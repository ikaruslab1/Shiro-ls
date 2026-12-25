"""
Generador Automático del Inventario Maestro — Proyecto Shiro-ls
---------------------------------------------------------------
En 3 líneas, ¿qué hace este archivo?
1. Lee directamente todos tus JSON reales en 'datos/' (pasos_base_*.json y guías de Illustrator, Photoshop, InDesign, etc.) sin depender de listas manuales.
2. Escanea tu carpeta 'media/' para verificar qué archivos .gif ya existen, cuánto pesan en KB, cuáles faltan por grabar y si quedó algún archivo huérfano.
3. Genera 'INVENTARIO_MAESTRO.md' (o un archivo por programa con --por-programa) listo para llevar el control real de grabaciones.

Ejemplos de uso (desde la raíz de Shiro-ls):
  • Generar el inventario unificado (Illustrator + Photoshop + InDesign):
      python generar_inventario.py
  • Recargar y mostrar los recursos nuevos o eliminados respecto al inventario anterior:
      python generar_inventario.py --recargar
  • Generar un inventario separado por cada programa:
      python generar_inventario.py --por-programa
"""

import argparse
import json
import re
import sys
from collections import OrderedDict
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

EXTENSIONES_MEDIA = {".gif", ".webp", ".mp4", ".webm", ".png", ".jpg", ".jpeg"}
LIMITE_KB_ALERTA = 350.0  # Umbral informativo para detectar GIFs demasiado pesados

NOMBRES_BONITOS = {
    "illustrator": "Adobe Illustrator 2026",
    "photoshop": "Adobe Photoshop 2026",
    "indesign": "Adobe InDesign 2026",
}


def configurar_consola_utf8() -> None:
    """Evita errores de impresión de emojis o acentos en consolas Windows."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8")
            except Exception:
                pass


def clave_orden_natural(texto: Any) -> List[Any]:
    """Ordena IDs de forma natural (ai_001, ai_002 ... ai_010 ... ai_100)."""
    return [int(p) if p.isdigit() else p.lower() for p in re.split(r"(\d+)", str(texto))]


def escapar_md(texto: Any) -> str:
    """Escapa caracteres que romperían una tabla Markdown."""
    return str(texto or "").replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


def normalizar_ruta_relativa(ruta: str) -> str:
    """Normaliza separadores a '/' para comparar rutas entre Windows y Linux."""
    return ruta.strip().replace("\\", "/").lstrip("./")


def inspeccionar_archivo_media(raiz: Path, ruta_media: str) -> Tuple[bool, float]:
    """Devuelve (existe_en_disco, peso_en_kb)."""
    norm = normalizar_ruta_relativa(ruta_media)
    archivo = raiz / Path(*norm.split("/"))
    if archivo.is_file():
        return True, archivo.stat().st_size / 1024.0
    return False, 0.0


def formatear_atajo(atajo: Any) -> str:
    """Formatea atajos de teclado (string o diccionario windows/mac)."""
    if not atajo:
        return "—"
    if isinstance(atajo, str):
        limpio = atajo.strip()
        if not limpio or limpio.lower() in {"sin atajo fijo", "ninguno", "n/a", "-"}:
            return "—"
        return f"`{escapar_md(limpio)}`"
    if isinstance(atajo, dict):
        win = str(atajo.get("windows", "")).strip()
        mac = str(atajo.get("mac", "")).strip()
        sin_win = not win or win.lower() in {"sin atajo fijo", "ninguno", "n/a", "-"}
        sin_mac = not mac or mac.lower() in {"sin atajo fijo", "ninguno", "n/a", "-"}
        if sin_win and sin_mac:
            return "—"
        if win == mac:
            return f"`{escapar_md(win)}`"
        partes = []
        if not sin_win:
            partes.append(f"Win: `{escapar_md(win)}`")
        if not sin_mac:
            partes.append(f"Mac: `{escapar_md(mac)}`")
        return " / ".join(partes)
    return "—"


def analizar_pasos(
    pasos: List[Any],
    refs: List[str],
    medias_propias: List[str],
    ramas_resumen: List[str],
    rescates_destino: List[str],
) -> None:
    """Recorre recursivamente pasos y bifurcaciones para extraer referencias, ramas y archivos multimedia."""
    for item in pasos:
        if not isinstance(item, dict):
            continue

        if item.get("tipo") == "bifurcacion":
            ramas = item.get("ramas", [])
            etiquetas: List[str] = []
            for rama in ramas:
                if not isinstance(rama, dict):
                    continue
                etiqueta = (
                    rama.get("etiqueta_boton")
                    or rama.get("titulo")
                    or rama.get("id_rama")
                    or "Opción"
                )
                etiquetas.append(str(etiqueta))
                analizar_pasos(
                    rama.get("pasos", []),
                    refs,
                    medias_propias,
                    ramas_resumen,
                    rescates_destino,
                )
            if etiquetas:
                resumen_corto = " / ".join(e[:45] + ("…" if len(e) > 45 else "") for e in etiquetas)
                ramas_resumen.append(f"🔀 {len(etiquetas)} ramas: {resumen_corto}")
            continue

        if "ref" in item:
            ref_id = str(item["ref"])
            if ref_id not in refs:
                refs.append(ref_id)
            # Si sobrescribe media sobre un paso base, registrarla como media propia
            if item.get("media"):
                m = normalizar_ruta_relativa(str(item["media"]))
                if m not in medias_propias:
                    medias_propias.append(m)
        else:
            if item.get("media"):
                m = normalizar_ruta_relativa(str(item["media"]))
                if m not in medias_propias:
                    medias_propias.append(m)

        rescate = item.get("rescate")
        if isinstance(rescate, dict) and rescate.get("guia_rescate_id"):
            rid = str(rescate["guia_rescate_id"])
            if rid not in rescates_destino:
                rescates_destino.append(rid)


def cargar_datos_proyecto(carpeta_datos: Path) -> Tuple[Dict[str, Dict[str, dict]], Dict[str, List[dict]]]:
    """
    Carga automáticamente todos los archivos 'pasos_base_*.json' y archivos de guías
    de la carpeta datos/, ignorando archivos auxiliares (sinonimos, bloques sueltos).
    """
    if not carpeta_datos.is_dir():
        print(f"\n❌ No se encontró la carpeta '{carpeta_datos}/'. Ejecuta este script desde la raíz de Shiro-ls.\n")
        sys.exit(1)

    pasos_base_por_prog: Dict[str, Dict[str, dict]] = {}
    guias_por_prog: Dict[str, List[dict]] = {}

    for archivo in sorted(carpeta_datos.glob("*.json")):
        nombre = archivo.name.lower()
        if nombre.startswith("bloque_") or nombre.startswith("sinonimos"):
            continue

        try:
            contenido = json.loads(archivo.read_text(encoding="utf-8"))
        except Exception as err:
            print(f"⚠️ No se pudo leer '{archivo.name}': {err}")
            continue

        # 1. Catálogos de pasos base compartidos
        if nombre.startswith("pasos_base_") and isinstance(contenido, dict):
            prog = archivo.stem.lower().replace("pasos_base_", "")
            pasos_base_por_prog[prog] = {
                k: v for k, v in contenido.items() if isinstance(v, dict)
            }
            continue

        # 2. Listas de guías por programa
        if isinstance(contenido, list):
            for ficha in contenido:
                if not isinstance(ficha, dict) or not ficha.get("id"):
                    continue
                prog = str(ficha.get("programa") or archivo.stem).lower().strip()
                guias_por_prog.setdefault(prog, []).append(ficha)

    return pasos_base_por_prog, guias_por_prog


def detectar_huerfanos(raiz: Path, medias_referenciadas: Set[str]) -> List[Tuple[str, float]]:
    """Encuentra archivos multimedia en 'media/' que ningún JSON referencia actualmente."""
    carpeta_media = raiz / "media"
    if not carpeta_media.is_dir():
        return []

    huerfanos: List[Tuple[str, float]] = []
    for archivo in sorted(carpeta_media.rglob("*")):
        if not archivo.is_file() or archivo.suffix.lower() not in EXTENSIONES_MEDIA:
            continue
        rel = normalizar_ruta_relativa(archivo.relative_to(raiz).as_posix())
        if rel not in medias_referenciadas:
            huerfanos.append((rel, archivo.stat().st_size / 1024.0))
    return huerfanos


def construir_seccion_programa(
    raiz: Path,
    programa: str,
    pasos_base: Dict[str, dict],
    guias: List[dict],
    medias_referenciadas: Set[str],
) -> Tuple[str, Dict[str, Any]]:
    """Construye el bloque Markdown completo para un programa y devuelve sus métricas."""
    nombre_titulo = NOMBRES_BONITOS.get(programa, programa.capitalize())
    lineas: List[str] = []

    # Contadores del programa
    base_total = len(pasos_base)
    base_listos = 0
    base_kb = 0.0
    base_faltantes: List[str] = []

    guias_total = len(guias)
    guias_rescates = 0
    guias_bifurcadas = 0
    guias_media_completa = 0

    medias_propias_unicas: Set[str] = set()
    medias_propias_listas: Set[str] = set()
    medias_propias_kb = 0.0
    archivos_pesados: List[Tuple[str, float]] = []

    lineas.append(f"# {nombre_titulo}")
    lineas.append("")

    # ------------------------------------------------------------------
    # SECCIÓN 0: PASOS BASE COMPARTIDOS
    # ------------------------------------------------------------------
    lineas.append(f"## 0. Pasos Base Reutilizables (`datos/pasos_base_{programa}.json`)")
    lineas.append("")

    if pasos_base:
        lineas.append("| ID Base (`ref`) | Título corto | Archivo multimedia | Peso | Estado |")
        lineas.append("| :--- | :--- | :--- | :---: | :---: |")

        for base_id in sorted(pasos_base.keys(), key=clave_orden_natural):
            bloque = pasos_base[base_id]
            titulo_corto = escapar_md(bloque.get("titulo_corto", "—"))
            media_raw = str(bloque.get("media", "")).strip()
            media_norm = normalizar_ruta_relativa(media_raw) if media_raw else ""

            if media_norm:
                medias_referenciadas.add(media_norm)
                existe, kb = inspeccionar_archivo_media(raiz, media_norm)
                if existe:
                    base_listos += 1
                    base_kb += kb
                    estado = "[x]"
                    peso_txt = f"{kb:.1f} KB" + (" ⚠️" if kb > LIMITE_KB_ALERTA else "")
                    if kb > LIMITE_KB_ALERTA:
                        archivos_pesados.append((media_norm, kb))
                else:
                    base_faltantes.append(media_norm)
                    estado = "[ ]"
                    peso_txt = "—"
                media_col = f"`{escapar_md(media_norm)}`"
            else:
                estado = "—"
                peso_txt = "—"
                media_col = "—"

            lineas.append(f"| `{escapar_md(base_id)}` | {titulo_corto} | {media_col} | {peso_txt} | {estado} |")
    else:
        lineas.append(f"*No se encontró `datos/pasos_base_{programa}.json` todavía.*")

    lineas.append("")

    # ------------------------------------------------------------------
    # SECCIONES POR CATEGORÍA (GUÍAS)
    # ------------------------------------------------------------------
    categorias: "OrderedDict[str, List[dict]]" = OrderedDict()
    for ficha in sorted(guias, key=lambda f: clave_orden_natural(f.get("id", ""))):
        cat = str(ficha.get("categoria") or "Sin categoría").strip()
        categorias.setdefault(cat, []).append(ficha)

    for indice_cat, (nombre_cat, lista_fichas) in enumerate(categorias.items(), start=1):
        lineas.append(f"## {indice_cat}. {escapar_md(nombre_cat)} ({len(lista_fichas)} guías)")
        lineas.append("")
        lineas.append("| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |")
        lineas.append("| :--- | :--- | :--- | :--- | :--- | :--- | :---: |")

        for ficha in lista_fichas:
            gid = str(ficha.get("id", ""))
            titulo = escapar_md(ficha.get("titulo", "Sin título"))
            ruta_res = escapar_md(ficha.get("ruta_resumen") or ficha.get("ruta_acceso") or "")
            es_rescate = bool(ficha.get("es_rescate", False))
            if es_rescate:
                guias_rescates += 1

            refs: List[str] = []
            medias_propias: List[str] = []
            ramas_resumen: List[str] = []
            rescates_dest: List[str] = []

            analizar_pasos(ficha.get("pasos", []), refs, medias_propias, ramas_resumen, rescates_dest)
            if not medias_propias and ficha.get("media"):
                medias_propias.append(normalizar_ruta_relativa(str(ficha["media"])))

            if ramas_resumen:
                guias_bifurcadas += 1

            # Evaluar estado multimedia de los pasos propios de esta guía
            listos_esta = 0
            nombres_media_fmt: List[str] = []
            for m in medias_propias:
                medias_referenciadas.add(m)
                existe, kb = inspeccionar_archivo_media(raiz, m)
                nombre_corto = Path(m).name
                if m not in medias_propias_unicas:
                    medias_propias_unicas.add(m)
                    if existe:
                        medias_propias_listas.add(m)
                        medias_propias_kb += kb
                        if kb > LIMITE_KB_ALERTA:
                            archivos_pesados.append((m, kb))
                if existe:
                    listos_esta += 1
                    nombres_media_fmt.append(f"✅ `{escapar_md(nombre_corto)}` ({kb:.0f} KB)")
                else:
                    nombres_media_fmt.append(f"`{escapar_md(nombre_corto)}`")

            if not medias_propias:
                col_estado_media = "—"
            elif listos_esta == len(medias_propias):
                col_estado_media = "[x]"
                guias_media_completa += 1
            elif listos_esta > 0:
                col_estado_media = f"{listos_esta}/{len(medias_propias)}"
            else:
                col_estado_media = "[ ]"

            # Formatear flujo
            partes_flujo: List[str] = []
            if es_rescate:
                partes_flujo.append("🛟 Rescate")
            if ramas_resumen:
                partes_flujo.extend(ramas_resumen)
            elif not es_rescate:
                partes_flujo.append("Lineal")
            else:
                partes_flujo.append("(Lineal)")
            if rescates_dest:
                partes_flujo.append("→ " + ", ".join(f"`{r}`" for r in rescates_dest))

            col_guia = f"**{titulo}**" + (f" (`{ruta_res}`)" if ruta_res else "")
            col_refs = ", ".join(f"`{escapar_md(r)}`" for r in refs) if refs else "—"
            col_flujo = escapar_md(" · ".join(partes_flujo))
            col_medias = "<br>".join(nombres_media_fmt) if nombres_media_fmt else "—"
            col_atajo = formatear_atajo(ficha.get("atajo_teclado"))

            lineas.append(
                f"| `{escapar_md(gid)}` | {col_guia} | {col_refs} | {col_flujo} | {col_medias} | {col_atajo} | {col_estado_media} |"
            )

        lineas.append("")

    metricas = {
        "programa": programa,
        "nombre": nombre_titulo,
        "base_listos": base_listos,
        "base_total": base_total,
        "base_kb": base_kb,
        "base_faltantes": base_faltantes,
        "guias_total": guias_total,
        "guias_rescates": guias_rescates,
        "guias_bifurcadas": guias_bifurcadas,
        "guias_media_completa": guias_media_completa,
        "propias_listas": len(medias_propias_listas),
        "propias_total": len(medias_propias_unicas),
        "propias_kb": medias_propias_kb,
        "archivos_pesados": archivos_pesados,
    }
    return "\n".join(lineas), metricas


def construir_resumen_global(
    metricas_lista: List[Dict[str, Any]],
    huerfanos: List[Tuple[str, float]],
    fecha_gen: str,
) -> str:
    """Arma el tablero superior de avance global y pendientes prioritarios."""
    lineas: List[str] = [
        "# Inventario Maestro de Rutas y Multimedia — Proyecto Shiro-ls",
        "",
        f"> Generado automáticamente desde `datos/` y `media/` el **{fecha_gen}**.",
        "> Vuelve a ejecutar `python generar_inventario.py` después de grabar nuevos `.gif` o editar cualquier JSON.",
        "",
        "## Resumen Global de Avance",
        "",
        "| Programa | Guías en JSON | Rescates / Ramificadas | Pasos Base (`.gif`) | Pasos Propios (`.gif`) | Peso actual en `media/` |",
        "| :--- | :---: | :---: | :---: | :---: | :---: |",
    ]

    tot_guias = tot_base_ok = tot_base = tot_prop_ok = tot_prop = 0
    tot_kb = 0.0
    todos_faltantes_base: List[str] = []
    todos_pesados: List[Tuple[str, float]] = []

    for m in metricas_lista:
        kb_prog = m["base_kb"] + m["propias_kb"]
        tot_guias += m["guias_total"]
        tot_base_ok += m["base_listos"]
        tot_base += m["base_total"]
        tot_prop_ok += m["propias_listas"]
        tot_prop += m["propias_total"]
        tot_kb += kb_prog
        todos_faltantes_base.extend(m["base_faltantes"])
        todos_pesados.extend(m["archivos_pesados"])

        lineas.append(
            f"| **{m['nombre']}** | {m['guias_total']} | "
            f"🛟 {m['guias_rescates']} / 🔀 {m['guias_bifurcadas']} | "
            f"**{m['base_listos']} / {m['base_total']}** | "
            f"**{m['propias_listas']} / {m['propias_total']}** | "
            f"{kb_prog / 1024:.2f} MB |"
        )

    lineas.append(
        f"| **TOTAL SHIRO-LS** | **{tot_guias}** | — | "
        f"**{tot_base_ok} / {tot_base}** | "
        f"**{tot_prop_ok} / {tot_prop}** | "
        f"**{tot_kb / 1024:.2f} MB** |"
    )
    lineas.append("")

    if todos_faltantes_base:
        lineas.append("### Prioridad inmediata: Pasos Base faltantes por grabar")
        lineas.append("")
        for ruta in todos_faltantes_base:
            lineas.append(f"- [ ] `{ruta}`")
        lineas.append("")

    if todos_pesados:
        lineas.append(f"### Archivos por encima de {LIMITE_KB_ALERTA:.0f} KB (revisar compresión)")
        lineas.append("")
        for ruta, kb in sorted(todos_pesados, key=lambda x: -x[1]):
            lineas.append(f"- ⚠️ `{ruta}` (**{kb:.1f} KB**)")
        lineas.append("")

    if huerfanos:
        lineas.append("### Archivos en `media/` sin referencia en ningún JSON (posibles huérfanos)")
        lineas.append("")
        for ruta, kb in huerfanos:
            lineas.append(f"- 🧹 `{ruta}` ({kb:.1f} KB)")
        lineas.append("")

    lineas.append("---")
    lineas.append("")
    return "\n".join(lineas)


def extraer_medias_previas(archivo_salida: Path) -> Set[str]:
    """Extrae los archivos multimedia que ya estaban marcados como existentes en el inventario previo."""
    if not archivo_salida.is_file():
        return set()
    texto = archivo_salida.read_text(encoding="utf-8")
    encontrados: Set[str] = set()
    # Pasos base marcados con [x]
    for m in re.finditer(r"\|\s*`([^`]+)`\s*\|\s*[^|]+\|\s*\[x\]\s*\|", texto):
        encontrados.add(normalizar_ruta_relativa(m.group(1)))
    # Archivos propios marcados con ✅ `nombre.ext`
    for m in re.finditer(r"✅\s*`([^`]+)`", texto):
        encontrados.add(normalizar_ruta_relativa(m.group(1)))
    return encontrados


def recargar_inventario(
    raiz: Path,
    archivo_salida: Path,
    programas_ordenados: List[str],
    pasos_base_por_prog: Dict[str, Dict[str, dict]],
    guias_por_prog: Dict[str, List[dict]],
    por_programa: bool,
) -> Tuple[List[Dict[str, Any]], List[Tuple[str, float]], List[str], List[str]]:
    """Recarga datos/ y media/, detecta diferencias contra el inventario previo y reescribe el Markdown."""
    previas = extraer_medias_previas(archivo_salida)

    fecha_gen = datetime.now().strftime("%Y-%m-%d %H:%M")
    medias_referenciadas: Set[str] = set()
    secciones_md: List[str] = []
    metricas_lista: List[Dict[str, Any]] = []

    for prog in programas_ordenados:
        md_prog, metricas = construir_seccion_programa(
            raiz=raiz,
            programa=prog,
            pasos_base=pasos_base_por_prog.get(prog, {}),
            guias=guias_por_prog.get(prog, []),
            medias_referenciadas=medias_referenciadas,
        )
        secciones_md.append(md_prog)
        metricas_lista.append(metricas)

        if por_programa:
            archivo_ind = raiz / f"inventario_{prog}.md"
            encabezado_ind = (
                f"> Generado automáticamente el **{fecha_gen}** desde `datos/` y `media/`.\n\n"
                f"**Avance {metricas['nombre']}:** "
                f"{metricas['guias_total']} guías | "
                f"Pasos base: {metricas['base_listos']}/{metricas['base_total']} | "
                f"Pasos propios: {metricas['propias_listas']}/{metricas['propias_total']}\n\n---\n\n"
            )
            archivo_ind.write_text(encabezado_ind + md_prog + "\n", encoding="utf-8")
            print(f"📄 Generado: {archivo_ind.name}")

    actuales_en_disco: Set[str] = set()
    for ruta_rel in medias_referenciadas:
        existe, _ = inspeccionar_archivo_media(raiz, ruta_rel)
        if existe:
            actuales_en_disco.add(ruta_rel)

    # Comparar usando tanto ruta relativa completa como nombre de archivo para evitar falsos positivos
    previas_nombres = {Path(p).name for p in previas}
    actuales_nombres = {Path(a).name for a in actuales_en_disco}

    nuevos = sorted(
        a for a in actuales_en_disco if a not in previas and Path(a).name not in previas_nombres
    )
    eliminados = sorted(
        p for p in previas if p not in actuales_en_disco and Path(p).name not in actuales_nombres
    )

    huerfanos = detectar_huerfanos(raiz, medias_referenciadas)
    resumen = construir_resumen_global(metricas_lista, huerfanos, fecha_gen)
    archivo_salida.write_text(resumen + "\n---\n\n".join(secciones_md) + "\n", encoding="utf-8")

    return metricas_lista, huerfanos, nuevos, eliminados


def main() -> None:
    configurar_consola_utf8()

    parser = argparse.ArgumentParser(
        description="Genera el Inventario Maestro Markdown sincronizado con datos/ y media/ de Shiro-ls."
    )
    parser.add_argument(
        "--raiz",
        default=str(Path(__file__).resolve().parent),
        help="Carpeta raíz del proyecto Shiro-ls (por defecto: la carpeta del script)",
    )
    parser.add_argument(
        "--salida",
        default="INVENTARIO_MAESTRO.md",
        help="Archivo Markdown de salida para el inventario unificado (por defecto: INVENTARIO_MAESTRO.md)",
    )
    parser.add_argument(
        "--por-programa",
        action="store_true",
        help="Genera además un archivo independiente por programa (inventario_illustrator.md, etc.)",
    )
    parser.add_argument(
        "--recargar",
        action="store_true",
        help="Fuerza la recarga de datos/ y media/, actualiza la lista y muestra los archivos nuevos o eliminados.",
    )
    args = parser.parse_args()

    raiz = Path(args.raiz).resolve()
    carpeta_datos = raiz / "datos"

    pasos_base_por_prog, guias_por_prog = cargar_datos_proyecto(carpeta_datos)

    # Orden estable: primero illustrator, photoshop, indesign y luego cualquier otro programa futuro
    orden_preferido = ["illustrator", "photoshop", "indesign"]
    programas_encontrados = set(pasos_base_por_prog.keys()) | set(guias_por_prog.keys())
    programas_ordenados = [p for p in orden_preferido if p in programas_encontrados] + sorted(
        p for p in programas_encontrados if p not in orden_preferido
    )

    if not programas_ordenados:
        print("\n⚠️ No se encontraron guías ni pasos base en 'datos/'.\n")
        sys.exit(1)

    archivo_salida = raiz / args.salida
    metricas_lista, huerfanos, nuevos, eliminados = recargar_inventario(
        raiz=raiz,
        archivo_salida=archivo_salida,
        programas_ordenados=programas_ordenados,
        pasos_base_por_prog=pasos_base_por_prog,
        guias_por_prog=guias_por_prog,
        por_programa=args.por_programa,
    )

    if args.recargar:
        print("\n🔄 Recarga completa de datos/ y media/ finalizada:")
        if nuevos:
            print(f"   • 🆕 Nuevos recursos detectados ({len(nuevos)}):")
            for r in nuevos:
                print(f"      + {r}")
        if eliminados:
            print(f"   • ➖ Recursos que ya no están en disco ({len(eliminados)}):")
            for r in eliminados:
                print(f"      - {r}")
        if not nuevos and not eliminados:
            print("   • Sin cambios en archivos multimedia respecto al inventario anterior.")

    print("\n✅ Inventario Maestro actualizado correctamente:")
    print(f"   → {archivo_salida}")
    for m in metricas_lista:
        print(
            f"   • {m['nombre']}: {m['guias_total']} guías | "
            f"Base: {m['base_listos']}/{m['base_total']} | "
            f"Propios: {m['propias_listas']}/{m['propias_total']} | "
            f"{(m['base_kb'] + m['propias_kb']) / 1024:.2f} MB"
        )
    if huerfanos:
        print(f"   • 🧹 Archivos sin referencia en media/: {len(huerfanos)} (revisa el final del inventario)")
    print()


if __name__ == "__main__":
    main()