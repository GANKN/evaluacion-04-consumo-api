from negocio import albums
from presentacion.entradas import pedir_id, pedir_texto
from presentacion.submenu import ejecutar_submenu


def pedir_datos():
    return {
        "userId": pedir_id("ID del usuario"),
        "title": pedir_texto("Título"),
    }


def mostrar_menu():
    ejecutar_submenu("albums", "album", albums, pedir_datos)
