# Proyecto Examen Final - Módulo 3: Implementación CAG

Proyecto desarrollado como parte de la evaluación final del Módulo 3. Este repositorio contiene la implementación completa del módulo **CAG (Context-Aware Generation)**, incluyendo persistencia en memoria, lógica de inyección de contexto y pruebas de validación automatizadas.

**Estudiante:** Anderson Chavajay
**Carné:** 090 - 20- 9587
**Curso:** Inteligencia Artificial

## Estado del Proyecto
✅ **Completado:** Implementación de persistencia de contexto, inyección dinámica de notas, serialización JSON y suite de pruebas `test.sh` en estado **Green**.

## Estructura del Repositorio
| Ruta | Contenido |
|---|---|
| `backend/` | Servidor Python, lógica `cag.py` y endpoints de contexto. |
| `frontend/` | Interfaz web interactiva conectada al backend. |
| `docs/evidencias/` | Capturas de pantalla de pruebas unitarias y validación. |
| `PROMPTS.md` | Bitácora técnica de prompts utilizados con la IA. |

## Ejecución del Backend
Para levantar el servidor correctamente y asegurar que el `PYTHONPATH` detecte los módulos, utiliza:

```bash
python -m backend.cag