# Break
# Ejemplo real: lista de nombres con un dato vacío ('')
# Sin break, el for muestra todos, incluido el vacío
names = ['john', 'maria', '', 'kumar']
for name in names:
    print(f'Name = {name}')  # john, maria, (vacío), kumar
    
# break dentro del if: el bucle se detiene SOLO al encontrar un nombre vacío
# break: detiene el bucle al encontrar un nombre vacío
# Lo que viene después (kumar) ya no se procesa
names = ['john', 'maria', '', 'kumar']
for name in names:
    if name == '':  # ¿el nombre está vacío?
        print('Empty value detected!')
        break  # sale del for de inmediato
    print(f'Name = {name}')  # john, maria → luego se detiene
    
# Continue
# continue: se salta el nombre vacío, pero sigue con los demás
names = ['john', 'maria', '', 'kumar']
for name in names:
    if name == '':  # ¿el nombre está vacío?
        print('Empty value detected!')
        continue  # se salta esta vuelta y pasa al siguiente nombre
    print(f'Name = {name}')  # john, maria, Empty value detected!, kumar
    
# Pass: no hace nada, solo rellena un bloque vacío para que no dé error
# Se usa poco: sobre todo como marcador temporal mientras programas
# pass como marcador: el if queda listo para completarlo después
names = ['john', 'maria', '', 'kumar']
for name in names:
    if name == '':
        pass  # todo: manejar el valor vacío
    print(f'Name = {name}')  # john, maria, (vacío), kumar
    
# Después de decidirlo con el equipo: el pass se reemplaza por el código real
names = ['john', 'maria', '', 'kumar']
for name in names:
    if name == '':
        name = name.replace('', 'unknown')  # el nombre vacío se reemplaza por "unknown"
    print(f'Name = {name}')  # john, maria, unknown, kumar
    
# Tarea: mostrar solo los días laborables, saltándose el fin de semana
days = ['Mon', 'Sun', 'Wed', 'Tue']
for day in days:
    if day in ['Sat', 'Sun']:  # ¿es fin de semana?
        continue  # se salta este día y sigue con el siguiente
    print(f'Workday: {day}')  # Mon, Wed, Tue
    
# Tarea: mostrar solo los días laborables, saltándose el fin de semana
# Otra forma más agradable es crear una nueva variable para poner los fines de semana
days = ['Mon', 'Sun', 'Wed', 'Tue']
weekends = ['Sat', 'Sun']  # en una variable aparte, el if se lee más claro
for day in days:
    if day in weekends:  # ¿es fin de semana?
        continue  # se salta este día y sigue con el siguiente
    print(f'Workday: {day}')  # Mon, Wed, Tue
    
# Tarea 2: revisar correos y bloquear datos peligrosos antes de que entren al sistema
# 'DROP TABLE USERS;' no es un correo: es un comando SQL que borraría la tabla de usuarios
# Este ataque se llama SQL Injection: meter código SQL donde debería ir un dato normal
emails = [
    'data@gmail.com',
    'baraa@outlook.de',
    'DROP TABLE USERS;',
    'maria@gmail.com'
]

for email in emails:
    # if 'DROP' in email:  # ¿el correo contiene un comando SQL peligroso?
    # El ; cierra comandos en SQL y un correo real nunca lo tiene → es sospechoso
    if ';' in email:
        print('SQL Injection: Hacker Attack')
        break  # se usa break y no continue: ante un ataque, se detiene todo el proceso
    print(f'Processing Email: {email}')  # data@gmail.com, baraa@outlook.de → luego se detiene
    
# Resumen:
# break    → sale del bucle. Riesgo crítico (seguridad, costos, integridad)
# continue → salta una vuelta y sigue. Riesgo medio (filas malas, datos vacíos)
# pass     → no hace nada. Marcador mientras planificas (todo)