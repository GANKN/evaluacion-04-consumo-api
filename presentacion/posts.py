from negocio import posts
from presentacion.entradas import pedir_id, pedir_texto
from presentacion.submenu import ejecutar_submenu


def pedir_datos():
    return {
        "userId": pedir_id("ID del usuario"),
        "title": pedir_texto("Título"),
        "body": pedir_texto("Contenido"),
    }


def mostrar_menu():
    ejecutar_submenu("posts", "post", posts, pedir_datos)
