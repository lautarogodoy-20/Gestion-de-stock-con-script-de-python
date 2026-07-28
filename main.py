print("Bienvenido al programa de gestion de stock de respuesto")
print("Ingrese el producto que quiere buscar")

productos = [
    {"nombre": "Filtro de aceite", "precio": 8500, "cantidad": 10},
    {"nombre": "Filtro de aire", "precio": 7200, "cantidad": 8},
    {"nombre": "Bujía", "precio": 3200, "cantidad": 25},
    {"nombre": "Pastillas de freno", "precio": 12500, "cantidad": 6},
    {"nombre": "Disco de freno", "precio": 18400, "cantidad": 4},
    {"nombre": "Amortiguador", "precio": 25600, "cantidad": 3},
    {"nombre": "Batería", "precio": 45800, "cantidad": 5},
    {"nombre": "Correa de distribución", "precio": 9300, "cantidad": 7},
    {"nombre": "Bomba de agua", "precio": 14200, "cantidad": 4},
    {"nombre": "Termostato", "precio": 6100, "cantidad": 9},
    {"nombre": "Sensor de oxígeno", "precio": 21200, "cantidad": 3},
    {"nombre": "Bobina de encendido", "precio": 16700, "cantidad": 6},
    {"nombre": "Radiador", "precio": 38900, "cantidad": 2},
    {"nombre": "Ventilador", "precio": 10400, "cantidad": 5},
    {"nombre": "Alternador", "precio": 43200, "cantidad": 2},
    {"nombre": "Motor de arranque", "precio": 39800, "cantidad": 3},
    {"nombre": "Limpiaparabrisas", "precio": 5400, "cantidad": 12},
    {"nombre": "Farola", "precio": 26700, "cantidad": 4},
    {"nombre": "Luz trasera", "precio": 15300, "cantidad": 6},
    {"nombre": "Intermitente", "precio": 4200, "cantidad": 10},
    {"nombre": "Espejo retrovisor", "precio": 18900, "cantidad": 5},
    {"nombre": "Parabrisas", "precio": 67200, "cantidad": 1},
    {"nombre": "Luneta", "precio": 34800, "cantidad": 2},
    {"nombre": "Manivela", "precio": 2800, "cantidad": 15},
    {"nombre": "Cerradura de puerta", "precio": 9200, "cantidad": 8},
    {"nombre": "Bisagra", "precio": 3600, "cantidad": 12},
    {"nombre": "Tapa depósito combustible", "precio": 5600, "cantidad": 7},
    {"nombre": "Manguera refrigerante", "precio": 7800, "cantidad": 9},
    {"nombre": "Correa accesorios", "precio": 6900, "cantidad": 11},
    {"nombre": "Tensador", "precio": 11300, "cantidad": 6},
    {"nombre": "Polea", "precio": 8400, "cantidad": 10},
    {"nombre": "Junta culata", "precio": 15600, "cantidad": 4},
    {"nombre": "Empaque tapa válvulas", "precio": 4900, "cantidad": 8},
    {"nombre": "Retén cigüeñal", "precio": 6200, "cantidad": 7},
    {"nombre": "Sonda lambda", "precio": 23100, "cantidad": 3},
    {"nombre": "Válvula EGR", "precio": 27800, "cantidad": 2},
    {"nombre": "Filtro combustible", "precio": 9600, "cantidad": 6},
    {"nombre": "Filtro habitáculo", "precio": 6700, "cantidad": 10},
    {"nombre": "Líquido frenos", "precio": 4200, "cantidad": 15},
    {"nombre": "Líquido refrigerante", "precio": 5100, "cantidad": 12},
    {"nombre": "Aceite motor", "precio": 13400, "cantidad": 8},
    {"nombre": "Aceite transmisión", "precio": 18900, "cantidad": 4},
    {"nombre": "Grasa multiuso", "precio": 3200, "cantidad": 20},
    {"nombre": "Anticongelante", "precio": 5600, "cantidad": 14},
    {"nombre": "Líquido dirección asistida", "precio": 7300, "cantidad": 9},
    {"nombre": "Bulbo temperatura", "precio": 2800, "cantidad": 18},
    {"nombre": "Bulbo presión aceite", "precio": 3400, "cantidad": 15},
    {"nombre": "Relé", "precio": 2400, "cantidad": 22},
    {"nombre": "Fusible", "precio": 800, "cantidad": 50},
    {"nombre": "Interruptor luz freno", "precio": 3700, "cantidad": 13}
]
# Bucle principal: se repite hasta que el usuario escriba "salir"
while True:
    # Pedimos el respuesto al usuario
    busqueda = input("\n¿Qué repuesto buscar? (escribe 'salir' para terminar) ").strip().lower()
    
    # Si el usuario escribe "salir", rompemos el bucle
    if busqueda == "salir":
        print("¡Hasta luego!")
        break
    
    # Variable para saber si encontramos el producto
    encontrado = False
    
    # Recorremos cada producto en la lista
    for producto in productos:
        # Comparamos el nombre del respuesto (en minúsculas) con la búsqueda
        if producto["nombre"].lower() == busqueda:
            # Mostramos la información en líneas separadas (más legible)
            print("\n--- Producto encontrado ---")
            print(f"Nombre:   {producto['nombre']}")
            print(f"Precio:   ${producto['precio']}")
            print(f"Stock:    {producto['cantidad']} unidades")
            print("----------------------------")

            encontrado = True
            break  # Salimos del bucle porque ya encontramos el producto
    
    # Después del bucle, si no se encontró, mostramos el mensaje UNA SOLA VEZ
    if not encontrado:
        print("\n❌ No se tiene ese repuesto!!")