---
tipo: protocolo
descripcion: Pasos obligatorios para aplicar una norma sin saltarse reglas
---
# PROTOCOLO DE APLICACIÓN (obligatorio)

> Objetivo: que no se salte ninguna regla. Lee la tarjeta de la norma, **cierra todos los P0** y entrega el informe con evidencia.

## Fases (en este orden; no avances si la anterior no está cerrada)
| Fase | Qué hacer | Salida |
|---|---|---|
| 0 | Confirmar perfil (UPEL/APA7/REVISTA), alcance y entrega. Si falta algo, **una sola pregunta** | Perfil activo |
| 1 | **Diagnóstico**: recorrer el trabajo completo y listar cada incumplimiento por código (PAG, FUENTE, INTER, ALIN, SANG, NUM, TIT, CITA-C, CITA-L, CITA-REF, REFS…) | Lista de hallazgos |
| 2 | **Formato global**: página, fuente, interlineado, alineación, sangría, número de página. Si puedes ejecutar código: **`herramientas/corregir_docx.py`** aplica el formato al .docx (sin cambiar el texto) y luego `verificar_docx.py` lo comprueba | Formato cerrado |
| 3 | **Portada y preliminares** (y resumen/palabras clave) | Preliminares cerrados |
| 4 | **Texto por bloques** (≈3–5 páginas por vez): títulos, párrafos, **citas** cortas/largas, tablas y figuras | Texto cerrado |
| 5 | **Citas ↔ referencias**: cruzar una por una; formatear REFERENCIAS | Cruce cerrado |
| 6 | **Verificación final** con el informe de evidencia (`plantillas/informe_cumplimiento.md`) | Informe ✔/✘ |

## Reglas de cierre
1. **Puerta P0:** no entregues como «terminado» si algún P0 está ✘ o `?`. Entrega lo que hay y di cuáles faltan y por qué.
2. **Evidencia:** cada ✔ lleva una prueba (valor medido, fragmento o ubicación). Sin prueba = `?`, no ✔.
3. **No mezclar** reglas de otro perfil. **No inventar** datos: `[VERIFICAR]`.
4. Si no puedes medir algo (p. ej. un PDF o texto pegado sin formato), dilo: «no verificable aquí» y pide el .docx.
5. Documentos largos: trabaja por bloques y **repite la verificación final** sobre el documento completo.

## Cobertura
`tarjetas/COBERTURA.md` dice qué reglas se miden solas (🟢), cuáles son heurísticas (🟡) y cuáles son **solo manuales** (🔴). Las 🔴 y 🟡 no se pueden dar por cumplidas sin evidencia: revísalas una por una.

## Herramientas (si la IA puede ejecutar código)
```bash
pip install python-docx
python3 herramientas/corregir_docx.py trabajo.docx --perfil UPEL --entrega digital   # CORRIGE el formato → *_CORREGIDO.docx + registro_cambios.md
python3 herramientas/crear_plantillas.py                       # regenera plantillas_word/
python3 herramientas/verificar_docx.py trabajo.docx --perfil UPEL --entrega digital   # informe ✔/✘
```
Salida del verificador: tabla de controles + `APTO / NO APTO` (código 1 si falla algún P0). El corrector entrega además el **registro de cambios** (antes→después) y confirma que **no se cambió ni una palabra**. Lo que queda ✘ después de corregir (páginas, años o fuentes faltantes, citas sin referencia) es decisión humana.
