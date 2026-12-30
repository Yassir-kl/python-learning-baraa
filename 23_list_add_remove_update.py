# Modificar listas: agregar (add), quitar (remove) y actualizar (update)
# ... (código de append e insert)
# .append(): agrega un valor al final de la lista (la forma más fácil)
letters = ['a', 'b', 'c']
letters.append('x')
print(letters)  # ['a', 'b', 'c', 'x']
letters.append('y')
print(letters)  # ['a', 'b', 'c', 'd', 'y'] → cada nuevo valor va al final

# .insert(posición, valor): agrega un valor en una posición específica
letters = ['a', 'b', 'c']
letters.insert(0, 'x')  # ['x', 'a', 'b', 'c'] → la 'x' entra al inicio
letters.insert(3, 'y')  # ['x', 'a', 'b', 'y', 'c'] → la 'y' entra en la posición 3
print(letters)  # ['x', 'a', 'b', 'y', 'c']

# En una matriz, append e insert agregan filas completas (listas)
matrix = [
    ['a', 'b', 'c'],  # Row 0
    ['d', 'e', 'f'],  # Row 1
    ['g', 'h', 'i']  # Row 2
]
matrix.append(['x', 'y', 'z'])  # Agrega una fila al final
matrix.insert(0, ['a', 'a', 'a'])  # Agrega una fila al inicio
# Agregar un valor dentro de una fila: primero eliges la fila, luego append
matrix[1].append('x')  # La 'x' entra al final de la fila 1
# Insertar un valor dentro de una fila: fila 0, posición 0
matrix[0].insert(0, 'z')  # La 'z' entra al inicio de la fila 0
print(matrix)
# [['z', 'a', 'a', 'a'], ['a', 'b', 'c', 'x'], ['d', 'e', 'f'],
#  ['g', 'h', 'i'], ['x', 'y', 'z']]

# Resumen para agregar:
# .append(valor) → agrega al final
# .insert(posición, valor) → agrega en la posición que elijas

# Quitar elementos: para limpiar duplicados, datos malos o datos viejos
# ... (código de remove)
# .clear(): borra todos los elementos de una vez (la forma más drástica)
letters = ['a', 'b', 'c']
letters.clear()
print(letters)  # [] → la lista sigue existiendo, pero vacía

# .remove(valor): borra un valor específico (solo el primero que encuentra)
letters = ['a', 'b', 'a']
letters.remove('a')  # ['b', 'a'] → borra la primera 'a'
letters.remove('a')  # ['b'] → ahora borra la que quedaba
print(letters)  # ['b']

# .pop(): borra el último elemento de la lista
# Además devuelve el valor que borró, así que lo puedes guardar
letters = ['a', 'b', 'c']
removed = letters.pop()
print(letters)  # ['a', 'b'] → se fue la 'c'
print('Removed Item:', removed)  # Removed Item: c

# .pop(posición): borra el elemento de esa posición y lo devuelve
letters = ['a', 'b', 'c']
removed = letters.pop(0)
print(letters)  # ['b', 'c']
print('Removed Item:', removed)  # Removed Item: a

# En una matriz, remove borra una fila completa (hay que escribirla igual)
matrix = [
    ['a', 'b', 'c'],  # Row 0
    ['d', 'e', 'f'],  # Row 1
    ['g', 'h', 'i']  # Row 2
]
matrix.remove(['a', 'b', 'c'])
# pop() en una matriz: borra la última fila
matrix.pop()
print(matrix)  # [['d', 'e', 'f']]
# Borrar un valor dentro de una fila: primero eliges la fila, luego remove
matrix[1].remove('e')  # Fila 1, borra la 'e'
matrix[-1].pop(0)  # Última fila, borra el de la posición 0 (la 'g')
matrix[0].pop()  # Fila 0, borra el último (la 'c')
# matrix[0].pop(-1)  # Igual que pop(): borra el último (la 'c')
print(matrix)  # [['a', 'b'], ['d', 'f'], ['h', 'i']]

# Resumen para quitar:
# .clear() → borra todo
# .remove(valor) → borra por valor (el primero que encuentra)
# .pop(posición) → borra por posición y lo devuelve (por defecto, el último)

# Actualizar: lista[posición] = nuevo valor
letters = ['a', 'b', 'c']
letters[0] = 'x'  # Reemplaza la 'a' (posición 0) por 'x'
letters[1] = 'y'  # Reemplaza la 'b' (posición 1) por 'y'
print(letters)  # ['x', 'y', 'c']

# Error común: sin corchetes, reemplazas toda la variable y la lista se pierde
letters = 'z'
print(letters)  # z
print(type(letters))  # <class 'str'> → ya no es una lista, ahora es un string

# Actualizar una fila completa en una matriz: matrix[fila] = nueva lista
matrix = [
    ['a', 'b', 'c'],  # Row 0
    ['d', 'e', 'f'],  # Row 1
    ['g', 'h', 'i']  # Row 2
]
matrix[-1] = ['x', 'y', 'z']  # Reemplaza la última fila
print(matrix)  # [['a', 'b', 'c'], ['d', 'e', 'f'], ['x', 'y', 'z']]

# Actualizar un solo valor en una matriz: matrix[fila][columna] = nuevo valor
matrix[0][0] = '-'  # Primera fila, primera columna: la 'a'
matrix[1][1] = '-'  # Fila 1, columna 1: la 'e'
matrix[-1][-1] = '-'  # Última fila, última columna: la 'z'
print(matrix)  # [['-', 'b', 'c'], ['d', '-', 'f'], ['x', 'y', '-']]

# Resumen para actualizar:
# lista[posición] = nuevo valor → reemplaza un valor de la lista
# matrix[fila] = nueva lista → reemplaza una fila completa
# matrix[fila][columna] = nuevo valor → reemplaza un solo valor de la matriz
# Siempre con corchetes: sin ellos reemplazas toda la variable
