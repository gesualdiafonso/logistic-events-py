# Logistics Automation & Integration Workflows (n8n + Python + IA)

Este repositorio contiene dos pruebas de concepto (PoC) para la automatización de procesos operativos en empresas de logística, integrando plataformas Low-Code, scripts en Python y servicios de Inteligencia Artificial.

## 🚀 Workflows Incluidos

### 1. Alerta Automática de Incidencias con IA (n8n + OpenAI)
- **Descripción:** Procesamiento en tiempo real de paquetes retenidos/demorados vía Webhook. Genera automáticamente una respuesta profesional para el cliente utilizando un modelo de IA y despacha la notificación.
- **Tecnologías:** n8n, Webhooks, JavaScript (Node.js), OpenAI API, JSON.
- **Carpeta:** [`workflow-1-n8n-ia/`](./workflow-1-n8n-ia)

### 2. Agente Generador de Eventos Logísticos (Python + n8n)
- **Descripción:** Script en Python que simula la captura de eventos en sistemas de depósito/flota y despacha alertas estructuradas hacia un webhook en n8n para su posterior procesamiento.
- **Tecnologías:** Python 3, `requests`, `dataclasses`, REST APIs, JSON formatting.
- **Carpeta:** [`workflow-2-python-n8n/`](./workflow-2-python-n8n)

## 🛠️ Cómo ejecutar

### Workflow 1 (n8n)
1. Importar el archivo `workflow-1-n8n-ia/workflow.json` en tu instancia de n8n (menú **⋮ → Import from File**).
2. Configurar las credenciales de OpenAI dentro del nodo correspondiente.
3. Activar el workflow y usar `payload_sample.json` para probar el webhook.

### Workflow 2 (Python)
```bash
cd workflow-2-python-n8n
python -m venv venv
source venv/bin/activate      # En Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Editar `WEBHOOK_URL` en `automation_agent.py` con la URL de tu webhook de n8n, luego ejecutar:

```bash
python automation_agent.py
```

Si la petición es exitosa, verás en consola:

```
[ÉXITO] Evento TRK-582910 enviado a n8n
```

## 📁 Estructura del repositorio

```
logistics-automation-n8n-python/
├── README.md
├── workflow-1-n8n-ia/
│   ├── README.md
│   ├── workflow.json         <-- Exportación del flujo desde n8n (agregar manualmente)
│   └── payload_sample.json   <-- JSON de prueba
└── workflow-2-python-n8n/
    ├── automation_agent.py   <-- Script de Python
    └── requirements.txt      <-- Dependencias
```

## 📄 Licencia

MIT
