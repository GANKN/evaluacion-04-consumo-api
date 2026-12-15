from auxiliares.urls import MAX_ALBUMS
from presentación.entradas import pedir_id, pedir_texto, pedir_url


def pedir_datos():
    return {
        "albumId": pedir_id("ID del álbum", MAX_ALBUMS),
        "title": pedir_texto("Título"),
        "url": pedir_url("URL de la imagen"),
        "thumbnailUrl": pedir_url("URL de la miniatura"),
    }
