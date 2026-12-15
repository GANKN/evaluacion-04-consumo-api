"""Conecta el menú principal con las operaciones de cada recurso."""

from auxiliares import menus
from auxiliares.urls import (
    MAX_ALBUMS, MAX_COMMENTS, MAX_PHOTOS, MAX_POSTS, MAX_TODOS, MAX_USERS,
)
from negocio import (
    negocio_albums, negocio_comments, negocio_photos, negocio_posts, negocio_todos,
    negocio_users,
)
from presentación import (
    presentacion_albums, presentacion_comments, presentacion_photos, presentacion_posts,
    presentacion_todos, presentacion_users,
)
from presentación.entradas import pedir_opcion
from presentación.submenu import ejecutar_submenu


def menu_posts():
    ejecutar_submenu("posts", "post", negocio_posts, presentacion_posts.pedir_datos, MAX_POSTS)


def menu_comments():
    ejecutar_submenu(
        "comments", "comment", negocio_comments, presentacion_comments.pedir_datos,
        MAX_COMMENTS,
    )


def menu_albums():
    ejecutar_submenu(
        "albums", "album", negocio_albums, presentacion_albums.pedir_datos, MAX_ALBUMS,
    )


def menu_photos():
    ejecutar_submenu(
        "photos", "photo", negocio_photos, presentacion_photos.pedir_datos, MAX_PHOTOS,
    )


def menu_todos():
    ejecutar_submenu("todos", "todo", negocio_todos, presentacion_todos.pedir_datos, MAX_TODOS)


def menu_users():
    ejecutar_submenu("users", "user", negocio_users, presentacion_users.pedir_datos, MAX_USERS)


def menu_principal():
    submenus = {
        menus.POSTS: menu_posts,
        menus.COMMENTS: menu_comments,
        menus.ALBUMS: menu_albums,
        menus.PHOTOS: menu_photos,
        menus.TODOS: menu_todos,
        menus.USERS: menu_users,
    }
    while True:
        print("\nMenú principal")
        for numero, nombre in menus.NOMBRES.items():
            print(f"{numero}. {nombre}")
        print(f"{menus.SALIR}. Salir")
        opcion = pedir_opcion(menus.SALIR, max(submenus))
        if opcion == menus.SALIR:
            return
        submenus[opcion]()
