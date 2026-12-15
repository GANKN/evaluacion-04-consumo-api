"""Operaciones de negocio para albums."""

from auxiliares.urls import URL_ALBUMS
from negocio.cliente_http import solicitar


def listar():
    return solicitar("GET", URL_ALBUMS)


def obtener(identificador):
    return solicitar("GET", f"{URL_ALBUMS}/{identificador}")


def crear(datos):
    return solicitar("POST", URL_ALBUMS, datos)


def actualizar(identificador, datos):
    return solicitar("PUT", f"{URL_ALBUMS}/{identificador}", {**datos, "id": identificador})


def eliminar(identificador):
    return solicitar("DELETE", f"{URL_ALBUMS}/{identificador}")
