"""Punto de entrada de la aplicación de consola."""

from presentacion import albums, comments, photos, posts, todos, users
from presentacion.entradas import pedir_opcion


def main():
    recursos = (
        ("Posts", posts.mostrar_menu),
        ("Comments", comments.mostrar_menu),
        ("Albums", albums.mostrar_menu),
        ("Photos", photos.mostrar_menu),
        ("Todos", todos.mostrar_menu),
        ("Users", users.mostrar_menu),
    )
    try:
        while True:
            print("\nMenú principal")
            for numero, (nombre, _) in enumerate(recursos, start=1):
                print(f"{numero}. {nombre}")
            print("0. Salir")
            opcion = pedir_opcion(0, len(recursos))
            if opcion == 0:
                break
            recursos[opcion - 1][1]()
    except (EOFError, KeyboardInterrupt):
        print()
    print("Hasta luego.")


if __name__ == "__main__":
    main()
