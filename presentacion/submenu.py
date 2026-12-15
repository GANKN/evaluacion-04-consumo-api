"""Agrupa el flujo de consola común a los seis recursos."""

import json

from negocio.cliente_http import ErrorAPI
from presentacion.entradas import pedir_id, pedir_opcion


def mostrar_lista(respuesta):
    registros = respuesta.datos
    if not registros:
        print("No se encontraron registros.")
        return

    for registro in registros:
        print(json.dumps(registro, ensure_ascii=False))
    print(f"Total de registros: {len(registros)}")


def mostrar_registro(respuesta):
    if respuesta.datos is not None:
        print(json.dumps(respuesta.datos, indent=2, ensure_ascii=False))


def ejecutar_submenu(plural, singular, operaciones, pedir_datos):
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
                mostrar_registro(operaciones.obtener(pedir_id()))
            elif opcion == 3:
                respuesta = operaciones.crear(pedir_datos())
                print(f"Creación simulada correctamente (HTTP {respuesta.codigo}).")
                mostrar_registro(respuesta)
            elif opcion == 4:
                identificador = pedir_id()
                respuesta = operaciones.actualizar(identificador, pedir_datos())
                print(f"Actualización simulada correctamente (HTTP {respuesta.codigo}).")
                mostrar_registro(respuesta)
            elif opcion == 5:
                identificador = pedir_id()
                respuesta = operaciones.eliminar(identificador)
                print(f"Eliminación simulada para el ID {identificador} (HTTP {respuesta.codigo}).")
            else:
                return
        except ErrorAPI as error:
            print(f"No se pudo completar la operación. {error}")
