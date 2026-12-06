#!/usr/bin/env python3
"""Genera compilados/COMPILADO_<NORMA>.md concatenando los archivos curados.
Uso (desde la raíz del repo): python3 herramientas/generar_compilados.py
"""
import glob, os, re
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PERFILES = {
    "UPEL": ["upel"],
    "APA7": ["apa7"],
    "ARTICULO_REVISTA": ["articulos_revista", "apa7/05_citas.md", "apa7/06_referencias.md", "plantillas"],
}
def quitar_frontmatter(t):
    return re.sub(r"\A---\n.*?\n---\n\n?", "", t, flags=re.S)
def archivos(item):
    p = os.path.join(RAIZ, item)
    return sorted(glob.glob(p + "/*.md")) if os.path.isdir(p) else [p]
os.makedirs(os.path.join(RAIZ, "compilados"), exist_ok=True)
comp = ["00_ROUTER_QUE_NORMA_APLICAR.md", "01_COMPARATIVA_UPEL_vs_APA7_vs_REVISTA.md"]
for nombre, items in PERFILES.items():
    partes = [f"# COMPILADO — {nombre}\n\n> Generado automáticamente. Contiene todas las reglas del perfil en un solo archivo para pegar en un prompt.\n"]
    for item in items:
        for f in archivos(item):
            rel = os.path.relpath(f, RAIZ)
            partes.append(f"\n\n<!-- ===== {rel} ===== -->\n" + quitar_frontmatter(open(f, encoding="utf-8").read()))
    # comparativa al final (resumen de conflictos)
    cmp_ = os.path.join(RAIZ, comp[1])
    partes.append("\n\n<!-- ===== " + comp[1] + " ===== -->\n" + quitar_frontmatter(open(cmp_, encoding="utf-8").read()))
    salida = os.path.join(RAIZ, "compilados", f"COMPILADO_{nombre}.md")
    open(salida, "w", encoding="utf-8").write("".join(partes))
    print(salida, os.path.getsize(salida), "bytes")
