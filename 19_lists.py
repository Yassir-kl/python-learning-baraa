# Create Lists
# Lista vacía: se crea sin elementos, para llenarla después
empty = []
print(empty)  # []
print(type(empty))  # <class 'list'>

# Lista con datos (en este caso, textos): van entre corchetes y separados por comas
letters = ['a', 'b', 'c']
print(letters)  # ['a', 'b', 'c']
print(type(letters))  # <class 'list'>

# Lista con números: sin comillas, porque son int
numbers = [1, 2, 3]
print(numbers)  # [1, 2, 3]
print(type(numbers))  # <class 'list'>

# Lista mezclada: puede guardar distintos tipos de datos a la vez (int, str, bool, None)
# Funciona porque por dentro la lista guarda direcciones que apuntan a cada valor
mixed = [1, 'a', True, None]
print(mixed)  # [1, 'a', True, None]
print(type(mixed))  # <class 'list'>

# Crear una lista a partir de datos existentes: list()
# list() vacío: otra forma de crear una lista vacía (igual que [])
empty = list()
print(empty)  # []

# list() con un texto: lo convierte en lista, separando letra por letra
letters = list('Python')
print(letters)  # ['P', 'y', 't', 'h', 'o', 'n']

# list() con range: convierte la secuencia de números en lista
numbers = list(range(5))
print(numbers)  # [0, 1, 2, 3, 4]

# Lista anidada: una lista que contiene otras listas
# Cada lista interna es una fila (row), como una tabla
matrix = [['a', 'b', 'c'], 
          ['d', 'e', 'f']]
print(matrix)  # [['a', 'b', 'c'], ['d', 'e', 'f']]
print(type(matrix))  # <class 'list'> → la de afuera también es una lista
# porque solo cuenta lo que hay directamente adentro de la lista de afuera, que son las 2 filas.
# No se cuenta a sí misma.
print(len(matrix))  # 2 → cuenta las filas

# Lista anidada mezclada: las filas pueden tener distinto tamaño y tipo de dato
mixed_matrix = [['a', 'b'],
                [1, 2, 3],
                [True]]
print(mixed_matrix)  # [['a', 'b'], [1, 2, 3], [True]]
print(type(mixed_matrix))  # <class 'list'>
print(len(mixed_matrix))  # 3 → cuenta las filas, aunque cada una tenga distinto tamaño

# Resumen: 4 formas de crear una lista
# 1. Lista vacía: [] o list() → para ir agregando datos después
# 2. Creación manual: ['a', 'b', 'c'] → escribes los datos tú mismo
# 3. Lista anidada (matrix): [['a', 'b'], ['c', 'd']] → listas dentro de listas
# 4. Por conversión: list('Python') → ['P', 'y', 't', 'h', 'o', 'n'] → a partir de datos existentes