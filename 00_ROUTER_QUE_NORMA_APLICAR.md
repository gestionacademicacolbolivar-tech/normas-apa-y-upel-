---
tipo: router
descripcion: Árbol de decisión para elegir qué carpeta de normas leer según el tipo de trabajo
---
# 00 · Router: ¿qué norma aplicar?

> **Lee este archivo primero.** Decide el *perfil* y luego carga solo los archivos de ese perfil.

## Paso 1 · Identifica el perfil

| Si el trabajo es… | Perfil | Carpeta | Complemento |
|---|---|---|---|
| Tesis doctoral, trabajo de grado (maestría/especialización), trabajo de ascenso, intención investigativa **UPEL** | **UPEL** | `upel/` | — |
| Trabajo universitario, ensayo, monografía, informe, tarea (APA «general») | **APA 7** | `apa7/` | — |
| Artículo para la **revista** (ensayo, revisión/estado del arte, reporte, experiencia pedagógica) | **ARTÍCULO DE REVISTA** | `articulos_revista/` | `apa7/05_citas.md`, `apa7/06_referencias.md` (la revista exige APA 7 para referencias) y `plantillas/` |
| El usuario pide **solo** una parte (p. ej. «solo citas», «solo referencias», «solo márgenes») | Según la norma elegida | Solo el archivo temático correspondiente | Ver Paso 2 |

**Si el perfil no está claro, pregunta una sola vez:** «¿Aplico UPEL, APA 7 o las normas de artículo de revista?»

## Paso 2 · Qué archivo leer según la tarea

| Tarea | UPEL | APA 7 | Artículo |
|---|---|---|---|
| Márgenes, hoja, numeración | `upel/01` | `apa7/01` | `articulos_revista/04` (guía rápida) |
| Fuente, cursiva, negrita, estilo | `upel/02` | `apa7/01` | `articulos_revista/04` |
| Interlineado, sangría, alineación | `upel/03` | `apa7/01` | `articulos_revista/04` |
| Títulos y subtítulos | `upel/04` | `apa7/03` | `articulos_revista/02` |
| Portada / preliminares / resumen | `upel/05` | `apa7/02` | `articulos_revista/01` |
| Estructura y extensión | `upel/06` | `apa7/02` | `articulos_revista/02` |
| Tablas y figuras | `upel/07` | `apa7/04` | `apa7/04` |
| **Cómo citar** | `upel/08` | `apa7/05` | `articulos_revista/03` |
| **Referencias** | `upel/09` | `apa7/06` | `articulos_revista/04` + `apa7/06` |
| Siglas, números, abreviaturas | `upel/10` | `apa7/01` | — |
| Ética, plagio, IA | `upel/11` | — | `articulos_revista/05` |
| Verificación final | `upel/12` | `apa7/07` | `articulos_revista/06` |

## Paso 3 · Conflictos entre normas (¡importante!)
Las tres normas **no coinciden** en varios puntos (interlineado, alineación, n.º de página, espaciado de referencias, paráfrasis, etc.). Consulta `01_COMPARATIVA_UPEL_vs_APA7_vs_REVISTA.md`.

**Orden de prioridad:**
1. Instrucción explícita del usuario, docente, tutor o revista para ese trabajo.
2. La norma del perfil elegido (**no mezclar reglas de otro perfil** salvo que el perfil lo indique).
3. Si hay un hueco en el perfil, completar con APA 7 y **declararlo** como adaptación.

## Paso 4 · Fuentes originales
Si falta un detalle, ver `fuentes_md/` (conversión fiel de los PDF/DOCX). Las reglas curadas son un resumen; las fuentes mandan en caso de duda.

## Mapa del repositorio
```
README.md
PROMPT_MAESTRO_NORMAS.md
00_ROUTER_QUE_NORMA_APLICAR.md
01_COMPARATIVA_UPEL_vs_APA7_vs_REVISTA.md
upel/                 12 archivos (01–12)
apa7/                  7 archivos (01–07)
articulos_revista/     6 archivos (01–06)
plantillas/            declaraciones y tablas modelo
compilados/            1 solo archivo por norma (para pegar en un prompt)
fuentes_md/            PDFs/DOCX convertidos a MD
(PDFs y DOCX originales en la raíz)
```
Raw base: `https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/`
