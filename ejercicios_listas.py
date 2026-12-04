my_list = [10, 1, 8, 3, 5]  # Se crea la lista my_list con 5 elementos
total = 0                  # Se crea una variable total con el valor inicial de 0

for i in range(len(my_list)):  # Se hace un recorrido del 0 al 4 (5), indexando
                               # valores de la lista my_list (10, 1, 8, 3, 5)
    total += my_list[i]        # Se declara la variable total, sumando a la misma
                               # variale, el valor de 1 de la lista

print(total)                   # Se muestra el último valor de total


my_list = [10, 1, 8, 3, 5]
total = 0

for i in my_list:
    total += i

print(total)


# Intercambio de valor de dos variables

variable_1 = 10
variable_2 = 15

variable_1, variable_2 = variable_2, variable_1

print(variable_1, variable_2)


my_list = [10, 1, 8, 3, 5]

my_list[0], my_list[4] = my_list[4], my_list[0]
my_list[1], my_list[3] = my_list[3], my_list[1]

print(my_list)


my_list = (10, 1, 8, 3, 5, 9, 4, 2, 6, 7, 11)
length = len(my_list)

for i in range(length // 2):
    my_list[i], my_list[length - i - 1] = my_list[length - i - 1], my_list[i]

print(my_list)

# LAB BEATLES

# Paso 1: crear una lista vacía
beatles = []  # Crea la lista llamada beatles
print("Paso 1:", beatles)  # Muestra la lista vacía

# Paso 2: agregar a los tres primeros miembros
beatles.append("John Lennon")  # Agrega a John al final
beatles.append("Paul McCartney")  # Agrega a Paul al final
beatles.append("George Harrison")  # Agrega a George al final
print("Paso 2:", beatles)  # Muestra la lista con 3 miembros

# Paso 3: pedir al usuario los dos miembros siguientes
for i in range(2):  # Repite 2 veces
    nuevo_miembro = input("Agrega un miembro (Stu Sutcliffe / Pete Best): ")
    beatles.append(nuevo_miembro)  # Agrega el nombre ingresado

print("Paso 3:", beatles)  # Muestra la lista con 5 miembros

# Paso 4: eliminar a Stu Sutcliffe y Pete Best
del beatles[-1]  # Elimina el último elemento
del beatles[-1]  # Elimina el que ahora es último
print("Paso 4:", beatles)  # Muestra la lista con 3 miembros

# Paso 5: agregar a Ringo Starr al principio
beatles.insert(0, "Ringo Starr")  # Inserta a Ringo en la posición 0
print("Paso 5:", beatles)  # Muestra la lista final

print("Los fabulosos:", len(beatles))  # Muestra cuántos miembros hay: 4