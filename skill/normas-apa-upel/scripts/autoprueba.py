#!/usr/bin/env python3
"""Prueba de regresión:
 1) las plantillas dan APTO;  2) el verificador detecta TODOS los errores sembrados;
 3) el corrector deja ✔ los controles de formato y NO cambia el texto.
Uso: python3 pruebas/probar_verificador.py   (código 1 si algo falla)"""
import os, sys, subprocess, tempfile
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get("NORMAS_PRUEBAS", "/tmp/normas_pruebas"); sys.path.insert(0, os.path.join(RAIZ, "scripts"))
from verificar_docx import verificar
from corregir_docx import corregir
subprocess.run([sys.executable, os.path.join(RAIZ, "scripts", "crear_trabajo_con_errores.py")], check=True, capture_output=True)
fallos = 0
for nombre, perfil, entrega in [("PLANTILLA_UPEL_digital", "UPEL", "digital"), ("PLANTILLA_UPEL_impreso", "UPEL", "impreso"), ("PLANTILLA_APA7", "APA7", "digital"), ("PLANTILLA_REVISTA", "REVISTA", "digital")]:
    inf = verificar(os.path.join(RAIZ, "assets", "plantillas_word", nombre + ".docx"), perfil, entrega)
    malos = [f["codigo"] for f in inf.filas if f["prioridad"] == "P0" and f["resultado"] is not True]
    print(("✔" if not malos else "✘"), nombre, "debe ser APTO", malos or ""); fallos += bool(malos)
FORMATO = {"PAG", "FUENTE", "INTER", "ALIN", "SANG", "NUM", "TIT", "CITA-L"}
CASOS = [("TRABAJO_UPEL_CON_ERRORES", "UPEL", "impreso", {"PAG", "FUENTE", "INTER", "ALIN", "SANG", "NUM", "TIT", "CITA-L", "CITA-C", "CITA-REF", "CITA-FMT", "REFS"}, FORMATO),
         ("TRABAJO_APA7_CON_ERRORES", "APA7", "digital", {"INTER", "ALIN", "SANG", "FUENTE", "NUM", "CITA-FMT"}, {"FUENTE", "INTER", "ALIN", "SANG", "NUM"}),
         ("TRABAJO_REVISTA_CON_ERRORES", "REVISTA", "digital", {"PAG", "IA-DECL", "CITA-FMT", "CITA-PAG", "CITA-REF"}, {"PAG"})]
for nombre, perfil, entrega, esperados, arreglables in CASOS:
    ruta = os.path.join(OUT, nombre + ".docx")
    inf = verificar(ruta, perfil, entrega)
    det = {f["codigo"] for f in inf.filas if f["prioridad"] == "P0" and f["resultado"] is False}
    falta = esperados - det
    print(("✔" if not falta else "✘"), f"{perfil}: errores sembrados detectados {sorted(det & esperados)} | NO detectados: {sorted(falta) or 'ninguno'}"); fallos += bool(falta)
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "c.docx"); log, integro, dif = corregir(ruta, out, perfil, entrega)
        d2 = verificar(out, perfil, entrega)
        aun = {f["codigo"] for f in d2.filas if f["codigo"] in arreglables and f["resultado"] is not True}
        ok = integro and not aun
        print(("✔" if ok else "✘"), f"{perfil}: corrector → formato ✔ y texto intacto" if ok else f"{perfil}: corrector falló. integro={integro} sin arreglar={sorted(aun)} dif={dict(list(dif.items())[:5])}"); fallos += (not ok)
# Word sin estilos de título: el corrector debe detectarlos por formato y dejar TIT ✔
ruta = os.path.join(OUT, "TRABAJO_UPEL_SIN_ESTILOS.docx")
with tempfile.TemporaryDirectory() as tmp:
    out = os.path.join(tmp, "c.docx"); log, integro, dif = corregir(ruta, out, "UPEL", "digital")
    d2 = verificar(out, "UPEL", "digital"); tit = next(f for f in d2.filas if f["codigo"] == "TIT")
    ok = integro and tit["resultado"] is True
    print(("✔" if ok else "✘"), "UPEL sin estilos: títulos detectados por formato y texto intacto" if ok else f"UPEL sin estilos: falló TIT={tit['evidencia']} integro={integro}"); fallos += (not ok)
sys.exit(1 if fallos else 0)
