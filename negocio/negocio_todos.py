"""Operaciones de negocio para todos."""

from auxiliares.urls import URL_TODOS
from negocio.cliente_http import solicitar


def listar():
    return solicitar("GET", URL_TODOS)


def obtener(identificador):
    return solicitar("GET", f"{URL_TODOS}/{identificador}")


def crear(datos):
    return solicitar("POST", URL_TODOS, datos)


def actualizar(identificador, datos):
    return solicitar("PUT", f"{URL_TODOS}/{identificador}", {**datos, "id": identificador})


def eliminar(identificador):
    return solicitar("DELETE", f"{URL_TODOS}/{identificador}")
