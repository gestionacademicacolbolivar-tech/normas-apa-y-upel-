---
tipo: indice
leer_primero: true
---
# INDEX — Menú de normas (lee SOLO este archivo y luego UNO más)

## 1 · Elige el perfil → lee **un** archivo
| Si el trabajo es… | PERFIL | Lee solo |
|---|---|---|
| Tesis, trabajo de grado, ascenso, intención investigativa UPEL | **UPEL** | `tarjetas/UPEL.md` (~1900 tok) |
| Ensayo, informe, monografía, tarea universitaria (APA general) | **APA7** | `tarjetas/APA7.md` (~1600 tok) |
| Artículo para la revista (ensayo, revisión, reporte, experiencias) | **REVISTA** | `tarjetas/REVISTA.md` (~1200 tok) |
| Dudas entre normas / quiero ver diferencias | — | `tarjetas/COMPARATIVA.md` (~1200 tok) |

Cada tarjeta es **autosuficiente** (formato, títulos, citas, referencias, tablas, checklist). Para la mayoría de tareas **no necesitas nada más**.

## 1b · Siempre (para no saltarse reglas)
| Archivo | Para qué |
|---|---|
| `tarjetas/PROTOCOLO.md` | Fases 0→6, puerta P0, informe con evidencia |
| `tarjetas/EJEMPLOS.md` | Correcto/incorrecto de citas, referencias, títulos |
| `plantillas_word/` | Plantillas .docx con el formato ya configurado (UPEL digital/impreso, APA7, REVISTA) |
| `tarjetas/COBERTURA.md` | Qué reglas se miden/corrigen solas (🟢🟡) y cuáles son solo manuales (🔴) |
| `skill/normas-apa-upel.zip` | Skill de Claude: súbela a Claude y aplica la norma sola (ver `skill/LEEME.md`) |
| `herramientas/corregir_docx.py` | **Corrige** el formato de tu .docx (sin cambiar el texto) y genera el registro de cambios |
| `herramientas/verificar_docx.py` | Mide el .docx y da ✔/✘ por control (PAG, FUENTE, INTER, ALIN, SANG, NUM, TIT, CITA-C, CITA-L, CITA-REF, REFS…) |
| `plantillas/informe_cumplimiento.md` | Formato del informe final con evidencia |

## 2 · ¿Necesitas más detalle de un tema? → abre **solo** ese archivo
| Tema | UPEL | APA7 | REVISTA |
|---|---|---|---|
| Página, fuente, espaciado | `upel/01`–`03` | `apa7/01` | `articulos_revista/04` |
| Títulos | `upel/04` | `apa7/03` | `articulos_revista/02` |
| Portada y preliminares | `upel/05` | `apa7/02` | `articulos_revista/01` |
| Estructura y extensión | `upel/06` | `apa7/02` | `articulos_revista/02` |
| Tablas y figuras | `upel/07` | `apa7/04` | `apa7/04` |
| **Citas** | `upel/08` | `apa7/05` | `articulos_revista/03` |
| **Referencias** | `upel/09` | `apa7/06` | `articulos_revista/04` |
| Siglas y números | `upel/10` | — | — |
| Ética, plagio, IA | `upel/11` | — | `articulos_revista/05` |
| Checklist | `upel/12` | `apa7/07` | `articulos_revista/06` |
Plantillas (declaración de IA, tabla de verificación de citas): `plantillas/`.

## 3 · Reglas de lectura (ahorro de tokens y cero confusión)
1. **Un perfil activo por trabajo.** No mezcles reglas de otro perfil (las normas se contradicen: interlineado, alineación, n.º de página, paráfrasis, referencias).
2. **Prioridad:** (1) instrucción explícita del usuario/docente/tutor/revista → (2) tarjeta del perfil → (3) hueco: completar con `tarjetas/APA7.md` y declararlo como adaptación.
3. **Citar el ID de la regla** al corregir (ej. `UPEL C4`, `APA7 F3`, `REVISTA C4`).
4. Dato faltante → `[VERIFICAR]`; nunca inventes referencias, páginas ni DOI.
5. **Cierra todos los 🔴 P0** de la tarjeta antes de decir «terminado»; un ✔ sin evidencia no vale.
6. **NO leas** `fuentes_md/`, `originales/` ni `compilados/` salvo para verificar un detalle puntual o si el usuario lo pide.

## 3b · Solo una parte del trabajo
| Pide… | Lee |
|---|---|
| «solo citas» | `<perfil>/…citas` (tabla 2) |
| «solo referencias» | `<perfil>/…referencias` (tabla 2) |
| «solo formato/márgenes» | sección **F** de la tarjeta |
| «auditar sin modificar» | tarjeta + checklist; entregar solo lista de incumplimientos |

## 4 · Enlaces directos
Si no puedes navegar carpetas, usa los enlaces de texto plano de `README.md` (raw.githubusercontent.com).

## 5 · Mapa del repo
```
INDEX.md                ← este menú
PROMPT_MAESTRO_NORMAS.md← prompt listo para copiar
tarjetas/               ← UPEL · APA7 · REVISTA · COMPARATIVA  (nivel 1)
upel/ apa7/ articulos_revista/ plantillas/   ← detalle por tema (nivel 2)
compilados/             ← PEGAR_<norma> (tarjeta+protocolo+ejemplos) y COMPILADO_<norma> (todo el detalle)
plantillas_word/        ← .docx con formato ya configurado
herramientas/           ← corregir_docx.py · verificar_docx.py · validar_citas.py · reglas.json · cobertura.json · crear_plantillas.py · generar_*.py
skill/                  ← Skill de Claude (carpeta + ZIP)
pruebas/                ← documento con errores sembrados + prueba de regresión
fuentes_md/ originales/ ← conversiones y PDF/DOCX originales (solo verificar)
```
