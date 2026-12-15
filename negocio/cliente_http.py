"""Envía solicitudes JSON y convierte los fallos en mensajes de la aplicación."""

from dataclasses import dataclass

import requests


class ErrorAPI(Exception):
    """Error al comunicarse con JSONPlaceholder."""


@dataclass
class RespuestaAPI:
    codigo: int
    datos: object


def solicitar(metodo, url, datos=None):
    try:
        respuesta = requests.request(
            metodo, url, json=datos, headers={"Accept": "application/json"}, timeout=(5, 15),
        )
    except requests.exceptions.Timeout as error:
        raise ErrorAPI("JSONPlaceholder tardó demasiado en responder.") from error
    except requests.exceptions.RequestException as error:
        raise ErrorAPI("No se pudo conectar con JSONPlaceholder. Revisa tu conexión.") from error

    codigo = respuesta.status_code
    if codigo == 404:
        raise ErrorAPI("HTTP 404. No se encontró el registro solicitado.")
    if not 200 <= codigo < 300:
        raise ErrorAPI(f"JSONPlaceholder devolvió HTTP {codigo}.")

    try:
        resultado = respuesta.json() if respuesta.content.strip() else None
    except requests.exceptions.JSONDecodeError as error:
        raise ErrorAPI(f"La API devolvió una respuesta JSON inválida (HTTP {codigo}).") from error

    return RespuestaAPI(codigo, resultado)
