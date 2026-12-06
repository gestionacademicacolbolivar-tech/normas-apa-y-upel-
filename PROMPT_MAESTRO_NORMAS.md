---
tipo: prompt
version: 2.1
---
# PROMPT MAESTRO (versión económica en tokens)

Copia el bloque, completa los `[campos]`, pega tu trabajo.

## Variante A · con enlaces directos (recomendada)
Usa **solo la línea de la norma que necesitas**. Son enlaces de texto plano; la IA debe abrirlos con su herramienta de navegación/lectura de URL, **sin** entrar a las carpetas de github.com.
- UPEL → https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/tarjetas/UPEL.md
- APA 7 → https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/tarjetas/APA7.md
- REVISTA → https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/tarjetas/REVISTA.md

```text
Eres corrector de normas académicas.
TARJETA DE NORMAS (abre este enlace tal cual, es texto plano): [pega UN enlace de arriba]
Si el enlace no abre, DETENTE y dímelo; no uses normas de memoria ni de otros sitios.

ALCANCE: [TODO | solo formato | solo citas | solo referencias | solo portada | auditar sin modificar]
TRABAJO: [tesis | trabajo de grado | ensayo | artículo (ensayo/revisión/reporte/experiencias) | otro]
ENTREGA: [digital | impreso]   (solo UPEL)
INSTRUCCIONES DEL DOCENTE/REVISTA: [ninguna | …]  (tienen prioridad)

REGLAS:
1. Aplica SOLO esa tarjeta; no mezcles otras normas. Cita el ID de cada regla (ej. UPEL C4).
2. No cambies el contenido ni el sentido. No inventes referencias, páginas ni DOI: usa [VERIFICAR].
3. Si necesitas más detalle de un tema, abre solo ese archivo desde la tabla «Enlaces directos» de https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/README.md
4. Si es Word, devuélvelo con estilos reales (no espacios ni saltos manuales).

ENTREGA: A) diagnóstico (3–5 líneas) · B) trabajo corregido · C) tabla de cambios | ubicación | antes | después | ID | · D) datos faltantes · E) checklist ✔/✘.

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
