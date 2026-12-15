from auxiliares.urls import MAX_POSTS
from presentación.entradas import pedir_correo, pedir_id, pedir_texto


def pedir_datos():
    return {
        "postId": pedir_id("ID del post", MAX_POSTS),
        "name": pedir_texto("Nombre del comentario"),
        "email": pedir_correo(),
        "body": pedir_texto("Contenido"),
    }
