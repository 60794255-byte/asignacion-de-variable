numeros = [1,2,3,4,5] #Creacion de una lista
print(numeros)        #Mostrando lista
numeros.append(6)     #Agregando un nuevo elementoa la lista
print(numeros)
numeros.insert(2,2.5) #Insertando un nuevo elemento en el indice 2 el valor de 2.5
print(numeros)

#=============================#
numbers = [111, 7, 2, 1] # Creacion de lista con nombre numbers
print(len(numbers)) # Mostrando la longitud e la lista ( cantidad de elementos)
print(numbers) # Mostrar lista completa

###

numbers.append(4) #Agregando un nuevo elemento al final de la lista

print(len(numbers)) # Mostrando la longitud e la lista ( cantidad de elementos)
print(numbers)    # Mostrar lista completa

###

numbers.insert(0, 222) #Insertando un nuevo elemento a la posicion 0 el 222
print(len(numbers))  # Mostrando la longitud e la lista ( cantidad de elementos)
print(numbers)  # Mostrar lista completa

###
numbers.insert(1, 333)
#
my_list = [] # Creando una nueva lista vacio.
for i in range(5):  # Recorrido desde el 0 hasta el 4
    my_list.append(i+1) #Agrega un nuevo elemento mas 1 
print(my_list)   #Muestra la lista
