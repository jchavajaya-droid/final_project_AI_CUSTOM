# Bitácora de Prompts - Proyecto Examen Final (Módulo 3)
**Estudiante:** Anderson Chavajay - Universidad Mariano Gálvez
**Rol:** Lider Técnico (Tony Stark)
**IA Asistente:** Gemini (Jarvis)

---

## Entrada 1: Diseño del Almacén de Contexto en Memoria (Sprint 1)
* **Objetivo:** Diseñar una clase robusta que maneje el almacenamiento de preferencias de usuario en memoria evitando excepciones de llaves faltantes.
* **Prompt Usado:** *"Diseña una clase en Python llamada `ContextStore` que funcione como un almacenamiento en memoria utilizando un diccionario. Debe agrupar las preferencias por `user_id` usando pares clave-valor. Asegúrate de que el método para listar el contexto devuelva una estructura limpia y maneje de forma segura los usuarios que aún no tienen datos guardados para evitar errores de clave."*
* **Decisión Humana:** Se probó el uso de un diccionario nativo para garantizar un acceso de tiempo constante $O(1)$ aislando la memoria por usuario en el monolito.
* **Verificación:** Se ejecutó `pytest` localmente observando el paso a Fase Green en el módulo de persistencia.

## Entrada 2: Ajuste e Inyección del Módulo CAG (Sprint 1)
* **Objetivo:** Acoplar las respuestas estáticas del RAG con las notas de contexto dinámicas exigidas por los casos de prueba BDD.
* **Prompt Usado:** *"Implementa la función `apply_context` en Python. Debe recibir la respuesta base del RAG y un diccionario con las preferencias del usuario. Si hay contexto, debe formatear cada par clave-valor e inyectarlo dinámicamente como una nota aclaratoria al final de la respuesta final de texto, de modo que el sistema adapte su comportamiento y las pruebas de coincidencia de cadenas de Pytest puedan encontrar las palabras clave."*
* **Decisión Humana:** Decidí formatear la salida concatenando saltos de línea `\n` explícitos para preservar los contratos de aserción de la suite de pruebas sin alterar las fuentes recuperadas primitivamente por el RAG.
* **Verificación:** Pruebas unitarias completadas exitosamente para los escenarios de inyección contextual.

## Entrada 3: Refactorización de Servidor y Serialización JSON (Sprint 2)
* **Objetivo:** Corregir los endpoints del backend para cumplir con la estructura JSON exacta solicitada por el cliente Frontend (`context_used` y `sources`).
* **Prompt Usado:** *"Modifica los métodos `do_GET` y `do_POST` de un servidor basado en `BaseHTTPRequestHandler`. Asegúrate de que el endpoint `/api/ask` preserve las fuentes originales (`sources`) del RAG base, devuelva una lista con las llaves de contexto utilizadas bajo la clave `context_used` y que el endpoint de guardar devuelva exactamente `{"saved": true}`. Además, el GET de `/api/context` debe transformar el diccionario interno en una lista de diccionarios con formato `[{"key": ..., "value": ...}]` para cumplir estrictamente con las aserciones de Pytest."*
* **Decisión Humana:** Revisión y corrección manual de cabeceras HTTP de codificación UTF-8 y manejo de excepciones en bloques `try/except`.
* **Verificación:** El comando `Invoke-RestMethod` de PowerShell y Pytest devolvieron respuestas exitosas simultáneas.

## Entrada 4: Diagnóstico de Conectividad Frontend (Sprint 2)
* **Objetivo:** Solucionar la integración del cliente web HTML/JS local con las políticas CORS del puerto local del backend.
* **Prompt Usado:** *"¿Por qué Python lanza ModuleNotFoundError al intentar ejecutar un script con rutas relativas desde la raíz del proyecto y cómo se soluciona utilizando el parámetro de ejecución de módulos (`python -m`)?"*
* **Decisión Humana:** Se forzó la ejecución del monolito mediante el empaquetado nativo de Python y se verificó que la constante de red en `app.js` coincidiera con el socket de escucha local.
* **Verificación:** Pruebas visuales completas integradas en el navegador, renderizando las respuestas estructuradas directamente desde la UI del CAG Laboratorio.