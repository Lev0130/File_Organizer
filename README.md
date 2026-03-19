# Organizador de carpetas

Pequeño script en Python que organiza archivos en una carpeta según su extensión.

## Funcionalidad

- Recorre todos los archivos en la carpeta especificada.
- Detecta la extensión de cada archivo (.pdf, .epub, etc.).
- Crea subcarpetas según la extensión (PDF, EPUB, etc.).
- Mueve cada archivo a su carpeta correspondiente.

## Aprendizajes

- Uso de `pathlib` para manejar rutas y archivos.
- Creación de carpetas con `.mkdir(exist_ok=True)`.
- Iteración de archivos con `iterdir()` y filtrado con `.is_file()`.
- Construcción de rutas y manejo de nombres de archivos.
- Uso de diccionarios para asociar archivos con extensiones.
- Movimiento de archivos con `.rename()`.

## Uso

1. Colocar el script en la carpeta principal donde están los archivos.
2. Ejecutar el script.
3. Los archivos se moverán a subcarpetas automáticamente.

## Posibles mejoras

- Convertir en una herramienta CLI con argumentos.
- Manejo de archivos duplicados.
- Añadir soporte para más extensiones de forma flexible.
