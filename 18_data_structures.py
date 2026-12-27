# Estructura de datos: forma de organizar y guardar datos para usarlos de manera eficiente
# Sirven para guardar MUCHOS valores juntos, no solo uno como las variables normales
# Forma mala: una variable por cada valor
cost1 = 10
cost2 = 15
cost3 = 20
cost4 = 25
cost5 = 30
total_cost = cost1 + cost2 + cost3 + cost4 + cost5
print(total_cost)  # 100

# Forma buena: todos los valores en una lista (estructura de datos)
# Y si llega uno nuevo, solo lo agregas a la lista.
costs = [10, 15, 20, 25, 30]
total_cost = sum(costs)  # sum() suma todos los elementos de la lista
print(total_cost)  # 100

# Las 4 estructuras de datos de Python:
# list  [ ] → corchetes. La más común, se puede modificar
# tuple ( ) → paréntesis. No se puede modificar
# set   { } → llaves. No permite valores repetidos
# dict  { } → llaves, con pares clave: valor (como una fila de una tabla)
#             Fundamental para analistas de datos: APIs, JSON y pandas lo usan


# Función vs método en listas:
# len(costs)        → devuelve un resultado (3) y NO cambia la lista
# costs.remove(10)  → cambia la lista original y NO devuelve nada (None)

# List comprehensions: for + if + transformación en una sola línea (se ve más adelante)