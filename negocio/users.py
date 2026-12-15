"""Operaciones de negocio para users."""

from auxiliares.urls import URL_USERS
from negocio.cliente_http import solicitar


def listar():
    return solicitar("GET", URL_USERS)


def obtener(identificador):
    return solicitar("GET", f"{URL_USERS}/{identificador}")


def crear(datos):
    return solicitar("POST", URL_USERS, datos)


def actualizar(identificador, datos):
    return solicitar("PUT", f"{URL_USERS}/{identificador}", {**datos, "id": identificador})


def eliminar(identificador):
    return solicitar("DELETE", f"{URL_USERS}/{identificador}")
