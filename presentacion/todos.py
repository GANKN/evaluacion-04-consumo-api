from negocio import todos
from presentacion.entradas import pedir_booleano, pedir_id, pedir_texto
from presentacion.submenu import ejecutar_submenu


def pedir_datos():
    return {
        "userId": pedir_id("ID del usuario"),
        "title": pedir_texto("Título"),
        "completed": pedir_booleano("¿Completada?"),
    }


def mostrar_menu():
    ejecutar_submenu("todos", "todo", todos, pedir_datos)
