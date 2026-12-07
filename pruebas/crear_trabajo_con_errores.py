#!/usr/bin/env python3
"""Genera pruebas/TRABAJO_UPEL_CON_ERRORES.docx: parte de la plantilla UPEL y siembra errores conocidos.
Sirve para comprobar que el verificador los detecta (python3 pruebas/probar_verificador.py)."""
import os, sys
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = Document(os.path.join(RAIZ, "plantillas_word", "PLANTILLA_UPEL_impreso.docx"))
for s in d.sections: s.left_margin = Cm(2.0)                      # ERROR PAG
n = d.paragraphs                                                    # cuerpo
cuerpo = [p for p in n if p.style.name == "Normal" and len(p.text.split()) >= 25]
cuerpo[0].paragraph_format.line_spacing = 1.0                       # ERROR INTER
cuerpo[1].paragraph_format.alignment = AL.LEFT                      # ERROR ALIN
cuerpo[2].paragraph_format.first_line_indent = Cm(0)               # ERROR SANG
for r in cuerpo[3].runs: r.font.name = "Arial"; r.font.size = Pt(11)  # ERROR FUENTE
for p in d.paragraphs:
    if p.style.name == "Heading 1" and p.text == "INTRODUCCIÓN": p.runs[0].text = "Introducción"  # ERROR TIT
d.sections[-1].footer.paragraphs[0].clear()                         # ERROR NUM
# cita larga en línea (>40 palabras entre comillas, estilo Normal)  -> ERROR CITA-L
largo = " ".join(["palabra"] * 45)
ref_h = next(x for x in d.paragraphs if x.text == "REFERENCIAS")
p = d.add_paragraph("Como afirma Pérez (2020), «" + largo + "» (p. 3). Este párrafo agrega suficientes palabras para ser considerado cuerpo del trabajo y evaluado.", style="Normal")
ref_h._p.addprevious(p._p)
# cita corta sin página -> ERROR CITA-C ; cita sin referencia (Gómez, 2018) -> ERROR CITA-REF
p2 = d.add_paragraph("Según el autor, «la forma importa mucho en todo trabajo académico serio» y además se afirma otra idea relevante (Gómez, 2018) en el mismo contexto de estudio general.", style="Normal")
ref_h._p.addprevious(p2._p)
# referencias: una desordenada y sin cita, otra sin año, con formato Normal -> ERROR REFS
for t in ["Zapata, R. (2019). Obra no citada. Editorial - País.", "Andrade, P. Obra sin año. Editorial - País."]:
    r = d.add_paragraph(t, style="Normal")
d.save(os.path.join(RAIZ, "pruebas", "TRABAJO_UPEL_CON_ERRORES.docx")); print("OK")
