"""Operaciones de negocio para posts."""

from auxiliares.urls import URL_POSTS
from negocio.cliente_http import solicitar


def listar():
    return solicitar("GET", URL_POSTS)


def obtener(identificador):
    return solicitar("GET", f"{URL_POSTS}/{identificador}")


def crear(datos):
    return solicitar("POST", URL_POSTS, datos)


def actualizar(identificador, datos):
    return solicitar("PUT", f"{URL_POSTS}/{identificador}", {**datos, "id": identificador})


def eliminar(identificador):
    return solicitar("DELETE", f"{URL_POSTS}/{identificador}")
