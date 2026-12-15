"""Operaciones de negocio para photos."""

from auxiliares.urls import URL_PHOTOS
from negocio.cliente_http import solicitar


def listar():
    return solicitar("GET", URL_PHOTOS)


def obtener(identificador):
    return solicitar("GET", f"{URL_PHOTOS}/{identificador}")


def crear(datos):
    return solicitar("POST", URL_PHOTOS, datos)


def actualizar(identificador, datos):
    return solicitar("PUT", f"{URL_PHOTOS}/{identificador}", {**datos, "id": identificador})


def eliminar(identificador):
    return solicitar("DELETE", f"{URL_PHOTOS}/{identificador}")
