"""Punto de entrada de la aplicación de consola."""

from presentación.menu_api import menu_principal


def main():
    try:
        menu_principal()
    except (EOFError, KeyboardInterrupt):
        print()
    print("Hasta luego.")


if __name__ == "__main__":
    main()
