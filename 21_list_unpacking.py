# Forma larga (sin unpacking): sacar cada elemento con indexing, uno por uno
person = ['Maria', 29, 'Data Engineer', 'Spain']
name = person[0]
age = person[1]
role = person[2]
country = person[3]

# Unpacking: guardar cada elemento en su variable, en una sola línea
# REGLA: el orden de las variables debe coincidir con el orden de los valores
person = ['Maria', 29, 'Data Engineer', 'Spain']
name, age, role, country = person
print(name)  # Maria
print(age)  # 29
print(role)  # Data Engineer
print(country)  # Spain

# Asterisco *: agrupa "el resto" de los valores en una lista
person = ['Maria', 29, 'Data Engineer', 'Spain']
name, *details, country = person
print(name)  # Maria → el primero
print(details)  # [29, 'Data Engineer'] → todo lo del medio, en una lista
print(country)  # Spain → el último

# Con *, puedes agregar valores a la lista sin cambiar las variables
person = ['Maria', 29, 'Data Engineer', 'city', 'Spain']
name, *details, country = person
print(name)  # Maria
print(details)  # [29, 'Data Engineer', 'city'] → ahora tiene 3 elementos
print(country)  # Spain

# Cuidado: si agregas un valor al inicio, cambian las posiciones
person = [1, 'Maria', 29, 'Data Engineer', 'city', 'Spain']
name, *details, country = person
print(name)  # 1 → ¡mal! ahora name recibe el 1, no 'Maria'
print(details)  # ['Maria', 29, 'Data Engineer', 'city']
print(country)  # Spain

# * al final: el primero va a su variable y todo lo demás ("el resto") a la lista
# Útil cuando solo te interesa un dato (name) y el resto lo dejas agrupado
person = ['Maria', 29, 'Data Engineer', 'city', 'Spain']
name, *details = person
print(name)  # Maria
print(details)  # [29, 'Data Engineer', 'city', 'Spain']

# * al inicio: el último va a su variable y todo lo anterior a la lista
# El orden importa: Python asigna por posición, no por el nombre de la variable
# El * ayuda con la cantidad de valores, pero el orden lo tienes que respetar tú
person = ['Maria', 29, 'Data Engineer', 'city', 'Spain']
*details, country = person
print(details)  # ['Maria', 29, 'Data Engineer', 'city']
print(country)  # Spain

# * al inicio con 2 variables al final: separas los 2 últimos valores
person = ['Maria', 29, 'Data Engineer', 'city', 'Spain']
*details, city, country = person
print(details)  # ['Maria', 29, 'Data Engineer']
print(city)  # city
print(country)  # Spain

# REGLAS
# sin *, la cantidad de variables debe ser igual a la cantidad de valores
# Ni más ni menos, si no da error:
# - Faltan valores → ValueError: not enough values to unpack
# - Sobran valores → ValueError: too many values to unpack
# Si no sobra nada, la variable con * recibe una lista vacía (no da error)
numbers = [1]
first, *rest = numbers
print(first)  # 1
print(rest)  # [] → no quedó nada para el resto

# Unpacking también funciona con strings (cualquier secuencia)
text = 'Hi'
first, *rest = text
print(first)  # H → un string (la primera letra)
print(rest)  # ['i'] → el * siempre devuelve una lista, aunque venga de un string

# Guion bajo _: ocupa el lugar de un valor que no necesitas (lo ignoras)
person = ['Maria', 29, 'Spain']
name, _, country = person
print(name)  # Maria
print(country)  # Spain

# Puedes usar _ varias veces para ignorar valores en distintas posiciones
person = ['Maria', 29, 'Data Engineer', 'Spain']
name, _, role, _ = person
print(name)  # Maria
print(role)  # Data Engineer

# *_ con person: te quedas con el nombre y el país, e ignoras lo del medio
person = ['Maria', 29, 'Data Engineer', 'Spain']
name, *_, country = person
print(name)  # Maria
print(country)  # Spain

# *_ al final: te quedas solo con el primero e ignoras todo lo demás
person = ['Maria', 29, 'Data Engineer', 'Spain']
name, *_ = person
print(name)  # Maria

# *_ al inicio: te quedas solo con el último e ignoras todo lo anterior
person = ['Maria', 29, 'Data Engineer', 'Spain']
*_, country = person
print(country)  # Spain

# Resumen: unpacking es sacar los datos de la lista (lo contrario de crearla)
# Sin *, la cantidad de variables debe ser igual a la de valores
# * guarda el resto en una nueva lista
# _ ignora valores que no necesitas