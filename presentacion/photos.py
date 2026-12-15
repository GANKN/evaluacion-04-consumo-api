from negocio import photos
from presentacion.entradas import pedir_id, pedir_texto, pedir_url
from presentacion.submenu import ejecutar_submenu


def pedir_datos():
    return {
        "albumId": pedir_id("ID del álbum"),
        "title": pedir_texto("Título"),
        "url": pedir_url("URL de la imagen"),
        "thumbnailUrl": pedir_url("URL de la miniatura"),
    }


def mostrar_menu():
    ejecutar_submenu("photos", "photo", photos, pedir_datos)
