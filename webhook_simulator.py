import datetime
import logging
import random
from dataclasses import dataclass, asdict, field

import requests

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger("logistics_webhook")

WEBHOOK_URL = "https://gesualdiafo.app.n8n.cloud/webhook-test/logistic-events"
REQUEST_TIMEOUT = 5  # segundos
HEADERS = {"Content-Type": "application/json"}

CLIENTES = ["Logística Express", "Depósito Central", "Mercado Global", "Envíos Rápidos S.A."]
EVENTOS = [
    "Paquete demorado en aduana",
    "Dirección de entrega incorrecta",
    "Rotura de stock en almacén",
    "Fallo en intento de entrega",
    "Daño en paquete detectado en tránsito"
]
PRIORIDADES = ["Alta", "Media", "Baja"]


@dataclass
class EventoLogistico:
    tracking_id: str
    cliente: str
    prioridad: str
    evento: str
    timestamp: str = field(
        default_factory=lambda: datetime.datetime.now(datetime.timezone.utc).isoformat()
    )

    def to_payload(self) -> dict:
        return asdict(self)


class WebhookError(Exception):
    """Error genérico al comunicarse con el webhook."""


def generar_evento_logistico() -> EventoLogistico:
    return EventoLogistico(
        tracking_id=f"TRK-{random.randint(100000, 999999)}",
        cliente=random.choice(CLIENTES),
        prioridad=random.choice(PRIORIDADES),
        evento=random.choice(EVENTOS),
    )


def enviar_evento_webhook(evento: EventoLogistico, url: str = WEBHOOK_URL) -> requests.Response:
    payload = evento.to_payload()

    try:
        response = requests.post(
            url,
            json=payload,
            headers=HEADERS,
            timeout=REQUEST_TIMEOUT,
        )
    except requests.exceptions.Timeout as error:
        raise WebhookError(f"Timeout tras {REQUEST_TIMEOUT}s al contactar el webhook: {error}") from error
    except requests.exceptions.ConnectionError as error:
        raise WebhookError(f"Error de conexión con el webhook: {error}") from error
    except requests.exceptions.RequestException as error:
        raise WebhookError(f"Error inesperado en la petición: {error}") from error

    return response


def procesar_respuesta(response: requests.Response, evento: EventoLogistico) -> bool:
    if response.status_code == 200:
        print(f"[ÉXITO] Evento {evento.tracking_id} enviado a n8n")
        logger.info(
            "Webhook OK | tracking_id=%s | cliente=%s | evento=%s",
            evento.tracking_id, evento.cliente, evento.evento
        )
        return True

    try:
        detalle = response.json()
    except ValueError:
        detalle = response.text

    logger.error(
        "Respuesta no exitosa del webhook | status=%s | tracking_id=%s | detalle=%s",
        response.status_code, evento.tracking_id, detalle
    )
    return False


def simular_envio_webhook() -> bool:
    evento = generar_evento_logistico()

    try:
        response = enviar_evento_webhook(evento)
    except WebhookError as error:
        logger.error("Fallo al enviar webhook | tracking_id=%s | motivo=%s", evento.tracking_id, error)
        return False

    return procesar_respuesta(response, evento)


if __name__ == "__main__":
    exito = simular_envio_webhook()
    if not exito:
        raise SystemExit(1)