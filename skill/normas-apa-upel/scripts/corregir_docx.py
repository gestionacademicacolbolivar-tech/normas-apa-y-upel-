#!/usr/bin/env python3
"""Corrige automáticamente el FORMATO de un .docx según UPEL, APA7 o REVISTA, sin cambiar el texto.
Uso:  python3 herramientas/corregir_docx.py trabajo.docx --perfil UPEL --entrega digital [--encuadernado] [--salida carpeta] [--fuente Arial] [--no-ordenar-refs] [--no-detectar-titulos]
Salida: <nombre>_CORREGIDO.docx + <nombre>_registro_cambios.md + informe antes/después.
Qué hace: hoja y márgenes · fuente y tamaño · interlineado, espacio entre párrafos, alineación y sangría · títulos (alineación, negrita, cursiva, mayúsculas) ·
          citas textuales largas → bloque «Cita larga» · referencias (sangría francesa, espaciado, orden alfabético) · tablas sin bordes verticales ·
          subrayado (UPEL) · número de página (lugar y visibilidad).
Qué NO hace (requiere decisión humana): agregar páginas faltantes a citas, fuentes o años, cruzar citas con referencias, reescribir paráfrasis, redactar texto.
Garantía: compara el conjunto de palabras antes/después; si difiere, lo avisa.
Requiere: pip install python-docx
"""
import sys, os, re, copy, argparse, collections
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.text.run import Run
from docx.text.paragraph import Paragraph
from lxml import etree
import crear_plantillas as CP
from verificar_docx import clasificar3, verificar, norm, palabras, R, ALN
from validar_citas import comillas

W = lambda t: qn("w:" + t)
SKIP_TAGS = {W(x) for x in ("drawing", "pict", "fldChar", "fldSimple", "footnoteReference", "endnoteReference", "commentReference", "bookmarkStart", "bookmarkEnd", "sdt", "object")}
FUENTE_POR_DEFECTO = {("UPEL", "digital"): "Calibri", ("UPEL", "impreso"): "Times New Roman", ("APA7", "digital"): "Times New Roman", ("APA7", "impreso"): "Times New Roman", ("REVISTA", "digital"): "Times New Roman", ("REVISTA", "impreso"): "Times New Roman"}

class Registro:
    def __init__(self): self.d = collections.OrderedDict()
    def add(self, cod, accion, ej=None, n=1):
        e = self.d.setdefault((cod, accion), [0, []]); e[0] += n
        if ej and len(e[1]) < 2: e[1].append(ej)

def corto(t, n=50): t = " ".join(t.split()); return t if len(t) <= n else t[:n] + "…"
def ptexto(pel): return "".join(t.text or "" for t in pel.iter(W("t")))
def runs_de(p): return [Run(r, p) for r in p._p.iter(W("r"))]
def palabras_doc(doc):
    t = " ".join(x.text or "" for x in doc.element.body.iter(W("t")))
    t = re.sub(r"[«»“”\"]", " ", t)
    return collections.Counter(re.findall(r"\w+", t.lower(), flags=re.U))

# ---------- fuentes ----------
def poner_fuente(run, fuente, tam=None):
    rPr = run._r.get_or_add_rPr()
    for el in rPr.findall(W("rFonts")): rPr.remove(el)
    rf = OxmlElement("w:rFonts")
    for a in ("ascii", "hAnsi", "eastAsia", "cs"): rf.set(W(a), fuente)
    rPr.insert(1 if rPr.find(W("rStyle")) is not None else 0, rf)
    if tam: run.font.size = Pt(tam)

def fuente_por_defecto_doc(doc, fuente):
    dd = doc.styles.element.find(W("docDefaults"))
    if dd is None: return
    rpr = dd.find(".//" + W("rPr"))
    if rpr is None: return
    for el in rpr.findall(W("rFonts")): rpr.remove(el)
    rf = OxmlElement("w:rFonts")
    for a in ("ascii", "hAnsi", "eastAsia", "cs"): rf.set(W(a), fuente)
    rpr.insert(0, rf)

def fmt_par(p, alin, inter, antes, despues, izq=0, der=0, primera=0, keep=None):
    pf = p.paragraph_format
    pf.alignment = ALN[alin][0]; pf.line_spacing = inter
    pf.space_before = Pt(antes); pf.space_after = Pt(despues)
    pf.left_indent = Cm(izq); pf.right_indent = Cm(der); pf.first_line_indent = Cm(primera)
    if keep is not None: pf.keep_with_next = keep

def tiene_lista(p): return p._p.pPr is not None and p._p.pPr.numPr is not None

# ---------- división de citas largas ----------
def keep_range(pel, a, b):
    off = 0
    for t in list(pel.iter(W("t"))):
        s = t.text or ""; n = len(s); lo = max(a - off, 0); hi = min(b - off, n); off += n
        if lo < hi: t.text = s[lo:hi]; t.set(qn("xml:space"), "preserve")
        else:
            r = t.getparent(); r.remove(t)
            if r.tag == W("r") and not [c for c in r if c.tag != W("rPr")]: r.getparent().remove(r)

def dividir_citas_largas(doc, reg, log):
    desde = reg["cita_larga_desde_palabras"]; hechas = 0
    estilo = doc.styles["Cita larga"]
    while hechas < 200:
        hecho = False
        for p in list(doc.paragraphs):
            if p.style.name.lower() == "cita larga": continue
            pel = p._p
            if any(el.tag in SKIP_TAGS for el in pel.iter()):
                continue
            t = ptexto(pel)
            for m in re.finditer(r"«([^»]+)»|“([^”]+)”|\"([^\"]+)\"", t):
                q = next(g for g in m.groups() if g)
                if palabras(q) < desde: continue
                qs, qe = m.start() + 1, m.end() - 1
                resto = t[m.end():]
                dm = re.match(r"\s*(\((?:[^()]*?(?:p\.|pp\.|párr\.|s/n|\d{4})[^()]*?)\))", resto)
                datos = dm.group(1) if dm else ""
                despues = resto[dm.end():] if dm else resto
                if dm: despues = re.sub(r"^[\s.,;:]+", "", despues)
                antes = t[:m.start()]
                bloque = copy.deepcopy(pel); keep_range(bloque, qs, qe)
                if datos:
                    ult = [r for r in bloque.iter(W("r")) if r.find(W("t")) is not None]
                    nr = OxmlElement("w:r")
                    if ult and ult[-1].find(W("rPr")) is not None: nr.append(copy.deepcopy(ult[-1].find(W("rPr"))))
                    tt = OxmlElement("w:t"); tt.text = " " + datos; tt.set(qn("xml:space"), "preserve"); nr.append(tt); bloque.append(nr)
                nuevos = []
                if antes.strip(): a = copy.deepcopy(pel); keep_range(a, 0, len(antes)); nuevos.append(("antes", a))
                nuevos.append(("bloque", bloque))
                if not re.fullmatch(r"[\s.,;:]*", despues):
                    c = copy.deepcopy(pel); keep_range(c, len(t) - len(despues), len(t)); nuevos.append(("despues", c))
                for tipo, el in nuevos:
                    pel.addprevious(el)
                    if tipo == "bloque":
                        pp = Paragraph(el, p._parent); pp.style = estilo
                        pr = el.pPr
                        if pr is not None:
                            for tag in ("numPr",):
                                for x in pr.findall(W(tag)): pr.remove(x)
                pel.getparent().remove(pel)
                log.add("CITA-L", f"cita de {palabras(q)} palabras pasada a bloque «Cita larga» (sin comillas, datos al final)", corto(q, 40)); hechas += 1; hecho = True
                break
            if hecho: break
        if not hecho: break

# ---------- páginas ----------
def poner_numero(zona, alin, fuente, tam):
    zona.is_linked_to_previous = False
    par = zona.paragraphs[0]
    for el in list(par._p):
        if el.tag != W("pPr"): par._p.remove(el)
    par.alignment = ALN[alin][0]; par.paragraph_format.first_line_indent = Cm(0); par.paragraph_format.left_indent = Cm(0)
    par.paragraph_format.line_spacing = 1.0; par.paragraph_format.space_after = Pt(0); par.paragraph_format.space_before = Pt(0)
    CP.campo_pagina(par, fuente, tam)

def quitar_numero(zona):
    n = 0
    for par in zona.paragraphs:
        if "PAGE" in par._p.xml:
            for el in list(par._p):
                if el.tag != W("pPr"): par._p.remove(el)
            n += 1
    return n

def salto_antes(doc, intro_p):
    body_sp = doc.element.body.sectPr
    prev = intro_p._p.getprevious()
    if prev is None or prev.tag != W("p"):
        prev = OxmlElement("w:p"); intro_p._p.addprevious(prev)
    pPr = prev.get_or_add_pPr(); sp = pPr.get_or_add_sectPr()
    for k, v in body_sp.attrib.items(): sp.set(k, v)
    for ch in body_sp:
        if ch.tag in (W("headerReference"), W("footerReference"), W("titlePg"), W("type")): continue
        sp.append(copy.deepcopy(ch))
    for tp in body_sp.findall(W("type")): body_sp.remove(tp)

def indice_seccion(doc, par):
    i = 0
    for el in doc.element.body:
        if el is par._p: return i
        if el.tag == W("p") and el.pPr is not None and el.pPr.find(W("sectPr")) is not None: i += 1
    return i

def aplicar_numeros(doc, perfil, reg, fuente, tam, log, pares):
    num = reg["num_pagina"]
    for s in doc.sections: s.different_first_page_header_footer = False
    if perfil == "UPEL":
        intro = next((p for p, r, c in pares if r == "titulo" and norm(p.text) in ("introduccion", "introduction")), None)
        desde = 0
        if intro is None:
            log.add("NUM", "AVISO: no se encontró «INTRODUCCIÓN»; el número queda visible desde la primera página — ajusta a mano")
        elif len(doc.sections) == 1:
            salto_antes(doc, intro); desde = 1
            log.add("NUM", "se insertó salto de sección antes de INTRODUCCIÓN: portada y preliminares se cuentan pero no muestran número", "INTRODUCCIÓN")
        else:
            desde = indice_seccion(doc, intro)
            log.add("NUM", f"el documento ya tenía secciones: el número se muestra desde la sección {desde + 1} (la de INTRODUCCIÓN)", f"{len(doc.sections)} secciones")
        for i, s in enumerate(doc.sections):
            quitar_numero(s.header)
            if i < desde: quitar_numero(s.footer)
            else: poner_numero(s.footer, num["alineacion"], fuente, tam)
        log.add("NUM", "número de página en el pie, a la derecha, visible desde la Introducción" if desde else "número de página en el pie, a la derecha")
    else:
        for s in doc.sections:
            quitar_numero(s.footer); poner_numero(s.header, num["alineacion"], fuente, tam)
        log.add("NUM", "número de página en el encabezado, a la derecha", f"{len(doc.sections)} sección(es)")


def detectar_titulos(doc, log):
    """Asigna estilo Heading 1-3 a párrafos que parecen títulos (negrita, cortos, sin punto final) después de RESUMEN/INTRODUCCIÓN."""
    pares = clasificar3(doc); ini = None
    for p in doc.paragraphs:
        if norm(p.text) in ("resumen", "introduccion", "introduction"): ini = p._p; break
    if ini is None: return
    en_tabla = {id(pp._p) for t in doc.tables for row in t.rows for c in row.cells for pp in c.paragraphs}
    visto, n = False, 0
    for p in doc.paragraphs:
        if p._p is ini: visto = True
        if not visto or id(p._p) in en_tabla: continue
        tx = p.text.strip(); sn = p.style.name.lower()
        if not tx or sn.startswith(("heading", "título", "titulo", "tabla", "portada", "resumen", "cita", "referencia", "caption")): continue
        if len(tx) > 100 or palabras(tx) > 12 or tx.endswith((".", ":", ";")) or re.match(r"(tabla|figura|nota)\b", tx, re.I) or tiene_lista(p): continue
        rs = [r for r in runs_de(p) if r.text.strip()]
        if not rs or not all(r.bold or (r.style is not None and r.style.font.bold) for r in rs): continue
        if norm(tx) in ("referencias", "anexos", "resumen", "abstract", "introduccion", "introduction"): continue
        letras = [c for c in tx if c.isalpha()]
        centrado = p.alignment == AL.CENTER
        k = 1 if (centrado or (letras and all(c.isupper() for c in letras))) else (3 if all(r.italic for r in rs) else 2)
        try: p.style = doc.styles[f"Heading {k}"]
        except KeyError: continue
        log.add("TIT", f"título detectado por formato (negrita, corto, sin punto) → estilo Heading {k} (verifica el nivel)", corto(tx, 35)); n += 1

# ---------- principal ----------
def corregir(entrada, salida_docx, perfil, entrega="digital", encuadernado=False, fuente=None, ordenar_refs=True, detectar=True):
    reg = R[perfil]; log = Registro()
    doc = Document(entrada); antes_palabras = palabras_doc(doc)
    z = doc.settings.element.find(W("zoom"))
    if z is not None and z.get(W("percent")) is None: z.set(W("percent"), "100")   # algunos .docx generados por librerías omiten este atributo
    permitidas = reg["fuentes"][entrega] if perfil == "UPEL" else reg["fuentes"]["unica"]
    fuente = fuente or FUENTE_POR_DEFECTO[(perfil, entrega)]
    if fuente not in permitidas: raise SystemExit(f"Fuente «{fuente}» no permitida en {perfil}/{entrega}. Opciones: {', '.join(permitidas)}")
    tam = permitidas[fuente]
    # 1) hoja y márgenes
    for s in doc.sections: CP.config_pagina(s, reg, encuadernado)
    log.add("PAG", f"hoja Carta y márgenes {reg['pagina']['margen_cm']} cm" + (f" (izq. {reg['pagina']['margen_izq_encuadernado_cm']} encuadernado)" if encuadernado else ""), f"{len(doc.sections)} sección(es)")
    # 2) estilos base (Normal, títulos, Cita larga, Referencia…) y fuente por defecto
    CP.estilos(doc, perfil, fuente, tam); fuente_por_defecto_doc(doc, fuente)
    log.add("FUENTE", f"estilos base configurados ({fuente} {tam} pt) y fuente por defecto del documento")
    # 3) citas largas en línea → bloque
    dividir_citas_largas(doc, reg, log)
    if detectar: detectar_titulos(doc, log)
    pares = clasificar3(doc)
    # índice del inicio del texto (después de preliminares)
    ini = next((i for i, (p, r, c) in enumerate(pares) if r == "titulo" and norm(p.text) in ("introduccion", "introduction")), None)
    if ini is None: ini = next((i for i, (p, r, c) in enumerate(pares) if r == "titulo" and p.style.name.lower().startswith("heading") and norm(p.text) not in ("resumen", "abstract")), 0)
    cl = reg["cita_larga"]; rf = reg["referencias"]
    for i, (p, rol, ctx) in enumerate(pares):
        runs = runs_de(p)
        if rol == "titulo":
            m = re.match(r"(?:heading|t[ií]tulo)\s*(\d)", p.style.name.lower()); k = m.group(1) if m else "1"
            t = reg["titulos"].get(k, reg["titulos"]["1"])
            if perfil == "REVISTA" and norm(p.text) in ("resumen", "abstract"):
                fmt_par(p, "left", reg["interlineado"], 0, 0, keep=True)
                for r in runs: poner_fuente(r, fuente, tam); r.bold = True; r.font.all_caps = True
                log.add("TIT", "rótulo RESUMEN/ABSTRACT: negrita y mayúsculas", corto(p.text)); continue
            fmt_par(p, t["alin"], reg["interlineado"], t.get("antes_pt", 0), t.get("despues_pt", 0), izq=t["sangria_cm"], keep=True)
            for r in runs:
                poner_fuente(r, fuente, tam); r.bold = t["negrita"]; r.italic = t["cursiva"]; r.font.all_caps = True if t["mayusculas"] else None
            log.add("TIT", f"título N{k} con formato {perfil}", corto(p.text, 35))
        elif rol == "cita_larga":
            fmt_par(p, "justify" if perfil != "APA7" else "left", cl["interlineado"], cl["antes_pt"], cl["despues_pt"], izq=cl["izq_cm"], der=cl["der_cm"])
            for r in runs: poner_fuente(r, fuente, cl["tam"] or tam)
            log.add("CITA-L", "bloque de cita larga formateado (sangrías, tamaño, interlineado)", corto(p.text, 35))
        elif rol == "ref":
            tam_r = (rf["tam_aceptados"] or [tam])[0]
            fmt_par(p, rf["alineacion"], rf["interlineado"], 0, rf.get("despues_pt", rf.get("despues_pt_min", 12)), izq=rf["francesa_cm"], primera=-rf["francesa_cm"])
            for r in runs: poner_fuente(r, fuente, tam_r)
            log.add("REFS", "referencia con sangría francesa, interlineado, espaciado y alineación", corto(p.text, 35))
        else:
            en_texto = (ctx == "texto" and i > ini)
            es_cuerpo = (rol == "cuerpo" and ctx == "texto") or (rol == "otro" and en_texto and palabras(p.text) >= 12 and not tiene_lista(p) and p.alignment not in (AL.CENTER, AL.RIGHT))
            if rol == "otro" and en_texto and not es_cuerpo:
                pf = p.paragraph_format; ind = pf.left_indent
                if ind is not None and ind.cm >= 1.0 and palabras(p.text) >= reg["cita_larga_desde_palabras"] and not tiene_lista(p) and not (pf.first_line_indent and pf.first_line_indent.cm != 0):
                    p.style = doc.styles["Cita larga"]; fmt_par(p, "justify" if perfil != "APA7" else "left", cl["interlineado"], cl["antes_pt"], cl["despues_pt"], izq=cl["izq_cm"], der=cl["der_cm"])
                    for r in runs: poner_fuente(r, fuente, cl["tam"] or tam)
                    log.add("CITA-L", "párrafo con sangría detectado como cita en bloque → estilo «Cita larga» (verifica que sea una cita)", corto(p.text, 35)); continue
            if es_cuerpo and not tiene_lista(p):
                fmt_par(p, reg["alineacion"], reg["interlineado"], 0, reg["esp_parrafo_pt"], primera=reg["sangria_cm"])
                for r in runs: poner_fuente(r, fuente, tam)
                log.add("INTER", f"cuerpo: interlineado {reg['interlineado']}, {reg['esp_parrafo_pt']} pt entre párrafos, {reg['alineacion']}, sangría {reg['sangria_cm']} cm", corto(p.text, 35))
            elif ctx == "excl":
                tam_res = 11 if perfil == "REVISTA" else tam
                fmt_par(p, "justify" if perfil != "APA7" else "left", 1.0 if perfil == "UPEL" else reg["interlineado"], 0, 0, primera=0)
                for r in runs: poner_fuente(r, fuente, tam_res)
                log.add("RESUMEN", "resumen/preliminar: sin sangría, interlineado de la norma", corto(p.text, 35))
            else:
                for r in runs: poner_fuente(r, fuente, tam if not (r.font.size and r.font.size.pt != tam and perfil != "UPEL") else r.font.size.pt)
    # 4) tablas
    for t in doc.tables:
        for row in t.rows:
            for c in row.cells:
                for pp in c.paragraphs:
                    for r in runs_de(pp): poner_fuente(r, fuente, 10 if perfil == "UPEL" else None)
        if perfil in ("UPEL", "APA7"):
            tblPr = t._tbl.tblPr
            for b in tblPr.findall(W("tblBorders")): tblPr.remove(b)
            CP.bordes_tabla(t)
    if doc.tables: log.add("TABLAS", "solo líneas horizontales" + (" y letra de 10 pt" if perfil == "UPEL" else ""), f"{len(doc.tables)} tabla(s)")
    # 5) subrayado (UPEL)
    if not reg.get("subrayado_permitido", True):
        n = 0
        for p in doc.paragraphs:
            for r in runs_de(p):
                if r.underline: r.underline = False; n += 1
        try:
            hs = doc.styles["Hyperlink"]; hs.font.underline = False; hs.font.color.rgb = RGBColor(0, 0, 0)
        except KeyError: pass
        if n: log.add("SUBR", "subrayado eliminado (UPEL: hipervínculos en negro sin subrayar)", n=n)
    # 6) orden alfabético de referencias
    if ordenar_refs:
        pares = clasificar3(doc); refs = [p for p, r, c in pares if r == "ref"]
        orden = sorted(refs, key=lambda p: norm(p.text))
        if [id(x._p) for x in orden] != [id(x._p) for x in refs]:
            marcas = []
            for p in refs:
                mk = etree.Comment("slot"); p._p.addprevious(mk); marcas.append(mk)
            for p in refs: p._p.getparent().remove(p._p)
            for mk, p in zip(marcas, orden): mk.addprevious(p._p); mk.getparent().remove(mk)
            log.add("REFS", "referencias reordenadas alfabéticamente", f"{len(refs)} entradas")
    # 7) número de página
    pares = clasificar3(doc); aplicar_numeros(doc, perfil, reg, fuente, tam, log, pares)
    doc.save(salida_docx)
    # 8) integridad
    despues = palabras_doc(Document(salida_docx)); dif = (antes_palabras - despues) + (despues - antes_palabras)
    return log, (not dif), dif

def informe(entrada, salida_docx, perfil, entrega, encuadernado, log, integro, dif):
    a = verificar(entrada, perfil, entrega, encuadernado); d = verificar(salida_docx, perfil, entrega, encuadernado)
    sym = {True: "✔", False: "✘", None: "?"}
    L = [f"# Registro de cambios — {os.path.basename(entrada)} → {os.path.basename(salida_docx)} — perfil {perfil}\n"]
    L.append(f"**Integridad del texto:** {'✔ el conjunto de palabras es idéntico (no se cambió ni agregó texto)' if integro else '✘ DIFERENCIAS: ' + str(dict(list(dif.items())[:8]))}\n")
    L.append("## Antes → después (controles)\n\n| Control | Prio | Antes | Después | Evidencia final |\n|---|---|---|---|---|")
    for fa, fd in zip(a.filas, d.filas):
        L.append(f"| {fd['codigo']} | {fd['prioridad']} | {sym[fa['resultado']]} | {sym[fd['resultado']]} | {fd['evidencia'][:110]} |")
    L.append("\n## Cambios aplicados\n\n| Control | Acción | Veces | Ejemplo |\n|---|---|---|---|")
    for (cod, acc), (n, ej) in log.d.items(): L.append(f"| {cod} | {acc} | {n} | {'; '.join(ej)} |")
    pend = [f for f in d.filas if f["resultado"] is not True and f["prioridad"] in ("P0", "P1")]
    L.append("\n## Queda por revisar (decisión humana)\n")
    if pend:
        for f in pend: L.append(f"- **{f['codigo']}** ({f['prioridad']}): {f['regla']} → {f['evidencia']}")
    else: L.append("- Nada pendiente en controles automáticos. Revisa a mano lo listado como «Revisión MANUAL obligatoria» del verificador.")
    L.append("\n> El corrector solo cambia formato. No agrega páginas, años ni fuentes, no corrige el contenido y no juzga la fidelidad de citas ni paráfrasis.")
    return "\n".join(L), d

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("archivo"); ap.add_argument("--perfil", required=True, choices=["UPEL", "APA7", "REVISTA"])
    ap.add_argument("--entrega", default="digital", choices=["digital", "impreso"]); ap.add_argument("--encuadernado", action="store_true")
    ap.add_argument("--salida", default=None); ap.add_argument("--fuente", default=None); ap.add_argument("--no-ordenar-refs", action="store_true"); ap.add_argument("--no-detectar-titulos", action="store_true")
    a = ap.parse_args()
    base = os.path.splitext(os.path.basename(a.archivo))[0]; carpeta = a.salida or os.path.dirname(os.path.abspath(a.archivo)); os.makedirs(carpeta, exist_ok=True)
    out = os.path.join(carpeta, base + "_CORREGIDO.docx")
    log, integro, dif = corregir(a.archivo, out, a.perfil, a.entrega, a.encuadernado, a.fuente, not a.no_ordenar_refs, not a.no_detectar_titulos)
    md, d = informe(a.archivo, out, a.perfil, a.entrega, a.encuadernado, log, integro, dif)
    ruta_md = os.path.join(carpeta, base + "_registro_cambios.md"); open(ruta_md, "w", encoding="utf-8").write(md)
    print(md); print(f"\nArchivos: {out}\n          {ruta_md}")
    sys.exit(0 if integro and not any(f['prioridad'] == 'P0' and f['resultado'] is False for f in d.filas) else 1)
