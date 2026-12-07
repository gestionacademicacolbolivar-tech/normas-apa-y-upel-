#!/usr/bin/env python3
"""Genera tarjetas/COBERTURA.md desde herramientas/cobertura.json (matriz de cobertura de reglas)."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
d = json.load(open(os.path.join(AQUI, "cobertura.json"), encoding="utf-8"))
V = {"auto": "🟢 automática", "heur": "🟡 heurística", "manual": "🔴 manual"}
C = {"auto": "🟢 corrige", "señala": "🟡 solo señala", "no": "—"}
rs = d["reglas"]; L = ["---\ntipo: cobertura\ndescripcion: Qué reglas verifica/corrige el script y cuáles hay que revisar a mano\n---\n# COBERTURA DE REGLAS\n",
 "> **Cómo leerla.** 🟢 el script lo mide o lo corrige solo · 🟡 heurístico (puede dar falsos positivos/negativos: revisa lo que marque) · 🔴 no lo cubre ningún script: **hazlo tú o pídeselo a la IA con evidencia**.",
 "> Los IDs son los de cada tarjeta (`tarjetas/UPEL.md`, `APA7.md`, `REVISTA.md`). «Control» es el código del informe del verificador.\n"]
for perfil in ("UPEL", "APA7", "REVISTA"):
    sub = [r for r in rs if r["perfil"] == perfil]
    n = {k: sum(1 for r in sub if r["verif"] == k) for k in V}
    L.append(f"\n## {perfil} — {n['auto']} 🟢 · {n['heur']} 🟡 · {n['manual']} 🔴 (de {len(sub)} reglas)\n")
    L.append("| ID | Regla | Verificación | Corrección | Control | Nota |\n|---|---|---|---|---|---|")
    for r in sub: L.append(f"| {r['id']} | {r['regla']} | {V[r['verif']]} | {C[r['corr']]} | {r['ctrl']} | {r['nota']} |")
    L.append(f"\n**Revisión manual obligatoria ({perfil}):**")
    L += [f"- {m}" for m in d["manual"][perfil]]
L.append("\n## Lo que ningún script puede garantizar\nFidelidad de las citas textuales y paráfrasis, calidad de la redacción, pertinencia de las fuentes y documentos sin estilos (formato manual con espacios/Enter). Para esto la IA debe dar **evidencia** o escribir «no verificable aquí».")
open(os.path.join(RAIZ, "tarjetas", "COBERTURA.md"), "w", encoding="utf-8").write("\n".join(L) + "\n"); print("tarjetas/COBERTURA.md", sum(len(x) for x in L), "caracteres")
