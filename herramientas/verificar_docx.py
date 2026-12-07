#!/usr/bin/env python3
"""Verifica un .docx contra UPEL, APA7 o REVISTA y entrega un informe ✔/✘ con evidencia.
Uso:  python3 herramientas/verificar_docx.py trabajo.docx --perfil UPEL [--entrega digital|impreso] [--encuadernado] [--json]
Código de salida: 0 si todos los controles P0 pasan; 1 si alguno falla.
Requiere: pip install python-docx
"""
import json, os, re, sys, argparse, unicodedata
from docx import Document
from docx.shared import Length, Cm
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL

AQUI = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(AQUI, "reglas.json"), encoding="utf-8"))
ALN = {"left": [AL.LEFT, None], "center": [AL.CENTER], "right": [AL.RIGHT], "justify": [AL.JUSTIFY]}
MARC_REFS = {"referencias", "references", "bibliografia"}
MARC_FIN = {"anexos", "anexo", "apendice", "apendices", "sintesis curricular", "notas"}
MARC_EXCL = {"resumen", "abstract", "dedicatoria", "agradecimiento", "agradecimientos", "reconocimiento", "tabla de contenido", "indice", "contenido", "lista de tablas", "lista de figuras"}

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn").strip(" .:")

def cadena_estilos(st):
    while st is not None:
        yield st; st = st.base_style

def pf_val(p, attr):
    v = getattr(p.paragraph_format, attr)
    if v is not None: return v
    for st in cadena_estilos(p.style):
        v = getattr(st.paragraph_format, attr)
        if v is not None: return v
    return None

def fuente_val(p, attr):
    vals = set()
    for r in p.runs:
        if not r.text.strip(): continue
        v = getattr(r.font, attr)
        if v is None and r.style is not None:
            for st in cadena_estilos(r.style):
                v = getattr(st.font, attr)
                if v is not None: break
        if v is None:
            for st in cadena_estilos(p.style):
                v = getattr(st.font, attr)
                if v is not None: break
        vals.add(v)
    return vals

def palabras(t): return len(re.findall(r"\w+", t, flags=re.U))
def cm(v): return None if v is None else round(Length(v).cm, 2)
def pt(v): return None if v is None else round(Length(v).pt, 1)
def corto(t, n=60): t = " ".join(t.split()); return t if len(t) <= n else t[:n] + "…"

class Informe:
    def __init__(self): self.filas = []
    def add(self, cod, prio, regla, ok, evid):  # ok: True/False/None(no verificable)
        self.filas.append(dict(codigo=cod, prioridad=prio, regla=regla, resultado=ok, evidencia=evid))

def interl_ok(p, esperado, tam):
    v = pf_val(p, "line_spacing")
    if v is None: return None
    if isinstance(v, Length) or (isinstance(v, int) and v > 100):
        return abs(Length(v).pt - esperado * (tam or 12)) <= 1.5
    return abs(float(v) - esperado) <= 0.06

def clasificar3(doc):
    """Devuelve lista de (parrafo, rol, contexto). rol: cuerpo, cita_larga, ref, titulo, otro. contexto: texto, refs, fin, excl."""
    out, ctx, en_tabla = [], "texto", set()
    for t in doc.tables:
        for row in t.rows:
            for c in row.cells:
                for pp in c.paragraphs: en_tabla.add(id(pp._p))
    for p in doc.paragraphs:
        tx = p.text.strip()
        if not tx or id(p._p) in en_tabla: continue
        n = norm(tx); sn = p.style.name.lower()
        es_tit = sn.startswith("heading") or sn.startswith("título") or sn.startswith("titulo") or sn == "title"
        if len(tx) < 40 and n in ("introduccion", "introduction"):
            ctx = "texto"; out.append((p, "titulo", ctx)); continue
        if len(tx) < 70 and (n in MARC_REFS or n in MARC_FIN or n in MARC_EXCL):
            ctx = "refs" if n in MARC_REFS else ("fin" if n in MARC_FIN else "excl")
            out.append((p, "titulo", ctx)); continue
        if es_tit:
            if ctx in ("excl", "refs", "fin"): ctx = "texto"
            out.append((p, "titulo", ctx)); continue
        if sn == "cita larga": out.append((p, "cita_larga", ctx)); continue
        if ctx == "refs": out.append((p, "ref", ctx)); continue
        if ctx in ("fin", "excl"): out.append((p, "otro", ctx)); continue
        if palabras(tx) >= 25: out.append((p, "cuerpo", ctx))
        else: out.append((p, "otro", ctx))
    return out

def clasificar(doc):
    return [(p, r) for p, r, _ in clasificar3(doc)]

def caps_formato(p):
    """True si el texto se ve en MAYÚSCULAS por formato (all_caps) aunque esté escrito en minúsculas."""
    runs = [r for r in p.runs if r.text.strip()]
    if not runs: return False
    def caps(r):
        if r.font.all_caps: return True
        if r.font.all_caps is False: return False
        if r.style is not None and r.style.font.all_caps: return True
        return any(st.font.all_caps for st in cadena_estilos(p.style))
    return all(caps(r) for r in runs)

def verificar(ruta, perfil, entrega="digital", encuadernado=False):
    reg = R[perfil]; doc = Document(ruta); inf = Informe()
    pares = clasificar(doc)
    cuerpo = [p for p, r in pares if r == "cuerpo"]
    # ---- PAG
    pg = reg["pagina"]; malos = []
    for i, s in enumerate(doc.sections, 1):
        w, h = cm(s.page_width), cm(s.page_height)
        if w is None or abs(w - pg["ancho_cm"]) > 0.1 or abs(h - pg["alto_cm"]) > 0.1: malos.append(f"sec{i} hoja {w}x{h} cm")
        izq_ok = [pg["margen_cm"], pg["margen_izq_encuadernado_cm"]] if not encuadernado else [pg["margen_izq_encuadernado_cm"]]
        for nom, v, oks in (("sup", s.top_margin, [pg["margen_cm"]]), ("inf", s.bottom_margin, [pg["margen_cm"]]), ("der", s.right_margin, [pg["margen_cm"]]), ("izq", s.left_margin, izq_ok)):
            if v is None or all(abs(cm(v) - o) > 0.05 for o in oks): malos.append(f"sec{i} margen {nom}={cm(v)}")
    inf.add("PAG", "P0", f"Carta {pg['ancho_cm']}×{pg['alto_cm']} cm, márgenes {pg['margen_cm']} cm", not malos, "; ".join(malos[:4]) or f"{len(doc.sections)} sección(es) correctas")
    # ---- FUENTE
    if perfil == "UPEL": permitidas = reg["fuentes"][entrega]
    else: permitidas = reg["fuentes"]["unica"]
    malos, usados = [], set()
    for p in cuerpo:
        ns = fuente_val(p, "name"); ts = fuente_val(p, "size")
        for n in ns:
            for t in ts:
                tt = None if t is None else round(Length(t).pt, 1)
                usados.add((n, tt))
                if n not in permitidas or (tt is not None and abs(tt - permitidas[n]) > 0.1): malos.append((corto(p.text, 35), n, tt))
    if not cuerpo: inf.add("FUENTE", "P0", "Fuente y tamaño del cuerpo", None, "no se detectaron párrafos de cuerpo (≥25 palabras)")
    else: inf.add("FUENTE", "P0", "Fuente y tamaño: " + ", ".join(f"{k} {v}" for k, v in permitidas.items()), not malos, (f"{len(malos)} párrafo(s) fuera: " + str(malos[:2])) if malos else f"usado: {sorted(usados, key=str)[:3]}")
    # ---- INTER / ALIN / SANG
    def rep(cod, regla, fn):
        malos = [p for p in cuerpo if fn(p) is False]; nv = [p for p in cuerpo if fn(p) is None]
        if not cuerpo: inf.add(cod, "P0", regla, None, "sin párrafos de cuerpo"); return
        ev = f"{len(cuerpo) - len(malos)}/{len(cuerpo)} párrafos cumplen" + (f"; p.ej.: «{corto(malos[0].text)}»" if malos else "") + (f" ({len(nv)} sin dato explícito)" if nv and not malos else "")
        inf.add(cod, "P0", regla, (not malos) if not (nv and len(nv) == len(cuerpo)) else None, ev)
    tam0 = list(permitidas.values())[0]
    rep("INTER", f"Interlineado {reg['interlineado']} y {reg['esp_parrafo_pt']} pt entre párrafos", lambda p: (
        None if interl_ok(p, reg["interlineado"], tam0) is None else
        (interl_ok(p, reg["interlineado"], tam0) and (pt(pf_val(p, "space_after")) or 0) + (pt(pf_val(p, "space_before")) or 0) >= reg["esp_parrafo_pt"] - 0.5 and
         (reg["esp_parrafo_pt"] > 0 or ((pt(pf_val(p, "space_after")) or 0) + (pt(pf_val(p, "space_before")) or 0)) <= 0.5))))
    rep("ALIN", f"Alineación: {reg['alineacion']}", lambda p: (lambda a: None if a is None else a in ([AL.LEFT, AL.LEFT] if reg["alineacion"] == "left" else ALN[reg["alineacion"]]))(pf_val(p, "alignment")) if pf_val(p, "alignment") is not None else (True if reg["alineacion"] == "left" else None))
    rep("SANG", f"Sangría de 1.ª línea {reg['sangria_cm']} cm", lambda p: (lambda v: None if v is None else abs(cm(v) - reg["sangria_cm"]) <= 0.1)(pf_val(p, "first_line_indent")))
    # ---- NUM (número de página)
    num = reg["num_pagina"]; ok_num = False; ev = "no se encontró campo PAGE"
    for i, s in enumerate(doc.sections, 1):
        zona = s.footer if num["ubicacion"] == "footer" else s.header
        for pp in zona.paragraphs:
            xml = pp._p.xml
            if "PAGE" in xml and ("instrText" in xml or "fldSimple" in xml):
                al = pp.alignment if pp.alignment is not None else pf_val(pp, "alignment")
                if al == ALN[num["alineacion"]][0]: ok_num = True; ev = f"campo PAGE en {num['ubicacion']} de sección {i}, alineado a {num['alineacion']}"
                else: ev = f"campo PAGE en {num['ubicacion']} pero alineación={al}"
        if ok_num: break
    if not ok_num:
        otra = s.header if num["ubicacion"] == "footer" else s.footer
        if any("PAGE" in pp._p.xml for s2 in doc.sections for pp in (s2.header.paragraphs + s2.footer.paragraphs)): ev = f"hay número de página pero no en {num['ubicacion']} a la {num['alineacion']}"
    inf.add("NUM", "P0", f"N.º de página en {'pie' if num['ubicacion']=='footer' else 'encabezado'}, a la {'derecha' if num['alineacion']=='right' else 'izquierda'}", ok_num, ev)
    # ---- TIT
    malos, n_tit, saltos = [], 0, []
    ult = 0
    for p, r in pares:
        m = re.match(r"(?:heading|t[ií]tulo)\s*(\d)", p.style.name.lower())
        if r != "titulo" or not m: continue
        k = m.group(1); t = reg["titulos"].get(k)
        if not t: continue
        n_tit += 1
        al = pf_val(p, "alignment"); al = AL.LEFT if al is None else al
        neg = any((x.bold or (x.style and x.style.font.bold) or (p.style.font.bold)) for x in p.runs) or bool(p.style.font.bold)
        cur = any((x.italic or (x.style and x.style.font.italic)) for x in p.runs) or bool(p.style.font.italic)
        pro = []
        if al != ALN[t["alin"]][0]: pro.append(f"alineación {al}")
        if bool(neg) != t["negrita"]: pro.append("negrita")
        if bool(cur) != t["cursiva"]: pro.append("cursiva")
        letras = [c for c in p.text if c.isalpha()]
        if t["mayusculas"] and letras and not all(c.isupper() for c in letras) and not caps_formato(p): pro.append("debe ir en MAYÚSCULAS")
        if int(k) > ult + 1 and ult: saltos.append(f"N{ult}→N{k}")
        ult = int(k)
        if pro: malos.append(f"N{k} «{corto(p.text, 30)}»: " + ", ".join(pro))
    # niveles 4-5 con estilo de carácter
    for p in doc.paragraphs:
        for r in p.runs:
            if r.style is not None and re.match(r"N([45]) run", r.style.name):
                k = r.style.name[1]; t = reg["titulos"].get(k); n_tit += 1
                if t and (bool(r.bold or r.style.font.bold) != t["negrita"] or bool(r.italic or r.style.font.italic) != t["cursiva"]): malos.append(f"N{k} formato")
                if not r.text.strip().endswith("."): malos.append(f"N{k} debe terminar en punto")
    if saltos: malos.append("niveles saltados: " + ", ".join(saltos))
    inf.add("TIT", "P0", "Títulos por niveles (alineación, negrita, cursiva, mayúsculas)", (not malos) if n_tit else None, "; ".join(malos[:3]) if malos else (f"{n_tit} título(s) con estilo correcto" if n_tit else "no se detectaron títulos con estilo Heading/Título (usa estilos de título)"))
    # ---- CITAS
    texto_cuerpo = [(p, p.text) for p, r in pares if r in ("cuerpo",)]
    patron_q = re.compile(r"«([^»]+)»|“([^”]+)”|\"([^\"]+)\"")
    largas_inline, cortas_sin_pag, nq = [], [], 0
    for p, t in texto_cuerpo:
        for m in patron_q.finditer(t):
            q = next(g for g in m.groups() if g); n = palabras(q)
            if n < 4: continue
            nq += 1
            if n >= reg["cita_larga_desde_palabras"]: largas_inline.append((n, corto(q, 40)))
            else:
                resto = t[m.end(): m.end() + 70]
                if not re.search(r"\(\s*[^)]*?(?:p\.|pp\.|s/n|párr\.)", resto) and not re.search(r"(?:p\.|pp\.|s/n|párr\.)", t[max(0, m.start() - 70): m.start()]): cortas_sin_pag.append(corto(q, 40))
    inf.add("CITA-L", "P0", f"Cita de {reg['cita_larga_desde_palabras']}+ palabras en bloque (estilo «Cita larga», sin comillas)", not largas_inline, f"{len(largas_inline)} cita(s) larga(s) dentro del párrafo: " + str(largas_inline[:2]) if largas_inline else "ninguna cita larga en línea")
    bloques = [p for p, r in pares if r == "cita_larga"]; mal_b = []
    cl = reg["cita_larga"]
    for p in bloques:
        pro = []
        izq = cm(pf_val(p, "left_indent")) or 0; der = cm(pf_val(p, "right_indent")) or 0
        if abs(izq - cl["izq_cm"]) > 0.1: pro.append(f"sangría izq {izq}")
        if abs(der - cl["der_cm"]) > 0.1: pro.append(f"sangría der {der}")
        ts = fuente_val(p, "size")
        if cl["tam"] and any(t is None or abs(Length(t).pt - cl["tam"]) > 0.1 for t in ts): pro.append(f"tamaño {[pt(t) for t in ts]} ≠ {cl['tam']}")
        if interl_ok(p, cl["interlineado"], cl["tam"] or tam0) is False: pro.append("interlineado")
        if patron_q.search(p.text): pro.append("lleva comillas (debe ir sin comillas)")
        if pro: mal_b.append(f"«{corto(p.text, 30)}»: " + ", ".join(pro))
    inf.add("CITA-L", "P0", "Formato del bloque de cita larga", (not mal_b) if bloques else None, "; ".join(mal_b[:2]) if mal_b else (f"{len(bloques)} bloque(s) correcto(s)" if bloques else "no hay bloques de cita larga (n/a)"))
    inf.add("CITA-C", "P0", "Cita corta entre comillas con página (p. / pp. / s/n)", not cortas_sin_pag, f"{len(cortas_sin_pag)} sin página: {cortas_sin_pag[:2]}" if cortas_sin_pag else f"{nq} cita(s) textual(es) revisada(s)")
    # ---- REFS
    refs = [p for p, r in pares if r == "ref"]
    rf = reg["referencias"]; mal = []
    for p in refs:
        pro = []
        izq = cm(pf_val(p, "left_indent")) or 0; pri = cm(pf_val(p, "first_line_indent")) or 0
        if abs(izq - rf["francesa_cm"]) > 0.1 or abs(pri + rf["francesa_cm"]) > 0.1: pro.append("sangría francesa")
        ts = fuente_val(p, "size"); tam_r = rf["tam_aceptados"][0] if rf.get("tam_aceptados") else tam0
        if rf.get("tam_aceptados") and any(t is None or round(Length(t).pt) not in rf["tam_aceptados"] for t in ts): pro.append(f"tamaño {[pt(t) for t in ts]}")
        if interl_ok(p, rf["interlineado"], tam_r) is False: pro.append("interlineado")
        a = pf_val(p, "alignment"); a = AL.LEFT if a is None else a
        if a != ALN[rf["alineacion"]][0]: pro.append("alineación")
        d = (pt(pf_val(p, "space_after")) or 0)
        if "despues_pt" in rf and abs(d - rf["despues_pt"]) > 0.5: pro.append(f"espacio entre entradas {d} pt")
        if "despues_pt_min" in rf and d < rf["despues_pt_min"]: pro.append(f"espacio entre entradas {d} pt")
        if not re.search(r"\((?:\d{4}[a-z]?|s\.f\.)(?:,[^)]*)?\)", p.text): pro.append("sin (año)")
        if pro: mal.append(f"«{corto(p.text, 28)}»: " + ", ".join(pro))
    orden = [norm(p.text) for p in refs]
    desord = [i for i in range(1, len(orden)) if orden[i] < orden[i - 1]]
    if desord: mal.append(f"no está en orden alfabético (entrada {desord[0] + 1}: «{corto(refs[desord[0]].text, 25)}»)")
    inf.add("REFS", "P0", "Lista de referencias: sangría francesa, espaciado, alfabética, con año", (not mal) if refs else False, "; ".join(mal[:3]) if mal else (f"{len(refs)} referencia(s) correctas" if refs else "no se encontró sección REFERENCIAS"))
    # ---- CITA-REF
    todo = " \n".join(t for _, t in texto_cuerpo) + " \n" + " \n".join(p.text for p in bloques)
    cit = set()
    for m in re.finditer(r"([A-ZÁÉÍÓÚÑ][\wáéíóúñü\-]+)(?:\s+y\s+[A-ZÁÉÍÓÚÑ][\wáéíóúñü\-]+|\s+et al\.)?(?:\s*\([^)]*?)?[,\s]*\((\d{4}[a-z]?|s\.f\.)", todo): cit.add((norm(m.group(1)), m.group(2)))
    for m in re.finditer(r"\(([^()]*?(?:\d{4}[a-z]?|s\.f\.)[^()]*?)\)", todo):
        for part in m.group(1).split(";"):
            mm = re.match(r"\s*(?:como se citó en |citado por |ver |véase )?([A-ZÁÉÍÓÚÑ][\wáéíóúñü\-]+)[^,]*?,\s*(\d{4}[a-z]?|s\.f\.)", part)
            if mm: cit.add((norm(mm.group(1)), mm.group(2)))
    if bloques is not None:
        for p in bloques:
            for m in re.finditer(r"([A-ZÁÉÍÓÚÑ][\wáéíóúñü\-]+)\s*\((\d{4}[a-z]?)\)", p.text): cit.add((norm(m.group(1)), m.group(2)))
    refkeys = []
    for p in refs:
        mm = re.match(r"\s*([^,(]+)", p.text); ym = re.search(r"\((\d{4}[a-z]?|s\.f\.)", p.text)
        if mm and ym: refkeys.append((norm(mm.group(1)), ym.group(1)))
    sin_ref = sorted(c for c in cit if not any(rk[0].startswith(c[0]) and rk[1] == c[1] for rk in refkeys))
    sin_cita = sorted(rk for rk in refkeys if not any(rk[0].startswith(c[0]) and rk[1] == c[1] for c in cit))
    ok = not sin_ref and not sin_cita
    inf.add("CITA-REF", "P0", "Toda cita está en REFERENCIAS y viceversa (revisión heurística)", ok if (cit or refkeys) else None,
            ("; ".join(filter(None, [f"citadas sin referencia: {sin_ref[:4]}" if sin_ref else "", f"referencias sin cita: {sin_cita[:4]}" if sin_cita else ""]))) or f"{len(cit)} cita(s) ↔ {len(refkeys)} referencia(s) coinciden")
    # ---- Validadores profundos de citas y referencias
    from validar_citas import validar_citas
    prof = validar_citas(perfil, R, [t for _, t in texto_cuerpo], [p.text for p in bloques], [p.text for p in refs])
    def fila(cod, prio, regla, lista, vacio):
        inf.add(cod, prio, regla, not lista, f"{len(lista)} hallazgo(s): " + "; ".join(lista[:3]) if lista else vacio)
    fila("CITA-FMT", "P0", "Formato de citas: «y» (no &), et al., 3+ autores, cita secundaria, p./pp., comas, puntuación", prof["CITA-FMT"], "sin problemas de formato detectados")
    if perfil == "REVISTA":
        fila("CITA-PAG", "P0", "Página en toda cita textual y paráfrasis", prof["CITA-PAG"], "todas las citas traen página")
        fila("PARAF-AUT", "P1", "Paráfrasis solo de autores clásicos (el resto, cita textual)", prof["PARAF-AUT"], "sin paráfrasis de autores no clásicos")
    fila("REFS-FMT", "P1", "Referencias: «y», sin «Recuperado de»/«DOI:», sin et al., a/b si repite autor-año", prof["REFS-FMT"], "sin problemas detectados")
    # ---- REVISTA
    if perfil == "REVISTA":
        textos = [norm(p.text) for p in doc.paragraphs]
        i_ia = next((i for i, t in enumerate(textos) if t.startswith("declaracion de uso de inteligencia artificial") or t.startswith("declaracion de uso de ia")), None)
        i_ref = next((i for i, t in enumerate(textos) if t in MARC_REFS), None)
        inf.add("IA-DECL", "P0", "Declaración de uso de IA presente y antes de REFERENCIAS", i_ia is not None and (i_ref is None or i_ia < i_ref), "encontrada" if i_ia is not None else "FALTA la declaración de uso de IA")
    # ---- RESUMEN / PCLAVE
    ires = next((i for i, p in enumerate(doc.paragraphs) if norm(p.text) == "resumen" or norm(p.text).startswith("resumen ")), None)
    if ires is not None:
        sig = next((doc.paragraphs[j].text for j in range(ires + 1, min(ires + 4, len(doc.paragraphs))) if doc.paragraphs[j].text.strip()), "")
        n = palabras(sig)
        if perfil == "REVISTA": lo, hi = reg["resumen_palabras"]
        else: lo, hi = 0, reg["resumen_max_palabras"]
        inf.add("RESUMEN", "P1", f"Resumen {'entre %d y %d' % (lo, hi) if lo else 'máx. %d' % hi} palabras", lo <= n <= hi, f"{n} palabras")
    else: inf.add("RESUMEN", "P1", "Resumen", None, "no se encontró RESUMEN")
    kw = next((p.text for p in doc.paragraphs if re.match(r"\s*(palabras clave|descriptores)\s*:", p.text, re.I)), None)
    if kw:
        items = [x for x in re.split(r"[,;]", kw.split(":", 1)[1]) if x.strip().strip(".")]
        if perfil == "REVISTA": lo, hi = reg["palabras_clave"]; ok = lo <= len(items) <= hi; rg = f"{lo}–{hi}"
        elif perfil == "UPEL":
            ok = len(items) <= reg["descriptores_max"] and [norm(x) for x in items] == sorted(norm(x) for x in items); rg = f"≤{reg['descriptores_max']} en orden alfabético"
        else: ok = len(items) >= 1; rg = "≥1"
        inf.add("PCLAVE", "P1", f"Palabras clave/descriptores: {rg}", ok, f"{len(items)} término(s)")
    else: inf.add("PCLAVE", "P1", "Palabras clave/descriptores", None, "no se encontraron")
    # ---- TABLAS
    mal = []
    for i, t in enumerate(doc.tables, 1):
        xml = t._tbl.xml
        if "w:tblBorders" in xml:
            vert = re.findall(r"<w:(?:left|right|insideV)\b[^>]*w:val=\"(\w+)\"", xml)
            if any(v not in ("nil", "none") for v in vert): mal.append(f"tabla {i}: bordes verticales")
        elif t.style is not None and "grid" in t.style.name.lower(): mal.append(f"tabla {i}: estilo con cuadrícula completa")
    inf.add("TABLAS", "P1", "Tablas: solo líneas horizontales", (not mal) if doc.tables else None, "; ".join(mal) if mal else (f"{len(doc.tables)} tabla(s) OK" if doc.tables else "sin tablas"))
    # ---- SUBR / GERUNDIO
    if not reg.get("subrayado_permitido", True):
        sub = sum(1 for p in cuerpo for r in p.runs if r.underline)
        inf.add("SUBR", "P1", "Sin subrayado (hipervínculos en negro, sin subrayar)", sub == 0, f"{sub} segmento(s) subrayado(s)")
    if perfil == "UPEL":
        parar = {"cuando", "fernando", "orlando", "armando", "hernando", "mando", "comando", "ando", "quando", "ferdinando"}
        ger = []
        for p in cuerpo:
            ger += [w for w in re.findall(r"\b\w+(?:ando|iendo|yendo)\b", p.text.lower()) if w not in parar]
        inf.add("GERUNDIO", "P2", "Evitar gerundios como forma verbal principal", len(ger) <= 3, f"{len(ger)} gerundio(s) (revisar): {sorted(set(ger))[:6]}")
    return inf

def imprimir(inf, ruta, perfil, as_json=False):
    if as_json: print(json.dumps(inf.filas, ensure_ascii=False, indent=2)); return
    sym = {True: "✔", False: "✘", None: "?"}
    print(f"# Informe de cumplimiento — {os.path.basename(ruta)} — perfil {perfil}\n")
    print("| Control | Prio | Regla | Resultado | Evidencia |\n|---|---|---|---|---|")
    for f in inf.filas: print(f"| {f['codigo']} | {f['prioridad']} | {f['regla']} | {sym[f['resultado']]} | {f['evidencia']} |")
    p0 = [f for f in inf.filas if f["prioridad"] == "P0"]
    fall = [f for f in p0 if f["resultado"] is False]; nov = [f for f in p0 if f["resultado"] is None]
    print(f"\n**P0:** {len(p0) - len(fall) - len(nov)} ✔ · {len(fall)} ✘ · {len(nov)} sin verificar" + ("  →  APTO" if not fall and not nov else ("  →  NO APTO" if fall else "  →  REVISAR a mano los '?'")))
    cob = os.path.join(AQUI, "cobertura.json")
    if os.path.exists(cob):
        man = json.load(open(cob, encoding="utf-8")).get("manual", {}).get(perfil, [])
        if man:
            print("\n**Revisión MANUAL obligatoria (el script no puede verificarlo):**")
            for m in man: print(f"- {m}")
    print("\nLimitaciones: verifica formato y coincidencias heurísticas; no juzga fidelidad de paráfrasis ni de citas textuales.")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("archivo"); ap.add_argument("--perfil", required=True, choices=["UPEL", "APA7", "REVISTA"])
    ap.add_argument("--entrega", default="digital", choices=["digital", "impreso"]); ap.add_argument("--encuadernado", action="store_true"); ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    inf = verificar(a.archivo, a.perfil, a.entrega, a.encuadernado); imprimir(inf, a.archivo, a.perfil, a.json)
    sys.exit(1 if any(f["prioridad"] == "P0" and f["resultado"] is False for f in inf.filas) else 0)
