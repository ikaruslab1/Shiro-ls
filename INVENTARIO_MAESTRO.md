# Inventario Maestro de Rutas y Multimedia — Proyecto Shiro-ls

> Generado automáticamente desde `datos/` y `media/` el **2026-12-25 14:29**.
> Vuelve a ejecutar `python generar_inventario.py` después de grabar nuevos `.gif` o editar cualquier JSON.

## Resumen Global de Avance

| Programa | Guías en JSON | Rescates / Ramificadas | Pasos Base (`.gif`) | Pasos Propios (`.gif`) | Peso actual en `media/` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Adobe Illustrator 2026** | 124 | 🛟 5 / 🔀 42 | **23 / 23** | **27 / 175** | 1.11 MB |
| **Adobe Photoshop 2026** | 15 | 🛟 1 / 🔀 3 | **0 / 11** | **0 / 18** | 0.00 MB |
| **Adobe InDesign 2026** | 14 | 🛟 1 / 🔀 1 | **0 / 7** | **0 / 17** | 0.00 MB |
| **TOTAL SHIRO-LS** | **153** | — | **23 / 41** | **27 / 210** | **1.11 MB** |

### Prioridad inmediata: Pasos Base faltantes por grabar

- [ ] `media/photoshop/comunes/barra_herramientas.mp4`
- [ ] `media/photoshop/comunes/grupo_corrector.mp4`
- [ ] `media/photoshop/comunes/grupo_lazo.mp4`
- [ ] `media/photoshop/comunes/grupo_seleccion.mp4`
- [ ] `media/photoshop/comunes/menu_archivo.mp4`
- [ ] `media/photoshop/comunes/menu_edicion.mp4`
- [ ] `media/photoshop/comunes/menu_filtro.mp4`
- [ ] `media/photoshop/comunes/menu_imagen.mp4`
- [ ] `media/photoshop/comunes/menu_seleccion.mp4`
- [ ] `media/photoshop/comunes/menu_ventana.mp4`
- [ ] `media/photoshop/comunes/panel_capas.mp4`
- [ ] `media/indesign/comunes/barra_herramientas.mp4`
- [ ] `media/indesign/comunes/menu_archivo.mp4`
- [ ] `media/indesign/comunes/menu_maquetacion.mp4`
- [ ] `media/indesign/comunes/menu_objeto.mp4`
- [ ] `media/indesign/comunes/menu_texto.mp4`
- [ ] `media/indesign/comunes/menu_ventana.mp4`
- [ ] `media/indesign/comunes/panel_paginas.mp4`

---
# Adobe Illustrator 2026

## 0. Pasos Base Reutilizables (`datos/pasos_base_illustrator.json`)

| ID Base (`ref`) | Título corto | Archivo multimedia | Peso | Estado |
| :--- | :--- | :--- | :---: | :---: |
| `ai_base_barra_herramientas` | Ubicar la Barra de herramientas | `media/illustrator/comunes/barra_herramientas.gif` | 103.5 KB | [x] |
| `ai_base_grupo_borrador` | Desplegar grupo de Borrador, Tijeras y Cuchilla | `media/illustrator/comunes/grupo_borrador.gif` | 10.2 KB | [x] |
| `ai_base_grupo_creador_formas` | Desplegar grupo de Creador de formas | `media/illustrator/comunes/grupo_creador_formas.gif` | 7.5 KB | [x] |
| `ai_base_grupo_escala` | Desplegar grupo de Escala y Distorsión | `media/illustrator/comunes/grupo_escala.gif` | 11.5 KB | [x] |
| `ai_base_grupo_lapiz` | Ubicar el grupo de Lápiz / Shaper | `media/illustrator/comunes/grupo_lapiz.gif` | 12.6 KB | [x] |
| `ai_base_grupo_linea` | Desplegar grupo de Segmento de línea | `media/illustrator/comunes/grupo_linea.gif` | 21.8 KB | [x] |
| `ai_base_grupo_pincel` | Desplegar opciones de Pincel | `media/illustrator/comunes/grupo_pincel.gif` | 12.1 KB | [x] |
| `ai_base_grupo_rectangulo` | Desplegar herramientas de Formas | `media/illustrator/comunes/grupo_rectangulo.gif` | 13.9 KB | [x] |
| `ai_base_grupo_rotar` | Desplegar grupo de Rotar y Reflejar | `media/illustrator/comunes/grupo_rotar.gif` | 11.3 KB | [x] |
| `ai_base_grupo_seleccion_directa` | Desplegar subherramientas de Selección directa | `media/illustrator/comunes/grupo_seleccion_directa.gif` | 14.2 KB | [x] |
| `ai_base_grupo_texto` | Desplegar herramientas de Texto | `media/illustrator/comunes/grupo_texto.gif` | 10.3 KB | [x] |
| `ai_base_menu_archivo` | Abrir el menú Archivo | `media/illustrator/comunes/menu_archivo.gif` | 29.6 KB | [x] |
| `ai_base_menu_archivo_exportar` | Entrar a Archivo > Exportar | `media/illustrator/comunes/menu_archivo_exportar.gif` | 15.3 KB | [x] |
| `ai_base_menu_edicion` | Abrir el menú Edición | `media/illustrator/comunes/menu_edicion.gif` | 22.8 KB | [x] |
| `ai_base_menu_edicion_colores` | Entrar a Edición > Editar colores | `media/illustrator/comunes/menu_edicion_colores.gif` | 11.7 KB | [x] |
| `ai_base_menu_efecto` | Abrir el menú Efecto | `media/illustrator/comunes/menu_efecto.gif` | 23.2 KB | [x] |
| `ai_base_menu_objeto` | Abrir el menú Objeto | `media/illustrator/comunes/menu_objeto.gif` | 24.5 KB | [x] |
| `ai_base_menu_objeto_trazado` | Entrar a Objeto > Trazado | `media/illustrator/comunes/menu_objeto_trazado.gif` | 18.0 KB | [x] |
| `ai_base_menu_seleccionar` | Abrir el menú Seleccionar | `media/illustrator/comunes/menu_seleccionar.gif` | 26.9 KB | [x] |
| `ai_base_menu_texto` | Abrir el menú Texto | `media/illustrator/comunes/menu_texto.gif` | 24.4 KB | [x] |
| `ai_base_menu_ventana` | Abrir el menú Ventana | `media/illustrator/comunes/menu_ventana.gif` | 21.8 KB | [x] |
| `ai_base_menu_ventana_texto` | Abrir el submenú Ventana > Texto | `media/illustrator/comunes/menu_ventana_texto.gif` | 39.9 KB | [x] |
| `ai_base_menu_ver` | Abrir el menú Ver | `media/illustrator/comunes/menu_ver.gif` | 20.1 KB | [x] |

## 1. Barra de herramientas (25 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ai_001` | **Herramienta Selección (Flecha negra)** (`Barra de herramientas izquierda > Primer ícono superior (Flecha negra)`) | `ai_base_barra_herramientas` | Lineal · → `ai_124` | ✅ `ai_001_activar.gif` (10 KB)<br>✅ `ai_001_usar.gif` (27 KB) | `V` | [x] |
| `ai_002` | **Herramienta Selección directa (Flecha blanca)** (`Barra de herramientas izquierda > Segundo ícono (Flecha blanca)`) | `ai_base_barra_herramientas` | Lineal | ✅ `ai_002_activar.gif` (10 KB)<br>✅ `ai_002_editar_nodo.gif` (43 KB) | `A` | [x] |
| `ai_003` | **Herramienta Selección de grupos** (`Barra de herramientas > Mantener clic en Selección directa > Selección de grupos`) | `ai_base_barra_herramientas`, `ai_base_grupo_seleccion_directa` | Lineal · → `ai_053` | ✅ `ai_003_seleccion_grupos.gif` (15 KB) | Win: `Mantener Alt mientras usas la tecla A` / Mac: `Mantener Opción mientras usas la tecla A` | [x] |
| `ai_004` | **Herramienta Varita mágica** (`Barra de herramientas izquierda > Grupo Selección > Varita mágica`) | `ai_base_barra_herramientas` | Lineal | ✅ `ai_004_varita.gif` (11 KB) | `Y` | [x] |
| `ai_005` | **Herramienta Lazo** (`Barra de herramientas izquierda > Grupo Selección > Lazo`) | `ai_base_barra_herramientas` | Lineal · → `ai_002` | ✅ `ai_005_lazo.gif` (11 KB) | `Q` | [x] |
| `ai_006` | **Herramienta Pluma (y Añadir, Eliminar o Editar punto de ancla)** (`Barra de herramientas izquierda > Pluma (mantén clic para subherramientas)`) | `ai_base_barra_herramientas` | 🔀 2 ramas: Dibujar líneas y curvas nuevas / Añadir, borrar o convertir un punto en curva | ✅ `ai_006_dibujar.gif` (8 KB)<br>✅ `ai_006_subherramientas.gif` (16 KB) | `P (Pluma) / Mayús + C (Punto de ancla)` | [x] |
| `ai_007` | **Herramienta Curvatura** (`Barra de herramientas izquierda > Curvatura (ícono de pluma con curva)`) | `ai_base_barra_herramientas` | Lineal | ✅ `ai_007_curvatura.gif` (9 KB) | `Mayús + ~` | [x] |
| `ai_008` | **Herramienta Lápiz (y Suavizar trazados)** (`Barra de herramientas > Mantener clic en Shaper/Lápiz > Lápiz o Suavizar`) | `ai_base_barra_herramientas`, `ai_base_grupo_lapiz` | 🔀 2 ramas: Dibujar a mano alzada (Lápiz) / Limpiar una línea chueca (Suavizar) · → `ai_001` | ✅ `ai_008_lapiz.gif` (19 KB)<br>✅ `ai_008_suavizar.gif` (20 KB) | `N (Lápiz)` | [x] |
| `ai_009` | **Herramienta Pincel y Pincel de manchas** (`Barra de herramientas > Pincel (B) / Mantener clic > Pincel de manchas (Mayús + B)`) | `ai_base_barra_herramientas`, `ai_base_grupo_pincel` | 🔀 2 ramas: Líneas editables (Pincel normal) / Zonas rellenas que se fusionan (Pincel de man… | ✅ `ai_009_pincel.gif` (7 KB)<br>✅ `ai_009_manchas.gif` (15 KB) | `B (Pincel) / Mayús + B (Pincel de manchas)` | [x] |
| `ai_010` | **Herramientas de Formas geométricas (Rectángulo, Elipse, Polígono y Estrella)** (`Barra de herramientas > Mantener clic en Rectángulo > Elegir Rectángulo, Elipse, Polígono o Estrella`) | `ai_base_barra_herramientas`, `ai_base_grupo_rectangulo` | 🔀 3 ramas: Un cuadrado o círculo perfecto / Una figura con medidas exactas (cm, mm o px) / Un triángulo, polígono o estrella con puntas … | ✅ `ai_010_proporcion.gif` (13 KB)<br>✅ `ai_010_medidas.gif` (27 KB)<br>✅ `ai_010_poligono_estrella.gif` (59 KB) | `M (Rectángulo) / L (Elipse)` | [x] |
| `ai_011` | **Herramienta Segmento de línea (y Arco, Espiral y Cuadrículas)** (`Barra de herramientas > Mantener clic en Segmento de línea > Elegir Línea, Arco, Espiral o Cuadrícula`) | `ai_base_barra_herramientas`, `ai_base_grupo_linea` | 🔀 2 ramas: Una línea recta simple o con ángulo exacto / Un arco, una espiral o una cuadrícula · → `ai_053` | ✅ `ai_011_linea.gif` (6 KB)<br>✅ `ai_011_subherramientas.gif` (15 KB) | `\ (Segmento de línea)` | [x] |
| `ai_012` | **Herramienta Texto (Puntual, de área, en trazado y vertical)** (`Barra de herramientas > Texto (T) / Mantener clic > Texto de área, Texto en trazado o Texto vertical`) | `ai_base_barra_herramientas`, `ai_base_grupo_texto` | 🔀 3 ramas: Un título o palabra suelta (Texto puntual) / Un párrafo dentro de una caja (Texto de área) / Texto siguiendo un círculo o una curva (Texto… · → `ai_001` | ✅ `ai_012_puntual.gif` (8 KB)<br>✅ `ai_012_area.gif` (21 KB)<br>✅ `ai_012_trazado.gif` (12 KB) | `T` | [x] |
| `ai_013` | **Herramienta Retocar texto** (`Barra de herramientas > Mantener clic en Texto (T) > Retocar texto`) | `ai_base_barra_herramientas`, `ai_base_grupo_texto` | Lineal · → `ai_053` | ✅ `ai_013_retocar_texto.gif` (68 KB) | `Mayús + T` | [x] |
| `ai_014` | **Herramientas Rotar y Reflejar (desde un punto de pivote)** (`Barra de herramientas > Rotar (R) / Mantener clic > Reflejar (O)`) | `ai_base_barra_herramientas`, `ai_base_grupo_rotar` | 🔀 2 ramas: Girar desde un punto exacto o con grados (Rot… / Voltear horizontal o verticalmente como espej… · → `ai_001` | ✅ `ai_014_rotar.gif` (72 KB)<br>✅ `ai_014_reflejar.gif` (84 KB) | `R (Rotar) / O (Reflejar)` | [x] |
| `ai_015` | **Herramientas Escala y Distorsión** (`Barra de herramientas > Escala (S) / Mantener clic > Distorsión`) | `ai_base_barra_herramientas`, `ai_base_grupo_escala` | 🔀 2 ramas: Cambiar tamaño por porcentaje exacto (Escala) / Inclinar o sesgar en ángulo (Distorsión) · → `ai_001`, `ai_053` | ✅ `ai_015_escala.gif` (10 KB)<br>✅ `ai_015_distorsion.gif` (11 KB) | `S (Escala)` | [x] |
| `ai_016` | **Herramienta Transformación libre (Distorsión libre y en perspectiva)** (`Barra de herramientas izquierda > Transformación libre (E)`) | `ai_base_barra_herramientas` | Lineal · → `ai_001` | `ai_016_transformacion_libre.gif` | `E` | [ ] |
| `ai_017` | **Herramienta Anchura (grosor variable en trazos)** (`Barra de herramientas izquierda > Anchura (Mayús + W)`) | `ai_base_barra_herramientas` | Lineal · → `ai_053` | `ai_017_anchura.gif` | `Mayús + W` | [ ] |
| `ai_018` | **Herramienta Creador de formas (Unir y restar áreas)** (`Seleccionar figuras > Barra de herramientas > Creador de formas (Mayús + M)`) | `ai_base_barra_herramientas` | 🔀 2 ramas: Fusionar o unir áreas en una sola figura (+) / Borrar o recortar áreas sobrantes (-) · → `ai_001` | `ai_018_unir.gif`<br>`ai_018_restar.gif` | `Mayús + M` | [ ] |
| `ai_019` | **Herramienta Bote de pintura interactiva** (`Seleccionar líneas > Barra de herramientas > Mantener clic en Creador de formas > Bote de pintura interactiva (K)`) | `ai_base_barra_herramientas`, `ai_base_grupo_creador_formas` | Lineal · → `ai_001` | `ai_019_pintura_interactiva.gif` | `K` | [ ] |
| `ai_020` | **Herramientas Degradado y Malla** (`Barra de herramientas izquierda > Degradado (G) o Malla (U)`) | `ai_base_barra_herramientas` | 🔀 2 ramas: Cambiar dirección y posición de un degradado … / Crear sombreados realistas en varios puntos (… · → `ai_001`, `ai_002` | `ai_020_degradado.gif`<br>`ai_020_malla.gif` | `G (Degradado) / U (Malla)` | [ ] |
| `ai_021` | **Herramienta Cuentagotas** (`Seleccionar objeto destino > Barra de herramientas > Cuentagotas (I) > Clic en el color muestra`) | `ai_base_barra_herramientas` | Lineal · → `ai_001` | `ai_021_cuentagotas.gif` | `I` | [ ] |
| `ai_022` | **Herramienta Fusión (Transiciones de forma y color)** (`Barra de herramientas izquierda > Fusión (W)`) | `ai_base_barra_herramientas` | Lineal · → `ai_001` | `ai_022_fusion.gif` | `W` | [ ] |
| `ai_023` | **Herramientas Borrador, Tijeras y Cuchilla** (`Barra de herramientas > Borrador (Mayús + E) / Mantener clic > Tijeras (C) o Cuchilla`) | `ai_base_barra_herramientas`, `ai_base_grupo_borrador` | 🔀 3 ramas: Borrar partes de una forma dejando bordes cer… / Cortar una línea o abrir un contorno en punto… / Rebanar una figura entera en pedazos (Cuchill… · → `ai_001` | `ai_023_borrador.gif`<br>`ai_023_tijeras.gif`<br>`ai_023_cuchilla.gif` | `Mayús + E (Borrador) / C (Tijeras)` | [ ] |
| `ai_024` | **Herramientas Objetos en trazado y Dimensión** (`Barra de herramientas izquierda > Objetos en trazado / Dimensión`) | `ai_base_barra_herramientas` | 🔀 2 ramas: Acomodar varios objetos sobre una curva o cír… / Colocar cotas y medidas técnicas visibles (Di… · → `ai_053` | `ai_024_objetos_trazado.gif`<br>`ai_024_dimension.gif` | — | [ ] |
| `ai_025` | **Herramientas Mesa de trabajo, Mano, Rotar vista y Zoom** (`Parte inferior de la Barra de herramientas > Mesa de trabajo (Mayús + O), Mano (H), Rotar vista (Mayús + H) y Zoom (Z)`) | `ai_base_barra_herramientas` | 🔀 2 ramas: Cambiar tamaño, mover o duplicar hojas (Mesa … / Mover la vista, hacer zoom o enderezar pantal… | `ai_025_mesa_trabajo.gif`<br>`ai_025_navegacion.gif` | `Mayús + O (Mesa) / Barra espaciadora o H (Mano) / Mayús + H (Rotar vista) / Z (Zoom)` | [ ] |

## 2. Paneles y Espacio de trabajo (28 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ai_026` | **Panel Propiedades (opciones rápidas del objeto seleccionado)** (`Ventana > Propiedades`) | `ai_base_menu_ventana` | Lineal · → `ai_052` | `ai_026_propiedades.gif` | — | [ ] |
| `ai_027` | **Panel Control (barra horizontal superior clásica)** (`Ventana > Control`) | `ai_base_menu_ventana` | Lineal · → `ai_052` | `ai_027_control.gif` | — | [ ] |
| `ai_028` | **Barra de tareas contextual (barra flotante rápida y de IA)** (`Ventana > Barra de tareas contextual`) | `ai_base_menu_ventana` | Lineal · → `ai_001` | `ai_028_barra_contextual.gif` | — | [ ] |
| `ai_029` | **Panel Capas (organizar, bloquear, ocultar y reordenar)** (`Ventana > Capas (o presiona F7)`) | `ai_base_menu_ventana` | Lineal · → `ai_115` | `ai_029_capas.gif` | `F7` | [ ] |
| `ai_030` | **Panel Mesas de trabajo (gestionar, reordenar y duplicar páginas)** (`Ventana > Mesas de trabajo`) | `ai_base_menu_ventana` | Lineal · → `ai_025` | `ai_030_mesas_trabajo.gif` | `Sin atajo fijo (herramienta: Mayús + O)` | [ ] |
| `ai_031` | **Panel Buscatrazos (Unificar, Menos frente, Intersección y Dividir)** (`Ventana > Buscatrazos (Mayús + Ctrl/Cmd + F9)`) | `ai_base_menu_ventana` | 🔀 2 ramas: Unir, perforar/restar o sacar intersección (M… / Cortar todos los cruces en piezas independien… · → `ai_001` | `ai_031_abrir.gif`<br>`ai_031_modos.gif`<br>`ai_031_dividir.gif` | Win: `Mayús + Ctrl + F9` / Mac: `Mayús + Cmd + F9` | [ ] |
| `ai_032` | **Panel Alinear (centrar en mesa de trabajo, entre objetos o con objeto clave)** (`Ventana > Alinear (Mayús + F7)`) | `ai_base_menu_ventana` | 🔀 2 ramas: Centrar en la mesa de trabajo o alinear/distr… / Alinear contra un objeto fijo que NO quiero q… · → `ai_001` | `ai_032_abrir.gif`<br>`ai_032_objeto_clave.gif` | `Mayús + F7` | [ ] |
| `ai_033` | **Panel Transformar (medidas exactas, posición X/Y, rotación y vértices)** (`Ventana > Transformar (Mayús + F8)`) | `ai_base_menu_ventana` | Lineal | `ai_033_transformar.gif` | `Mayús + F8` | [ ] |
| `ai_034` | **Panel Color (mezclar colores en CMYK, RGB, HSB o código hexadecimal)** (`Ventana > Color (o presiona F6)`) | `ai_base_menu_ventana` | Lineal | `ai_034_color.gif` | `F6` | [ ] |
| `ai_035` | **Panel Muestras (guardar paletas, colores globales y bibliotecas)** (`Ventana > Muestras`) | `ai_base_menu_ventana` | Lineal | `ai_035_muestras.gif` | — | [ ] |
| `ai_036` | **Panel Guía de color (armonías cromáticas, tintes y matices)** (`Ventana > Guía de color (Mayús + F3)`) | `ai_base_menu_ventana` | Lineal · → `ai_034` | `ai_036_guia_color.gif` | `Mayús + F3` | [ ] |
| `ai_037` | **Panel Degradado (lineal, radial, forma libre y opacidad)** (`Ventana > Degradado (Ctrl / Cmd + F9)`) | `ai_base_menu_ventana` | Lineal · → `ai_020` | `ai_037_degradado.gif` | Win: `Ctrl + F9` / Mac: `Cmd + F9` | [ ] |
| `ai_038` | **Panel Trazo (grosor, extremos redondeados, alineación, líneas discontinuas y flechas)** (`Ventana > Trazo (Ctrl / Cmd + F10)`) | `ai_base_menu_ventana` | Lineal | `ai_038_trazo.gif` | Win: `Ctrl + F10` / Mac: `Cmd + F10` | [ ] |
| `ai_039` | **Panel Apariencia (múltiples rellenos/trazos y editar o borrar efectos)** (`Ventana > Apariencia (Mayús + F6)`) | `ai_base_menu_ventana` | Lineal · → `ai_001` | `ai_039_apariencia.gif` | `Mayús + F6` | [ ] |
| `ai_040` | **Panel Transparencia (opacidad, modos de fusión y máscara de opacidad)** (`Ventana > Transparencia (Mayús + Ctrl/Cmd + F10)`) | `ai_base_menu_ventana` | 🔀 2 ramas: Bajar la opacidad o aplicar un modo de fusión… / Difuminar gradualmente un objeto o imagen (Má… · → `ai_039` | `ai_040_opacidad.gif`<br>`ai_040_mascara.gif` | Win: `Mayús + Ctrl + F10` / Mac: `Mayús + Cmd + F10` | [ ] |
| `ai_041` | **Panel Pinceles (aplicar, crear y abrir bibliotecas de pinceles)** (`Ventana > Pinceles (o presiona F5)`) | `ai_base_menu_ventana` | Lineal · → `ai_009` | `ai_041_pinceles.gif` | `F5` | [ ] |
| `ai_042` | **Panel Símbolos (reutilizar elementos y editar instancias a la vez)** (`Ventana > Símbolos (Mayús + Ctrl / Cmd + F11)`) | `ai_base_menu_ventana` | Lineal · → `ai_001` | `ai_042_simbolos.gif` | Win: `Mayús + Ctrl + F11` / Mac: `Mayús + Cmd + F11` | [ ] |
| `ai_043` | **Panel Estilos gráficos (guardar y reutilizar combinaciones de efectos)** (`Ventana > Estilos gráficos (Mayús + F5)`) | `ai_base_menu_ventana` | Lineal · → `ai_039` | `ai_043_estilos_graficos.gif` | `Mayús + F5` | [ ] |
| `ai_044` | **Panel Carácter (fuente, tamaño, interlineado, kerning y tracking)** (`Ventana > Texto > Carácter (Ctrl / Cmd + T)`) | `ai_base_menu_ventana`, `ai_base_menu_ventana_texto` | Lineal · → `ai_012` | `ai_044_caracter.gif` | Win: `Ctrl + T` / Mac: `Cmd + T` | [ ] |
| `ai_045` | **Panel Párrafo (alineación, sangrías, espaciado y quitar guiones)** (`Ventana > Texto > Párrafo (Alt / Opción + Ctrl / Cmd + T)`) | `ai_base_menu_ventana`, `ai_base_menu_ventana_texto` | Lineal · → `ai_012` | `ai_045_parrafo.gif` | Win: `Alt + Ctrl + T` / Mac: `Opción + Cmd + T` | [ ] |
| `ai_046` | **Panel Pictogramas (caracteres especiales, acentos y ornamentos de fuente)** (`Ventana > Texto > Pictogramas (Alt / Opción + Mayús + F11)`) | `ai_base_menu_ventana`, `ai_base_menu_ventana_texto` | Lineal · → `ai_012` | `ai_046_pictogramas.gif` | Win: `Alt + Mayús + F11` / Mac: `Opción + Mayús + F11` | [ ] |
| `ai_047` | **Panel Enlaces (reenlazar imágenes perdidas o incrustar fotografías)** (`Ventana > Enlaces`) | `ai_base_menu_ventana` | 🔀 2 ramas: Reparar o reemplazar una imagen perdida/modif… / Guardar la foto dentro del archivo .ai para q… | `ai_047_reenlazar.gif`<br>`ai_047_incrustar.gif` | — | [ ] |
| `ai_048` | **Panel Calco de imagen (vectorizar fotografías, bocetos o logotipos)** (`Ventana > Calco de imagen > Elegir ajuste > Expandir`) | `ai_base_menu_ventana` | Lineal · → `ai_001` | `ai_048_calco.gif`<br>`ai_048_expandir.gif` | — | [ ] |
| `ai_049` | **Panel 3D y materiales (extrusión, giro, inflado, materiales e iluminación)** (`Ventana > 3D y materiales`) | `ai_base_menu_ventana` | Lineal · → `ai_039` | `ai_049_3d_materiales.gif` | — | [ ] |
| `ai_050` | **Panel Exportación de recursos (exportar íconos e ilustraciones por lotes)** (`Ventana > Exportación de recursos`) | `ai_base_menu_ventana` | Lineal · → `ai_001` | `ai_050_exportacion_recursos.gif` | — | [ ] |
| `ai_051` | **Paneles De texto a gráfico vectorial y Maqueta (IA generativa y Mockups 3D)** (`Ventana > De texto a gráfico vectorial / Ventana > Maqueta`) | `ai_base_menu_ventana` | 🔀 2 ramas: Generar ilustraciones, íconos o motivos con I… / Probar mi diseño sobre envases, ropa o cartel… · → `ai_028`, `ai_001` | `ai_051_texto_vector.gif`<br>`ai_051_maqueta.gif` | — | [ ] |
| `ai_052` | **Restaurar el espacio de trabajo (recuperar paneles perdidos)** (`Ventana > Espacio de trabajo > Restaurar [nombre del espacio activo]`) | `ai_base_menu_ventana` | 🛟 Rescate · (Lineal) | `ai_052_restaurar.gif` | — | [ ] |
| `ai_053` | **Activar la Barra de herramientas Avanzada (cuando faltan íconos)** (`Ventana > Barras de herramientas > Avanzada`) | `ai_base_menu_ventana` | 🛟 Rescate · (Lineal) · → `ai_052` | `ai_053_barra_avanzada.gif` | — | [ ] |

## 3. Menú Archivo (11 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ai_054` | **Crear un Nuevo documento (para Impresión CMYK o Pantalla RGB)** (`Archivo > Nuevo... (Ctrl / Cmd + N)`) | `ai_base_menu_archivo` | 🔀 2 ramas: Para impresión (carteles, tarjetas, folletos … / Para pantallas, redes sociales o web (RGB en … · → `ai_064`, `ai_025` | `ai_054_impresion.gif`<br>`ai_054_pantalla.gif` | Win: `Ctrl + N` / Mac: `Cmd + N` | [ ] |
| `ai_055` | **Abrir un archivo existente (.ai, .pdf, .svg o .eps)** (`Archivo > Abrir... (Ctrl / Cmd + O)`) | `ai_base_menu_archivo` | Lineal · → `ai_047` | `ai_055_abrir.gif` | Win: `Ctrl + O` / Mac: `Cmd + O` | [ ] |
| `ai_056` | **Colocar una imagen, boceto o archivo externo en el lienzo** (`Archivo > Colocar... (Mayús + Ctrl / Cmd + P)`) | `ai_base_menu_archivo` | Lineal · → `ai_047` | `ai_056_colocar.gif` | Win: `Mayús + Ctrl + P` / Mac: `Mayús + Cmd + P` | [ ] |
| `ai_057` | **Guardar y Guardar como (archivo editable .ai o PDF)** (`Archivo > Guardar (Ctrl / Cmd + S) / Archivo > Guardar como... (Mayús + Ctrl / Cmd + S)`) | `ai_base_menu_archivo` | 🔀 2 ramas: Guardar mi archivo editable de Illustrator (.… / Guardar un PDF para entrega o impresión (.pdf… · → `ai_058` | `ai_057_guardar_ai.gif`<br>`ai_057_guardar_pdf.gif` | Win: `Ctrl + S (Guardar) / Mayús + Ctrl + S (Guardar como)` / Mac: `Cmd + S (Guardar) / Mayús + Cmd + S (Guardar como)` | [ ] |
| `ai_058` | **Guardar una copia (PDF de entrega o respaldo sin salir de tu .ai)** (`Archivo > Guardar una copia... (Alt / Opción + Ctrl / Cmd + S)`) | `ai_base_menu_archivo` | Lineal · → `ai_060` | `ai_058_guardar_copia.gif` | Win: `Alt + Ctrl + S` / Mac: `Opción + Cmd + S` | [ ] |
| `ai_059` | **Exportar para pantallas (múltiples mesas de trabajo a PNG, JPG o SVG)** (`Archivo > Exportar > Exportar para pantallas... (Alt / Opción + Ctrl / Cmd + E)`) | `ai_base_menu_archivo`, `ai_base_menu_archivo_exportar` | Lineal · → `ai_030` | `ai_059_exportar_pantallas.gif` | Win: `Alt + Ctrl + E` / Mac: `Opción + Cmd + E` | [ ] |
| `ai_060` | **Exportar como... (JPG, PNG con fondo transparente, PSD o SVG)** (`Archivo > Exportar > Exportar como...`) | `ai_base_menu_archivo`, `ai_base_menu_archivo_exportar` | Lineal · → `ai_059` | `ai_060_exportar_como.gif` | — | [ ] |
| `ai_061` | **Guardar para Web (heredado) — controlar peso en KB y compresión** (`Archivo > Exportar > Guardar para Web (heredado)... (Alt / Opción + Mayús + Ctrl / Cmd + S)`) | `ai_base_menu_archivo`, `ai_base_menu_archivo_exportar` | Lineal · → `ai_060` | `ai_061_guardar_web.gif` | Win: `Alt + Mayús + Ctrl + S` / Mac: `Opción + Mayús + Cmd + S` | [ ] |
| `ai_062` | **Empaquetar documento (reunir .ai, fuentes e imágenes para entrega)** (`Archivo > Empaquetar... (Alt / Opción + Mayús + Ctrl / Cmd + P)`) | `ai_base_menu_archivo` | Lineal · → `ai_047` | `ai_062_empaquetar.gif` | Win: `Alt + Mayús + Ctrl + P` / Mac: `Opción + Mayús + Cmd + P` | [ ] |
| `ai_063` | **Ajustar documento (cambiar unidades, sangrado y cuadrícula de transparencia)** (`Archivo > Ajustar documento... (Alt / Opción + Ctrl / Cmd + P)`) | `ai_base_menu_archivo` | Lineal · → `ai_025` | `ai_063_ajustar_documento.gif` | Win: `Alt + Ctrl + P` / Mac: `Opción + Cmd + P` | [ ] |
| `ai_064` | **Cambiar Modo de color del documento (CMYK vs RGB)** (`Archivo > Modo de color del documento > Color CMYK / Color RGB`) | `ai_base_menu_archivo` | Lineal · → `ai_034` | `ai_064_modo_color.gif` | — | [ ] |

## 4. Menú Edición (9 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ai_065` | **Deshacer y Rehacer pasos** (`Edición > Deshacer (Ctrl / Cmd + Z) / Edición > Rehacer (Mayús + Ctrl / Cmd + Z)`) | `ai_base_menu_edicion` | Lineal · → `ai_115` | `ai_065_deshacer_rehacer.gif` | Win: `Ctrl + Z (Deshacer) / Mayús + Ctrl + Z (Rehacer)` / Mac: `Cmd + Z (Deshacer) / Mayús + Cmd + Z (Rehacer)` | [ ] |
| `ai_066` | **Pegar delante y Pegar detrás (duplicar en la misma posición exacta)** (`Edición > Pegar delante (Ctrl / Cmd + F) / Edición > Pegar detrás (Ctrl / Cmd + B)`) | `ai_base_menu_edicion` | 🔀 2 ramas: Exactamente encima del objeto seleccionado (P… / Exactamente detrás del objeto seleccionado (P… · → `ai_029`, `ai_001` | `ai_066_delante.gif`<br>`ai_066_detras.gif` | Win: `Ctrl + F (Delante) / Ctrl + B (Detrás)` / Mac: `Cmd + F (Delante) / Cmd + B (Detrás)` | [ ] |
| `ai_067` | **Pegar en el mismo lugar (en otra capa o en otra mesa de trabajo)** (`Edición > Pegar en el mismo lugar (Mayús + Ctrl / Cmd + V)`) | `ai_base_menu_edicion` | Lineal · → `ai_030` | `ai_067_mismo_lugar.gif` | Win: `Mayús + Ctrl + V` / Mac: `Mayús + Cmd + V` | [ ] |
| `ai_068` | **Pegar en todas las mesas de trabajo** (`Edición > Pegar en todas las mesas de trabajo (Alt / Opción + Mayús + Ctrl / Cmd + V)`) | `ai_base_menu_edicion` | Lineal · → `ai_030` | `ai_068_todas_mesas.gif` | Win: `Alt + Mayús + Ctrl + V` / Mac: `Opción + Mayús + Cmd + V` | [ ] |
| `ai_069` | **Buscar y reemplazar texto en todo el documento** (`Edición > Buscar y reemplazar...`) | `ai_base_menu_edicion` | Lineal · → `ai_012` | `ai_069_buscar_reemplazar.gif` | — | [ ] |
| `ai_070` | **Revisar ortografía en tu diseño** (`Edición > Revisar ortografía... (Ctrl / Cmd + I)`) | `ai_base_menu_edicion` | Lineal · → `ai_044` | `ai_070_ortografia.gif` | Win: `Ctrl + I` / Mac: `Cmd + I` | [ ] |
| `ai_071` | **Volver a colorear ilustración (Rueda cromática y Recoloración generativa IA)** (`Edición > Editar colores > Volver a colorear ilustración...`) | `ai_base_menu_edicion`, `ai_base_menu_edicion_colores` | 🔀 2 ramas: Girar la rueda cromática o copiar colores de … / Pedirle paletas temáticas con texto a la IA (… · → `ai_001` | `ai_071_rueda.gif`<br>`ai_071_ia_colores.gif` | — | [ ] |
| `ai_072` | **Convertir colores (Escala de grises, CMYK, RGB o Invertir colores)** (`Edición > Editar colores > Convertir a escala de grises / CMYK / RGB`) | `ai_base_menu_edicion`, `ai_base_menu_edicion_colores` | Lineal · → `ai_064` | `ai_072_convertir_colores.gif` | — | [ ] |
| `ai_073` | **Preferencias / Ajustes y Métodos abreviados (Unidades, Interfaz y Atajos)** (`Edición > Preferencias (Win) / Illustrator > Ajustes (Mac) — Atajo: Ctrl / Cmd + K`) | `ai_base_menu_edicion` | 🔀 2 ramas: Windows (Edición > Preferencias) / macOS (Illustrator > Ajustes) · → `ai_063` | `ai_073_pref_win.gif`<br>`ai_073_pref_mac.gif` | Win: `Ctrl + K (Preferencias) / Alt + Mayús + Ctrl + K (Atajos)` / Mac: `Cmd + K (Ajustes) / Opción + Mayús + Cmd + K (Atajos)` | [ ] |

## 5. Menú Objeto (21 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ai_074` | **Transformar y Volver a transformar (Mover, Rotar, Reflejar, Escalar y repetir en serie)** (`Objeto > Transformar > Mover / Rotar / Escalar / Volver a transformar (Ctrl / Cmd + D)`) | `ai_base_menu_objeto` | 🔀 2 ramas: Mover, rotar, reflejar o escalar con valores … / Repetir automáticamente la última acción o du… · → `ai_014` | `ai_074_transformar.gif`<br>`ai_074_repetir.gif` | Win: `Ctrl + D (Volver a transformar) / Alt + Mayús + Ctrl + D (Transformar individualmente)` / Mac: `Cmd + D (Volver a transformar) / Opción + Mayús + Cmd + D (Transformar individualmente)` | [ ] |
| `ai_075` | **Organizar (Traer al frente, Hacia adelante, Hacia atrás y Enviar detrás)** (`Objeto > Organizar > Traer al frente / Hacia adelante / Hacia atrás / Enviar detrás`) | `ai_base_menu_objeto` | Lineal · → `ai_029` | `ai_075_organizar.gif` | Win: `Mayús + Ctrl + ] (Al frente) / Mayús + Ctrl + [ (Detrás)` / Mac: `Mayús + Cmd + ] (Al frente) / Mayús + Cmd + [ (Detrás)` | [ ] |
| `ai_076` | **Agrupar y Desagrupar objetos** (`Objeto > Agrupar (Ctrl / Cmd + G) / Objeto > Desagrupar (Mayús + Ctrl / Cmd + G)`) | `ai_base_menu_objeto` | 🔀 2 ramas: Mantener varios elementos juntos (Agrupar) / Separar las piezas de un grupo (Desagrupar) · → `ai_003`, `ai_093` | `ai_076_agrupar.gif`<br>`ai_076_desagrupar.gif` | Win: `Ctrl + G (Agrupar) / Mayús + Ctrl + G (Desagrupar)` / Mac: `Cmd + G (Agrupar) / Mayús + Cmd + G (Desagrupar)` | [ ] |
| `ai_077` | **Bloquear selección y Desbloquear todo** (`Objeto > Bloquear > Selección (Ctrl / Cmd + 2) / Objeto > Desbloquear todo (Alt / Opción + Ctrl / Cmd + 2)`) | `ai_base_menu_objeto` | 🔀 2 ramas: Inmovilizar el objeto seleccionado (Bloquear) / Liberar objetos bloqueados (Desbloquear todo) · → `ai_029` | `ai_077_bloquear.gif`<br>`ai_077_desbloquear.gif` | Win: `Ctrl + 2 (Bloquear) / Alt + Ctrl + 2 (Desbloquear todo)` / Mac: `Cmd + 2 (Bloquear) / Opción + Cmd + 2 (Desbloquear todo)` | [ ] |
| `ai_078` | **Ocultar selección y Mostrar todo** (`Objeto > Ocultar > Selección (Ctrl / Cmd + 3) / Objeto > Mostrar todo (Alt / Opción + Ctrl / Cmd + 3)`) | `ai_base_menu_objeto` | 🔀 2 ramas: Esconder el objeto seleccionado (Ocultar) / Volver a ver lo que oculté (Mostrar todo) · → `ai_029` | `ai_078_ocultar.gif`<br>`ai_078_mostrar.gif` | Win: `Ctrl + 3 (Ocultar) / Alt + Ctrl + 3 (Mostrar todo)` / Mac: `Cmd + 3 (Ocultar) / Opción + Cmd + 3 (Mostrar todo)` | [ ] |
| `ai_079` | **Expandir (convertir rellenos, trazos, fusiones o calcos en vectores independientes)** (`Objeto > Expandir...`) | `ai_base_menu_objeto` | Lineal · → `ai_080` | `ai_079_expandir.gif` | — | [ ] |
| `ai_080` | **Expandir apariencia (volver definitivos efectos, pinceles, trazos variables y 3D)** (`Objeto > Expandir apariencia`) | `ai_base_menu_objeto` | Lineal · → `ai_079` | `ai_080_expandir_apariencia.gif` | — | [ ] |
| `ai_081` | **Rasterizar (convertir un vector en imagen de píxeles dentro del lienzo)** (`Objeto > Rasterizar...`) | `ai_base_menu_objeto` | Lineal · → `ai_065` | `ai_081_rasterizar.gif` | — | [ ] |
| `ai_082` | **Unir y Promediar trazados (cerrar nodos abiertos o alinear dos puntos)** (`Objeto > Trazado > Unir (Ctrl / Cmd + J) / Objeto > Trazado > Promediar... (Alt / Opción + Ctrl / Cmd + J)`) | `ai_base_menu_objeto`, `ai_base_menu_objeto_trazado` | 🔀 2 ramas: Conectar dos puntos abiertos en una sola líne… / Alinear dos o más puntos en la misma posición… · → `ai_002` | `ai_082_unir.gif`<br>`ai_082_promediar.gif` | Win: `Ctrl + J (Unir) / Alt + Ctrl + J (Promediar)` / Mac: `Cmd + J (Unir) / Opción + Cmd + J (Promediar)` | [ ] |
| `ai_083` | **Contornear trazado (convertir una línea con grosor en forma rellena)** (`Objeto > Trazado > Contornear trazado`) | `ai_base_menu_objeto`, `ai_base_menu_objeto_trazado` | Lineal · → `ai_080` | `ai_083_contornear_trazado.gif` | — | [ ] |
| `ai_084` | **Desplazamiento de trazado (crear bordes de sticker, marcos o contornos paralelos)** (`Objeto > Trazado > Desplazamiento...`) | `ai_base_menu_objeto`, `ai_base_menu_objeto_trazado` | Lineal · → `ai_031` | `ai_084_desplazamiento.gif` | — | [ ] |
| `ai_085` | **Simplificar trazado (reducir exceso de puntos de ancla y suavizar curvas)** (`Objeto > Trazado > Simplificar...`) | `ai_base_menu_objeto`, `ai_base_menu_objeto_trazado` | Lineal · → `ai_008` | `ai_085_simplificar.gif` | — | [ ] |
| `ai_086` | **Dividir objetos debajo y Filas y columnas (cortar con líneas o crear retículas)** (`Objeto > Trazado > Dividir objetos debajo / Filas y columnas...`) | `ai_base_menu_objeto`, `ai_base_menu_objeto_trazado` | 🔀 2 ramas: Cortar las figuras de abajo usando una línea … / Dividir un rectángulo en cajas iguales con má… · → `ai_001`, `ai_010` | `ai_086_dividir.gif`<br>`ai_086_filas_columnas.gif` | — | [ ] |
| `ai_087` | **Crear motivo / Patrón sin costuras (Pattern)** (`Objeto > Motivo > Crear`) | `ai_base_menu_objeto` | Lineal · → `ai_035` | `ai_087_motivo.gif` | — | [ ] |
| `ai_088` | **Repetir en vivo (Radial, Cuadrícula y Espejo)** (`Objeto > Repetir > Radial / Cuadrícula / Espejo`) | `ai_base_menu_objeto` | 🔀 3 ramas: En círculo como flor, corona o mandala (Radia… / En filas y columnas con espaciado interactivo… / Simetría automática en tiempo real (Espejo) · → `ai_079`, `ai_026`, `ai_001` | `ai_088_radial.gif`<br>`ai_088_cuadricula.gif`<br>`ai_088_espejo.gif` | — | [ ] |
| `ai_089` | **Fusión desde menú Objeto (Crear, Opciones de fusión y Reemplazar lomo)** (`Objeto > Fusión > Crear (Alt / Opción + Ctrl / Cmd + B) / Opciones de fusión...`) | `ai_base_menu_objeto` | 🔀 2 ramas: Crear la transición entre dos o más objetos (… / Cambiar la cantidad de pasos intermedios o su… · → `ai_001`, `ai_022` | `ai_089_crear.gif`<br>`ai_089_opciones.gif` | Win: `Alt + Ctrl + B (Crear fusión) / Alt + Mayús + Ctrl + B (Soltar)` / Mac: `Opción + Cmd + B (Crear fusión) / Opción + Mayús + Cmd + B (Soltar)` | [ ] |
| `ai_090` | **Distorsión de envolvente (Deformación, Malla y Objeto superior)** (`Objeto > Distorsión de envolvente > Crear con deformación / malla / objeto superior (Alt / Opción + Ctrl / Cmd + C)`) | `ai_base_menu_objeto` | 🔀 3 ramas: Curvar con estilos predefinidos como Arco, Ba… / Deformar libremente jalando nodos como tela e… / Adaptar texto o vectores a la silueta de otra… · → `ai_026`, `ai_002`, `ai_075` | `ai_090_deformacion.gif`<br>`ai_090_malla.gif`<br>`ai_090_objeto_sup.gif` | Win: `Alt + Mayús + Ctrl + W (Deformación) / Alt + Ctrl + M (Malla) / Alt + Ctrl + C (Objeto superior)` / Mac: `Opción + Mayús + Cmd + W (Deformación) / Opción + Cmd + M (Malla) / Opción + Cmd + C (Objeto superior)` | [ ] |
| `ai_091` | **Entrelazar (hacer que figuras o letras pasen por encima y por debajo entre sí)** (`Objeto > Entrelazar > Crear`) | `ai_base_menu_objeto` | Lineal · → `ai_001` | `ai_091_entrelazar.gif` | — | [ ] |
| `ai_092` | **Objetos en trazado (adjuntar y distribuir varios elementos sobre una curva)** (`Objeto > Objetos en trazado > Adjuntar`) | `ai_base_menu_objeto` | Lineal · → `ai_024` | `ai_092_objetos_trazado.gif` | — | [ ] |
| `ai_093` | **Máscara de recorte (meter fotos o vectores dentro de una figura y soltar)** (`Objeto > Máscara de recorte > Crear (Ctrl / Cmd + 7) / Soltar (Alt / Opción + Ctrl / Cmd + 7)`) | `ai_base_menu_objeto` | 🔀 2 ramas: Recortar una foto o vector dentro de una figu… / Deshacer el recorte y recuperar la imagen com… · → `ai_094`, `ai_001` | `ai_093_crear.gif`<br>`ai_093_soltar.gif` | Win: `Ctrl + 7 (Crear) / Alt + Ctrl + 7 (Soltar)` / Mac: `Cmd + 7 (Crear) / Opción + Cmd + 7 (Soltar)` | [ ] |
| `ai_094` | **Trazado compuesto (perforar formas o unir varias figuras como una sola máscara)** (`Objeto > Trazado compuesto > Crear (Ctrl / Cmd + 8) / Soltar (Alt / Opción + Mayús + Ctrl / Cmd + 8)`) | `ai_base_menu_objeto` | 🔀 2 ramas: Perforar una figura o unir varias formas en u… / Deshacer una perforación o separar un trazado… · → `ai_076`, `ai_115` | `ai_094_crear.gif`<br>`ai_094_soltar.gif` | Win: `Ctrl + 8 (Crear) / Alt + Mayús + Ctrl + 8 (Soltar)` / Mac: `Cmd + 8 (Crear) / Opción + Mayús + Cmd + 8 (Soltar)` | [ ] |

## 6. Menú Texto (8 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ai_095` | **Crear contornos (convertir texto a curvas o vectores editables)** (`Texto > Crear contornos (Mayús + Ctrl / Cmd + O)`) | `ai_base_menu_texto` | Lineal · → `ai_076` | `ai_095_crear_contornos.gif` | Win: `Mayús + Ctrl + O` / Mac: `Mayús + Cmd + O` | [ ] |
| `ai_096` | **Opciones de texto de área (dividir caja en columnas, filas y márgenes internos)** (`Texto > Opciones de texto de área...`) | `ai_base_menu_texto` | Lineal · → `ai_012` | `ai_096_texto_area.gif` | — | [ ] |
| `ai_097` | **Opciones de texto en trazado (voltear texto en círculos y centrarlo)** (`Texto > Texto en trazado > Opciones de texto en trazado...`) | `ai_base_menu_texto` | Lineal · → `ai_012` | `ai_097_texto_trazado.gif` | — | [ ] |
| `ai_098` | **Texto enlazado (conectar cajas para que un párrafo largo fluya entre ellas)** (`Texto > Texto enlazado > Crear`) | `ai_base_menu_texto` | Lineal · → `ai_012` | `ai_098_texto_enlazado.gif` | — | [ ] |
| `ai_099` | **Ceñir texto alrededor de un objeto (hacer que el texto rodee una imagen o figura)** (`Objeto > Ceñir texto > Crear (con la figura encima del texto de área)`) | `ai_base_menu_objeto` | Lineal · → `ai_075` | `ai_099_cenir_texto.gif` | — | [ ] |
| `ai_100` | **Retype (identificar fuentes y volver editable texto dentro de imágenes o vectores)** (`Texto > Retype`) | `ai_base_menu_texto` | Lineal · → `ai_048` | `ai_100_retype.gif` | — | [ ] |
| `ai_101` | **Cambiar mayúsculas y minúsculas (sin tener que volver a escribir)** (`Texto > Cambiar mayúsculas y minúsculas > MAYÚSCULAS / minúsculas / Tipo título / Tipo frase`) | `ai_base_menu_texto` | Lineal · → `ai_044` | `ai_101_mayusculas.gif` | — | [ ] |
| `ai_102` | **Buscar/reemplazar fuente y Mostrar caracteres ocultos** (`Texto > Buscar/reemplazar fuente... / Texto > Mostrar caracteres ocultos (Alt / Opción + Ctrl / Cmd + I)`) | `ai_base_menu_texto` | 🔀 2 ramas: Sustituir una tipografía por otra en todo el … / Ver u ocultar puntos azules de espacios y sal… · → `ai_069` | `ai_102_fuente.gif`<br>`ai_102_ocultos.gif` | Win: `Alt + Ctrl + I (Caracteres ocultos)` / Mac: `Opción + Cmd + I (Caracteres ocultos)` | [ ] |

## 7. Menú Seleccionar (5 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ai_103` | **Seleccionar todo y Seleccionar todo en la mesa de trabajo activa** (`Seleccionar > Todo (Ctrl / Cmd + A) / Todo en la mesa de trabajo activa (Alt / Opción + Ctrl / Cmd + A)`) | `ai_base_menu_seleccionar` | 🔀 2 ramas: Todo lo desbloqueado del archivo completo (To… / Solo los objetos de la página actual (Todo en… · → `ai_077`, `ai_030` | `ai_103_todo.gif`<br>`ai_103_mesa_activa.gif` | Win: `Ctrl + A (Todo) / Alt + Ctrl + A (Mesa activa)` / Mac: `Cmd + A (Todo) / Opción + Cmd + A (Mesa activa)` | [ ] |
| `ai_104` | **Invertir selección (y Deseleccionar)** (`Seleccionar > Invertir (o Seleccionar > Deseleccionar)`) | `ai_base_menu_seleccionar` | Lineal | `ai_104_invertir.gif` | Win: `Mayús + Ctrl + A (Deseleccionar) / Sin atajo fijo (Invertir)` / Mac: `Mayús + Cmd + A (Deseleccionar) / Sin atajo fijo (Invertir)` | [ ] |
| `ai_105` | **Seleccionar mismo (Color de relleno, Color de trazo, Grosor o Apariencia)** (`Seleccionar un objeto muestra > Seleccionar > Mismo > Color de relleno / Color de trazo / Grosor de trazo`) | `ai_base_menu_seleccionar` | Lineal · → `ai_004` | `ai_105_mismo.gif` | — | [ ] |
| `ai_106` | **Seleccionar por tipo de objeto (Todos los textos, Máscaras de recorte o Puntos sueltos)** (`Seleccionar > Objeto > Todos los objetos de texto / Máscaras de recorte / Puntos sueltos`) | `ai_base_menu_seleccionar` | Lineal · → `ai_095` | `ai_106_por_objeto.gif` | — | [ ] |
| `ai_107` | **Guardar selección (recuperar selecciones complejas con un clic)** (`Seleccionar > Guardar selección... (y recuperarla al final del menú Seleccionar)`) | `ai_base_menu_seleccionar` | Lineal · → `ai_076` | `ai_107_guardar_seleccion.gif` | — | [ ] |

## 8. Menú Efecto (7 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ai_108` | **Aplicar último efecto (repetir rápidamente un efecto en otro objeto)** (`Efecto > Aplicar [nombre del efecto] (Mayús + Ctrl / Cmd + E)`) | `ai_base_menu_efecto` | Lineal · → `ai_039` | `ai_108_ultimo_efecto.gif` | Win: `Mayús + Ctrl + E (Aplicar) / Alt + Mayús + Ctrl + E (Abrir opciones)` / Mac: `Mayús + Cmd + E (Aplicar) / Opción + Mayús + Cmd + E (Abrir opciones)` | [ ] |
| `ai_109` | **Efectos 3D y materiales (Extrusión y biselado, Girar e Inflar desde el menú Efecto)** (`Efecto > 3D y materiales > Extrusión y biselado / Girar / Inflar`) | `ai_base_menu_efecto` | Lineal · → `ai_049` | `ai_109_3d_efecto.gif` | — | [ ] |
| `ai_110` | **Deformar (Arco, Bandera, Pez, Abombar y estilos editables)** (`Efecto > Deformar > Arco / Bandera / Abombar / Pez...`) | `ai_base_menu_efecto` | Lineal · → `ai_039` | `ai_110_deformar.gif` | — | [ ] |
| `ai_111` | **Distorsionar y transformar (Transformar en vivo, Zigzag y Emborronar)** (`Efecto > Distorsionar y transformar > Transformar... / Zigzag... / Emborronar...`) | `ai_base_menu_efecto` | 🔀 2 ramas: Crear copias en serie o espirales editables e… / Crear ondas, sellos o bordes orgánicos hechos… · → `ai_039`, `ai_080` | `ai_111_transformar.gif`<br>`ai_111_zigzag_emborronar.gif` | — | [ ] |
| `ai_112` | **Estilizar: Sombra paralela, Resplandor y Desvanecer** (`Efecto > Estilizar > Sombra paralela... / Resplandor exterior... / Desvanecer...`) | `ai_base_menu_efecto` | Lineal · → `ai_039` | `ai_112_sombra_desvanecer.gif` | — | [ ] |
| `ai_113` | **Estilizar: Redondear vértices y Garabatear** (`Efecto > Estilizar > Redondear vértices... / Garabatear...`) | `ai_base_menu_efecto` | 🔀 2 ramas: Suavizar todas las esquinas de forma no destr… / Dar textura de trazos de lápiz o crayola al r… · → `ai_002`, `ai_039` | `ai_113_redondear.gif`<br>`ai_113_garabatear.gif` | — | [ ] |
| `ai_114` | **Desenfocar y Galería de efectos (Efectos de Photoshop: Gaussiano, Grano y Texturas)** (`Efecto > Desenfocar > Desenfoque gaussiano... / Efecto > Galería de efectos...`) | `ai_base_menu_efecto` | 🔀 2 ramas: Difuminar suavemente un vector o luz (Desenfo… / Añadir grano, texturas, trazos de pincel o bo… · → `ai_039`, `ai_064` | `ai_114_desenfocar.gif`<br>`ai_114_galeria.gif` | — | [ ] |

## 9. Menú Ver (10 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ai_115` | **Salir de vista Contornear / Volver a Previsualizar (todo se ve blanco y negro)** (`Ver > Previsualizar (o Previsualización de GPU)`) | `ai_base_menu_ver` | 🛟 Rescate · (Lineal) | `ai_115_previsualizar.gif` | Win: `Ctrl + Y` / Mac: `Cmd + Y` | [ ] |
| `ai_116` | **Previsualización de recorte (ocultar todo lo que sobresale fuera de la hoja)** (`Ver > Previsualización de recorte`) | `ai_base_menu_ver` | Lineal · → `ai_060` | `ai_116_recorte.gif` | — | [ ] |
| `ai_117` | **Previsualización de píxeles (ver nitidez real para pantalla y web)** (`Ver > Previsualización de píxeles (Alt / Opción + Ctrl / Cmd + Y)`) | `ai_base_menu_ver` | Lineal · → `ai_124` | `ai_117_pixeles.gif` | Win: `Alt + Ctrl + Y` / Mac: `Opción + Cmd + Y` | [ ] |
| `ai_118` | **Encajar mesa de trabajo en ventana y Encajar todo en ventana** (`Ver > Encajar mesa de trabajo en ventana (Ctrl / Cmd + 0) / Encajar todo en ventana (Alt / Opción + Ctrl / Cmd + 0)`) | `ai_base_menu_ver` | Lineal · → `ai_025` | `ai_118_encajar.gif` | Win: `Ctrl + 0 (Mesa actual) / Alt + Ctrl + 0 (Todas las mesas)` / Mac: `Cmd + 0 (Mesa actual) / Opción + Cmd + 0 (Todas las mesas)` | [ ] |
| `ai_119` | **Reglas (Mostrar / Ocultar reglas y cambiar unidades con clic derecho)** (`Ver > Reglas > Mostrar reglas (Ctrl / Cmd + R)`) | `ai_base_menu_ver` | Lineal · → `ai_063` | `ai_119_reglas.gif` | Win: `Ctrl + R` / Mac: `Cmd + R` | [ ] |
| `ai_120` | **Guías (Mostrar, Bloquear, Crear guías desde figuras y Soltar guías)** (`Ver > Guías > Ocultar / Bloquear / Crear guías (Ctrl / Cmd + 5) / Soltar guías`) | `ai_base_menu_ver` | 🔀 2 ramas: Ocultar, mostrar, bloquear, desbloquear o bor… / Convertir cualquier figura o retícula en guía… · → `ai_119`, `ai_001` | `ai_120_guias_basicas.gif`<br>`ai_120_crear_guias.gif` | Win: `Ctrl + 5 (Crear guías) / Ctrl + ; (Ocultar/Mostrar) / Alt + Ctrl + ; (Bloquear/Desbloquear)` / Mac: `Cmd + 5 (Crear guías) / Cmd + ; (Ocultar/Mostrar) / Opción + Cmd + ; (Bloquear/Desbloquear)` | [ ] |
| `ai_121` | **Guías inteligentes (líneas guía rosas automáticas de alineación)** (`Ver > Guías inteligentes (Ctrl / Cmd + U)`) | `ai_base_menu_ver` | Lineal · → `ai_124` | `ai_121_guias_inteligentes.gif` | Win: `Ctrl + U` / Mac: `Cmd + U` | [ ] |
| `ai_122` | **Mostrar cuadrícula y Mostrar cuadrícula de transparencia** (`Ver > Mostrar cuadrícula (Ctrl / Cmd + ') / Ver > Mostrar cuadrícula de transparencia (Mayús + Ctrl / Cmd + D)`) | `ai_base_menu_ver` | 🔀 2 ramas: Cuadrícula de retícula tipo hoja cuadriculada… / Cuadritos blancos y grises para comprobar fon… · → `ai_124`, `ai_060` | `ai_122_cuadricula.gif`<br>`ai_122_transparencia.gif` | Win: `Ctrl + ' (Cuadrícula) / Mayús + Ctrl + D (Cuadrícula de transparencia)` / Mac: `Cmd + ' (Cuadrícula) / Mayús + Cmd + D (Cuadrícula de transparencia)` | [ ] |
| `ai_123` | **Ocultar Cuadrícula de perspectiva (quitar la malla 3D)** (`Ver > Cuadrícula de perspectiva > Ocultar cuadrícula`) | `ai_base_menu_ver` | 🛟 Rescate · (Lineal) | `ai_123_ocultar_perspectiva.gif` | Win: `Mayús + Ctrl + I` / Mac: `Mayús + Cmd + I` | [ ] |
| `ai_124` | **Mostrar Cuadro delimitador y desactivar Ajustar a píxel o punto** (`Ver > Mostrar cuadro delimitador / Ver > Desmarcar Ajustar a píxel o Ajustar a punto`) | `ai_base_menu_ver` | 🛟 Rescate · 🔀 2 ramas: No me salen los cuadritos en las esquinas par… / Mi figura brinca o se mueve a saltos (Ajustar… · → `ai_001` | `ai_124_cuadro_delimitador.gif`<br>`ai_124_ajustar_pixel.gif` | Win: `Mayús + Ctrl + B (Mostrar cuadro delimitador)` / Mac: `Mayús + Cmd + B (Mostrar cuadro delimitador)` | [ ] |

---

# Adobe Photoshop 2026

## 0. Pasos Base Reutilizables (`datos/pasos_base_photoshop.json`)

| ID Base (`ref`) | Título corto | Archivo multimedia | Peso | Estado |
| :--- | :--- | :--- | :---: | :---: |
| `ps_base_barra_herramientas` | Ubicar la Barra de herramientas de Photoshop | `media/photoshop/comunes/barra_herramientas.mp4` | — | [ ] |
| `ps_base_grupo_corrector` | Desplegar grupo de Pincel corrector | `media/photoshop/comunes/grupo_corrector.mp4` | — | [ ] |
| `ps_base_grupo_lazo` | Desplegar grupo de Lazo | `media/photoshop/comunes/grupo_lazo.mp4` | — | [ ] |
| `ps_base_grupo_seleccion` | Desplegar herramientas de Selección inteligente | `media/photoshop/comunes/grupo_seleccion.mp4` | — | [ ] |
| `ps_base_menu_archivo` | Abrir el menú Archivo | `media/photoshop/comunes/menu_archivo.mp4` | — | [ ] |
| `ps_base_menu_edicion` | Abrir el menú Edición | `media/photoshop/comunes/menu_edicion.mp4` | — | [ ] |
| `ps_base_menu_filtro` | Abrir el menú Filtro | `media/photoshop/comunes/menu_filtro.mp4` | — | [ ] |
| `ps_base_menu_imagen` | Abrir el menú Imagen | `media/photoshop/comunes/menu_imagen.mp4` | — | [ ] |
| `ps_base_menu_seleccion` | Abrir el menú Selección | `media/photoshop/comunes/menu_seleccion.mp4` | — | [ ] |
| `ps_base_menu_ventana` | Abrir el menú Ventana | `media/photoshop/comunes/menu_ventana.mp4` | — | [ ] |
| `ps_base_panel_capas` | Abrir el panel Capas | `media/photoshop/comunes/panel_capas.mp4` | — | [ ] |

## 1. Barra de herramientas (2 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ps_001` | **Herramienta Mover (y Selección automática de capas)** (`Barra de herramientas izquierda > Primer ícono (Mover)`) | `ps_base_barra_herramientas` | Lineal | `ps_001_mover.mp4` | `V` | [ ] |
| `ps_006` | **Herramienta Recortar (y enderezar fotografía)** (`Barra de herramientas izquierda > Recortar (C)`) | `ps_base_barra_herramientas` | Lineal | `ps_006_recortar.mp4` | Win: `C (Enter para confirmar / Esc para cancelar)` / Mac: `C (Intro para confirmar / Esc para cancelar)` | [ ] |

## 2. Selección y Recorte (2 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ps_002` | **Quitar el fondo de una imagen (Seleccionar sujeto y Máscara)** (`Menú Selección > Sujeto (o Barra de tareas contextual > Quitar fondo)`) | `ps_base_panel_capas`, `ps_base_menu_seleccion` | Lineal · → `ps_004` | `ps_002_quitar_fondo.mp4` | Win: `W (Selección rápida) / Ctrl + D (Deseleccionar)` / Mac: `W (Selección rápida) / Cmd + D (Deseleccionar)` | [ ] |
| `ps_003` | **Selección rápida, Selección de objetos y Varita mágica** (`Barra de herramientas izquierda > Mantener clic en grupo Selección (W)`) | `ps_base_barra_herramientas`, `ps_base_grupo_seleccion` | 🔀 2 ramas: Pintar zonas u objetos complejos (Selección r… / Seleccionar un color plano (Varita mágica) | `ps_003_rapida.mp4`<br>`ps_003_varita.mp4` | Win: `W (Shift + W alterna entre las tres)` / Mac: `W (Mayús + W alterna entre las tres)` | [ ] |

## 3. Capas y Máscaras (3 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ps_004` | **Máscaras de capa (ocultar sin borrar de forma no destructiva)** (`Panel Capas (F7) > Botón inferior 'Añadir máscara de capa'`) | `ps_base_panel_capas` | Lineal | `ps_004_mascara.mp4` | `B (Pincel) · D (Blanco/Negro) · X (Intercambiar)` | [ ] |
| `ps_005` | **Capas de ajuste (Brillo, Niveles, Curvas y Tono/Saturación)** (`Panel Capas > Ícono círculo mitad blanco/negro > Elegir ajuste`) | `ps_base_panel_capas` | Lineal | `ps_005_ajustes.mp4` | Win: `Alt + Clic entre dos capas (aplicar solo a la capa inferior)` / Mac: `Opción + Clic entre dos capas (aplicar solo a la capa inferior)` | [ ] |
| `ps_012` | **Objetos inteligentes (escalar y aplicar filtros sin perder calidad)** (`Panel Capas > Clic derecho sobre la capa > Convertir en objeto inteligente`) | `ps_base_panel_capas` | Lineal | `ps_012_smart_object.mp4` | `Sin atajo predeterminado (clic derecho en la capa)` | [ ] |

## 4. Retoque fotográfico (3 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ps_007` | **Pincel corrector puntual y Herramienta Quitar (borrar imperfecciones)** (`Barra de herramientas izquierda > Grupo Pincel corrector (J)`) | `ps_base_barra_herramientas`, `ps_base_grupo_corrector` | Lineal | `ps_007_corrector.mp4` | `J` | [ ] |
| `ps_008` | **Tampón de clonar (duplicar o cubrir áreas con textura exacta)** (`Barra de herramientas izquierda > Tampón de clonar (S)`) | `ps_base_barra_herramientas` | Lineal | `ps_008_clonar.mp4` | Win: `S (Alt + Clic para tomar muestra)` / Mac: `S (Opción + Clic para tomar muestra)` | [ ] |
| `ps_009` | **Relleno según contenido (eliminar personas u objetos grandes)** (`Seleccionar objeto (L) > Edición > Relleno según contenido...`) | `ps_base_grupo_lazo`, `ps_base_menu_edicion` | Lineal | `ps_009_segun_contenido.mp4` | `Mayús + F5 (Rellenar > Según contenido)` | [ ] |

## 5. Menú Edición (1 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ps_010` | **Transformación libre (escalar, rotar, voltear y distorsionar)** (`Menú Edición > Transformación libre (Ctrl/Cmd + T)`) | `ps_base_panel_capas`, `ps_base_menu_edicion` | Lineal | `ps_010_transformar.mp4` | Win: `Ctrl + T` / Mac: `Cmd + T` | [ ] |

## 6. Menú Imagen (1 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ps_011` | **Tamaño de imagen vs Tamaño de lienzo (cambiar medidas sin deformar)** (`Menú Imagen > Tamaño de imagen... o Tamaño de lienzo...`) | `ps_base_menu_imagen` | 🔀 2 ramas: Cambiar resolución o tamaño de toda la foto (… / Agregar espacio alrededor sin estirar la foto… | `ps_011_imagen.mp4`<br>`ps_011_lienzo.mp4` | Win: `Alt + Ctrl + I (Imagen) / Alt + Ctrl + C (Lienzo)` / Mac: `Opción + Cmd + I (Imagen) / Opción + Cmd + C (Lienzo)` | [ ] |

## 7. Menú Filtro (1 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ps_013` | **Desenfoque gaussiano (difuminar fondos o crear profundidad)** (`Menú Filtro > Desenfocar > Desenfoque gaussiano...`) | `ps_base_panel_capas`, `ps_base_menu_filtro` | Lineal · → `ps_012` | `ps_013_desenfoque.mp4` | `Sin atajo predeterminado` | [ ] |

## 8. Menú Archivo (1 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ps_014` | **Exportar imagen final (PNG transparente, JPG o Guardar PSD editable)** (`Menú Archivo > Exportar > Exportar como... (o Guardar una copia)`) | `ps_base_menu_archivo` | 🔀 2 ramas: Imagen final PNG (transparente) o JPG para pa… / Archivo editable .PSD con capas o PDF | `ps_014_exportar.mp4`<br>`ps_014_guardar_psd.mp4` | Win: `Alt + Mayús + Ctrl + W (Exportar como) / Ctrl + S (Guardar PSD)` / Mac: `Opción + Mayús + Cmd + W (Exportar como) / Cmd + S (Guardar PSD)` | [ ] |

## 9. Paneles y Espacio de trabajo (1 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `ps_015` | **Restaurar espacio de trabajo y recuperar paneles/barra perdida** (`Menú Ventana > Espacio de trabajo > Restaurar Aspectos esenciales`) | `ps_base_menu_ventana` | 🛟 Rescate · (Lineal) | `ps_015_restaurar.mp4` | `Tab (mostrar/ocultar paneles) · F (modo pantalla)` | [ ] |

---

# Adobe InDesign 2026

## 0. Pasos Base Reutilizables (`datos/pasos_base_indesign.json`)

| ID Base (`ref`) | Título corto | Archivo multimedia | Peso | Estado |
| :--- | :--- | :--- | :---: | :---: |
| `id_base_barra_herramientas` | Ubicar la Barra de herramientas de InDesign | `media/indesign/comunes/barra_herramientas.mp4` | — | [ ] |
| `id_base_menu_archivo` | Abrir el menú Archivo | `media/indesign/comunes/menu_archivo.mp4` | — | [ ] |
| `id_base_menu_maquetacion` | Abrir el menú Maquetación | `media/indesign/comunes/menu_maquetacion.mp4` | — | [ ] |
| `id_base_menu_objeto` | Abrir el menú Objeto | `media/indesign/comunes/menu_objeto.mp4` | — | [ ] |
| `id_base_menu_texto` | Abrir el menú Texto | `media/indesign/comunes/menu_texto.mp4` | — | [ ] |
| `id_base_menu_ventana` | Abrir el menú Ventana | `media/indesign/comunes/menu_ventana.mp4` | — | [ ] |
| `id_base_panel_paginas` | Abrir el panel Páginas | `media/indesign/comunes/panel_paginas.mp4` | — | [ ] |

## 1. Menú Archivo (3 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `id_001` | **Nuevo documento en InDesign (Páginas opuestas, Márgenes y Sangrado)** (`Menú Archivo > Nuevo > Documento...`) | `id_base_menu_archivo` | Lineal | `id_001_nuevo.mp4` | Win: `Ctrl + N` / Mac: `Cmd + N` | [ ] |
| `id_012` | **Empaquetar proyecto (reunir .indd, fuentes e imágenes para entrega)** (`Menú Archivo > Empaquetar...`) | `id_base_menu_archivo` | Lineal · → `id_008` | `id_012_empaquetar.mp4` | Win: `Ctrl + Alt + Mayús + P` / Mac: `Cmd + Opción + Mayús + P` | [ ] |
| `id_013` | **Exportar PDF (para Imprenta con marcas/sangrado o Digital interactivo)** (`Menú Archivo > Exportar... (Ctrl/Cmd + E)`) | `id_base_menu_archivo` | 🔀 2 ramas: Impresión / Imprenta (alta calidad con sangra… / Pantalla / Entrega digital (ligero o en plieg… | `id_013_pdf_imprenta.mp4`<br>`id_013_pdf_digital.mp4` | Win: `Ctrl + E` / Mac: `Cmd + E` | [ ] |

## 2. Menú Maquetación (1 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `id_002` | **Configurar Márgenes y Columnas (retícula editorial)** (`Menú Maquetación > Márgenes y columnas...`) | `id_base_menu_maquetacion` | Lineal · → `id_003` | `id_002_margenes.mp4` | `Sin atajo predeterminado` | [ ] |

## 3. Panel Páginas (2 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `id_003` | **Páginas principales / maestras y Numeración automática de páginas** (`Panel Páginas (F12) > Doble clic en A-Principal > Texto > Insertar carácter especial > Marcadores > Número de página actual`) | `id_base_panel_paginas` | Lineal | `id_003_maestra.mp4`<br>`id_003_numeracion.mp4` | Win: `Ctrl + Alt + Mayús + N (Insertar número de página actual)` / Mac: `Cmd + Opción + Mayús + N (Insertar número de página actual)` | [ ] |
| `id_010` | **Panel Páginas (agregar, duplicar, reordenar o eliminar páginas)** (`Panel Páginas (F12) > Botón '+' inferior o menú del panel`) | `id_base_panel_paginas` | Lineal | `id_010_paginas.mp4` | Win: `F12 (Panel Páginas) · Ctrl + Mayús + P (Insertar página)` / Mac: `F12 (Panel Páginas) · Cmd + Mayús + P (Insertar página)` | [ ] |

## 4. Herramientas de Texto (1 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `id_004` | **Herramienta Texto y enlazar Texto desbordado (cuadro rojo '+')** (`Barra izquierda > Texto (T) · Flecha negra (V) > Clic en cuadro rojo '+'`) | `id_base_barra_herramientas` | Lineal | `id_004_desbordado.mp4` | `T (Texto) / V (Enlazar marco)` | [ ] |

## 5. Imágenes y Marcos (3 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `id_005` | **Colocar imagen y Encaje en marco (llenar o ajustar proporcionalmente)** (`Archivo > Colocar (Ctrl/Cmd + D) > Objeto > Encaje`) | `id_base_menu_archivo` | Lineal | `id_005_colocar.mp4`<br>`id_005_encaje.mp4` | Win: `Ctrl + D (Colocar) · Ctrl + Alt + Mayús + C (Llenar marco)` / Mac: `Cmd + D (Colocar) · Cmd + Opción + Mayús + C (Llenar marco)` | [ ] |
| `id_006` | **Ceñir texto alrededor de una imagen (Text Wrap)** (`Menú Ventana > Ceñir texto`) | `id_base_menu_ventana` | Lineal | `id_006_cenir.mp4` | Win: `Ctrl + Alt + W` / Mac: `Cmd + Opción + W` | [ ] |
| `id_008` | **Panel Vínculos (corregir imágenes pixeladas, modificadas o faltantes)** (`Menú Ventana > Vínculos`) | `id_base_menu_ventana` | Lineal | `id_008_vinculos.mp4` | Win: `Ctrl + Mayús + D` / Mac: `Cmd + Mayús + D` | [ ] |

## 6. Estilos y Tipografía (2 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `id_007` | **Estilos de párrafo y Estilos de carácter (diseño consistente)** (`Menú Ventana > Estilos > Estilos de párrafo (o Estilos de carácter)`) | `id_base_menu_ventana` | Lineal | `id_007_estilos.mp4` | Win: `F11 (Estilos de párrafo) / Shift + F11 (Estilos de carácter)` / Mac: `Cmd + F11 (Estilos de párrafo) / Mayús + Cmd + F11 (Carácter)` | [ ] |
| `id_011` | **Crear contornos en texto (convertir títulos en trazados vectoriales)** (`Seleccionar marco (V) > Menú Texto > Crear contornos`) | `id_base_menu_texto` | Lineal | `id_011_contornos.mp4` | Win: `Ctrl + Mayús + O` / Mac: `Cmd + Mayús + O` | [ ] |

## 7. Visualización (1 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `id_009` | **Modo Previsualización (ocultar guías y marcos al instante con tecla W)** (`Barra de herramientas (último ícono inferior) o tecla W`) | `id_base_barra_herramientas` | Lineal | `id_009_previsualizar.mp4` | `W (fuera de caja de texto)` | [ ] |

## 8. Paneles y Espacio de trabajo (1 guías)

| ID | Guía y ruta resumen | Pasos Base (`ref`) | Flujo / Ramas | Archivos propios (`media/`) | Atajo | Media |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `id_014` | **Restaurar espacio de trabajo y paneles en InDesign** (`Menú Ventana > Espacio de trabajo > Aspectos esenciales clásicos (y Restaurar)`) | `id_base_menu_ventana` | 🛟 Rescate · (Lineal) | `id_014_restaurar.mp4` | Win: `Tab (mostrar/ocultar paneles) · Ctrl + Alt + 6 (Barra de control)` / Mac: `Tab (mostrar/ocultar paneles) · Cmd + Opción + 6 (Barra de control)` | [ ] |

