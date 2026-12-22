"""
Servidor API del Tutor Visual de Adobe — FastAPI Async + RAG Híbrido + SSE Streaming
------------------------------------------------------------------------------------
En 3 líneas, ¿qué hace este archivo?
1. Expone una API asíncrona con FastAPI sobre el motor RAG híbrido (bge-m3 + BM25F español),
   entregando la guía interactiva en ~18 ms y transmitiendo la orientación de qwen2.5:3b por SSE.
2. Optimiza Ollama (cliente persistente 127.0.0.1, num_ctx=1024, keep_alive=30m, warm-up
   en segundo plano, control de concurrencia y caché LRU de aula para consultas repetidas).
3. Sirve la interfaz conversacional minimalista, un catálogo ligero (/guias) para menús
   desplegables y los archivos .gif con caché de navegador de 7 días.
"""

from __future__ import annotations

import asyncio
import copy
import hmac
import os
import socket
import time
from collections import OrderedDict
from collections.abc import AsyncIterable
from contextlib import asynccontextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Annotated, Any, Dict, List, Literal, Optional, Tuple

import numpy as np
import ollama
import uvicorn
from fastapi import FastAPI, Header, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.sse import EventSourceResponse, ServerSentEvent
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from buscador_rag import (
    EMBED_KEEP_ALIVE,
    MODELO_EMBEDDINGS,
    OLLAMA_HOST,
    OLLAMA_NUM_THREAD,
    UMBRAL_ALTERNATIVA,
    UMBRAL_SIMILITUD,
    buscar_guias_con_vector_async,
    crear_cliente_ollama_async,
    detectar_rama_recomendada,
    indexar_base_datos,
    indice_hibrido,
    inicializar_almacen_vectores,
    listar_modelos_ollama,
    normalizar_texto,
    obtener_guia_por_id,
    verificar_ollama,
)


# ==============================================================================
# CONFIGURACIÓN OPTIMIZADA PARA KAMRUI E3B (Ryzen 5 7530U · 6C/12T · 16 GB RAM)
# ==============================================================================
MODELO_CHAT = os.getenv("TUTOR_MODELO_CHAT", "qwen2.5:3b")
CHAT_KEEP_ALIVE = os.getenv("TUTOR_CHAT_KEEP_ALIVE", "60m")
CHAT_NUM_THREAD = int(os.getenv("TUTOR_NUM_THREAD", str(OLLAMA_NUM_THREAD)))  # 6 núcleos físicos Zen 3
# Prompt + few-shot + ficha + 85 tokens salida < 380 tokens: num_ctx=512 reduce tráfico KV en LPDDR4X
CHAT_NUM_CTX = int(os.getenv("TUTOR_CHAT_NUM_CTX", "512"))
CHAT_NUM_BATCH = int(os.getenv("TUTOR_CHAT_NUM_BATCH", "256"))
CHAT_NUM_PREDICT = int(os.getenv("TUTOR_CHAT_NUM_PREDICT", "85"))

# En CPU (LPDDR4X 16 GB, TDP 15-28 W), 1 inferencia LLM a la vez rinde más y evita throttling;
# si la cola supera LLM_MAX_ESPERA_COLA_SEG, el alumno recibe respaldo factual inmediato sin bloqueo.
MAX_CONCURRENCIA_LLM = int(os.getenv("TUTOR_MAX_CONCURRENCIA_LLM", "1"))
MAX_CONCURRENCIA_EMBED = int(os.getenv("TUTOR_MAX_CONCURRENCIA_EMBED", "2"))
LLM_MAX_ESPERA_COLA_SEG = float(os.getenv("TUTOR_LLM_MAX_ESPERA_COLA_SEG", "3.5"))

# Caché de aula para toda una clase (1 hora, 512 respuestas en RAM < 5 MB)
CACHE_CAPACIDAD = int(os.getenv("TUTOR_CACHE_CAPACIDAD", "512"))
CACHE_TTL_SEG = float(os.getenv("TUTOR_CACHE_TTL_SEG", "3600"))
# Caché LLM de 2 niveles: semántica (coseno >= 0.93) + por (programa, guia_id, rama_id)
CACHE_SEMANTICA_UMBRAL = float(os.getenv("TUTOR_CACHE_SEMANTICA_UMBRAL", "0.93"))
CACHE_POR_GUIA_ACTIVO = os.getenv("TUTOR_CACHE_POR_GUIA", "1").strip().lower() not in {"0", "false", "no"}
MARGEN_AMBIGUEDAD = float(os.getenv("TUTOR_MARGEN_AMBIGUEDAD", "0.06"))

CARPETA_MEDIA = Path("media")
CARPETA_FRONTEND = Path("frontend")
HOST_SERVIDOR = os.getenv("TUTOR_HOST", "0.0.0.0")
PUERTO_SERVIDOR = int(os.getenv("TUTOR_PUERTO", "8000"))
ADMIN_TOKEN = os.getenv("TUTOR_ADMIN_TOKEN", "").strip()
HOSTS_LOCALES_ADMIN = {"127.0.0.1", "::1", "localhost"}
HEADERS_PROXY_EXTERNO = (
    "cf-connecting-ip",
    "cf-ray",
    "cf-visitor",
    "x-forwarded-for",
    "x-real-ip",
    "forwarded",
)

ProgramaValido = Literal["illustrator", "photoshop", "indesign", "todos"]
PROGRAMAS_PERMITIDOS = {"illustrator", "photoshop", "indesign", "todos"}

# Prompt sobrio + few-shot para qwen2.5:3b: máxima fidelidad factual, tono natural y cero alucinaciones
SYSTEM_PROMPT = """Eres el tutor de diseño digital de Adobe (Illustrator, Photoshop e InDesign).
Responde en español natural y cercano, en 1 o 2 oraciones breves (máximo 40 palabras).
Reglas obligatorias:
1. Copia el nombre de la Guía, la Ruta exacta y el Atajo tal cual aparecen en la FICHA. Jamás inventes letras de atajo ni menús que no estén en la FICHA.
2. No describas gestos ni pasos adicionales: el estudiante seguirá la guía visual interactiva.
3. Si la ficha incluye un botón recomendado, dile exactamente qué botón elegir en la guía."""

FEW_SHOT_EJEMPLOS: List[Dict[str, str]] = [
    {
        "role": "user",
        "content": (
            'Pregunta: "como recortar una foto"\n'
            "FICHA:\n"
            "Guía: Herramienta Recortar\n"
            "Ruta exacta: Barra de herramientas izquierda > Recortar\n"
            "Atajo: C"
        ),
    },
    {
        "role": "assistant",
        "content": (
            "Para eso usa la **Herramienta Recortar** (atajo **C**), ubicada en la barra de herramientas izquierda. "
            "Sigue los pasos de la guía interactiva."
        ),
    },
    {
        "role": "user",
        "content": (
            'Pregunta: "como exportar mi proyecto para web"\n'
            "FICHA:\n"
            "Guía: Exportar archivo final (PNG, JPG y PDF)\n"
            "Ruta exacta: Archivo > Exportar > Exportar como\n"
            'Botón recomendado en la guía: "Imagen ligera para pantalla (PNG o JPG)"'
        ),
    },
    {
        "role": "assistant",
        "content": (
            "Usa **Exportar archivo final (PNG, JPG y PDF)** desde **Archivo > Exportar > Exportar como**. "
            'En la guía interactiva elige la opción **"Imagen ligera para pantalla (PNG o JPG)"**.'
        ),
    },
]


# ==============================================================================
# CACHÉS EN MEMORIA (RESPUESTAS DE AULA + EXISTENCIA DE MEDIA)
# ==============================================================================
@dataclass
class _EntradaCacheRespuesta:
    timestamp: float
    payload: Dict[str, Any]


class CacheRespuestas:
    """Caché LRU con TTL para consultas repetidas en salón de clases."""

    def __init__(self, capacidad: int = 128, ttl_segundos: float = 600.0) -> None:
        self.capacidad = capacidad
        self.ttl_segundos = ttl_segundos
        self._datos: OrderedDict[Tuple[str, str, bool], _EntradaCacheRespuesta] = OrderedDict()

    def get(self, clave: Tuple[str, str, bool]) -> Optional[Dict[str, Any]]:
        entrada = self._datos.get(clave)
        if entrada is None:
            return None
        if (time.monotonic() - entrada.timestamp) > self.ttl_segundos:
            self._datos.pop(clave, None)
            return None
        self._datos.move_to_end(clave)
        return copy.deepcopy(entrada.payload)

    def set(self, clave: Tuple[str, str, bool], payload: Dict[str, Any]) -> None:
        self._datos[clave] = _EntradaCacheRespuesta(
            timestamp=time.monotonic(),
            payload=copy.deepcopy(payload),
        )
        self._datos.move_to_end(clave)
        if len(self._datos) > self.capacidad:
            self._datos.popitem(last=False)

    def clear(self) -> None:
        self._datos.clear()

    def __len__(self) -> int:
        return len(self._datos)


class CacheMedia:
    """Evita llamadas repetitivas a Path.is_file() en disco con refresco cada 15 s."""

    def __init__(self, ttl_segundos: float = 15.0) -> None:
        self.ttl_segundos = ttl_segundos
        self._datos: Dict[str, Tuple[float, bool]] = {}

    def existe(self, ruta_limpia: str) -> bool:
        ahora = time.monotonic()
        registro = self._datos.get(ruta_limpia)
        if registro is not None and (ahora - registro[0]) < self.ttl_segundos:
            return registro[1]
        resultado = Path(ruta_limpia).is_file()
        self._datos[ruta_limpia] = (ahora, resultado)
        return resultado

    def clear(self) -> None:
        self._datos.clear()


@dataclass
class _EntradaSemanticaLLM:
    timestamp: float
    vector_norm: np.ndarray
    mensaje_ia: str


class CacheOrientacionLLM:
    """
    Caché de 2 niveles para la orientación generada por qwen2.5:3b en aula:
    - Nivel 1A (Semántica): reutiliza la orientación si el vector de pregunta tiene
      similitud coseno >= umbral_semantico dentro del mismo (programa, guia_id, rama_id).
    - Nivel 1B (Por guía + rama): para consultas inequívocas (sin empate cercano entre guías),
      reutiliza la orientación ya generada para (programa, guia_id, rama_id) ante cualquier paráfrasis.
    """

    def __init__(
        self,
        capacidad_guias: int = 512,
        max_vectores_por_clave: int = 6,
        ttl_segundos: float = 3600.0,
        umbral_semantico: float = 0.93,
    ) -> None:
        self.capacidad_guias = capacidad_guias
        self.max_vectores_por_clave = max_vectores_por_clave
        self.ttl_segundos = ttl_segundos
        self.umbral_semantico = umbral_semantico
        self._por_guia: OrderedDict[Tuple[str, str, str], Tuple[float, str]] = OrderedDict()
        self._semantico: OrderedDict[Tuple[str, str, str], List[_EntradaSemanticaLLM]] = OrderedDict()

    @staticmethod
    def _normalizar_vector(vector: Optional[List[float]]) -> Optional[np.ndarray]:
        if not vector:
            return None
        arr = np.asarray(vector, dtype=np.float32)
        norma = float(np.linalg.norm(arr))
        if norma <= 0.0:
            return None
        return arr / norma

    def buscar(
        self,
        programa: str,
        guia_id: str,
        rama_id: Optional[str],
        vector_pregunta: Optional[List[float]],
        permitir_por_guia: bool = True,
    ) -> Optional[Tuple[str, str]]:
        """
        Devuelve (mensaje_ia, origen) donde origen es 'semantica' o 'guia', o None si hay miss.
        """
        ahora = time.monotonic()
        clave = (programa, guia_id, rama_id or "")

        # 1A. Coincidencia semántica sobre el vector de consulta (siempre segura: misma guía y rama)
        q_norm = self._normalizar_vector(vector_pregunta)
        if q_norm is not None and clave in self._semantico:
            vigentes = [
                e for e in self._semantico[clave]
                if (ahora - e.timestamp) <= self.ttl_segundos
            ]
            if vigentes:
                self._semantico[clave] = vigentes
                self._semantico.move_to_end(clave)
                mejor_sim = -1.0
                mejor_msg = ""
                for entrada in vigentes:
                    if entrada.vector_norm.shape == q_norm.shape:
                        sim = float(np.dot(entrada.vector_norm, q_norm))
                        if sim > mejor_sim:
                            mejor_sim = sim
                            mejor_msg = entrada.mensaje_ia
                if mejor_sim >= self.umbral_semantico and mejor_msg:
                    return mejor_msg, "semantica"
            else:
                self._semantico.pop(clave, None)

        # 1B. Caché directa por (programa, guia_id, rama_id) para consultas inequívocas en clase
        if permitir_por_guia and CACHE_POR_GUIA_ACTIVO and clave in self._por_guia:
            ts, msg = self._por_guia[clave]
            if (ahora - ts) <= self.ttl_segundos:
                self._por_guia.move_to_end(clave)
                return msg, "guia"
            self._por_guia.pop(clave, None)

        return None

    def guardar(
        self,
        programa: str,
        guia_id: str,
        rama_id: Optional[str],
        vector_pregunta: Optional[List[float]],
        mensaje_ia: str,
        guardar_por_guia: bool = True,
    ) -> None:
        texto = (mensaje_ia or "").strip()
        if not texto:
            return
        ahora = time.monotonic()
        clave = (programa, guia_id, rama_id or "")

        if guardar_por_guia and CACHE_POR_GUIA_ACTIVO:
            self._por_guia[clave] = (ahora, texto)
            self._por_guia.move_to_end(clave)
            if len(self._por_guia) > self.capacidad_guias:
                self._por_guia.popitem(last=False)

        q_norm = self._normalizar_vector(vector_pregunta)
        if q_norm is not None:
            lista = self._semantico.get(clave, [])
            lista = [e for e in lista if (ahora - e.timestamp) <= self.ttl_segundos]
            lista.append(_EntradaSemanticaLLM(timestamp=ahora, vector_norm=q_norm, mensaje_ia=texto))
            if len(lista) > self.max_vectores_por_clave:
                lista = lista[-self.max_vectores_por_clave :]
            self._semantico[clave] = lista
            self._semantico.move_to_end(clave)
            if len(self._semantico) > self.capacidad_guias:
                self._semantico.popitem(last=False)

    def clear(self) -> None:
        self._por_guia.clear()
        self._semantico.clear()

    def __len__(self) -> int:
        return max(len(self._por_guia), len(self._semantico))


# Estado compartido gestionado en el ciclo de vida de FastAPI
class EstadoServidor:
    def __init__(self) -> None:
        self.coleccion: Any = None
        self.cliente_ollama: Optional[ollama.AsyncClient] = None
        self.semaforo_llm: asyncio.Semaphore = asyncio.Semaphore(MAX_CONCURRENCIA_LLM)
        self.semaforo_embed: asyncio.Semaphore = asyncio.Semaphore(MAX_CONCURRENCIA_EMBED)
        self.lock_recarga: asyncio.Lock = asyncio.Lock()
        self.embeddings_disponible: bool = False
        self.modelo_chat_disponible: bool = False
        self.cache_respuestas: CacheRespuestas = CacheRespuestas(
            capacidad=CACHE_CAPACIDAD,
            ttl_segundos=CACHE_TTL_SEG,
        )
        self.cache_orientacion: CacheOrientacionLLM = CacheOrientacionLLM(
            capacidad_guias=CACHE_CAPACIDAD,
            ttl_segundos=CACHE_TTL_SEG,
            umbral_semantico=CACHE_SEMANTICA_UMBRAL,
        )
        self.cache_media: CacheMedia = CacheMedia(ttl_segundos=15.0)
        self.total_consultas: int = 0
        self.cache_hits: int = 0
        self.llm_cache_hits: int = 0
        self.llm_llamadas: int = 0
        self.fallbacks_por_cola: int = 0
        self.suma_busqueda_ms: float = 0.0
        self.tarea_warmup: Optional[asyncio.Task] = None


estado = EstadoServidor()


def _detectar_ip_lan() -> Optional[str]:
    """Detecta la IP local de la red Ethernet/LAN para compartir con el aula."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except Exception:
        return None


# ==============================================================================
# UTILIDADES: MODELOS, MEDIA Y CONTEXTO COMPACTO PARA EL LLM
# ==============================================================================
def verificar_modelo_chat() -> bool:
    """Comprueba si el modelo de chat (qwen2.5:3b) está descargado en Ollama."""
    try:
        nombres = listar_modelos_ollama()
        return any(MODELO_CHAT in nombre for nombre in nombres)
    except Exception:
        return False


def _actualizar_media_en_pasos_inplace(pasos: List[Dict[str, Any]]) -> None:
    """Actualiza 'media_url' y 'media_existe' in-place consultando CacheMedia (TTL 15 s)."""
    for bloque in pasos:
        if bloque.get("tipo") == "bifurcacion":
            for rama in bloque.get("ramas", []):
                _actualizar_media_en_pasos_inplace(rama.get("pasos", []))
        else:
            ruta_relativa = bloque.get("media", "")
            if ruta_relativa:
                ruta_limpia = ruta_relativa.replace("\\", "/").lstrip("/")
                bloque["media_url"] = f"/{ruta_limpia}"
                bloque["media_existe"] = estado.cache_media.existe(ruta_limpia)
            else:
                bloque["media_url"] = None
                bloque["media_existe"] = False


def preparar_media_en_pasos(pasos: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Enriquece pasos y ramas con 'media_url' y 'media_existe' usando caché ligera."""
    pasos_enriquecidos = copy.deepcopy(pasos)
    _actualizar_media_en_pasos_inplace(pasos_enriquecidos)
    return pasos_enriquecidos


def preparar_ficha_para_web(ficha: Dict[str, Any]) -> Dict[str, Any]:
    """Devuelve una copia de la ficha lista para la interfaz web."""
    ficha_web = copy.deepcopy(ficha)
    _actualizar_media_en_pasos_inplace(ficha_web.get("pasos", []))
    return ficha_web


def _refrescar_media_en_cache_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """
    Refresca los flags 'media_existe' en una respuesta recuperada de CacheRespuestas
    para que nuevas animaciones subidas con -SoloMedia aparezcan en ≤15 s sin esperar 1 h.
    """
    guia = payload.get("guia")
    if isinstance(guia, dict) and isinstance(guia.get("pasos"), list):
        _actualizar_media_en_pasos_inplace(guia["pasos"])
    return payload


def _verificar_acceso_admin(request: Request, x_admin_token: Optional[str]) -> None:
    """
    Restringe endpoints administrativos a loopback local directo (127.0.0.1 / ::1
    sin cabeceras de proxy/túnel como CF-Connecting-IP o X-Forwarded-For) o a
    clientes que envíen el header X-Admin-Token coincidente con TUTOR_ADMIN_TOKEN.
    """
    if ADMIN_TOKEN and x_admin_token and hmac.compare_digest(x_admin_token.strip(), ADMIN_TOKEN):
        return
    client_host = request.client.host if request.client else ""
    viene_de_proxy = any(request.headers.get(h) for h in HEADERS_PROXY_EXTERNO)
    if client_host in HOSTS_LOCALES_ADMIN and not viene_de_proxy:
        return
    raise HTTPException(
        status_code=403,
        detail="Acceso administrativo denegado. Usa 127.0.0.1 local directo o envía un header X-Admin-Token válido.",
    )


def _texto_respaldo_guia(ficha: Dict[str, Any], rama_sugerida: Optional[Dict[str, Any]] = None) -> str:
    """Mensaje limpio, instantáneo y sin alucinaciones cuando se omite o falla el LLM."""
    titulo = ficha.get("titulo", "esta herramienta")
    atajos = ficha.get("atajo_teclado", {}) or {}
    atajo_win = str(atajos.get("windows", "")).strip()
    atajo_txt = (
        f" (atajo: **{atajo_win}**)"
        if atajo_win and "sin atajo" not in atajo_win.lower()
        else ""
    )

    if rama_sugerida and rama_sugerida.get("etiqueta_boton"):
        return (
            f"Para esto usa **{titulo}**{atajo_txt}. "
            f"Al llegar a la pregunta de la guía, elige **\"{rama_sugerida['etiqueta_boton']}\"**."
        )
    return f"Para resolverlo usa **{titulo}**{atajo_txt}. Puedes seguir los pasos visuales aquí o abrir la ruta completa."


def resumir_ficha_para_ia(
    ficha: Dict[str, Any],
    rama_sugerida: Optional[Dict[str, Any]] = None,
) -> str:
    """
    Extrae exclusivamente los hechos estructurados (título, ruta exacta, atajo y botón recomendado)
    para que qwen2.5:3b redacte una orientación impecable sin mezclar ni inventar pasos.
    """
    lineas = [
        f"Guía: {ficha.get('titulo', '')}",
        f"Ruta exacta: {ficha.get('ruta_resumen', '')}",
    ]

    atajos = ficha.get("atajo_teclado", {}) or {}
    win = str(atajos.get("windows", "")).strip()
    mac = str(atajos.get("mac", "")).strip()
    if win and "sin atajo" not in win.lower():
        if mac and mac != win:
            lineas.append(f"Atajo: Windows ({win}) / Mac ({mac})")
        else:
            lineas.append(f"Atajo: {win}")

    if rama_sugerida and rama_sugerida.get("etiqueta_boton"):
        lineas.append(f'Botón recomendado en la guía: "{rama_sugerida["etiqueta_boton"]}"')
    else:
        etiquetas: List[str] = []
        for bloque in ficha.get("pasos", []):
            if bloque.get("tipo") == "bifurcacion":
                for rama in bloque.get("ramas", []):
                    etq = str(rama.get("etiqueta_boton", "")).strip()
                    if etq:
                        etiquetas.append(f'"{etq}"')
        if etiquetas:
            lineas.append(f"Opciones dentro de la guía: {', '.join(etiquetas)}")

    return "\n".join(lineas)


def _construir_mensajes_chat(
    pregunta_alumno: str,
    ficha: Dict[str, Any],
    rama_sugerida: Optional[Dict[str, Any]] = None,
) -> List[Dict[str, str]]:
    contexto = resumir_ficha_para_ia(ficha, rama_sugerida=rama_sugerida)
    mensaje_usuario = f'Pregunta: "{pregunta_alumno}"\nFICHA:\n{contexto}'
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        *FEW_SHOT_EJEMPLOS,
        {"role": "user", "content": mensaje_usuario},
    ]


def _opciones_ollama_chat() -> Dict[str, Any]:
    return {
        "temperature": 0.1,
        "top_p": 0.85,
        "repeat_penalty": 1.08,
        "num_ctx": CHAT_NUM_CTX,
        "num_batch": CHAT_NUM_BATCH,
        "num_thread": CHAT_NUM_THREAD,
        "num_predict": CHAT_NUM_PREDICT,
    }


async def _adquirir_slot_llm_con_limite() -> bool:
    """
    Intenta tomar el turno exclusivo de CPU para el LLM sin exceder LLM_MAX_ESPERA_COLA_SEG.
    Si el aula satura momentáneamente la mini-PC, devuelve False para usar respaldo instantáneo.
    """
    try:
        await asyncio.wait_for(estado.semaforo_llm.acquire(), timeout=LLM_MAX_ESPERA_COLA_SEG)
        return True
    except asyncio.TimeoutError:
        estado.fallbacks_por_cola += 1
        return False


async def generar_intro_con_ia_async(
    pregunta_alumno: str,
    ficha: Dict[str, Any],
    rama_sugerida: Optional[Dict[str, Any]] = None,
) -> str:
    """Genera la orientación completa de forma asíncrona protegiendo la CPU ante picos."""
    respaldo = _texto_respaldo_guia(ficha, rama_sugerida)
    if not estado.modelo_chat_disponible or estado.cliente_ollama is None:
        return respaldo

    if not await _adquirir_slot_llm_con_limite():
        return respaldo

    mensajes = _construir_mensajes_chat(pregunta_alumno, ficha, rama_sugerida)
    try:
        respuesta = await estado.cliente_ollama.chat(
            model=MODELO_CHAT,
            messages=mensajes,
            keep_alive=CHAT_KEEP_ALIVE,
            options=_opciones_ollama_chat(),
        )
        contenido = (
            respuesta["message"]["content"]
            if isinstance(respuesta, dict)
            else respuesta.message.content
        )
        texto_limpio = str(contenido or "").strip()
        return texto_limpio if texto_limpio else respaldo
    except Exception as error:
        print(f"⚠️ Aviso: {MODELO_CHAT} no respondió ({error}). Usando texto de respaldo.")
        return respaldo
    finally:
        estado.semaforo_llm.release()


async def _precalentar_modelos() -> None:
    """
    Pre-carga secuencial de bge-m3 y qwen2.5:3b en RAM con exactamente los mismos
    parámetros (num_ctx, num_batch, num_thread) para evitar recargas en la primera consulta.
    """
    if estado.cliente_ollama is None:
        return
    try:
        if estado.embeddings_disponible:
            await estado.cliente_ollama.embed(
                model=MODELO_EMBEDDINGS,
                input="warmup",
                keep_alive=EMBED_KEEP_ALIVE,
                options={"num_thread": CHAT_NUM_THREAD},
            )
        if estado.modelo_chat_disponible:
            opts_warmup = _opciones_ollama_chat()
            opts_warmup["num_predict"] = 1
            await estado.cliente_ollama.chat(
                model=MODELO_CHAT,
                messages=[{"role": "system", "content": SYSTEM_PROMPT}, *FEW_SHOT_EJEMPLOS, {"role": "user", "content": "ok"}],
                keep_alive=CHAT_KEEP_ALIVE,
                options=opts_warmup,
            )
        print(
            f"🔥 Modelos precalentados en RAM (num_thread={CHAT_NUM_THREAD}, "
            f"num_ctx={CHAT_NUM_CTX}, keep_alive={CHAT_KEEP_ALIVE})."
        )
    except Exception as error:
        print(f"ℹ️ Warm-up omitido: {error}")


# ==============================================================================
# ARCHIVOS ESTÁTICOS CON POLÍTICAS DE CACHÉ DIFERENCIADAS
# ==============================================================================
class MediaConCache(StaticFiles):
    """Sirve archivos .gif con caché de 7 días (reutilización de pasos compartidos)."""

    async def get_response(self, path: str, scope):
        respuesta = await super().get_response(path, scope)
        if respuesta.status_code == 200:
            respuesta.headers["Cache-Control"] = "public, max-age=604800"
        return respuesta


class FrontendSinCacheObsoleto(StaticFiles):
    """
    Evita que CSS/JS actualizados queden atrapados en caché agresiva del navegador,
    pero aplica caché inmutable (30 días) a fuentes locales .woff2 para uso offline LAN.
    """

    async def get_response(self, path: str, scope):
        respuesta = await super().get_response(path, scope)
        if respuesta.status_code == 200:
            if path.lower().endswith((".woff2", ".woff")):
                respuesta.headers["Cache-Control"] = "public, max-age=2592000, immutable"
            else:
                respuesta.headers["Cache-Control"] = "no-cache"
        return respuesta


# ==============================================================================
# CICLO DE VIDA DE LA APLICACIÓN
# ==============================================================================
@asynccontextmanager
async def ciclo_de_vida(app: FastAPI):
    """Inicialización no bloqueante, indexación incremental y warm-up en segundo plano."""
    print(f"\n🚀 Iniciando Servidor API del Tutor Adobe (Ollama: {OLLAMA_HOST})...")
    CARPETA_MEDIA.mkdir(parents=True, exist_ok=True)
    CARPETA_FRONTEND.mkdir(parents=True, exist_ok=True)
    (CARPETA_MEDIA / "illustrator" / "comunes").mkdir(parents=True, exist_ok=True)

    estado.cliente_ollama = crear_cliente_ollama_async()
    estado.embeddings_disponible = verificar_ollama(salir_si_falla=False)
    estado.modelo_chat_disponible = verificar_modelo_chat()

    if estado.modelo_chat_disponible:
        print(
            f"🤖 Modelo de chat '{MODELO_CHAT}' detectado "
            f"(perfil KAMRUI E3B: num_thread={CHAT_NUM_THREAD}, num_ctx={CHAT_NUM_CTX}, "
            f"max_concurrencia={MAX_CONCURRENCIA_LLM})."
        )
    else:
        print(f"⚠️ No se encontró '{MODELO_CHAT}' en Ollama. Funcionará con respuestas de respaldo.")

    coleccion = inicializar_almacen_vectores()
    estado.coleccion = coleccion

    if estado.embeddings_disponible:
        total = await asyncio.to_thread(indexar_base_datos, coleccion)
        print(f"📚 Base de datos lista con {total} guías cargadas.")
        estado.tarea_warmup = asyncio.create_task(_precalentar_modelos())
    else:
        print("⚠️ Embeddings no disponibles al arranque; usa POST /recargar cuando enciendas Ollama.")

    ip_lan = _detectar_ip_lan()
    print(f"🎨 Interfaz local:              http://127.0.0.1:{PUERTO_SERVIDOR}/")
    if ip_lan:
        print(f"🌐 Acceso aula (Ethernet LAN):  http://{ip_lan}:{PUERTO_SERVIDOR}/")
    print(f"🧪 Documentación OpenAPI:       http://127.0.0.1:{PUERTO_SERVIDOR}/docs\n")

    yield

    if estado.tarea_warmup and not estado.tarea_warmup.done():
        estado.tarea_warmup.cancel()
    print("\n👋 Cerrando Servidor API del Tutor Adobe...")


app = FastAPI(
    title="Tutor Visual de Adobe",
    description="API asíncrona del Tutor Visual Conversacional para Illustrator, Photoshop e InDesign.",
    version="2.0.0",
    lifespan=ciclo_de_vida,
)

# Nota CORS: allow_origins=['*'] no debe combinarse con allow_credentials=True
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)
# Compresión GZip ligera (nivel 4 = bajo uso de CPU en 15 W; excluye SSE y .gif automáticamente)
app.add_middleware(GZipMiddleware, minimum_size=1024, compresslevel=4)

CARPETA_MEDIA.mkdir(parents=True, exist_ok=True)
CARPETA_FRONTEND.mkdir(parents=True, exist_ok=True)
app.mount("/media", MediaConCache(directory=str(CARPETA_MEDIA)), name="media")
app.mount("/static", FrontendSinCacheObsoleto(directory=str(CARPETA_FRONTEND)), name="static")


# ==============================================================================
# RUTA PRINCIPAL (INTERFAZ WEB CONVERSACIONAL)
# ==============================================================================
@app.get("/", include_in_schema=False)
def servir_interfaz_web():
    """Sirve frontend/index.html con revalidación limpia."""
    archivo_index = CARPETA_FRONTEND / "index.html"
    if archivo_index.is_file():
        return FileResponse(archivo_index, headers={"Cache-Control": "no-cache"})

    return HTMLResponse(
        content=(
            "<h2>Tutor Adobe API activo</h2>"
            "<p>No se encontró <code>frontend/index.html</code>. "
            "Prueba la API en <a href='/docs'>/docs</a>.</p>"
        ),
        status_code=200,
    )


# ==============================================================================
# ESQUEMAS DE ENTRADA Y SALIDA (PYDANTIC V2)
# ==============================================================================
class SolicitudPregunta(BaseModel):
    pregunta: str = Field(
        min_length=2,
        max_length=400,
        description="Duda escrita por el alumno en lenguaje natural.",
        examples=["como hacer un triangulo con medidas exactas"],
    )
    programa: str = Field(
        default="illustrator",
        description="Filtro de programa: illustrator, photoshop, indesign o todos.",
        examples=["illustrator"],
    )
    usar_ia: bool = Field(
        default=True,
        description="Si es False, responde al instante sin invocar qwen2.5:3b.",
    )


class AlternativaGuia(BaseModel):
    id: str
    titulo: str
    similitud_porcentaje: float


class RespuestaPregunta(BaseModel):
    encontrado: bool
    mensaje_ia: str
    similitud_porcentaje: float
    tiempo_segundos: float
    guia: Optional[Dict[str, Any]] = None
    alternativas: List[AlternativaGuia] = Field(default_factory=list)
    rama_sugerida: Optional[str] = None
    desde_cache: bool = False


class ItemCatalogo(BaseModel):
    id: str
    programa: str
    categoria: str
    titulo: str
    es_rescate: bool = False
    atajo_win: str = ""
    preguntas_frecuentes: List[str] = Field(default_factory=list)


class RespuestaCatalogo(BaseModel):
    total: int
    guias: List[ItemCatalogo]


# ==============================================================================
# LÓGICA COMPARTIDA DE RECUPERACIÓN RAG
# ==============================================================================
def _validar_programa(programa: str) -> str:
    programa_limpio = programa.strip().lower()
    if programa_limpio not in PROGRAMAS_PERMITIDOS:
        raise HTTPException(
            status_code=400,
            detail="Programa no válido. Usa: illustrator, photoshop, indesign o todos.",
        )
    return programa_limpio


async def _ejecutar_busqueda_rag(
    pregunta_limpia: str,
    programa_limpio: str,
) -> Tuple[Dict[str, Any], float]:
    """
    Ejecuta la recuperación híbrida asíncrona (~18 ms) y devuelve (paquete_retrieval, ms_busqueda).
    """
    if estado.coleccion is None or estado.cliente_ollama is None:
        raise HTTPException(status_code=503, detail="La base de datos aún no está inicializada.")
    if not estado.embeddings_disponible:
        raise HTTPException(
            status_code=503,
            detail=f"El modelo de embeddings '{MODELO_EMBEDDINGS}' no está disponible en Ollama.",
        )

    t0 = time.perf_counter()
    try:
        async with estado.semaforo_embed:
            resultados, _emb_hit, vector_pregunta = await buscar_guias_con_vector_async(
                pregunta_alumno=pregunta_limpia,
                cliente_async=estado.cliente_ollama,
                programa=programa_limpio,
                n_resultados=4,
            )
    except Exception as error:
        raise HTTPException(status_code=500, detail=f"Error en la búsqueda híbrida: {error}")

    busqueda_ms = round((time.perf_counter() - t0) * 1000, 1)
    estado.total_consultas += 1
    estado.suma_busqueda_ms += busqueda_ms

    if not resultados:
        return {
            "encontrado": False,
            "mensaje_base": "Todavía no hay guías cargadas para ese programa. Consulta con tu profesor en clase.",
            "similitud_porcentaje": 0.0,
            "guia": None,
            "alternativas": [],
            "rama_sugerida_obj": None,
            "vector_pregunta": vector_pregunta,
            "es_ambigua": False,
        }, busqueda_ms

    mejor = resultados[0]
    similitud_pct = round(mejor["similitud"] * 100, 1)

    alternativas = [
        AlternativaGuia(
            id=item["id"],
            titulo=item["ficha"].get("titulo", ""),
            similitud_porcentaje=round(item["similitud"] * 100, 1),
        )
        for item in resultados[1:]
        if item["similitud"] >= UMBRAL_ALTERNATIVA
    ]

    if mejor["similitud"] < UMBRAL_SIMILITUD:
        return {
            "encontrado": False,
            "mensaje_base": (
                "No tengo una guía verificada para esa herramienta o tarea todavía. "
                "Para no darte una ruta equivocada, pregúntale a tu profesor o describe "
                "el nombre del menú o herramienta con otras palabras."
            ),
            "similitud_porcentaje": similitud_pct,
            "guia": None,
            "alternativas": alternativas,
            "rama_sugerida_obj": None,
            "vector_pregunta": vector_pregunta,
            "es_ambigua": False,
        }, busqueda_ms

    ficha_lista = preparar_ficha_para_web(mejor["ficha"])
    rama_sugerida_obj = detectar_rama_recomendada(pregunta_limpia, ficha_lista)
    es_ambigua = (
        len(resultados) > 1
        and resultados[1]["similitud"] >= UMBRAL_ALTERNATIVA
        and (mejor["similitud"] - resultados[1]["similitud"]) < MARGEN_AMBIGUEDAD
    )

    return {
        "encontrado": True,
        "mensaje_base": _texto_respaldo_guia(ficha_lista, rama_sugerida_obj),
        "similitud_porcentaje": similitud_pct,
        "guia": ficha_lista,
        "alternativas": alternativas,
        "rama_sugerida_obj": rama_sugerida_obj,
        "vector_pregunta": vector_pregunta,
        "es_ambigua": es_ambigua,
    }, busqueda_ms


# ==============================================================================
# ENDPOINTS DE LA API
# ==============================================================================
@app.get("/salud", tags=["Sistema"])
def verificar_salud() -> Dict[str, Any]:
    """Comprueba estado del servidor, modelos Ollama y métricas en vivo."""
    programas = sorted({doc.programa for doc in indice_hibrido.docs})
    promedio_ms = (
        round(estado.suma_busqueda_ms / estado.total_consultas, 1)
        if estado.total_consultas > 0
        else 0.0
    )
    return {
        "estado": "activo" if estado.embeddings_disponible else "limitado",
        "perfil_hardware": "kamrui_e3b_cpu",
        "almacen_vectores": "numpy_npz",
        "guias_indexadas": len(indice_hibrido.docs),
        "programas_disponibles": programas,
        "modelo_embeddings": MODELO_EMBEDDINGS,
        "embeddings_disponible": estado.embeddings_disponible,
        "modelo_chat": MODELO_CHAT,
        "modelo_chat_disponible": estado.modelo_chat_disponible,
        "ajuste_cpu": {
            "num_thread": CHAT_NUM_THREAD,
            "num_ctx": CHAT_NUM_CTX,
            "max_concurrencia_llm": MAX_CONCURRENCIA_LLM,
            "llm_max_espera_cola_seg": LLM_MAX_ESPERA_COLA_SEG,
            "cache_semantica_umbral": CACHE_SEMANTICA_UMBRAL,
            "cache_por_guia": CACHE_POR_GUIA_ACTIVO,
        },
        "metricas": {
            "consultas_totales": estado.total_consultas,
            "cache_hits": estado.cache_hits,
            "llm_cache_hits": estado.llm_cache_hits,
            "llm_llamadas": estado.llm_llamadas,
            "cache_entradas": len(estado.cache_respuestas),
            "cache_orientaciones": len(estado.cache_orientacion),
            "fallbacks_por_cola": estado.fallbacks_por_cola,
            "busqueda_promedio_ms": promedio_ms,
        },
    }


@app.get("/guias", tags=["Tutor"])
def listar_guias(
    programa: Annotated[str, Query(description="Filtro por programa o 'todos'.")] = "todos",
) -> RespuestaCatalogo:
    """Devuelve el catálogo ligero de guías para poblar menús desplegables al instante."""
    programa_limpio = _validar_programa(programa)
    items = indice_hibrido.listar_catalogo(programa=programa_limpio)
    return RespuestaCatalogo(
        total=len(items),
        guias=[ItemCatalogo(**item) for item in items],
    )


@app.post("/preguntar", tags=["Tutor"])
async def preguntar_al_tutor(solicitud: SolicitudPregunta) -> RespuestaPregunta:
    """
    Flujo RAG híbrido completo (retrocompatible):
    1. Revisa caché de aula para respuestas repetidas (< 2 ms).
    2. Búsqueda híbrida (bge-m3 + BM25F español) en ~18 ms.
    3. Escudo anti-alucinaciones y generación breve con qwen2.5:3b.
    """
    inicio = time.perf_counter()
    pregunta_limpia = solicitud.pregunta.strip()
    programa_limpio = _validar_programa(solicitud.programa)

    clave_cache = (programa_limpio, normalizar_texto(pregunta_limpia), solicitud.usar_ia)
    en_cache = estado.cache_respuestas.get(clave_cache)
    if en_cache is not None:
        estado.cache_hits += 1
        _refrescar_media_en_cache_payload(en_cache)
        en_cache["tiempo_segundos"] = round(time.perf_counter() - inicio, 3)
        en_cache["desde_cache"] = True
        return RespuestaPregunta(**en_cache)

    paquete, _ms = await _ejecutar_busqueda_rag(pregunta_limpia, programa_limpio)

    if not paquete["encontrado"]:
        duracion = round(time.perf_counter() - inicio, 2)
        respuesta = RespuestaPregunta(
            encontrado=False,
            mensaje_ia=paquete["mensaje_base"],
            similitud_porcentaje=paquete["similitud_porcentaje"],
            tiempo_segundos=duracion,
            guia=None,
            alternativas=paquete["alternativas"],
        )
        estado.cache_respuestas.set(clave_cache, respuesta.model_dump())
        return respuesta

    ficha_lista = paquete["guia"]
    rama_obj = paquete["rama_sugerida_obj"]
    guia_id = str(ficha_lista.get("id", ""))
    rama_id = str(rama_obj.get("id_rama", "")) if rama_obj else ""
    desde_cache_llm = False

    if solicitud.usar_ia and estado.modelo_chat_disponible:
        hit_orientacion = estado.cache_orientacion.buscar(
            programa=programa_limpio,
            guia_id=guia_id,
            rama_id=rama_id,
            vector_pregunta=paquete.get("vector_pregunta"),
            permitir_por_guia=not paquete.get("es_ambigua", False),
        )
        if hit_orientacion is not None:
            mensaje_ia, _origen_cache = hit_orientacion
            estado.llm_cache_hits += 1
            desde_cache_llm = True
        else:
            fallbacks_antes = estado.fallbacks_por_cola
            estado.llm_llamadas += 1
            mensaje_ia = await generar_intro_con_ia_async(pregunta_limpia, ficha_lista, rama_obj)
            if estado.fallbacks_por_cola == fallbacks_antes:
                estado.cache_orientacion.guardar(
                    programa=programa_limpio,
                    guia_id=guia_id,
                    rama_id=rama_id,
                    vector_pregunta=paquete.get("vector_pregunta"),
                    mensaje_ia=mensaje_ia,
                    guardar_por_guia=not paquete.get("es_ambigua", False),
                )
    else:
        mensaje_ia = paquete["mensaje_base"]

    duracion = round(time.perf_counter() - inicio, 2)
    respuesta = RespuestaPregunta(
        encontrado=True,
        mensaje_ia=mensaje_ia,
        similitud_porcentaje=paquete["similitud_porcentaje"],
        tiempo_segundos=duracion,
        guia=ficha_lista,
        alternativas=paquete["alternativas"],
        rama_sugerida=rama_obj["etiqueta_boton"] if rama_obj else None,
        desde_cache=desde_cache_llm,
    )
    estado.cache_respuestas.set(clave_cache, respuesta.model_dump())
    return respuesta


@app.post("/preguntar/stream", response_class=EventSourceResponse, tags=["Tutor"])
async def preguntar_al_tutor_stream(
    solicitud: SolicitudPregunta,
) -> AsyncIterable[ServerSentEvent]:
    """
    Flujo RAG conversacional en streaming nativo (SSE):
    - Evento 'meta': entrega en ~20 ms la guía interactiva, confianza y alternativas.
    - Evento 'token': transmite progresivamente el texto de qwen2.5:3b.
    - Evento 'done': confirma cierre con tiempo total y estado de caché.
    """
    inicio = time.perf_counter()
    pregunta_limpia = solicitud.pregunta.strip()
    programa_limpio = _validar_programa(solicitud.programa)

    clave_cache = (programa_limpio, normalizar_texto(pregunta_limpia), solicitud.usar_ia)
    en_cache = estado.cache_respuestas.get(clave_cache)
    if en_cache is not None:
        estado.cache_hits += 1
        _refrescar_media_en_cache_payload(en_cache)
        yield ServerSentEvent(
            event="meta",
            data={
                "encontrado": en_cache["encontrado"],
                "similitud_porcentaje": en_cache["similitud_porcentaje"],
                "guia": en_cache["guia"],
                "alternativas": en_cache["alternativas"],
                "rama_sugerida": en_cache.get("rama_sugerida"),
                "busqueda_ms": round((time.perf_counter() - inicio) * 1000, 1),
                "desde_cache": True,
            },
        )
        yield ServerSentEvent(event="token", data={"texto": en_cache["mensaje_ia"]})
        yield ServerSentEvent(
            event="done",
            data={
                "mensaje_ia": en_cache["mensaje_ia"],
                "tiempo_segundos": round(time.perf_counter() - inicio, 3),
                "desde_cache": True,
            },
        )
        return

    paquete, busqueda_ms = await _ejecutar_busqueda_rag(pregunta_limpia, programa_limpio)
    alternativas_dump = [a.model_dump() for a in paquete["alternativas"]]
    rama_obj = paquete["rama_sugerida_obj"]
    rama_etiqueta = rama_obj["etiqueta_boton"] if rama_obj else None

    # 1. Entregar de inmediato la guía interactiva (~18 ms) sin esperar al LLM
    yield ServerSentEvent(
        event="meta",
        data={
            "encontrado": paquete["encontrado"],
            "similitud_porcentaje": paquete["similitud_porcentaje"],
            "guia": paquete["guia"],
            "alternativas": alternativas_dump,
            "rama_sugerida": rama_etiqueta,
            "busqueda_ms": busqueda_ms,
            "desde_cache": False,
        },
    )

    # 2. Si no hubo coincidencia o el usuario activó Modo Rápido (sin IA), terminar al instante
    if not paquete["encontrado"] or not solicitud.usar_ia or not estado.modelo_chat_disponible:
        texto_final = paquete["mensaje_base"]
        duracion = round(time.perf_counter() - inicio, 2)
        estado.cache_respuestas.set(
            clave_cache,
            {
                "encontrado": paquete["encontrado"],
                "mensaje_ia": texto_final,
                "similitud_porcentaje": paquete["similitud_porcentaje"],
                "tiempo_segundos": duracion,
                "guia": paquete["guia"],
                "alternativas": alternativas_dump,
                "rama_sugerida": rama_etiqueta,
                "desde_cache": False,
            },
        )
        yield ServerSentEvent(event="token", data={"texto": texto_final})
        yield ServerSentEvent(
            event="done",
            data={
                "mensaje_ia": texto_final,
                "tiempo_segundos": duracion,
                "desde_cache": False,
            },
        )
        return

    # 3. Revisar caché de orientación LLM de 2 niveles (semántica >= 0.93 + por guía/rama)
    ficha_lista = paquete["guia"]
    guia_id = str(ficha_lista.get("id", ""))
    rama_id = str(rama_obj.get("id_rama", "")) if rama_obj else ""
    es_ambigua = bool(paquete.get("es_ambigua", False))
    vector_pregunta = paquete.get("vector_pregunta")

    hit_orientacion = estado.cache_orientacion.buscar(
        programa=programa_limpio,
        guia_id=guia_id,
        rama_id=rama_id,
        vector_pregunta=vector_pregunta,
        permitir_por_guia=not es_ambigua,
    )
    if hit_orientacion is not None:
        texto_cache, origen_cache = hit_orientacion
        estado.llm_cache_hits += 1
        duracion = round(time.perf_counter() - inicio, 3)
        estado.cache_respuestas.set(
            clave_cache,
            {
                "encontrado": True,
                "mensaje_ia": texto_cache,
                "similitud_porcentaje": paquete["similitud_porcentaje"],
                "tiempo_segundos": duracion,
                "guia": ficha_lista,
                "alternativas": alternativas_dump,
                "rama_sugerida": rama_etiqueta,
                "desde_cache": True,
            },
        )
        yield ServerSentEvent(event="token", data={"texto": texto_cache})
        yield ServerSentEvent(
            event="done",
            data={
                "mensaje_ia": texto_cache,
                "tiempo_segundos": duracion,
                "desde_cache": True,
                "origen_cache_llm": origen_cache,
            },
        )
        return

    # 4. Streaming token a token con qwen2.5:3b (protegido con límite de espera en cola para aula)
    mensajes = _construir_mensajes_chat(pregunta_limpia, ficha_lista, rama_obj)
    fragmentos: List[str] = []
    uso_respaldo_por_cola = False
    hubo_error_stream = False

    if await _adquirir_slot_llm_con_limite():
        estado.llm_llamadas += 1
        try:
            flujo = await estado.cliente_ollama.chat(
                model=MODELO_CHAT,
                messages=mensajes,
                stream=True,
                keep_alive=CHAT_KEEP_ALIVE,
                options=_opciones_ollama_chat(),
            )
            async for parte in flujo:
                msg = parte.get("message") if isinstance(parte, dict) else getattr(parte, "message", None)
                trozo = (
                    msg.get("content", "")
                    if isinstance(msg, dict)
                    else getattr(msg, "content", "")
                )
                if trozo:
                    fragmentos.append(trozo)
                    yield ServerSentEvent(event="token", data={"texto": trozo})
        except Exception as error:
            hubo_error_stream = True
            print(f"⚠️ Aviso en stream ({MODELO_CHAT}): {error}. Usando texto de respaldo.")
            if not fragmentos:
                respaldo = paquete["mensaje_base"]
                fragmentos.append(respaldo)
                yield ServerSentEvent(event="token", data={"texto": respaldo})
        finally:
            estado.semaforo_llm.release()
    else:
        # La mini-PC está ocupada atendiendo a otro alumno: entregamos respaldo factual inmediato
        uso_respaldo_por_cola = True
        respaldo = paquete["mensaje_base"]
        fragmentos.append(respaldo)
        yield ServerSentEvent(event="token", data={"texto": respaldo})

    texto_final = "".join(fragmentos).strip() or paquete["mensaje_base"]
    duracion = round(time.perf_counter() - inicio, 2)

    if not uso_respaldo_por_cola and not hubo_error_stream:
        estado.cache_orientacion.guardar(
            programa=programa_limpio,
            guia_id=guia_id,
            rama_id=rama_id,
            vector_pregunta=vector_pregunta,
            mensaje_ia=texto_final,
            guardar_por_guia=not es_ambigua,
        )
        estado.cache_respuestas.set(
            clave_cache,
            {
                "encontrado": True,
                "mensaje_ia": texto_final,
                "similitud_porcentaje": paquete["similitud_porcentaje"],
                "tiempo_segundos": duracion,
                "guia": ficha_lista,
                "alternativas": alternativas_dump,
                "rama_sugerida": rama_etiqueta,
                "desde_cache": False,
            },
        )

    yield ServerSentEvent(
        event="done",
        data={
            "mensaje_ia": texto_final,
            "tiempo_segundos": duracion,
            "desde_cache": False,
            "respaldo_por_cola": uso_respaldo_por_cola,
        },
    )


@app.get("/guia/{guia_id}", tags=["Tutor"])
def obtener_guia_directa(guia_id: str) -> Dict[str, Any]:
    """
    Devuelve una guía exacta por su ID desde memoria en < 1 ms (sin pasar por el LLM).
    Usado por: guías de rescate, alternativas y el menú desplegable del catálogo.
    """
    if estado.coleccion is None:
        raise HTTPException(status_code=503, detail="Base de datos no disponible.")

    ficha = obtener_guia_por_id(estado.coleccion, guia_id)
    if not ficha:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontró ninguna guía con el ID '{guia_id}'.",
        )

    return {
        "encontrado": True,
        "guia": preparar_ficha_para_web(ficha),
    }


@app.post("/recargar", tags=["Administración"])
async def recargar_guias(
    request: Request,
    x_admin_token: Annotated[Optional[str], Header(alias="X-Admin-Token")] = None,
) -> Dict[str, Any]:
    """
    Re-lee los JSON y pasos base en 'datos/' con indexación incremental,
    limpia cachés y refresca el estado de los modelos de Ollama sin reiniciar.
    Protegido: requiere origen local (127.0.0.1/::1) o header X-Admin-Token válido.
    """
    _verificar_acceso_admin(request, x_admin_token)

    if estado.coleccion is None:
        raise HTTPException(status_code=503, detail="Base de datos no disponible.")

    async with estado.lock_recarga:
        try:
            embeddings_ok, chat_ok = await asyncio.gather(
                asyncio.to_thread(verificar_ollama, False),
                asyncio.to_thread(verificar_modelo_chat),
            )
            estado.embeddings_disponible = embeddings_ok
            estado.modelo_chat_disponible = chat_ok
            estado.cache_media.clear()
            estado.cache_respuestas.clear()
            estado.cache_orientacion.clear()

            if not estado.embeddings_disponible:
                raise HTTPException(
                    status_code=503,
                    detail=f"Ollama o el modelo '{MODELO_EMBEDDINGS}' no están disponibles.",
                )

            total = await asyncio.to_thread(indexar_base_datos, estado.coleccion)
            return {
                "estado": "recargado",
                "guias_indexadas": total,
                "modelo_chat_disponible": estado.modelo_chat_disponible,
            }
        except HTTPException:
            raise
        except Exception as error:
            raise HTTPException(status_code=500, detail=f"Error al recargar las guías: {error}")


# ==============================================================================
# PUNTO DE ENTRADA
# ==============================================================================
if __name__ == "__main__":
    uvicorn.run(
        "servidor_tutor:app",
        host=HOST_SERVIDOR,
        port=PUERTO_SERVIDOR,
        reload=False,
    )
