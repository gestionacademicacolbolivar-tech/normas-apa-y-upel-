---
name: normas-apa-upel
description: >-
  Aplica, verifica y corrige normas UPEL, APA 7 y de artículos de revista en .docx: márgenes,
  citas, referencias, portada, interlineado. Úsala con tesis, normas APA/UPEL o cómo citar.
compatibility: >-
  python3 con python-docx y lxml.
---

# Normas académicas: UPEL · APA 7 · Artículo de revista

## Cuándo usarla
Úsala siempre que el usuario hable de normas UPEL o APA («normas APA», «séptima edición»), tesis, trabajo de grado, trabajo de ascenso, artículo científico o de revista, cómo citar, referencias bibliográficas, sangría francesa, márgenes, interlineado o portada de un trabajo, o pida «aplica las normas» a un documento, aunque no nombre la skill. También para revisar citas, auditar un .docx o preparar un artículo con declaración de IA.

Esta skill aplica **una** norma a un trabajo y comprueba el resultado con herramientas, porque leer reglas no basta: nadie mide a ojo un margen, una sangría ni el interlineado de 40 páginas. Las reglas están en archivos cortos (para gastar pocos tokens) y los scripts miden y corrigen el Word real.

`SKILL_DIR` = carpeta de esta skill (donde está este archivo; p. ej. `/mnt/skills/user/normas-apa-upel`). Todas las rutas de abajo son relativas a ella.

## Flujo (síguelo en orden)

**1. Elegir el perfil.** Las tres normas se contradicen (interlineado, alineación, lugar del número de página, paráfrasis, referencias), así que se aplica **una sola** y no se mezclan:

| El trabajo es… | PERFIL | Tarjeta |
|---|---|---|
| Tesis doctoral, trabajo de grado, ascenso, intención investigativa UPEL | `UPEL` | `references/tarjetas/UPEL.md` |
| Ensayo, informe, monografía, tarea universitaria (APA general) | `APA7` | `references/tarjetas/APA7.md` |
| Artículo para la revista (ensayo, revisión/estado del arte, reporte, experiencias pedagógicas) | `REVISTA` | `references/tarjetas/REVISTA.md` |

Si el perfil no está claro, pregunta una sola vez. Para UPEL pregunta también si la entrega es **digital o impresa** y si va **encuadernada** (cambia la fuente y el margen izquierdo). Si el docente, tutor o revista dio instrucciones propias, **tienen prioridad** sobre la norma.

**2. Leer solo lo necesario.** Lee completos `references/tarjetas/<PERFIL>.md` y `references/tarjetas/PROTOCOLO.md`. Cada tarjeta es autosuficiente y empieza con una tabla 🔴 **P0** (los controles que nunca se pueden saltar). Abre otros archivos solo si hace falta (tabla del final). No cargues `references/` entera.

**3. Si recibes un .docx** (normalmente en `/mnt/user-data/uploads`):

```bash
cd SKILL_DIR/scripts
python3 verificar_docx.py "/ruta/trabajo.docx" --perfil UPEL --entrega digital          # diagnóstico ✔/✘ por control
python3 corregir_docx.py  "/ruta/trabajo.docx" --perfil UPEL --entrega digital --salida /mnt/user-data/outputs
```
`--perfil` = `UPEL`, `APA7` o `REVISTA` · `--entrega digital|impreso` (solo cambia UPEL) · añade `--encuadernado` si aplica.
El corrector escribe `<nombre>_CORREGIDO.docx` y `<nombre>_registro_cambios.md` (antes→después, cambios aplicados y pendientes) **sin tocar el original** y comprueba que no cambió ni una palabra. El código de salida 1 solo significa que quedan P0 ✘ (normal si falta contenido), no que el script falló. Corrige: hoja y márgenes, fuente, interlineado, espacio entre párrafos, alineación, sangría, títulos (con estilo, o detectados por formato), citas largas → bloque, referencias (sangría francesa, espaciado, orden alfabético), tablas, subrayado (UPEL) y número de página.

**4. Resolver lo que el script no puede.** Lo que queda ✘ o `?` en el registro es decisión humana: páginas, años o fuentes que faltan, citas sin referencia, paráfrasis, portada, estructura. Resuélvelo leyendo el texto **cita por cita y párrafo por párrafo** (los validadores de citas son heurísticos: úsalos como alerta, no como prueba). Pregunta al usuario por cualquier dato que falte; no lo inventes.

**5. Si no hay .docx** (texto pegado o petición de crear el documento): copia `assets/plantillas_word/PLANTILLA_<PERFIL>.docx` (UPEL tiene `_digital` e `_impreso`), vuelca el contenido usando sus estilos — `Normal` (cuerpo), `Heading 1–3` (títulos), `Cita larga`, `Referencia`, y los estilos de carácter `N4 run`/`N5 run` (títulos en línea) — y verifícalo con `verificar_docx.py`. `scripts/crear_plantillas.py --encuadernado` regenera las plantillas con margen izquierdo de 3 cm (UPEL).

**6. Entregar.** Verifica el archivo final con `verificar_docx.py` y presenta: el .docx corregido, el registro de cambios y el informe de cumplimiento (formato en `references/plantillas/informe_cumplimiento.md`).

## Reglas de oro (y por qué)

- **Una norma por trabajo.** Mezclar reglas produce documentos incoherentes; las diferencias están en `references/tarjetas/COMPARATIVA.md`.
- **No cambies el contenido ni el sentido.** Esta skill es de forma; el corrector garantiza la integridad del texto y tú también debes hacerlo.
- **No inventes** referencias, páginas, años, DOI, nombres de instituto o línea de investigación. Escribe `[VERIFICAR: …]` y pregunta. Una referencia falsa es peor que una referencia ausente.
- **Un ✔ sin evidencia no vale.** Cada control cumplido lleva su prueba (valor medido, fragmento o ubicación). Si no puedes medir algo (texto pegado, PDF), escribe «no verificable aquí» y pide el .docx.
- **Puerta P0.** No digas «terminado» si algún P0 está ✘ o `?`: entrega lo que hay y di exactamente qué falta y por qué.
- **Sé honesto con los límites.** Ningún script juzga si una cita textual o una paráfrasis es fiel a la fuente, ni la calidad de la redacción. Revisa `references/tarjetas/COBERTURA.md` (🟢 automático · 🟡 heurístico · 🔴 manual) y dile al usuario qué debe revisar él.
- **Prioridad del usuario.** Si el docente o la revista piden algo distinto a la norma, hazlo y dilo.

## Formato de la respuesta final

1. **Diagnóstico** (3–5 líneas): perfil aplicado, qué estaba mal.
2. **Archivos**: `_CORREGIDO.docx` y `_registro_cambios.md`.
3. **Informe de cumplimiento**: tabla Control | ✔/✘/? | Evidencia (resumida), con el estado P0: APTO / NO APTO.
4. **Pendientes para el usuario**: lo `[VERIFICAR]` y la revisión manual de su norma (sección «Revisión manual obligatoria» del verificador).

## Qué leer y cuándo

| Necesidad | Archivo |
|---|---|
| Reglas completas del perfil (siempre) | `references/tarjetas/<PERFIL>.md` + `PROTOCOLO.md` |
| Ejemplos ✔/✘ de citas, referencias, títulos | `references/tarjetas/EJEMPLOS.md` |
| Qué se verifica solo y qué es manual | `references/tarjetas/COBERTURA.md` |
| Diferencias entre normas | `references/tarjetas/COMPARATIVA.md` |
| Detalle UPEL (páginas, tipografía, espaciado, títulos, portada, estructura, tablas, citas, referencias, siglas, ética, checklist) | `references/upel/01…12_*.md` |
| Detalle APA 7 | `references/apa7/01…07_*.md` |
| Detalle artículo de revista | `references/articulos_revista/01…06_*.md` |
| Declaraciones de IA y originalidad, tabla de verificación de citas, ficha del autor | `references/plantillas/` |
| Plantillas Word con el formato ya configurado | `assets/plantillas_word/` |
| Valores numéricos de cada norma (fuente única) | `scripts/reglas.json` |

## Comprobar que las herramientas funcionan

```bash
python3 SKILL_DIR/scripts/autoprueba.py     # plantillas = APTO · errores sembrados = detectados · corrector deja formato ✔ y texto intacto
```
Si falla un `import`, instala `python-docx` (`pip install python-docx --break-system-packages`).
