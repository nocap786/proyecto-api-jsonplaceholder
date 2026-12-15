# Cliente de la API JSONPlaceholder

Aplicación de consola en Python con las operaciones CRUD de posts, comments,
albums, photos, todos y users sobre https://jsonplaceholder.typicode.com.

Reutiliza la organización por capas, los menús y las validaciones del sistema
de reservas de restaurante desarrollado anteriormente.

## Instalación y ejecución

    python -m pip install -r requirements.txt
    python main.py

## Estructura

    main.py            Punto de entrada
    auxiliares/        URLs, mensajes, opciones de menú y validaciones
    negocio/           Solicitudes HTTP y procesamiento de respuestas
    presentación/      Menús, ingreso de datos y resultados

## Validaciones

- Identificadores: no vacíos, numéricos y mayores que cero.
- Correos y URLs con formato válido.
- Respuestas 2xx como éxito; errores HTTP y de conexión con mensajes claros.

JSONPlaceholder es una API de prueba: POST, PUT y DELETE son simulados.
