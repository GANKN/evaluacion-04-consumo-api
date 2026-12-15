from auxiliares.urls import MAX_USERS
from presentación.entradas import pedir_id, pedir_texto


def pedir_datos():
    return {
        "userId": pedir_id("ID del usuario", MAX_USERS),
        "title": pedir_texto("Título"),
        "body": pedir_texto("Contenido"),
    }
