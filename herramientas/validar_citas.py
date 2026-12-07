#!/usr/bin/env python3
"""Validadores profundos de citas y referencias (heurísticos, por texto).
Los usa verificar_docx.py. Devuelve problemas por código:
  CITA-FMT  (P0)  formato de cita: «&», et al., 3+ autores, cita secundaria, abreviaturas de página, comas, signos
  CITA-PAG  (P0, REVISTA) página obligatoria en toda cita textual y paráfrasis
  PARAF-AUT (P1, REVISTA) paráfrasis de autores que no son clásicos (debe ser cita textual)
  REFS-FMT  (P1)  «&», «Recuperado de», «DOI:», «et al.» en la lista de referencias, duplicados sin a/b
"""
import re, unicodedata

AP = r"[A-ZÁÉÍÓÚÑ][\wáéíóúñü\-']+"
AÑO = r"(?:\d{4}[a-z]?|s\.f\.)"

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn").strip(" .:")

def corto(t, n=48):
    t = " ".join(t.split()); return t if len(t) <= n else t[:n] + "…"

def comillas(t):
    """(inicio, fin, texto) de cada cita entre comillas con >= 4 palabras."""
    out = []
    for m in re.finditer(r"«([^»]+)»|“([^”]+)”|\"([^\"]+)\"", t):
        q = next(g for g in m.groups() if g)
        if len(re.findall(r"\w+", q)) >= 4: out.append((m.start(), m.end(), q))
    return out

def citas(t):
    """Extrae citas: lista de dict(txt, ini, fin, autores, año, pagina_en_cita)."""
    res = []
    for m in re.finditer(rf"({AP})((?:\s+y\s+{AP})|(?:\s+et al\.?))?\s*\(\s*({AÑO})(,[^)]*)?\)", t):   # narrativa
        res.append(dict(txt=m.group(0), ini=m.start(), fin=m.end(), autor=m.group(1), año=m.group(3), extra=m.group(2) or "", resto=m.group(4) or "", tipo="narrativa"))
    for m in re.finditer(r"\(([^()]*?(?:\d{4}[a-z]?|s\.f\.)[^()]*?)\)", t):                           # parentética
        pos = m.start(1)
        for parte in m.group(1).split(";"):
            mm = re.match(rf"\s*(?:como se citó en |citado por |ver |véase )?({AP})([^,()]*?),\s*({AÑO})(,[^)]*)?\s*$", parte)
            if mm: res.append(dict(txt="(" + parte.strip() + ")", ini=m.start(), fin=m.end(), autor=mm.group(1), año=mm.group(3), extra=mm.group(2) or "", resto=mm.group(4) or "", tipo="parentetica"))
            pos += len(parte) + 1
    return res

def tiene_pagina(c, t):
    if re.search(r"\b(p\.|pp\.|párr\.|s/n)", c["resto"]): return True
    ventana = t[c["fin"]: c["fin"] + 220]
    sig = re.search(rf"\(\s*(?:{AP}[^)]*?,\s*)?(?:{AÑO},\s*)?(?:p\.|pp\.|párr\.|s/n)", ventana)
    otra = re.search(rf"({AP})[^()]{{0,30}}\(\s*{AÑO}|\(\s*{AP}[^)]*{AÑO}", ventana)
    return bool(sig and (not otra or sig.start() <= otra.start()))

def es_textual(c, t):
    for a, b, q in comillas(t):
        if b <= c["ini"] and t[b:c["ini"]].strip() == "": return True   # «…» (Autor, año)
        if 0 <= a - c["fin"] <= 160: return True           # Autor (año) señala que «…»
    return False

def validar_citas(perfil, reg_todas, textos_cuerpo, textos_bloques, textos_refs):
    reg = reg_todas[perfil]; out = {"CITA-FMT": [], "CITA-PAG": [], "PARAF-AUT": [], "REFS-FMT": []}
    cuerpo = textos_cuerpo + textos_bloques
    for t in cuerpo:
        # 1) «&» en lugar de «y»
        for m in re.finditer(rf"{AP}\s*&\s*{AP}", t): out["CITA-FMT"].append(f"«&» en lugar de «y»: «{corto(t[max(0,m.start()-5):m.end()+10])}»")
        # 2) et al.
        for m in re.finditer(r"\bet\.?\s*al\b(?!\.)|\bet\.\s*al\.?", t): out["CITA-FMT"].append(f"«et al.» mal escrito: «{corto(t[max(0,m.start()-12):m.end()+6])}»")
        for m in re.finditer(rf"{AP}\s+y\s+{AP}\s+et al\.", t): out["CITA-FMT"].append(f"«et al.» con solo 2 autores: «{corto(m.group(0))}»")
        # 3) 3+ autores escritos completos en el texto
        for m in re.finditer(rf"{AP},\s+{AP},?\s+(?:y|&)\s+{AP},?\s*\(?\s*{AÑO}", t): out["CITA-FMT"].append(f"3+ autores en el texto: usa «et al.»: «{corto(m.group(0))}»")
        # 4) cita secundaria
        if perfil in ("UPEL", "APA7"):
            for m in re.finditer(r"\bcitad[oa]s? (?:por|en)\b|\bapud\b", t, re.I): out["CITA-FMT"].append(f"cita secundaria: usa «como se citó en»: «{corto(t[max(0,m.start()-18):m.end()+18])}»")
        else:
            for m in re.finditer(r"\bcomo se citó en\b", t, re.I): out["CITA-FMT"].append(f"cita secundaria: en la revista va «(citado por Autor, año, p.)»: «{corto(t[max(0,m.start()-18):m.end()+18])}»")
        # 5) abreviaturas de página
        for m in re.finditer(r"\b(?:pag|pág|pags|págs|pg|pgs)\.?\s*\d", t, re.I): out["CITA-FMT"].append(f"abreviatura de página incorrecta (usa p./pp.): «{corto(t[max(0,m.start()-10):m.end()+6])}»")
        for m in re.finditer(r"\bpp?\.\d", t): out["CITA-FMT"].append(f"falta espacio tras «p.»: «{corto(t[max(0,m.start()-10):m.end()+6])}»")
        for m in re.finditer(r"\bp\.\s*\d+\s*[-–]\s*\d+", t): out["CITA-FMT"].append(f"rango de páginas: usa «pp.»: «{corto(t[max(0,m.start()-8):m.end()+4])}»")
        for m in re.finditer(r"\bpp\.\s*\d+\s*\)", t): out["CITA-FMT"].append(f"una sola página: usa «p.»: «{corto(t[max(0,m.start()-8):m.end()+2])}»")
        # 6) sin página: s/n (UPEL) vs párr. (APA)
        if perfil == "UPEL":
            for m in re.finditer(r"\bs\.\s?n\.|\bs/p\b|\bs\.p\.", t): out["CITA-FMT"].append(f"sin página en UPEL se escribe «s/n»: «{corto(t[max(0,m.start()-12):m.end()+3])}»")
        else:
            for m in re.finditer(r"\bs/n\b", t): out["CITA-FMT"].append(f"sin página en {perfil} se usa «párr.» o sección, no «s/n»: «{corto(t[max(0,m.start()-12):m.end()+3])}»")
        # 7) coma entre autor y año
        for m in re.finditer(rf"\(\s*{AP}(?:\s+y\s+{AP})?\s+\d{{4}}", t): out["CITA-FMT"].append(f"falta coma entre autor y año: «{corto(m.group(0))}»")
        # 8) puntuación en cita textual corta (APA/REVISTA: el punto va después del paréntesis)
        if perfil in ("APA7", "REVISTA"):
            for m in re.finditer(r"[.!?]»\s*\(|[.!?]\"\s*\(|[.!?]”\s*\(", t): out["CITA-FMT"].append(f"el punto final va después del paréntesis: «{corto(t[max(0,m.start()-20):m.end()+10])}»")
    # 9) bloques
    for t in textos_bloques:
        n = len(re.findall(r"\w+", t))
        if perfil == "UPEL" and n > reg.get("cita_larga_max_palabras", 500) and not re.search(r"derechos reservados", t, re.I): out["CITA-FMT"].append(f"cita de {n} palabras (>500): requiere nota «Derechos reservados… con permiso de…»")
        if perfil in ("APA7", "REVISTA") and re.search(r"\)\.\s*$", t.strip()): out["CITA-FMT"].append(f"bloque de cita: el punto va ANTES del paréntesis final: «{corto(t[-40:])}»")
    # 10) página obligatoria y paráfrasis restringida (REVISTA)
    if perfil == "REVISTA":
        clasicos = {norm(a) for a in reg.get("autores_clasicos", [])}
        for t in textos_bloques:   # el bloque es cita textual: basta con que lleve página al final
            if not re.search(r"\((?:[^)]*,\s*)?(?:p\.|pp\.|párr\.)", t): out["CITA-PAG"].append(f"bloque de cita sin página: «{corto(t)}»")
        for t in textos_cuerpo:
            for c in citas(t):
                if not tiene_pagina(c, t): out["CITA-PAG"].append(f"sin página: «{corto(c['txt'])}»")
                if not es_textual(c, t) and norm(c["autor"]) not in clasicos: out["PARAF-AUT"].append(f"posible paráfrasis de autor no clásico (debe ser cita textual): «{corto(c['txt'])}»")
    # 11) referencias
    vistos = {}
    for t in textos_refs:
        if re.search(rf"{AP},\s*[A-ZÁÉÍÓÚÑ]\.?[^()]{{0,40}}&", t): out["REFS-FMT"].append(f"«&» en lugar de «y»: «{corto(t)}»")
        if perfil in ("APA7", "REVISTA") and re.search(r"Recuperad[oa] de|Retrieved from", t): out["REFS-FMT"].append(f"APA 7 ya no usa «Recuperado de»: «{corto(t)}»")
        if re.search(r"\bDOI\s*:", t, re.I): out["REFS-FMT"].append(f"el DOI va como enlace https://doi.org/…, sin «DOI:»: «{corto(t)}»")
        if re.search(r"\bet al\.", t[:80]): out["REFS-FMT"].append(f"en la lista van todos los autores (no «et al.»): «{corto(t)}»")
        m = re.match(r"\s*([^,(]+),.*?\((\d{4})\)", t)
        if m: vistos.setdefault((norm(m.group(1)), m.group(2)), []).append(t)
    for k, v in vistos.items():
        if len(v) > 1: out["REFS-FMT"].append(f"mismo autor y año sin letras a/b: {k[0]} ({k[1]})")
    return out
