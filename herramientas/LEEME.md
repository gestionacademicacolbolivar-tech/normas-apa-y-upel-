# Herramientas

| Script | Qué hace |
|---|---|
| `reglas.json` | **Fuente única** de valores numéricos (márgenes, fuentes, interlineados, sangrías, umbrales de cita…). Edita aquí si una norma cambia |
| `crear_plantillas.py` | Genera `plantillas_word/*.docx` con estilos reales desde `reglas.json` (`--encuadernado` usa margen izq. 3 cm en UPEL) |
| `corregir_docx.py` | **Corrige** el formato de un .docx según UPEL/APA7/REVISTA sin cambiar el texto; genera `*_CORREGIDO.docx` y `*_registro_cambios.md`; comprueba que el conjunto de palabras sea idéntico |
| `validar_citas.py` | Validadores de citas/referencias (los usa el verificador): «&», et al., 3+ autores, cita secundaria, p./pp., s/n, punto en cita, página obligatoria y paráfrasis (REVISTA) |
| `cobertura.json` + `generar_cobertura.py` | Matriz de cobertura → `tarjetas/COBERTURA.md` |
| `verificar_docx.py` | Mide un .docx y entrega informe ✔/✘/? por control con evidencia. Código de salida 1 si falla algún P0 |
| `generar_skill.py` | Construye el **Skill de Claude** (`skill/normas-apa-upel/` y su ZIP) desde el repo |
| `generar_compilados.py` | Regenera `compilados/` |
| `../pruebas/probar_verificador.py` | Prueba de regresión: plantillas = APTO · errores sembrados (UPEL, APA7, REVISTA) = detectados · corrector deja el formato ✔ y el texto intacto |

```bash
pip install python-docx
python3 herramientas/corregir_docx.py mi_trabajo.docx --perfil UPEL --entrega digital   # añade --encuadernado si aplica
python3 herramientas/crear_plantillas.py
python3 herramientas/verificar_docx.py mi_trabajo.docx --perfil UPEL --entrega digital
python3 pruebas/probar_verificador.py
python3 herramientas/generar_compilados.py
python3 herramientas/generar_cobertura.py
```

## Qué verifica (y qué no)
**Mide:** hoja y márgenes · fuente y tamaño · interlineado y espacio entre párrafos · alineación · sangría · campo de n.º de página (lugar y alineación) · títulos (Heading 1–5) · citas textuales largas fuera de bloque · citas cortas sin página · formato del bloque de cita larga · formato y orden de REFERENCIAS · cruce cita↔referencia (heurístico) · resumen y palabras clave · tablas con bordes verticales · subrayado · gerundios · declaración de IA (REVISTA).
**No puede juzgar:** fidelidad de paráfrasis o de citas textuales al original, calidad de la redacción, ni documentos sin estilos (usa los estilos de las plantillas para que la medición sea exacta). Párrafos con menos de 25 palabras se tratan como portada/listas y no se miden como cuerpo.

## Qué corrige el corrector (y qué no)
**Corrige:** hoja y márgenes · fuente y tamaño · interlineado, espacio entre párrafos, alineación y sangría del cuerpo · títulos (con estilo Heading 1–5, o detectados por formato: negrita, cortos y sin punto final; se desactiva con `--no-detectar-titulos`) · citas textuales largas dentro del párrafo → bloque «Cita larga» · referencias (sangría francesa, espaciado, alineación, orden alfabético) · tablas (sin bordes verticales; 10 pt en UPEL) · subrayado (UPEL) · número de página (en UPEL, visible desde la Introducción).
**No corrige (lo señala):** página/año/fuente que falten, cita sin referencia, paráfrasis, redacción, portada y estructura; ante títulos detectados por formato, el nivel se adivina: revísalo.
**Seguridad:** nunca modifica el original; escribe `*_CORREGIDO.docx`. Guarda copia antes de usarlo en un trabajo importante y **revisa el resultado en Word**.
