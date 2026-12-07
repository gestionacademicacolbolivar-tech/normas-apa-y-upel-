---
tipo: cobertura
descripcion: Qué reglas verifica/corrige el script y cuáles hay que revisar a mano
---
# COBERTURA DE REGLAS

> **Cómo leerla.** 🟢 el script lo mide o lo corrige solo · 🟡 heurístico (puede dar falsos positivos/negativos: revisa lo que marque) · 🔴 no lo cubre ningún script: **hazlo tú o pídeselo a la IA con evidencia**.
> Los IDs son los de cada tarjeta (`tarjetas/UPEL.md`, `APA7.md`, `REVISTA.md`). «Control» es el código del informe del verificador.


## UPEL — 9 🟢 · 10 🟡 · 11 🔴 (de 30 reglas)

| ID | Regla | Verificación | Corrección | Control | Nota |
|---|---|---|---|---|---|
| F1 | Carta · márgenes 2,54 (izq. 3 cm encuadernado) · vertical | 🟢 automática | 🟢 corrige | PAG |  |
| F2 | Fuente 12 pt: Calibri/Arial/Minion (digital) · TNR/Georgia (impreso) | 🟢 automática | 🟢 corrige | FUENTE |  |
| F3 | Interlineado 1,5 + 18 pt entre párrafos · justificado | 🟢 automática | 🟢 corrige | INTER, ALIN | mide solo párrafos de cuerpo (≥25 palabras) |
| F4 | Sangría 1.ª línea 1,27 cm | 🟢 automática | 🟢 corrige | SANG |  |
| F5 | N.º abajo a la derecha, visible desde Introducción | 🟡 heurística | 🟢 corrige | NUM | verifica campo PAGE, lugar y alineación; que los preliminares no muestren número se revisa a mano |
| F6 | Sin subrayado; hipervínculos negros; cursiva/negrita según uso | 🟡 heurística | 🟢 corrige | SUBR | solo subrayado; el uso correcto de cursiva y comillas es manual |
| F7 | Pasado/antepresente, sin gerundios, persona gramatical | 🟡 heurística | — | GERUNDIO | solo gerundios (aviso P2) |
| F8 | Enumeraciones (a); (b) / 1. 2. | 🔴 manual | — | — |  |
| T | Títulos N1–N5 (alineación, negrita, cursiva, MAYÚSC., punto en N4/N5) | 🟢 automática | 🟢 corrige | TIT | el verificador exige estilos Heading 1–3 y «N4 run»/«N5 run»; el corrector detecta como título los párrafos en negrita, cortos y sin punto, y les asigna el nivel (revisa el nivel) |
| P1 | Portada completa y en orden (logos, instituto, línea, título ≤25 palabras, autor/tutor, fecha) | 🔴 manual | — | — |  |
| P2 | Orden de preliminares, dedicatoria/agradecimiento ≤1 pág., listas de tablas y figuras | 🔴 manual | — | — |  |
| P3 | Resumen ≤250 palabras; 3–5 descriptores alfabéticos | 🟢 automática | 🟢 corrige | RESUMEN, PCLAVE | el formato del resumen (sin sangría, sencillo) lo corrige el corrector |
| P4 | Estructura (Introducción, I–VI, Referencias, Anexos) y extensión máxima | 🔴 manual | — | — |  |
| C1 | Narrativa / parentética / énfasis en el año | 🔴 manual | — | — |  |
| C3 | Textual hasta 40 palabras: comillas + (p. x) o s/n | 🟡 heurística | 🟡 solo señala | CITA-C | no inventa páginas: las señala |
| C4 | Textual >40: bloque, 10 pt, sencillo, sangría 1,27 izq. y der., sin comillas | 🟢 automática | 🟢 corrige | CITA-L | divide el párrafo, quita comillas y aplica «Cita larga» |
| C5 | Cita >500 palabras: nota de permiso | 🟡 heurística | 🟡 solo señala | CITA-FMT |  |
| C6 | s/n · omisión … / …. · (sic) · énfasis añadido | 🟡 heurística | 🟡 solo señala | CITA-FMT | s/n y abreviaturas de página sí; omisión, (sic) y énfasis son manuales |
| C7 | 2 autores «y» · 3+ et al. · mismo apellido · a/b | 🟡 heurística | 🟡 solo señala | CITA-FMT, REFS-FMT | «&», et al. mal escrito, 3+ autores completos, falta de coma; a/b en referencias |
| C8 | Cita secundaria «como se citó en» | 🟡 heurística | 🟡 solo señala | CITA-FMT |  |
| C9 | Comunicación personal: fuera de referencias, con fecha completa | 🔴 manual | — | — |  |
| C10 | Sin fecha s.f. · sin autor · autor corporativo con sigla | 🔴 manual | — | — |  |
| C11 | Ley, traducida, clásica, versos, IA | 🔴 manual | — | — |  |
| C12 | Tabla/figura ajena con fuente | 🔴 manual | — | — |  |
| C13 | Toda cita está en referencias y viceversa | 🟡 heurística | — | CITA-REF | heurístico: puede fallar con autores corporativos o apellidos compuestos |
| R1 | REFERENCIAS: página nueva, alfabética, sencillo + 15 pt, sangría francesa, justificada, con año | 🟢 automática | 🟢 corrige | REFS | incluye reordenar alfabéticamente |
| R2 | Patrón correcto por tipo de fuente (libro, revista, tesis, web, ley…) | 🟡 heurística | — | REFS-FMT | solo señales: «&», «Recuperado de», «DOI:», et al., duplicados autor-año |
| TB1 | Tablas: solo líneas horizontales, 10 pt | 🟢 automática | 🟢 corrige | TABLAS |  |
| TB2 | «Tabla N» negrita, título en cursiva, Nota., mención previa en el texto | 🔴 manual | — | — |  |
| E | Ética, plagio, uso de IA, originalidad | 🔴 manual | — | — |  |

**Revisión manual obligatoria (UPEL):**
- Portada completa y en orden; título ≤25 palabras; preliminares en su orden y página de aceptación
- Estructura (Introducción, I–VI, anexos) y extensión máxima del nivel
- Que los preliminares NO muestren número de página y la Introducción sí (el script verifica el campo, no lo que ves)
- Citas: omisión (…/….), (sic), énfasis añadido, comunicación personal, ley/traducida/clásica, tablas y figuras ajenas con fuente
- Referencias: patrón correcto por tipo de fuente (libro, tesis, web…), cursivas y «Editorial - País»
- Nivel de cada título detectado por formato (el corrector lo adivina por alineación/mayúsculas) y títulos N4/N5
- Fidelidad de cada cita textual y de cada paráfrasis a la fuente; ética y plagio

## APA7 — 10 🟢 · 7 🟡 · 8 🔴 (de 25 reglas)

| ID | Regla | Verificación | Corrección | Control | Nota |
|---|---|---|---|---|---|
| F1 | Carta · márgenes 2,54 | 🟢 automática | 🟢 corrige | PAG |  |
| F2 | Una sola fuente: TNR 12 · Georgia 11 · Calibri 11 · Arial 11 · Lucida 10 · Computer Modern 10 | 🟢 automática | 🟢 corrige | FUENTE |  |
| F3 | Interlineado doble · 0 pt extra entre párrafos | 🟢 automática | 🟢 corrige | INTER |  |
| F4 | Alineado a la izquierda | 🟢 automática | 🟢 corrige | ALIN |  |
| F5 | Sangría 1,27 cm | 🟢 automática | 🟢 corrige | SANG |  |
| F6 | N.º arriba a la derecha, todas las páginas | 🟢 automática | 🟢 corrige | NUM |  |
| F7 | Titulillo (profesional) ≤50 caracteres MAYÚSCULAS | 🔴 manual | — | — |  |
| F8 | Excepciones: tablas, notas al pie, ecuaciones | 🔴 manual | — | — |  |
| P1 | Portada estudiante/profesional y orden del documento | 🔴 manual | — | — |  |
| P2 | Resumen ≤250 palabras; palabras clave en cursiva | 🟡 heurística | 🟢 corrige | RESUMEN, PCLAVE |  |
| P3 | Apéndices en página aparte, etiqueta y título centrados | 🔴 manual | — | — |  |
| T | Títulos N1–N5 consecutivos, sin numerar | 🟢 automática | 🟢 corrige | TIT | el criterio de mayúsculas en español (oración vs. capitalizado) es manual |
| C2 | Textual <40: comillas + (p. x) | 🟡 heurística | 🟡 solo señala | CITA-C |  |
| C3 | Textual ≥40: bloque, sangría solo izq., sin comillas, doble espacio | 🟢 automática | 🟢 corrige | CITA-L, CITA-FMT | el punto antes del paréntesis lo señala CITA-FMT |
| C4 | Paráfrasis con autor y año | 🔴 manual | — | — |  |
| C5 | 2 autores «y» · 3+ et al. · corporativo con sigla | 🟡 heurística | 🟡 solo señala | CITA-FMT |  |
| C6 | Varias obras en un paréntesis (orden alfabético, «;») | 🔴 manual | — | — |  |
| C7 | Sin autor · sin fecha · sin página (párr.) | 🟡 heurística | 🟡 solo señala | CITA-FMT |  |
| C8 | Cita de una cita «como se citó en» | 🟡 heurística | 🟡 solo señala | CITA-FMT |  |
| C9 | Comunicación personal fuera de referencias | 🔴 manual | — | — |  |
| C10 | Toda cita está en referencias y viceversa | 🟡 heurística | — | CITA-REF |  |
| R1 | Referencias: página nueva, alfabética, doble, sangría francesa, sin ciudad/país, con año | 🟢 automática | 🟢 corrige | REFS |  |
| R2 | Patrón por tipo de fuente | 🟡 heurística | — | REFS-FMT | «&», «Recuperado de», «DOI:», et al., duplicados |
| TB1 | Tablas: solo líneas horizontales | 🟢 automática | 🟢 corrige | TABLAS |  |
| TB2 | Etiqueta negrita, título cursiva, Nota., atribución y permisos | 🔴 manual | — | — |  |

**Revisión manual obligatoria (APA7):**
- Portada (estudiante o profesional) y titulillo
- Criterio de mayúsculas de los títulos en español
- Paráfrasis fiel y citas con varias obras ordenadas alfabéticamente
- Referencias: patrón correcto por tipo de fuente y DOI/URL activo
- Tablas y figuras: etiqueta en negrita, título en cursiva, Nota., atribución y permisos
- Fidelidad de cada cita textual y de cada paráfrasis a la fuente

## REVISTA — 6 🟢 · 6 🟡 · 7 🔴 (de 19 reglas)

| ID | Regla | Verificación | Corrección | Control | Nota |
|---|---|---|---|---|---|
| F1 | Márgenes 2,54 · TNR 12 o Arial 11 · doble · justificado · sangría 1,27 · n.º arriba derecha | 🟢 automática | 🟢 corrige | PAG, FUENTE, INTER, ALIN, SANG, NUM |  |
| F2 | Título ES/EN centrado, negrita, 14–16 pt | 🔴 manual | — | — |  |
| F3 | Autor con nota al pie ≤40 palabras, 10 pt | 🔴 manual | — | — |  |
| F4 | ORCID, email, adscripción, línea de investigación | 🔴 manual | — | — |  |
| F5 | Resumen y Abstract 150–250 palabras | 🟢 automática | 🟢 corrige | RESUMEN | el formato (sin sangría, 11 pt) lo corrige el corrector |
| F6 | Palabras clave / Key words 4–6 | 🟢 automática | — | PCLAVE |  |
| S1 | Tipología (ensayo sin subtítulos, IMRD), páginas, «revisión/estado del arte» en el título | 🔴 manual | — | — |  |
| C1 | Citas transcritas a mano y verificadas contra la fuente | 🔴 manual | — | — |  |
| C2 | Corta <40 con comillas · larga ≥40 en bloque | 🟢 automática | 🟢 corrige | CITA-C, CITA-L | CITA-C solo señala (no inventa páginas) |
| C3 | Página obligatoria en toda cita textual y paráfrasis | 🟡 heurística | 🟡 solo señala | CITA-PAG |  |
| C4 | Paráfrasis solo de autores clásicos; vivos → cita textual | 🟡 heurística | 🟡 solo señala | PARAF-AUT | usa una lista de clásicos en reglas.json; es un aviso P1, la decisión es tuya |
| C5 | Segunda mano «(citado por Autor, año, p.)» | 🟡 heurística | 🟡 solo señala | CITA-FMT |  |
| C6 | 2 autores «y» · 3+ et al. | 🟡 heurística | 🟡 solo señala | CITA-FMT |  |
| C7 | Toda cita está en referencias y viceversa | 🟡 heurística | — | CITA-REF |  |
| R1 | Referencias APA 7: alfabética, sangría francesa, simple + doble entre entradas | 🟢 automática | 🟢 corrige | REFS |  |
| R2 | Patrón por tipo de fuente | 🟡 heurística | — | REFS-FMT |  |
| D1 | Declaración de uso de IA antes de REFERENCIAS | 🟢 automática | — | IA-DECL | el texto de la declaración lo escribes tú (plantillas/declaraciones.md) |
| D2 | Declaración de originalidad y cesión de derechos | 🔴 manual | — | — |  |
| D3 | Turnitin ≤15 % (sin referencias ni coincidencias ≤9 palabras) | 🔴 manual | — | — |  |

**Revisión manual obligatoria (REVISTA):**
- Título ES/EN (14–16 pt, negrita, centrado), nota del autor ≤40 palabras, ORCID, email, adscripción, línea de investigación
- Tipología correcta, estructura IMRD y subtítulos (el ensayo no lleva), páginas, «revisión/estado del arte» en el título
- Transcripción manual de cada cita textual y verificación contra la fuente primaria
- Decidir qué paráfrasis son de autores clásicos y cuáles deben ser cita textual
- Contenido de las declaraciones de IA y de originalidad; Turnitin ≤15 %
- Referencias: patrón correcto por tipo de fuente

## Lo que ningún script puede garantizar
Fidelidad de las citas textuales y paráfrasis, calidad de la redacción, pertinencia de las fuentes y documentos sin estilos (formato manual con espacios/Enter). Para esto la IA debe dar **evidencia** o escribir «no verificable aquí».
