# Evaluación 04 · Consumo de API

Aplicación de consola en Python para consultar y operar los seis recursos de [JSONPlaceholder](https://jsonplaceholder.typicode.com/).

## Ejecución

Requiere Python 3.10 o posterior y conexión a internet. Desde la raíz del proyecto, instala las dependencias e inicia el menú.

```bash
python -m pip install -r requirements.txt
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

- `auxiliares/urls.py` define la URL base, los endpoints y el rango de IDs de cada recurso. `auxiliares/menus.py` contiene las opciones del menú principal.
- `negocio/negocio_*.py` contiene cinco funciones por recurso. `negocio/cliente_http.py` envía las solicitudes con `requests` y comprueba las respuestas 2xx.
- `presentación/menu_api.py` conecta el menú principal con los seis submenús. Los módulos `presentacion_*.py` recogen los datos de cada recurso y `submenu.py` muestra los resultados con `prettytable`.
- `main.py` inicia la aplicación.
