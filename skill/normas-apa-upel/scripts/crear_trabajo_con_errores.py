#!/usr/bin/env python3
"""Genera 3 documentos con errores sembrados (UPEL, APA7, REVISTA) a partir de las plantillas.
Sirven para comprobar que el verificador detecta los errores y que el corrector los arregla (python3 pruebas/probar_verificador.py)."""
import os
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
from docx.oxml.ns import qn
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get("NORMAS_PRUEBAS", "/tmp/normas_pruebas"); os.makedirs(OUT, exist_ok=True)
def abrir(n): return Document(os.path.join(RAIZ, "assets", "plantillas_word", n))
def cuerpo(d): return [p for p in d.paragraphs if p.style.name == "Normal" and len(p.text.split()) >= 25]
def antes_de_refs(d, texto):
    h = next(x for x in d.paragraphs if x.text.strip().upper() == "REFERENCIAS")
    p = d.add_paragraph(texto, style="Normal"); h._p.addprevious(p._p); return p
def limpiar(p):
    for el in list(p._p):
        if el.tag != qn("w:pPr"): p._p.remove(el)

# ---------------- UPEL ----------------
d = abrir("PLANTILLA_UPEL_impreso.docx")
for s in d.sections: s.left_margin = Cm(2.0)                                   # PAG
c = cuerpo(d)
c[0].paragraph_format.line_spacing = 1.0                                       # INTER
c[1].paragraph_format.alignment = AL.LEFT                                      # ALIN
c[2].paragraph_format.first_line_indent = Cm(0)                               # SANG
for r in c[3].runs: r.font.name = "Arial"; r.font.size = Pt(11)               # FUENTE
for p in d.paragraphs:
    if p.style.name == "Heading 1" and p.text == "INTRODUCCIÓN": p.runs[0].text = "Introducción"   # TIT
limpiar(d.sections[-1].footer.paragraphs[0])                                   # NUM
antes_de_refs(d, "Como afirma Pérez (2020), «" + " ".join(["palabra"] * 45) + "» (p. 3). Este párrafo agrega suficientes palabras para ser considerado cuerpo del trabajo y evaluado.")   # CITA-L
antes_de_refs(d, "Según el autor, «la forma importa mucho en todo trabajo académico serio» y además se afirma otra idea relevante (Gómez, 2018) en el mismo contexto de estudio general.")      # CITA-C, CITA-REF
antes_de_refs(d, "En trabajos previos se observó que Pérez & Gómez (2020) y García, López y Ruiz (2019), citado por Díaz (2018, pag. 5), coinciden en que la forma de un trabajo académico importa mucho para su evaluación y su lectura posterior por otros.")  # CITA-FMT
for t in ["Zapata, R. (2019). Obra no citada. Editorial - País.", "Andrade, P. Obra sin año. Editorial - País."]: d.add_paragraph(t, style="Normal")   # REFS
d.save(os.path.join(OUT, "TRABAJO_UPEL_CON_ERRORES.docx"))

# ---------------- APA 7 ----------------
d = abrir("PLANTILLA_APA7.docx"); c = cuerpo(d)
c[0].paragraph_format.line_spacing = 1.0                                       # INTER
c[1].paragraph_format.alignment = AL.JUSTIFY                                   # ALIN
c[2].paragraph_format.first_line_indent = Cm(0)                               # SANG
for r in c[3].runs: r.font.name = "Arial"; r.font.size = Pt(12)               # FUENTE (Arial va en 11)
limpiar(d.sections[0].header.paragraphs[0])                                    # NUM (se mueve al pie)
f = d.sections[0].footer; f.is_linked_to_previous = False
import sys; sys.path.insert(0, os.path.join(RAIZ, "scripts")); import crear_plantillas as CP
CP.campo_pagina(f.paragraphs[0], "Times New Roman", 12)
for p in d.paragraphs:
    if p.style.name == "Cita larga": p.runs[0].text = p.runs[0].text.replace(". (p. 45)", " (p. 45).")   # CITA-FMT (punto después del paréntesis)
antes_de_refs(d, "Sobre este asunto, Pérez & Gómez (2020) sostienen que la forma de un trabajo importa mucho para su evaluación, y otros autores coinciden con esa idea en estudios posteriores sobre el mismo tema de investigación.")  # CITA-FMT
d.save(os.path.join(OUT, "TRABAJO_APA7_CON_ERRORES.docx"))

# ---------------- REVISTA ----------------
d = abrir("PLANTILLA_REVISTA.docx")
d.sections[0].top_margin = Cm(3.0)                                             # PAG
ia = next(i for i, p in enumerate(d.paragraphs) if p.text.startswith("Declaración de uso de inteligencia artificial"))
for p in (d.paragraphs[ia], d.paragraphs[ia + 1]): p._p.getparent().remove(p._p)  # IA-DECL
antes_de_refs(d, "Según Gómez (2020) el aprendizaje depende mucho del contexto escolar, y como se citó en Pérez (2019) las condiciones del aula influyen en los resultados obtenidos por los estudiantes durante todo el año lectivo.")   # CITA-PAG, PARAF-AUT, CITA-FMT, CITA-REF
d.save(os.path.join(OUT, "TRABAJO_REVISTA_CON_ERRORES.docx"))

# ---------------- UPEL sin estilos de título (formato manual) ----------------
from docx import Document as _D
d = _D()
for s_ in d.sections: s_.left_margin = Cm(3.5)
d.styles["Normal"].font.name = "Arial"; d.styles["Normal"].font.size = Pt(11)
def P(t, bold=False, center=False):
    p = d.add_paragraph(); r = p.add_run(t); r.bold = bold; p.paragraph_format.line_spacing = 2.0
    if center: p.alignment = AL.CENTER
    return p
P("RESUMEN", True, True); P("Este es un resumen breve de la investigación realizada durante el año escolar, con el propósito de comprobar el comportamiento del corrector ante documentos reales.")
P("Descriptores: formato, normas, tesis"); P("INTRODUCCIÓN", True, True)
P("Este trabajo estudia la forma en que los docentes aplican las normas académicas en sus escritos. " * 3)
P("Marco teórico", True); P("Otro párrafo del cuerpo del trabajo con suficiente extensión para ser tratado como texto principal por las herramientas de formato. " * 2)
P("Antecedentes de la investigación", True); P("Más texto del cuerpo del trabajo con suficiente extensión para ser tratado como texto principal por las herramientas de formato. " * 2)
d.save(os.path.join(OUT, "TRABAJO_UPEL_SIN_ESTILOS.docx"))
print("OK")
