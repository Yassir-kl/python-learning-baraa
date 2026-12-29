# Access & Read: leer los elementos de una lista
# Se llama lst (no list) para no pisar la función list()
lst = ['a', 'b', 'c', 'd']
print(lst)  # ['a', 'b', 'c', 'd'] → imprime la lista completa

# Indexing: sacar un solo elemento por su posición
#  índice positivo:   0    1    2    3
#  índice negativo:  -4   -3   -2   -1
lst = ['a', 'b', 'c', 'd']
print(lst[0])  # a → primer elemento (se empieza a contar desde 0)
print(lst[-1])  # d → último elemento
print(lst[-2])  # c → penúltimo elemento

# Indexing en una matriz: matrix[fila][columna]
matrix = [
    ['a', 'b', 'c'],  # Row 0
    ['d', 'e', 'f'],  # Row 1
    ['g', 'h', 'i']  # Row 2
]
print(matrix)  # [['a', 'b', 'c'], ['d', 'e', 'f'], ['g', 'h', 'i']]
# Un solo corchete: saca la fila completa (una lista)
print(matrix[2])  # ['g', 'h', 'i'] → Row 2
# -1 saca siempre la última fila, sin importar cuántas filas tenga la matriz
print(matrix[-1])  # ['g', 'h', 'i']
# Dos corchetes: [fila][columna] → saca un solo elemento
print(matrix[-1][2])  # i → última fila, columna 2
print(matrix[-1][-1])  # i → última fila, última columna
print(matrix[0][0])  # a → primera fila y primera columna (el primer elemento)
print(matrix[1][1])  # e → fila 1, columna 1 (en esta matriz 3x3 es el centro)

# Slicing: sacar un pedazo de la lista → lst[inicio:fin]
# El inicio se incluye y el fin NO (igual que en range y en strings)
# Si no pones inicio, empieza en 0; si no pones fin, llega hasta el final
# Siempre devuelve una lista (por eso sale con corchetes)
print(lst[:2])  # ['a', 'b'] → desde el inicio hasta la posición 2 (sin incluirla)
print(lst[2:])  # ['c', 'd'] → desde la posición 2 hasta el final
print(lst[:])  # ['a', 'b', 'c', 'd'] → sin inicio ni fin: la lista completa (una copia)

# Slicing en matriz: con un corchete, corta filas
print(matrix[:2])  # [['a', 'b', 'c'], ['d', 'e', 'f']] → las primeras 2 filas (0 y 1)
print(matrix[1:])  # [['d', 'e', 'f'], ['g', 'h', 'i']] → desde la fila 1 hasta el final

# Primero eliges la fila, luego cortas dentro de ella
print(matrix[2][:2])  # ['g', 'h'] → fila 2, primeras 2 columnas