from negocio import users
from presentacion.entradas import pedir_coordenada, pedir_correo, pedir_texto
from presentacion.submenu import ejecutar_submenu


def pedir_datos():
    nombre = pedir_texto("Nombre completo")
    usuario = pedir_texto("Nombre de usuario")
    correo = pedir_correo()
    telefono = pedir_texto("Teléfono")
    sitio_web = pedir_texto("Sitio web")

    print("Dirección")
    direccion = {
        "street": pedir_texto("Calle"),
        "suite": pedir_texto("Número, oficina o departamento"),
        "city": pedir_texto("Ciudad"),
        "zipcode": pedir_texto("Código postal"),
        "geo": {
            "lat": pedir_coordenada("Latitud", 90),
            "lng": pedir_coordenada("Longitud", 180),
        },
    }

    print("Empresa")
    empresa = {
        "name": pedir_texto("Nombre de la empresa"),
        "catchPhrase": pedir_texto("Eslogan"),
        "bs": pedir_texto("Actividad comercial"),
    }
    return {
        "name": nombre,
        "username": usuario,
        "email": correo,
        "phone": telefono,
        "website": sitio_web,
        "address": direccion,
        "company": empresa,
    }


def mostrar_menu():
    ejecutar_submenu("users", "user", users, pedir_datos)
