# Evaluación 04 · Consumo de API

Aplicación de consola en Python para consultar y operar los seis recursos de [JSONPlaceholder](https://jsonplaceholder.typicode.com/).

## Ejecución

Requiere Python 3.8 o posterior y conexión a internet para consultar la API. Usa la biblioteca estándar de Python.

```bash
python main.py
```

## Operaciones

El menú principal permite entrar a Posts, Comments, Albums, Photos, Todos o Users. Cada submenú ofrece cinco operaciones y una opción para volver.

| Opción | Acción | Solicitud |
| --- | --- | --- |
| 1 | Listar todos los registros | `GET /recurso` |
| 2 | Consultar por ID | `GET /recurso/{id}` |
| 3 | Crear | `POST /recurso` |
| 4 | Actualizar por ID | `PUT /recurso/{id}` |
| 5 | Eliminar por ID | `DELETE /recurso/{id}` |
| 6 | Regresar al menú principal | |

Para probar la consulta individual puedes ingresar el ID `1` en cualquiera de los recursos. Usa información de ejemplo al crear o actualizar. JSONPlaceholder simula las escrituras. Las respuestas de POST, PUT y DELETE informan el resultado de la solicitud, y una consulta posterior muestra los datos originales del servicio.

## Organización

- `auxiliares/urls.py` define la URL base y los endpoints.
- `negocio/` contiene un módulo por recurso y el cliente HTTP compartido.
- `presentacion/` contiene los submenús, los formularios de consola y la validación de entradas.
- `main.py` conecta los seis submenús.
