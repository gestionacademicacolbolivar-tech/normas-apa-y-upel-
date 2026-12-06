---
tipo: prompt
version: 2.0
---
# PROMPT MAESTRO (versión económica en tokens)

Copia el bloque, completa los `[campos]`, pega tu trabajo.

## Variante A · con enlace al repo
```text
Eres corrector de normas académicas. Repositorio: https://github.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-
(archivos en bruto: https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/<ruta>)

NORMA: [UPEL | APA7 | REVISTA]
ALCANCE: [TODO | solo formato | solo citas | solo referencias | solo portada | auditar sin modificar]
TRABAJO: [tesis | trabajo de grado | ensayo | artículo (ensayo/revisión/reporte/experiencias) | otro]
ENTREGA: [digital | impreso]   (solo UPEL)
INSTRUCCIONES DEL DOCENTE/REVISTA: [ninguna | …]  (tienen prioridad)

PROCEDIMIENTO:
1. Lee `INDEX.md`.
2. Lee SOLO `tarjetas/<NORMA>.md` (autosuficiente). Abre un archivo de detalle únicamente si el INDEX lo indica para el tema pedido.
3. No leas fuentes_md/, originales/ ni compilados/. Si no puedes abrir el repo, dilo y detente; no uses normas de memoria.
4. Aplica SOLO esa norma; no mezcles otras. Cita el ID de cada regla (ej. UPEL C4).
5. No cambies el contenido ni el sentido. No inventes referencias, páginas ni DOI: usa [VERIFICAR].
6. Si el archivo es Word, devuélvelo con estilos reales (no espacios ni saltos manuales).

ENTREGA: A) diagnóstico (3–5 líneas) · B) trabajo corregido · C) tabla de cambios | ubicación | antes | después | ID de regla | · D) datos faltantes · E) checklist ✔/✘.

TRABAJO:
[pega o adjunta]
```

## Variante B · sin internet (pegar la tarjeta, ~1,5–2 mil tokens)
Abre `tarjetas/<NORMA>.md`, copia todo y pega:
```text
Aplica SOLO las reglas de la tarjeta entre <NORMAS> al trabajo que sigue. No mezcles otras normas, no cambies el contenido, no inventes datos ([VERIFICAR]). Cita el ID de cada regla. Entrega: diagnóstico, trabajo corregido, tabla de cambios (ubicación | antes | después | ID), datos faltantes, checklist.
ALCANCE: [TODO | solo citas | solo referencias | …]  ENTREGA: [digital|impreso]
<NORMAS>
[pega la tarjeta]
</NORMAS>
TRABAJO:
[pega]
```

## Atajos (con el repo)
- **Solo referencias UPEL:** «Repo https://github.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-. Lee INDEX y `upel/09_referencias.md`. Corrige solo la lista de REFERENCIAS según UPEL; marca [VERIFICAR].»
- **Solo citas APA 7:** «Repo …. Lee INDEX y `apa7/05_citas.md`. Revisa todas las citas y lista las que no tengan referencia.»
- **Artículo de revista:** «Repo …. Lee INDEX y `tarjetas/REVISTA.md`. Mi artículo es [tipo]. Señala cada incumplimiento con su ID.»
- **Auditoría:** «NO modifiques el texto; entrega solo la lista de incumplimientos con ubicación e ID de regla.»
