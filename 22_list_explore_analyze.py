# Explorar y analizar listas
# Funciones: max(), min(), sum(), len(), all(), any() → la lista va dentro
# Métodos: .count(), .index() → van con punto después de la lista
# Operadores: in, is, ==, > → van entre dos valores

# max(): devuelve el valor más alto de la lista
numbers = [1, 5, 2, 4, 3]
print("Max:", max(numbers))  # Max: 5

# min(): devuelve el valor más bajo de la lista
numbers = [1, 5, 2, 4, 3]
print("Min:", min(numbers))  # Min: 1

# sum(): suma todos los valores de la lista (solo funciona con números)
print("Sum:", sum(numbers))  # Sum: 15 → 1 + 5 + 2 + 4 + 3
# sum(['a', 'b']) → TypeError: no se pueden sumar textos

# len(): cuenta cuántos elementos tiene la lista
# Funciona con cualquier tipo de dato, porque solo cuenta, no opera con los valores
print("Length:", len(numbers))  # Length: 5

# all(): devuelve True si TODOS los valores son verdaderos (ninguno vacío ni 0)
print("All:", all(numbers))  # All: True → ninguno es 0
print("All:", all([1, 0, 2]))  # All: False → el 0 cuenta como falso
print("All:", all(['a', '', 'b']))  # All: False → el texto vacío '' cuenta como falso

# any(): devuelve True si AL MENOS UN valor es verdadero
print("Any:", any(numbers))  # Any: True → hay números distintos de 0
print("Any:", any([1, 0, 2]))  # Any: True → aunque haya un 0, el 1 y el 2 son verdaderos
print("Any:", any(['a', '', 'b']))  # Any: True → 'a' y 'b' no están vacíos
# La única manera de que any() dé False es que todos los valores sean falsos
print("Any:", any([0, 0, 0]))  # Any: False → ninguno es verdadero

# .count(): método que cuenta cuántas veces aparece un valor en la lista
print("Count:", numbers.count(5))  # Count: 1 → el 5 aparece una vez

# .index(): método que dice en qué posición aparece un valor (la primera vez)
print("Index:", numbers.index(5))  # Index: 1 → el 5 está en la posición 1

# Ejemplo para mostrar el método index (repito de nuevo la lista y agrego un 5)
numbers = [1, 5, 2, 5, 3]
print(numbers.index(5))  # 1 → la posición del primer 5 (el segundo, en la posición 3, lo ignora)

# in: operador que revisa si un valor existe en la lista (True o False)
numbers = [1, 5, 5, 4, 3]
print(4 in numbers)  # True → el 4 está en la lista
print(10 in numbers)  # False → el 10 no está
print(10 not in numbers)  # True → es verdad que el 10 NO está

# ==: compara si dos listas tienen el mismo contenido y en el mismo orden
list1 = [1, 2, 3]
list2 = [1, 2, 3]
print(list1 == list2)  # True → mismos valores, mismo orden

list1 = [1, 2, 3, 4]
list2 = [1, 2, 3]
print(list1 == list2)  # False → list1 tiene un elemento más (el 4)

# <, >: comparan elemento por elemento; el primer valor distinto decide
list1 = [1, 2, 3]
list2 = [5, 2, 3]
print(list1 < list2)  # True → en la posición 0, 1 < 5, y ahí se decide
print([1, 100] < [2, 0])  # True → 1 < 2 decide, aunque 100 sea más grande

# Vuelvo a asignar las variables con nuevas listas, para mostrar otro ejemplo
list1 = [5, 8, 3]
list2 = [5, 2, 3]
print(list1 < list2)  # False → 5 y 5 empatan; luego 8 < 2 es falso

# is: revisa si son el MISMO objeto en memoria (no si tienen el mismo contenido)
print(list1 == list2)  # True → mismo contenido
# Aunque tengan lo mismo adentro, cada lista tiene un id diferente en memoria
print(list1 is list2)  # False → son dos listas distintas en memoria