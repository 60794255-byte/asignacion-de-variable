my_list = [10, 8, 6, 4, 2]
new_list = my_list[:3]      #Se crea la lista new_list y toma valores de
                            #la anterior lista my_list: Unica,emte desde el indice 
                            # 0 hasta el 3-1 esto detallada en la rebanada my_list [:3] 
                            # por ello el resultado sera 10,8,6

print(new_list)
#REBANADA SIN FINAL (End)
my_list = [10, 8, 6, 4, 2]
new_list = my_list[1:3]     #Se crea la lista new_list y toma valores de
                            # la anterior lista my_list : Los valores seran desde el indice 
                            #3 hasta la longitud de la lista (5) por ello el resultado 
                            # será [4,2]
print(new_list)

#MAS SOBRE LA INSTRUCCION
my_list = [10, 8, 6, 4, 2]
del my_list[1:3]     #Con la instruccion del y rebanada se eliminara 
                            #los indices 1 y 3-1 (2), dando como 
                            # resultado [8,6]
print(new_list)

#Eliminar todos los elelmentos a la vez
my_list = [10, 8, 6, 4, 2]
del my_list[:]          #Con la rebanada vacia se eliminaran todos los elementos
print(new_list)

#Eliminacion de una lista
my_list = [10, 8, 6, 4, 2]
del my_list[:]              #Elimina la lista
print(my_list)              #Muestra la lista pero sale error por que ya no existe la lista

# Los operadores in y not in
my_list = [0, 3, 12, 8, 2]

print(5 in my_list)            #Verifica si el elemento 5 esta almacenada
print(5 not in my_list)        #Verifica si el elemento no esta en la lista
print(12 in my_list)           #Verifica si el elemento 12 esta almacenado

# PROGRAMA SIMPLE CON LISTA
my_list = [17, 3, 11, 5, 1, 9, 7, 15, 13]
largest = my_list[0]                        # Se declara la variable Largest 
                                            # Y tendra como valor el indice 0 de la lista
                                            # en este caso valdra 12 

for i in my_list:                           # Se crea un recorrido desde el indice 1 hasta 
                                            # el ultimo..
    if i > largest:                         #Si i =3 es mayor a Largest
        largest = i                         # Cuando es verdadero a supuesto_mayor
                                            # Cuando sea flaso seguiria con el bucle

print(largest)

# LAB PRACTICA
my_list = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]
new_list = []

for number in my_list:
    if number not in new_list:
        new_list.append(number)

print("La lista con elementos únicos:")
print(new_list)
