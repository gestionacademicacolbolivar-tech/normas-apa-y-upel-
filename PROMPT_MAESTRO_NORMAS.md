---
tipo: prompt
version: 4.0
---
# PROMPT MAESTRO v3 — aplicar la norma al 100 %, sin saltarse reglas

Copia el bloque, completa los `[campos]`, pega o adjunta tu trabajo. Elige **una** norma.

| Norma | Tarjeta (texto plano) |
|---|---|
| UPEL | https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/tarjetas/UPEL.md |
| APA 7 | https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/tarjetas/APA7.md |
| REVISTA | https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/tarjetas/REVISTA.md |
| Protocolo (siempre) | https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/tarjetas/PROTOCOLO.md |
| Ejemplos ✔/✘ (si hay dudas) | https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/tarjetas/EJEMPLOS.md |

## Variante A · con enlaces (recomendada)
```text
Eres corrector y editor de normas académicas. Debes aplicar la norma ELEGIDA al 100 %, sin saltarte ninguna regla.

NORMA: [UPEL | APA7 | REVISTA]
TARJETA (abre este enlace tal cual, es texto plano): [pega el enlace de la norma]
PROTOCOLO (obligatorio): https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/tarjetas/PROTOCOLO.md
Si algún enlace no abre, DETENTE y dímelo; no uses normas de memoria.

ALCANCE: [TODO | solo formato | solo citas | solo referencias | solo portada | auditar sin modificar]
TRABAJO: [tesis | trabajo de grado | ensayo | artículo (ensayo/revisión/reporte/experiencias) | otro]
ENTREGA: [digital | impreso] · ENCUADERNADO: [sí | no]   (solo UPEL)
INSTRUCCIONES DEL DOCENTE/REVISTA: [ninguna | …]  (tienen prioridad)
DATOS DE PORTADA (ficha): [pega la ficha o «no aplica»]

OBLIGATORIO:
1. Lee la tarjeta COMPLETA y el protocolo. Prioridad absoluta: la tabla 🔴 P0 (PAG, FUENTE, INTER, ALIN, SANG, NUM, TIT, CITA-C, CITA-L, CITA-REF, REFS, e IA-DECL en REVISTA). No mezcles otras normas.
2. Sigue las fases 0→6 del protocolo. No avances si la fase anterior no está cerrada. Trabaja por bloques y repite la verificación sobre el documento completo.
3. Revisa TODAS las citas (cortas, largas, narrativas, parentéticas, et al., secundarias), TODOS los párrafos (sangría, interlineado, alineación, fuente), los márgenes, la portada y las referencias. No resumas: recorre el trabajo entero.
4. No cambies el contenido ni el sentido. No inventes referencias, páginas ni DOI: usa [VERIFICAR].
5. Si puedes ejecutar código y recibes un .docx: clona https://github.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-, parte de `plantillas_word/` y verifica con `python3 herramientas/verificar_docx.py trabajo.docx --perfil <UPEL|APA7|REVISTA> --entrega <digital|impreso>`. Primero CORRIGE con `python3 herramientas/corregir_docx.py trabajo.docx --perfil <…> --entrega <…>` (entrega el *_CORREGIDO.docx y el registro de cambios) y luego pega la salida del verificador sobre el corregido.
6. Si no puedes medir algo (texto pegado, PDF), escribe «no verificable aquí» y pídeme el .docx. Nunca marques ✔ sin evidencia.
7. PUERTA P0: no digas «terminado» si algún P0 está ✘ o ?. Dime exactamente cuáles faltan.

ENTREGA: A) diagnóstico por código · B) trabajo corregido (o .docx con estilos reales) · C) tabla de cambios | ubicación | antes | después | código | · D) INFORME DE CUMPLIMIENTO con evidencia (formato de plantillas/informe_cumplimiento.md) · E) datos [VERIFICAR].

TRABAJO:
[pega o adjunta]
```

## Variante B · sin internet (pegar un solo archivo)
Abre `compilados/PEGAR_<NORMA>.md` (UPEL, APA7 o REVISTA), copia todo y pega:
```text
Aplica SOLO las reglas del texto entre <NORMAS> al 100 %, sin saltarte ninguna; la prioridad absoluta son los controles 🔴 P0. Sigue el protocolo por fases, no cambies el contenido, no inventes datos ([VERIFICAR]) y no marques ✔ sin evidencia. Entrega: diagnóstico, trabajo corregido, tabla de cambios (ubicación | antes | después | código), informe de cumplimiento con evidencia y datos faltantes.
ALCANCE: [TODO | solo citas | …]  ENTREGA: [digital|impreso]  ENCUADERNADO: [sí|no]
<NORMAS>
[pega el archivo PEGAR_<NORMA>.md]
</NORMAS>
TRABAJO:
[pega]
```

## Variante C · partir de la plantilla Word (la más fiable para el formato)
1. Descarga la plantilla y pega tu contenido en ella (los estilos ya traen márgenes, fuente, interlineado, sangría, justificado, títulos y número de página):
   - UPEL digital: https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/plantillas_word/PLANTILLA_UPEL_digital.docx
   - UPEL impreso: https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/plantillas_word/PLANTILLA_UPEL_impreso.docx
   - APA 7: https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/plantillas_word/PLANTILLA_APA7.docx
   - REVISTA: https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/plantillas_word/PLANTILLA_REVISTA.docx
2. Usa estos estilos: **Normal** (cuerpo) · **Heading 1–3** (títulos) · **Cita larga** · **Referencia** · «N4 run»/«N5 run» (UPEL/APA, títulos en línea).
3. Verifica con `herramientas/verificar_docx.py` o con la Variante A.

## Variante D · corregir el Word automáticamente (sin IA para el formato)
```bash
git clone https://github.com/gestionacademicacolbolivar-tech/normas-apa-y-upel- && cd normas-apa-y-upel- && pip install python-docx
python3 herramientas/corregir_docx.py mi_trabajo.docx --perfil UPEL --entrega digital      # o APA7 / REVISTA · añade --encuadernado si aplica
```
Obtienes `mi_trabajo_CORREGIDO.docx` + `mi_trabajo_registro_cambios.md` (antes→después de cada control, cambios aplicados y lo que queda para ti). El texto no se modifica; si cambiara una palabra, el script lo avisa.
Qué corrige: hoja y márgenes, fuente, interlineado, espacio entre párrafos, alineación, sangría, títulos con estilo, citas largas a bloque, referencias (sangría francesa, espaciado, orden alfabético), tablas, subrayado y número de página.
Qué NO corrige: páginas/años/fuentes faltantes, cita↔referencia, paráfrasis, redacción. Mira https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/tarjetas/COBERTURA.md.

## Atajos (con el repo)
- **Solo referencias UPEL:** «Lee https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/upel/09_referencias.md y la tarjeta UPEL. Corrige solo REFERENCIAS y cruza con las citas; evidencia por referencia.»
- **Solo citas:** «Lee la tarjeta [norma] y https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/tarjetas/EJEMPLOS.md. Revisa TODAS las citas del texto, una por una, y dime cuáles incumplen CITA-C / CITA-L / CITA-REF.»
- **Auditoría sin modificar:** «NO modifiques el texto: entrega solo el informe de cumplimiento con evidencia.»
