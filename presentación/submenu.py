"""Agrupa el flujo de consola común a los seis recursos."""

import json

from prettytable import PrettyTable

from negocio.cliente_http import ErrorAPI
from presentación.entradas import pedir_id, pedir_opcion


def texto_celda(valor):
    if isinstance(valor, str):
        return valor
    return json.dumps(valor, ensure_ascii=False)


def mostrar_lista(respuesta):
    registros = respuesta.datos
    if registros == []:
        print("No se encontraron registros.")
        return

    if not isinstance(registros, list) or not all(isinstance(item, dict) for item in registros):
        raise ErrorAPI("La API devolvió un formato inesperado para el listado.")

    columnas = list(dict.fromkeys(campo for registro in registros for campo in registro))
    tabla = PrettyTable(columnas)
    tabla.align = "l"
    tabla.max_width = 32
    for registro in registros:
        tabla.add_row([texto_celda(registro[campo]) if campo in registro else "" for campo in columnas])
    print(tabla)
    print(f"Total de registros: {len(registros)}")


def mostrar_registro(respuesta):
    registro = respuesta.datos
    if not isinstance(registro, dict):
        raise ErrorAPI("La API devolvió un formato inesperado para el registro.")
    tabla = PrettyTable(["Campo", "Valor"])
    tabla.align = "l"
    tabla.max_width = 72
    for campo, valor in registro.items():
        tabla.add_row([campo, texto_celda(valor)])
    print(tabla)


def ejecutar_submenu(plural, singular, operaciones, pedir_datos, maximo):
    while True:
        print(f"\n{plural.upper()}")
        print(f"1. Consultar todos los {plural}")
        print(f"2. Consultar {singular} por ID")
        print(f"3. Crear {singular}")
        print(f"4. Actualizar {singular}")
        print(f"5. Eliminar {singular}")
        print("6. Regresar al menú principal")
        opcion = pedir_opcion(1, 6)

        try:
            if opcion == 1:
                mostrar_lista(operaciones.listar())
            elif opcion == 2:
                mostrar_registro(operaciones.obtener(pedir_id("ID del registro", maximo)))
            elif opcion == 3:
                respuesta = operaciones.crear(pedir_datos())
                print(f"Creación simulada correctamente (HTTP {respuesta.codigo}).")
                mostrar_registro(respuesta)
            elif opcion == 4:
                identificador = pedir_id("ID del registro", maximo)
                respuesta = operaciones.actualizar(identificador, pedir_datos())
                print(f"Actualización simulada correctamente (HTTP {respuesta.codigo}).")
                mostrar_registro(respuesta)
            elif opcion == 5:
                identificador = pedir_id("ID del registro", maximo)
                respuesta = operaciones.eliminar(identificador)
                print(f"Eliminación simulada para el ID {identificador} (HTTP {respuesta.codigo}).")
            else:
                return
        except ErrorAPI as error:
            print(f"No se pudo completar la operación. {error}")
