#!/usr/bin/env python3
"""Genera plantillas Word con el formato de cada norma ya configurado (estilos reales).
Uso: python3 herramientas/crear_plantillas.py [--salida plantillas_word] [--encuadernado]
Requiere: pip install python-docx
"""
import json, os, sys, argparse
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL, WD_BREAK
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE as ST
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

AQUI = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(AQUI, "reglas.json"), encoding="utf-8"))
ALIN = {"left": AL.LEFT, "center": AL.CENTER, "right": AL.RIGHT, "justify": AL.JUSTIFY}

def set_font(style, name, size, bold=None, italic=None):
    rPr = style.element.get_or_add_rPr()
    for el in rPr.findall(qn("w:rFonts")):
        rPr.remove(el)
    rf = OxmlElement("w:rFonts")
    for a in ("ascii", "hAnsi", "eastAsia", "cs"):
        rf.set(qn("w:" + a), name)
    rPr.insert(0, rf)
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.italic = italic
    style.font.color.rgb = RGBColor(0, 0, 0)

def para_fmt(style, alin, inter, antes=0, despues=0, izq=0, der=0, primera=0, keep=False):
    pf = style.paragraph_format
    pf.alignment = ALIN[alin]; pf.line_spacing = inter
    pf.space_before = Pt(antes); pf.space_after = Pt(despues)
    pf.left_indent = Cm(izq); pf.right_indent = Cm(der); pf.first_line_indent = Cm(primera)
    pf.keep_with_next = keep

def nuevo(doc, nombre, tipo=ST.PARAGRAPH, base="Normal"):
    try:
        s = doc.styles[nombre]
    except KeyError:
        s = doc.styles.add_style(nombre, tipo)
    if tipo == ST.PARAGRAPH:
        s.base_style = doc.styles[base]
    return s

def campo_pagina(p, fuente, tam):
    r = p.add_run()
    r.font.name = fuente; r.font.size = Pt(tam)
    for t, txt in (("begin", None), ("instr", "PAGE"), ("separate", None), ("text", "1"), ("end", None)):
        if t == "instr":
            e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt
        elif t == "text":
            e = OxmlElement("w:t"); e.text = txt
        else:
            e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), t)
        r._r.append(e)

def bordes_tabla(tabla):
    """Solo líneas horizontales (sin verticales)."""
    tblPr = tabla._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for lado, val in (("top", "single"), ("left", "nil"), ("bottom", "single"), ("right", "nil"), ("insideH", "nil"), ("insideV", "nil")):
        e = OxmlElement("w:" + lado); e.set(qn("w:val"), val)
        if val == "single":
            e.set(qn("w:sz"), "8"); e.set(qn("w:color"), "000000")
        b.append(e)
    for tag in ("shd", "tblLayout", "tblCellMar", "tblLook", "tblCaption", "tblDescription"):
        ref = tblPr.find(qn("w:" + tag))
        if ref is not None:
            ref.addprevious(b); return
    tblPr.append(b)

def config_pagina(sec, reg, encuadernado):
    p = reg["pagina"]
    sec.page_width, sec.page_height = Cm(p["ancho_cm"]), Cm(p["alto_cm"])
    sec.top_margin = sec.bottom_margin = sec.right_margin = Cm(p["margen_cm"])
    sec.left_margin = Cm(p["margen_izq_encuadernado_cm"] if encuadernado else p["margen_cm"])

def estilos(doc, perfil, fuente, tam):
    reg = R[perfil]
    n = doc.styles["Normal"]
    set_font(n, fuente, tam)
    para_fmt(n, reg["alineacion"], reg["interlineado"], 0, reg["esp_parrafo_pt"], primera=reg["sangria_cm"])
    # títulos 1..5
    for k, t in reg["titulos"].items():
        if k in ("4", "5"):
            cs = nuevo(doc, f"N{k} run", ST.CHARACTER)
            cs.font.name = fuente; cs.font.size = Pt(tam)
            cs.font.bold = t["negrita"]; cs.font.italic = t["cursiva"]
            continue
        try:
            h = doc.styles[f"Heading {k}"]
        except KeyError:
            h = doc.styles.add_style(f"Heading {k}", ST.PARAGRAPH); h.base_style = doc.styles["Normal"]
        set_font(h, fuente, tam, bold=t["negrita"], italic=t["cursiva"])
        para_fmt(h, t["alin"], reg["interlineado"], t.get("antes_pt", 0), t.get("despues_pt", 0), izq=t["sangria_cm"], keep=True)
        h.paragraph_format.first_line_indent = Cm(0)
    if perfil == "APA7" or perfil == "REVISTA":
        for k in ("4", "5"):
            if k in reg["titulos"]:
                continue
    # estilos auxiliares
    cl = reg["cita_larga"]
    s = nuevo(doc, "Cita larga"); set_font(s, fuente, cl["tam"] or tam)
    para_fmt(s, "justify" if perfil != "APA7" else "left", cl["interlineado"], cl["antes_pt"], cl["despues_pt"], izq=cl["izq_cm"], der=cl["der_cm"])
    rf = reg["referencias"]
    s = nuevo(doc, "Referencia"); set_font(s, fuente, (rf["tam_aceptados"] or [tam])[0])
    para_fmt(s, rf["alineacion"], rf["interlineado"], 0, rf.get("despues_pt", rf.get("despues_pt_min", 12)), izq=rf["francesa_cm"], primera=-rf["francesa_cm"])
    s = nuevo(doc, "Portada"); set_font(s, fuente, tam); para_fmt(s, "center", 1.0, 0, 6)
    s = nuevo(doc, "Resumen texto"); set_font(s, fuente, tam); para_fmt(s, "justify", 1.0 if perfil == "UPEL" else reg["interlineado"], 0, 0)
    s = nuevo(doc, "Tabla numero"); set_font(s, fuente, tam if perfil != "UPEL" else 10, bold=True); para_fmt(s, "left", 1.0, 12, 0, keep=True)
    s = nuevo(doc, "Tabla titulo"); set_font(s, fuente, tam if perfil != "UPEL" else 10, italic=True); para_fmt(s, "left", 1.0, 0, 6, keep=True)
    s = nuevo(doc, "Tabla nota"); set_font(s, fuente, tam if perfil != "UPEL" else 10); para_fmt(s, "left", 1.0, 6, 12)
    return reg

def p(doc, texto, estilo="Normal", runs=None):
    par = doc.add_paragraph(style=estilo)
    if runs:
        for t, est in runs:
            r = par.add_run(t)
            if est: r.style = doc.styles[est] if est in [s.name for s in doc.styles] else None
    else:
        par.add_run(texto)
    return par

def salto(doc):
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

CUERPO = ("Este párrafo es un ejemplo del cuerpo del trabajo: borra este texto, escribe el tuyo y conserva el estilo «Normal», "
          "que ya trae fuente, interlineado, alineación y sangría de la norma; no uses espacios ni saltos manuales para sangrar o separar.")

def tabla_ejemplo(doc, perfil):
    p(doc, "Tabla 1", "Tabla numero"); p(doc, "Título de la tabla en cursiva", "Tabla titulo")
    t = doc.add_table(rows=3, cols=3); bordes_tabla(t)
    for i, fila in enumerate([["ENCABEZADO 1", "ENCABEZADO 2", "ENCABEZADO 3"], ["dato", "dato", "dato"], ["dato", "dato", "dato"]]):
        for j, v in enumerate(fila):
            c = t.cell(i, j); c.text = ""
            par = c.paragraphs[0]; par.paragraph_format.first_line_indent = Cm(0)
            par.alignment = AL.CENTER; par.paragraph_format.line_spacing = 1.0; par.paragraph_format.space_after = Pt(0)
            r = par.add_run(v); r.font.size = Pt(10 if perfil == "UPEL" else 11); r.bold = (i == 0)
    n = p(doc, "", "Tabla nota"); r = n.add_run("Nota."); r.italic = True; n.add_run(" Fuente o aclaración (Autor, año).")

def construir(perfil, fuente, tam, salida, encuadernado):
    doc = Document()
    z = doc.settings.element.find(qn("w:zoom"))
    if z is not None and z.get(qn("w:percent")) is None: z.set(qn("w:percent"), "100")
    reg = estilos(doc, perfil, fuente, tam)
    sec = doc.sections[0]; config_pagina(sec, reg, encuadernado)
    num = reg["num_pagina"]
    if perfil == "UPEL":
        # Sección 1: preliminares (se cuentan pero NO muestran número)
        for t in ["[Logo institucional]", "REPÚBLICA BOLIVARIANA DE VENEZUELA", "UNIVERSIDAD PEDAGÓGICA EXPERIMENTAL LIBERTADOR",
                  "[Instituto Pedagógico] · [Programa de postgrado]", "[Línea de investigación]", "", "",
                  ]:
            p(doc, t, "Portada")
        t = p(doc, "", "Portada"); r = t.add_run("TÍTULO DEL TRABAJO (MÁXIMO 25 PALABRAS)"); r.bold = True
        t = p(doc, "", "Portada"); r = t.add_run("[Tipo de producto y grado al que se opta]"); r.bold = True
        for _ in range(3): p(doc, "", "Portada")
        for tx in ["Autor: [Apellidos, Nombres]", "Tutor: [Apellidos, Nombres]"]:
            q = p(doc, tx, "Portada"); q.alignment = AL.RIGHT
        p(doc, "[Ciudad], [mes y año]", "Portada")
        salto(doc)
        p(doc, "RESUMEN", "Heading 1")
        p(doc, "[Resumen de máximo 250 palabras, un solo párrafo, interlineado sencillo y sin sangría.]", "Resumen texto")
        p(doc, "Descriptores: [de tres a cinco, en orden alfabético, separados por coma]", "Resumen texto")
        s2 = doc.add_section(WD_SECTION.NEW_PAGE); config_pagina(s2, reg, encuadernado)
        s2.footer.is_linked_to_previous = False
        fp = s2.footer.paragraphs[0]; fp.alignment = ALIN[num["alineacion"]]; fp.paragraph_format.first_line_indent = Cm(0)
        campo_pagina(fp, fuente, tam)
        sec1_footer_note = True
    else:
        h = sec.header; h.is_linked_to_previous = False
        hp = h.paragraphs[0]; hp.alignment = ALIN[num["alineacion"]]; hp.paragraph_format.first_line_indent = Cm(0)
        campo_pagina(hp, fuente, tam)
        if perfil == "APA7":
            for tx in ["[Título del trabajo en negrita, centrado]", "[Nombre del autor]", "[Afiliación]", "[Curso]", "[Profesor/a]", "[Fecha de entrega]"]:
                p(doc, tx, "Portada")
            salto(doc)
        else:
            t = p(doc, "", "Portada"); t.add_run("TÍTULO EN ESPAÑOL").bold = True
            t = p(doc, "", "Portada"); t.add_run("Title in English").bold = True
            for tx in ["Nombre del autor¹", "CÓDIGO ORCID: 0000-0000-0000-0000", "Email: autor@correo.com", "[Institución de adscripción]", "[Línea de investigación]"]:
                p(doc, tx, "Portada")
            t = p(doc, "", "Resumen texto"); t.add_run("RESUMEN").bold = True
            p(doc, "[150 a 250 palabras, un párrafo, sin sangría, 10 u 11 pt.]", "Resumen texto")
            t = p(doc, "", "Resumen texto"); t.add_run("ABSTRACT").bold = True
            p(doc, "[Traducción fiel del resumen.]", "Resumen texto")
            t = p(doc, "", "Resumen texto"); t.add_run("Palabras clave:").bold = True; t.add_run(" término 1, término 2, término 3, término 4.")
            t = p(doc, "", "Resumen texto"); t.add_run("Key words:").bold = True; t.add_run(" term 1, term 2, term 3, term 4.")
    # Cuerpo común
    p(doc, "INTRODUCCIÓN" if perfil != "APA7" else "Título del trabajo", "Heading 1")
    p(doc, CUERPO)
    p(doc, "Subtítulo de nivel 2", "Heading 2"); p(doc, CUERPO)
    p(doc, "Subtítulo de nivel 3", "Heading 3"); p(doc, CUERPO)
    if perfil != "REVISTA":
        q = doc.add_paragraph(style="Normal"); r = q.add_run("Subtítulo de nivel 4."); r.style = doc.styles["N4 run"]
        q.add_run(" El texto continúa en la misma línea del subtítulo. " + CUERPO)
        q = doc.add_paragraph(style="Normal"); r = q.add_run("Subtítulo de nivel 5."); r.style = doc.styles["N5 run"]
        q.add_run(" El texto continúa en la misma línea del subtítulo. " + CUERPO)
    # Citas
    parafrasis = ("Una paráfrasis de un autor clásico lleva autor, año y página (Vygotsky, 2008, p. 87)." if perfil == "REVISTA"
                  else "Una paráfrasis lleva solo autor y año (Ojeda, 2022).")
    p(doc, "Una cita textual corta va entre comillas dentro del párrafo: según Esteves (2024), «la forma es parte del rigor académico» (p. 12). "
           + parafrasis + " Reemplaza estos ejemplos por tus propias citas y verifica que cada una esté en las referencias.")
    p(doc, "Una cita de más de 40 palabras va en bloque aparte, con el estilo «Cita larga», sin comillas:")
    p(doc, "Ojeda (2022) sostiene que el formato de un trabajo académico no es un asunto cosmético sino una condición de legibilidad y de verificación de las fuentes, "
           "pues permite que cualquier lector identifique con rapidez de dónde proviene cada idea y qué parte pertenece al autor del trabajo" + (" (p. 45)." if perfil == "UPEL" else ". (p. 45)"), "Cita larga")
    tabla_ejemplo(doc, perfil)
    if perfil == "REVISTA":
        p(doc, "Declaración de uso de inteligencia artificial", "Heading 1")
        p(doc, "[Declaro que no utilicé herramientas de IA para redactar, parafrasear ni generar citas. Ver plantillas/declaraciones.md]")
    salto(doc)
    p(doc, "REFERENCIAS" if perfil != "APA7" else "Referencias", "Heading 1")
    for e in ["Esteves, M. (2024). *Título del libro de ejemplo*. Editorial - País." if perfil == "UPEL" else "Esteves, M. (2024). *Título del libro de ejemplo*. Editorial.",
              "Ojeda, L. (2022). Título del artículo de ejemplo. *Nombre de la Revista*, 10(2), 1-20."] + (
              ["Vygotsky, L. (2008). *El desarrollo de los procesos psicológicos superiores*. Crítica."] if perfil == "REVISTA" else []):
        par = doc.add_paragraph(style="Referencia")
        partes = e.split("*")
        for i, t in enumerate(partes):
            r = par.add_run(t); r.italic = (i % 2 == 1)
    doc.core_properties.title = f"Plantilla {R[perfil]['nombre']}"
    doc.core_properties.author = ""
    doc.save(salida)
    print("OK", salida)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--salida", default="plantillas_word"); ap.add_argument("--encuadernado", action="store_true")
    a = ap.parse_args(); os.makedirs(a.salida, exist_ok=True)
    sfx = "_encuadernado" if a.encuadernado else ""
    construir("UPEL", "Calibri", 12, f"{a.salida}/PLANTILLA_UPEL_digital{sfx}.docx", a.encuadernado)
    construir("UPEL", "Times New Roman", 12, f"{a.salida}/PLANTILLA_UPEL_impreso{sfx}.docx", a.encuadernado)
    construir("APA7", "Times New Roman", 12, f"{a.salida}/PLANTILLA_APA7.docx", False)
    construir("REVISTA", "Times New Roman", 12, f"{a.salida}/PLANTILLA_REVISTA.docx", False)
