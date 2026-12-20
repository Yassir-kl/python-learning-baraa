#Bucle anidado: tenemos un bucle dentro de otro bucle
# Bucle anidado con range
for x in range(3):  # outer loop (externo): 0, 1, 2
    for y in range(2):  # inner loop (interno): 0, 1, se repite por cada x
        print(f"({x}, {y})")  # (0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1)
        
# Tres bucles anidados: se pueden anidar todos los for que quieras
# El print va dentro del último for, para que se ejecute en cada combinación
for x in range(3):  # outer loop: 0, 1, 2
    for y in range(2):  # inner loop: 0, 1
        for z in range(2):  # tercer nivel: 0, 1
            print(f"({x}, {y}, {z})")  # (0, 0, 0) ... (2, 1, 1) → 12 combinaciones
            
# ¿Por qué necesitamos bucles anidados?
# - Tablas (filas × columnas): recorrer cada celda de una tabla o un Excel
# - Combinaciones: probar todas las parejas posibles (ej. cada producto con cada tienda)
# - Comparar elementos entre sí: por ejemplo, buscar duplicados

# PRIMER CASO DE USO
# 1. Crossing Data: combinar cada elemento de una lista con cada elemento de otra
# Ejemplo real: todas las variantes de un producto (color × talla)
# 3 colores × 3 tallas = 9 combinaciones
colors = ['red', 'blue', 'green']
sizes = ['L', 'M', 'S']

for color in colors:  # outer loop: cada color
    for size in sizes:  # inner loop: cada talla, por cada color
        print(f'{color} - Size {size}')  # red - Size L, red - Size M ... green - Size S
        
# SEGUNDO CASO DE USO (QUE ES EL MÁS IMPORTANTE)
# 2. Navigate Hierarchy: recorrer datos organizados por niveles (como un árbol)
# Ejemplo real: crear un informe por cada año → mes → día
# 2 años × 2 meses × 28 días = 112 informes
years = [2026, 2027]
months = ['Jan', 'Feb']
days = range(1, 29)  # del 1 al 28 (el 29 no se incluye)

for y in years:  # nivel 1: cada año
    for m in months:  # nivel 2: cada mes de ese año
        for d in days:  # nivel 3: cada día de ese mes
            print(f'report_{y}_{m}_{d}.csv')  # report_2026_Jan_1.csv ... report_2027_Feb_28.csv

# 3. El caso más común en datos: tablas → columnas → filas
# Una base de datos tiene varias tablas, cada tabla varias columnas y cada columna varias filas
# Con bucles anidados se recorre todo para limpiar, validar o revisar los datos
# Caso real: revisar valores nulos (NULL) en varias tablas y columnas
# En vez de escribir una consulta SQL por cada tabla y columna, los for las generan
# 4 tablas × 2 columnas = 8 consultas
tables = ['customers', 'orders', 'products', 'prices']
columns = ['id', 'create_date']

for t in tables:  # outer loop: cada tabla
    for c in columns:  # inner loop: cada columna de esa tabla
        print(f'SELECT count(*) FROM {t} WHERE {c} IS NULL;')
        # SELECT count(*) FROM customers WHERE id IS NULL;
        # SELECT count(*) FROM customers WHERE create_date IS NULL; ...