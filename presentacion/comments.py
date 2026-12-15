from negocio import comments
from presentacion.entradas import pedir_correo, pedir_id, pedir_texto
from presentacion.submenu import ejecutar_submenu


def pedir_datos():
    return {
        "postId": pedir_id("ID del post"),
        "name": pedir_texto("Nombre del comentario"),
        "email": pedir_correo(),
        "body": pedir_texto("Contenido"),
    }


def mostrar_menu():
    ejecutar_submenu("comments", "comment", comments, pedir_datos)
