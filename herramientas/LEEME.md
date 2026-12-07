# Herramientas

| Script | Qué hace |
|---|---|
| `reglas.json` | **Fuente única** de valores numéricos (márgenes, fuentes, interlineados, sangrías, umbrales de cita…). Edita aquí si una norma cambia |
| `crear_plantillas.py` | Genera `plantillas_word/*.docx` con estilos reales desde `reglas.json` (`--encuadernado` usa margen izq. 3 cm en UPEL) |
| `verificar_docx.py` | Mide un .docx y entrega informe ✔/✘/? por control con evidencia. Código de salida 1 si falla algún P0 |
| `generar_compilados.py` | Regenera `compilados/` |
| `../pruebas/probar_verificador.py` | Prueba de regresión: plantillas = APTO y 11 errores sembrados = detectados |

```bash
pip install python-docx
python3 herramientas/crear_plantillas.py
python3 herramientas/verificar_docx.py mi_trabajo.docx --perfil UPEL --entrega digital
python3 pruebas/probar_verificador.py
python3 herramientas/generar_compilados.py
```

## Qué verifica (y qué no)
**Mide:** hoja y márgenes · fuente y tamaño · interlineado y espacio entre párrafos · alineación · sangría · campo de n.º de página (lugar y alineación) · títulos (Heading 1–5) · citas textuales largas fuera de bloque · citas cortas sin página · formato del bloque de cita larga · formato y orden de REFERENCIAS · cruce cita↔referencia (heurístico) · resumen y palabras clave · tablas con bordes verticales · subrayado · gerundios · declaración de IA (REVISTA).
**No puede juzgar:** fidelidad de paráfrasis o de citas textuales al original, calidad de la redacción, ni documentos sin estilos (usa los estilos de las plantillas para que la medición sea exacta). Párrafos con menos de 25 palabras se tratan como portada/listas y no se miden como cuerpo.
