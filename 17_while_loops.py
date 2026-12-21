# while: repite un bloque de código mientras la condición sea True
# for vs while?
# for   → sabes cuántas veces repetir (recorres una lista, texto o range)
# while → no sabes cuántas veces, depende de una condición
# while: la condición la defines tú (libertad)
# Riesgo: no sabes cuántas veces se repite → si la condición nunca es False, el bucle es infinito
# Si te pasa, detén el programa con Ctrl + C en la terminal

# Las 3 partes de un while con contador:
# La misma variable (count) se usa en las 3: se crea, se revisa y se actualiza
count = 1  # 1. Inicialización: valor inicial
while count <= 5:  # 2. Condición: sigue mientras sea True
    print(count)  # 1, 2, 3, 4, 5
    count += 1  # 3. Actualización: sin esto, el bucle sería infinito
# Al salir, count vale 6 (por eso count <= 5 dio False)

# El update decide de cuánto en cuánto avanza el contador
count = 1
while count <= 10:
    print(count)  # 1, 3, 5, 7, 9
    count += 2  # avanza de 2 en 2 (como el step de range)
# Al salir, count vale 11

# Tarea: seguir preguntando "Do you agree?" hasta que el usuario escriba "yes"
# Forma 1: while con condición
# Se revisa al inicio de cada vuelta, por eso answer necesita un valor antes del bucle
# while porque no sabemos cuántas veces va a responder
answer = ""  # 1. Inicialización: vacía, para que la condición sea True la primera vez
while answer != "yes":  # 2. Condición: sigue mientras la respuesta NO sea "yes"
    answer = input("Do you agree?(yes/no): ")  # 3. Actualización: el usuario escribe una nueva respuesta
print("Thank You")  # se ejecuta cuando por fin escribe "yes"

# Bucle infinito: while True sin break → nunca termina
# Si lo ejecutas, detenlo con Ctrl + C en la terminal
# while True:
#     print("I'm unstoppable!")

# Forma 2: while True + break
# Primero pregunta y después revisa → no hace falta inicializar answer
while True:
    answer = input("Do you agree? (yes/no): ")  # pregunta
    if answer == "yes":  # revisa: ¿escribió "yes"?
        break  # única salida del bucle
print("Thank You")  # se ejecuta cuando por fin escribe "yes"

# Challenge: máximo 3 intentos
# Si escribe "yes" → "Glad we're on the same page"; si no → "3 strikes. You're out!"
attempts = 0  # Inicialización: contador de intentos
while attempts < 3:  # Condición: máximo 3 vueltas
    answer = input("Do you agree? (yes/no): ")
    if answer == "yes":
        print("Glad we're on the same page")
        break  # escribió "yes" → sale y se salta el else
    attempts += 1  # Actualización: suma un intento
else:
    print("3 strikes. You're out!")  # solo si usó los 3 intentos sin escribir "yes"

# NOTAS 
# ¿Cuál usar?
# while condición → más seguro y fácil de leer. Para contadores y reintentos limitados (recomendado)
# while True      → más flexible, pero con riesgo de bucle infinito si olvidas el break
#                   Para esperas abiertas: base de datos, datos en tiempo real (stream), APIs
# for vs while:
# for   → recorre una secuencia fija, sabes cuántas vueltas da. Para procesar datos
#         Simple, claro y seguro, pero limitado
# while → repite mientras una condición sea True, no sabes cuántas vueltas da
#         Para esperar eventos externos (usuario, API). Flexible, pero más complejo y con riesgo