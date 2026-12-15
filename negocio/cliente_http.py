"""Envía solicitudes JSON y convierte los fallos en mensajes de la aplicación."""

import json
from dataclasses import dataclass
from http.client import HTTPException
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class ErrorAPI(Exception):
    """Error al comunicarse con JSONPlaceholder."""


@dataclass
class RespuestaAPI:
    codigo: int
    datos: object


def solicitar(metodo, url, datos=None):
    encabezados = {"Accept": "application/json"}
    cuerpo = None
    if datos is not None:
        encabezados["Content-Type"] = "application/json; charset=utf-8"
        cuerpo = json.dumps(datos, ensure_ascii=False).encode("utf-8")

    peticion = Request(url, data=cuerpo, headers=encabezados, method=metodo)
    try:
        with urlopen(peticion, timeout=15) as respuesta:
            codigo = respuesta.status
            contenido = respuesta.read()
    except HTTPError as error:
        mensaje = "No se encontró el recurso" if error.code == 404 else error.reason
        raise ErrorAPI(f"HTTP {error.code}. {mensaje}.") from error
    except (TimeoutError, URLError, OSError, HTTPException) as error:
        raise ErrorAPI("No se pudo conectar con JSONPlaceholder. Revisa tu conexión.") from error

    if not 200 <= codigo < 300:
        raise ErrorAPI(f"La API devolvió HTTP {codigo}.")

    try:
        resultado = json.loads(contenido) if contenido.strip() else None
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise ErrorAPI(f"La API devolvió una respuesta JSON inválida (HTTP {codigo}).") from error

    return RespuestaAPI(codigo, resultado)
