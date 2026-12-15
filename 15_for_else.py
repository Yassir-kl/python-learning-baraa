# for normal: recorre todos los elementos
items = [1, 3, 4, 7]
for i in items:
    print(i)  # 1, 3, 4, 7

# for-else: el else se ejecuta al final, porque el for terminó sin break
items = [1, 3, 4, 7]
for i in items:
    print(i)  # 1, 3, 4, 7
else:
    print("Loop is completed")  # se ejecuta: no hubo break
    
# Sin else: el print va después del for y se ejecuta SIEMPRE
# Sin break, el else es inútil: da el mismo resultado que este print
items = [1, 3, 4, 7]
for i in items:
    print(i)  # 1, 3, 4, 7
print("Loop is completed")

# ¿Es totalmente inútil?
# El else solo tiene sentido si dentro del for hay un break
# for-else para buscar: el else avisa si NO se encontró nada
# Revisa si hay algún número par en la lista
items = [1, 3, 4, 7]
for i in items:
    if i % 2 == 0:  # ¿es par? (el resto al dividir entre 2 es 0)
        print("Even Nr. Found:", i)  # Even Nr. Found 4
        break  # encontró uno → se detiene y se salta el else
else:
    print("All numbers are odd")  # solo si recorrió todo sin encontrar un par
    
# Sin números pares: el break nunca se activa → el else sí se ejecuta
items = [1, 3, 5, 7]
for i in items:
    if i % 2 == 0:
        print("Even Nr. Found:", i)
        break
else:
    print("All numbers are odd")  # All numbers are odd
    
# Tarea: revisar si falta algún nombre en la lista (None)
names = ['Kamara', 'Tuba', None, 'Mounika']

for name in names:
    if name is None:  # para None se usa is, no ==
        print("Found a missing name")  # Found a missing name
        break  # encontró uno → se detiene y se salta el else
else:
    print("All names are available")  # solo si no falta ningún nombre

# Tarea: revisar si falta algún nombre (caso con la lista completa, sin None)
names = ['Kamara', 'Tuba', 'Maria', 'Mounika']

for name in names:
    if name is None:  # para None se usa is, no ==
        print("Found a missing name")  # no se ejecuta: ningún nombre es None
        break  # no se activa → el for termina solo
else:
    print("All names are available")  # se ejecuta: el for terminó sin break
    
# Tarea: revisar si todos los archivos son CSV
# not: el if busca el PROBLEMA → un archivo que NO termine en .csv
files = ['data1.csv',
         'report.pdf',
         'report2.csv']

for file in files:
    if not file.endswith('.csv'):  # ¿no es CSV?
        print(f'{file} is not a CSV')  # report.pdf is not a CSV
        break  # encontró uno → se detiene y se salta el else
else:
    print('All files are CSV')  # solo si todos terminan en .csv

# Tarea: revisar si todos los archivos son CSV (caso con todos los archivos CSV)
# not: el if busca el PROBLEMA → un archivo que NO termine en .csv
files = ['data1.csv',
         'report.csv',
         'report2.csv']

for file in files:
    if not file.endswith('.csv'):  # ¿no es CSV?
        print(f'{file} is not a CSV')  # no se ejecuta: todos son CSV
        break  # no se activa → el for termina solo
else:
    print('All files are CSV')  # se ejecuta: el for terminó sin break

# Con break: solo detecta el PRIMER archivo malo
# report.pdf y data2.txt no son CSV, pero el break corta al encontrar el primero
files = ['data1.csv',
         'report.pdf',
         'data2.txt',
         'report2.csv']

for file in files:
    if not file.endswith('.csv'):  # ¿no es CSV?
        print(f'{file} is not a CSV')  # report.pdf is not a CSV
        break  # se detiene aquí → data2.txt nunca se revisa
else:
    print('All files are CSV')  # no se ejecuta, porque hubo break

# Recordar:
# break + else → para saber si hay AL MENOS UNO malo
# continue     → para ver TODOS los malos (pero el else se ejecutaría siempre)

# continue + else: NO tiene sentido
# El for nunca se corta → el else se ejecuta SIEMPRE, aunque haya archivos malos
files = ['data1.csv',
         'report.pdf',
         'data2.txt',
         'report2.csv']

for file in files:
    if not file.endswith('.csv'):
        print(f'{file} is not a CSV')  # report.pdf, data2.txt
        continue  # no hace nada: es lo último del for
else:
    print('All files are CSV')  # X se ejecuta igual, y es falso

# Recordar: el else del for solo tiene sentido con break

# Solución del profe: la pregunta es "¿todos son CSV?"
# Basta con encontrar UNO malo para responder que no → break + else
files = ['data1.csv',
         'report.pdf',
         'data2.txt',
         'report2.csv']

for file in files:
    if not file.endswith('.csv'):  # ¿no es CSV?
        print('Not all files are CSV')  # Not all files are CSV
        break  # ya sabemos la respuesta → no hace falta revisar más
else:
    print('All files are CSV')  # solo si ninguno falló
    
# Python challenge
# Challenge: revisar si algún nombre de archivo se repite
# Si hay uno repetido → "Duplicate found"
# Si no → "All files are unique"
file_list = [
    'report.csv',
    'data.xlsx',
    'summary.docx',
    'report.csv',
    'data.csv'
]

for file in file_list:
    if file_list.count(file) > 1:  # ¿este archivo aparece más de una vez?
        print("Duplicate found")  # Duplicate found
        break  # ya encontró un duplicado → no hace falta revisar más
else:
    print("All files are unique")  # solo si ningún archivo se repite