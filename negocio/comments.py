"""Operaciones de negocio para comments."""

from auxiliares.urls import URL_COMMENTS
from negocio.cliente_http import solicitar


def listar():
    return solicitar("GET", URL_COMMENTS)


def obtener(identificador):
    return solicitar("GET", f"{URL_COMMENTS}/{identificador}")


def crear(datos):
    return solicitar("POST", URL_COMMENTS, datos)


def actualizar(identificador, datos):
    return solicitar("PUT", f"{URL_COMMENTS}/{identificador}", {**datos, "id": identificador})


def eliminar(identificador):
    return solicitar("DELETE", f"{URL_COMMENTS}/{identificador}")
