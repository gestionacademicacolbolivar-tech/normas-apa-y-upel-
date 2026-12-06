---
tipo: prompt
version: 1.0
descripcion: Prompt reutilizable para aplicar normas UPEL, APA 7 o de artículo de revista a un trabajo usando este repositorio
---
# PROMPT MAESTRO — Aplicar normas desde el repositorio

> **Cómo usarlo:** copia el bloque **«PROMPT»** en un chat nuevo, completa los campos entre `[corchetes]`, adjunta o pega tu trabajo y envía. Si la IA no puede abrir enlaces, usa la **Variante B** (compilados).

---

## PROMPT (Variante A · con enlace al repositorio)

```text
Actúa como corrector experto en normas académicas (UPEL, APA 7.ª edición y normas de artículos de revista) y como editor de formato.

REPOSITORIO DE NORMAS (fuente única de verdad):
https://github.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-
Archivos en bruto: https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/<ruta>

NORMA A APLICAR: [UPEL | APA 7 | ARTÍCULO DE REVISTA | UPEL + solo referencias APA 7 | …]
ALCANCE: [TODO | solo márgenes y formato | solo citas | solo referencias | solo portada | revisión sin modificar]
TIPO DE TRABAJO: [tesis doctoral | trabajo de grado | ensayo | artículo de revista (ensayo/revisión/reporte/experiencia) | informe | otro]
FORMATO DE ENTREGA: [digital | impreso]  (solo UPEL: define sans serif vs serif)
INSTRUCCIONES PARTICULARES DEL DOCENTE/TUTOR/REVISTA: [ninguna | …]  (tienen prioridad sobre la norma)

PROCEDIMIENTO (síguelo en orden):
1. Abre y lee COMPLETO `00_ROUTER_QUE_NORMA_APLICAR.md` y `01_COMPARATIVA_UPEL_vs_APA7_vs_REVISTA.md`.
2. Según el router, lee COMPLETOS todos los archivos de la carpeta de la norma elegida (`upel/`, `apa7/` o `articulos_revista/`), más `plantillas/` si aplica. No te saltes ninguno y no resumas de memoria: usa solo lo que dicen esos archivos. Si necesitas verificar un detalle, consulta `fuentes_md/`.
3. Si no puedes abrir los archivos, DETENTE y dímelo; no apliques normas de memoria.
4. Aplica ÚNICAMENTE las reglas del perfil elegido. No mezcles reglas de otro perfil. Si hay un hueco, completa con APA 7 y decláralo como adaptación.
5. Ejecuta el ALCANCE indicado sobre el trabajo que te entrego a continuación.

REGLAS DE ORO:
- NO cambies el contenido, las ideas ni el sentido; solo forma, estructura, citas y referencias.
- NO inventes referencias, páginas, DOI, URL, años ni nombres. Si falta un dato, escribe [VERIFICAR: …] y pregúntamelo al final.
- NO fabriques citas textuales. Si una cita no trae página, márcala [FALTA PÁGINA].
- Verifica la correspondencia cita ↔ referencia (todo lo citado está en la lista y viceversa).
- Respeta el idioma original del trabajo.
- Si es un archivo Word, devuélvelo con formato real (estilos, márgenes, interlineado, sangrías, numeración de página) y no con espacios o saltos manuales.

ENTREGA (en este orden):
A. DIAGNÓSTICO: perfil aplicado, archivos del repo consultados y problemas principales.
B. TRABAJO CORREGIDO completo (o solo las partes del ALCANCE).
C. TABLA DE CAMBIOS: | Ubicación | Qué estaba | Qué quedó | Norma y archivo que lo exige |
D. LISTA [VERIFICAR] / datos faltantes (portada, instituto, línea de investigación, páginas, DOI…).
E. CHECKLIST FINAL del archivo `*/12_checklist*` o equivalente, marcando ✔ / ✘ / n.a.

TRABAJO A CORREGIR:
[pega aquí el texto o adjunta el archivo]
```

---

## PROMPT (Variante B · sin acceso a internet: pegar el compilado)

1. Abre en el repo `compilados/COMPILADO_<NORMA>.md` (`UPEL`, `APA7` o `ARTICULO_REVISTA`) y copia todo su contenido.
2. Pega este mensaje y luego el compilado:

```text
Actúa como corrector experto en normas académicas. A continuación te entrego el texto OFICIAL de la norma a aplicar (entre <NORMAS> y </NORMAS>). Aplica SOLO esas reglas al trabajo que te daré después, sin inventar datos ni cambiar el contenido. Entrega: A) diagnóstico, B) trabajo corregido, C) tabla de cambios (ubicación | antes | después | regla), D) datos faltantes [VERIFICAR], E) checklist final.
ALCANCE: [TODO | solo citas | solo referencias | …]  FORMATO: [digital | impreso]

<NORMAS>
[pega aquí el compilado]
</NORMAS>

TRABAJO A CORREGIR:
[pega aquí]
```

---

## Mini-prompts (atajos con el repositorio)

**Solo referencias en UPEL**
```text
Usa https://github.com/gestionacademicacolbolivar-tech/normas-apa-y-upel- → lee `00_ROUTER…` y `upel/09_referencias.md` y `upel/08_citas.md`. Reorganiza y corrige SOLO la lista de REFERENCIAS de mi trabajo según UPEL (orden alfabético, sangría francesa, cursivas, formatos por tipo). No inventes datos; marca [VERIFICAR]. Entrega tabla de cambios.
```

**Solo citas en APA 7**
```text
Usa https://github.com/gestionacademicacolbolivar-tech/normas-apa-y-upel- → `apa7/05_citas.md`. Revisa todas las citas del texto según APA 7 (narrativa/parentética, < 40 y ≥ 40 palabras, et al., cita secundaria, s.f.) y lista las citas que no tengan su referencia. No cambies mis ideas.
```

**Formato completo de tesis UPEL**
```text
Usa https://github.com/gestionacademicacolbolivar-tech/normas-apa-y-upel- → carpeta `upel/` completa. Formatea mi documento Word como [tesis doctoral | trabajo de grado] UPEL, versión [digital|impresa]: portada, preliminares, títulos de 5 niveles, interlineado, sangrías, tablas/figuras, citas y referencias. Devuélvelo en .docx con estilos reales y la tabla de cambios.
```

**Artículo de revista**
```text
Usa https://github.com/gestionacademicacolbolivar-tech/normas-apa-y-upel- → carpeta `articulos_revista/` + `apa7/05_citas.md` y `apa7/06_referencias.md` + `plantillas/`. Mi artículo es de tipo [ensayo | revisión | reporte | experiencia pedagógica]. Verifica formato inicial, estructura, citas (corta/larga, página obligatoria), paráfrasis solo de autores clásicos, referencias APA 7 y declaraciones obligatorias. Señala cada incumplimiento.
```

**Auditoría sin modificar**
```text
Usa https://github.com/gestionacademicacolbolivar-tech/normas-apa-y-upel- y la norma [UPEL|APA 7|ARTÍCULO]. NO modifiques el texto: audita mi trabajo y entrégame solo la lista de incumplimientos, con ubicación, regla y archivo del repositorio que la exige.
```

---

## Notas para quien mantiene el repositorio
- Cada archivo curado tiene *front matter* (`norma`, `tema`, `cuando_usar`, `fuente`) para que la IA detecte rápido qué leer.
- Para agregar una norma nueva (Vancouver, ICONTEC, Chicago…): crea `carpeta_nueva/` con archivos numerados, añádela a la tabla del Router y regenera los compilados con `python3 herramientas/generar_compilados.py`.
- Si cambias un archivo curado, vuelve a generar los compilados.
