#!/usr/bin/env python3
"""Prueba de regresión: el verificador debe (1) dar APTO en las plantillas y (2) detectar TODOS los errores sembrados.
Uso: python3 pruebas/probar_verificador.py   (sale con código 1 si algo falla)"""
import os, sys, subprocess
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(RAIZ, "herramientas"))
from verificar_docx import verificar
subprocess.run([sys.executable, os.path.join(RAIZ, "pruebas", "crear_trabajo_con_errores.py")], check=True, capture_output=True)
fallos = 0
for nombre, perfil, entrega in [("PLANTILLA_UPEL_digital", "UPEL", "digital"), ("PLANTILLA_UPEL_impreso", "UPEL", "impreso"), ("PLANTILLA_APA7", "APA7", "digital"), ("PLANTILLA_REVISTA", "REVISTA", "digital")]:
    inf = verificar(os.path.join(RAIZ, "plantillas_word", nombre + ".docx"), perfil, entrega)
    malos = [f["codigo"] for f in inf.filas if f["prioridad"] == "P0" and f["resultado"] is not True]
    print(("✔" if not malos else "✘"), nombre, "debe ser APTO", malos or ""); fallos += bool(malos)
esperados = {"PAG", "FUENTE", "INTER", "ALIN", "SANG", "NUM", "TIT", "CITA-L", "CITA-C", "CITA-REF", "REFS"}
inf = verificar(os.path.join(RAIZ, "pruebas", "TRABAJO_UPEL_CON_ERRORES.docx"), "UPEL", "impreso")
detectados = {f["codigo"] for f in inf.filas if f["prioridad"] == "P0" and f["resultado"] is False}
faltan = esperados - detectados
print(("✔" if not faltan else "✘"), "errores sembrados detectados:", sorted(detectados & esperados), "| NO detectados:", sorted(faltan) or "ninguno"); fallos += bool(faltan)
sys.exit(1 if fallos else 0)
