# Skill de Claude: normas-apa-upel

Convierte este repositorio en una **habilidad (skill) de Claude**: cuando le pidas aplicar normas UPEL, APA 7 o de artículo de revista, Claude la carga sola, lee solo la tarjeta de tu norma y **ejecuta el corrector y el verificador** sobre tu Word, sin que pegues enlaces ni prompts.

## Archivos
| Archivo | Qué es |
|---|---|
| `normas-apa-upel.zip` | **El que se sube a Claude** (la carpeta `normas-apa-upel/` va como nivel superior del ZIP) |
| `normas-apa-upel/` | La misma skill sin comprimir (para Claude Code o para revisarla) |

Descarga directa del ZIP: `https://raw.githubusercontent.com/gestionacademicacolbolivar-tech/normas-apa-y-upel-/main/skill/normas-apa-upel.zip`

## Instalar en claude.ai
1. Debe estar activada la opción **Code execution and file creation** (Settings > Capabilities).
2. Entra en **Customize > Skills**, pulsa **+**, luego **+ Create skill** y **Upload a skill**.
3. Sube `normas-apa-upel.zip` y activa el interruptor de la skill.
4. Prueba con un mensaje como: *«Aplica las normas UPEL (impreso) a este documento»* adjuntando tu .docx. Si Claude no la usa, dile «usa la skill normas-apa-upel».

## Instalar en Claude Code
Copia la carpeta `normas-apa-upel/` a `~/.claude/skills/` (o a `.claude/skills/` dentro de tu proyecto) y reinicia la sesión.

## Qué hace Claude con la skill
1. Identifica la norma (UPEL, APA 7 o REVISTA) y pregunta lo imprescindible (digital/impreso, encuadernado).
2. Lee la tarjeta de esa norma y el protocolo.
3. Verifica y **corrige el formato** del .docx (sin cambiar el texto) y entrega `*_CORREGIDO.docx`, el registro de cambios y un informe de cumplimiento con evidencia.
4. Te dice qué quedó para revisar a mano (páginas o fuentes faltantes, cita↔referencia, paráfrasis, portada, estructura).

## Actualizar la skill
Si cambias tarjetas, reglas o scripts del repo:
```bash
python3 herramientas/generar_skill.py     # regenera skill/normas-apa-upel/ y el ZIP
```
y vuelve a subir el ZIP (borra o reemplaza la versión anterior en Customize > Skills).

## Límites
- La descripción de la skill debe tener ≤200 caracteres en claude.ai (la actual tiene 181).
- Necesita ejecución de código; sin ella Claude solo puede leer las reglas, no medir ni corregir el Word.
- El corrector y el verificador no juzgan si una cita o paráfrasis es fiel a la fuente: eso lo revisas tú.
