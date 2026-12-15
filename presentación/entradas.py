"""Lee y valida los campos de la consola."""

import re
from urllib.parse import urlsplit


def pedir_texto(etiqueta):
    while True:
        valor = input(f"{etiqueta}: ").strip()
        if valor:
            return valor
        print("Este campo es obligatorio.")


def pedir_opcion(minimo, maximo):
    opciones = {str(numero): numero for numero in range(minimo, maximo + 1)}
    while True:
        valor = input("Opción: ").strip()
        if valor in opciones:
            return opciones[valor]
        print(f"Elige una opción entre {minimo} y {maximo}.")


def pedir_id(etiqueta, maximo):
    while True:
        valor = input(f"{etiqueta} (1 a {maximo}): ").strip()
        if valor.isascii() and valor.isdecimal():
            digitos = valor.lstrip("0")
            if digitos and len(digitos) <= len(str(maximo)) and (numero := int(digitos)) <= maximo:
                return numero
        print(f"Ingresa un número entero entre 1 y {maximo}.")


def pedir_correo():
    while True:
        correo = pedir_texto("Correo electrónico")
        if re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", correo):
            return correo
        print("Ingresa un correo válido. Ejemplo: persona@example.com.")


def pedir_url(etiqueta):
    while True:
        valor = pedir_texto(etiqueta)
        try:
            partes = urlsplit(valor)
            if partes.scheme in ("http", "https") and partes.hostname and not any(
                caracter.isspace() for caracter in valor
            ):
                return valor
        except ValueError:
            pass
        print("Ingresa una URL completa que comience con http:// o https://.")


def pedir_booleano(etiqueta):
    valores = {"s": True, "sí": True, "si": True, "n": False, "no": False}
    while True:
        valor = input(f"{etiqueta} (s/n): ").strip().lower()
        if valor in valores:
            return valores[valor]
        print("Responde con s o n.")


def pedir_coordenada(etiqueta, limite):
    while True:
        valor = pedir_texto(etiqueta).replace(",", ".")
        try:
            if -limite <= float(valor) <= limite:
                return valor
        except ValueError:
            pass
        print(f"Ingresa un número entre {-limite} y {limite}.")
