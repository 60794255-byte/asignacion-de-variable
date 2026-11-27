numbers = [10, 5, 7, 2, 1]
numero1 = 10
numero2 = 5
numero3 = 7
numero4 = 2
numero5 = 1
#INDEXACIÓN DE LISTAS
numeros = [10, 5, 7, 2, 1]
print("Contenido de la lista: ", numeros)
print(numeros[2])
numeros[0] = 111
print("Contenido de la lista:", numeros)

numeros[1] = numeros[4]  
print("Nuevo contenido de la lista:", numeros)  
numeros[1] = numeros[4]  
print("Contenido de la lista con intercambio:", numeros) 

print("\nLongitud de la lista:", len(numeros)) 
#Eliminando elementos de una lista
print(numeros)
del numeros [1]
print(len(numeros))
print(numeros)
print(numeros[1])

# #No puedes acceder a un elemento que no existe
# print(numeros([4]))
# numeros [4] = 1

#Los indices negativos son legales
print(numeros)
print("Valor del indice -1 (el ultimos de la lista)", numeros[-1])

lista_sombrero = [1, 2, 3, 4, 5]
lista_sombrero[2] = int(input("Ingrese un número: "))

del lista_sombrero[-1]

print(lista_sombrero)

print("Longitud de la lista:", len(lista_sombrero))