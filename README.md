# Gestión de stock con script de Python

Este proyecto consiste en un script de consola en Python que permite consultar el stock de repuestos de automóviles. Está diseñado para ser ejecutado en terminal y ofrece una interfaz sencilla para buscar productos por su nombre exacto.

## Descripción


El bucle se repite hasta que el usuario escribe la palabra `salir`, momento en el que el programa finaliza.

## Características

- **Lista de productos** con más de 50 repuestos de automóvil.
- **Búsqueda exacta** por nombre (ignorando mayúsculas/minúsculas).
- **Mensaje de error** cuando el producto no se encuentra.
- **Interfaz en español** (mensajes y nombres de los campos).
- **Código limpio y comentado** para facilitar su comprensión y modificación.

## Instalación y ejecución

### Requisitos
- Python 3.x instalado en el sistema.

### Pasos
1. Clona este repositorio o descarga el archivo `main.py`.
2. Abre una terminal o consola en la carpeta donde se encuentra el script.
3. Ejecuta el siguiente comando:
   ```bash
   python main.py
   ```

## Uso

Al ejecutar el programa, verás el mensaje de bienvenida y se te pedirá que ingreses el nombre de un repuesto.

```
Bienvenido al programa de gestion de stock de respuesto
¿Qué repuesto buscar? (escribe 'salir' para terminar)
```

- Escribe el nombre exacto del repuesto (por ejemplo, `Filtro de aceite`) y presiona Enter.
- Si el producto existe, se mostrará su precio y stock.
- Si no existe, se mostrará un mensaje de error.
- Para salir del programa, escribe `salir`.

### Ejemplo de ejecución

```
¿Qué repuesto buscar? (escribe 'salir' para terminar) Filtro de aceite

--- Producto encontrado ---
Nombre:   Filtro de aceite
Precio:   $8500
Stock:    10 unidades
----------------------------

¿Qué repuesto buscar? (escribe 'salir' para terminar) Bujía

--- Producto encontrado ---
Nombre:   Bujía
Precio:   $3200
Stock:    25 unidades
----------------------------

¿Qué repuesto buscar? (escribe 'salir' para terminar) filtro de aceite

--- Producto encontrado ---
Nombre:   Filtro de aceite
Precio:   $8500
Stock:    10 unidades
----------------------------

¿Qué repuesto buscar? (escribe 'salir' para terminar) Tornillo

❌ No se tiene ese repuesto!!

¿Qué repuesto buscar? (escribe 'salir' para terminar) salir
¡Hasta luego!
```

## Estructura del código

- **Lista `productos`**: contiene diccionarios con las claves `nombre`, `precio` y `cantidad`.
- **Bucle `while True`**: mantiene el programa en ejecución hasta que se ingresa `salir`.
- **Búsqueda**: recorre la lista y compara el nombre ingresado (en minúsculas) con cada nombre de producto (también en minúsculas).
- **Variable `encontrado`**: controla si se mostró o no la información para evitar mensajes duplicados.

## Mejoras futuras

- Permitir búsqueda por coincidencia parcial (no solo exacta).
- Agregar opción para listar todos los productos.
- Permitir actualizar el stock o el precio desde la consola.
- Almacenar los datos en un archivo (JSON, CSV) para persistencia.
- Ordenar los resultados por precio o stock.

## Autor

Creado por Lautaro Godoy para fines de aprendizaje y demostración.

Este proyecto es de código abierto y puede ser utilizado y modificado libremente.
