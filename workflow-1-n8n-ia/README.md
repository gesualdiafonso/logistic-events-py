# Workflow 1 — Alerta Automática de Incidencias con IA (n8n + OpenAI)

Esta carpeta debe contener la exportación real de tu workflow de n8n (`workflow.json`).

## Cómo exportarlo desde n8n

1. Abre tu workflow en el editor de n8n.
2. Menú (⋮ arriba a la derecha) → **Download**.
3. Se descargará un archivo `.json` con el nombre del workflow.
4. Renómbralo a `workflow.json` y colócalo en esta carpeta.

## Contenido de esta carpeta

- `workflow.json` — Exportación del flujo (agrégalo manualmente, no se genera aquí).
- `payload_sample.json` — Ejemplo de payload que dispara el webhook, usado para pruebas con `curl`, Postman o el propio script de Python del workflow 2.
