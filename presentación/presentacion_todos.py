from auxiliares.urls import MAX_USERS
from presentación.entradas import pedir_booleano, pedir_id, pedir_texto


def pedir_datos():
    return {
        "userId": pedir_id("ID del usuario", MAX_USERS),
        "title": pedir_texto("Título"),
        "completed": pedir_booleano("¿Completada?"),
    }
