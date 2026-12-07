#rebanadas poderosas en listas
list_1 = [1]            # Crea una lista con 5 elementos
list_2 = list_1[:]      # Se crea otra lista donde sus elementos
list_1[0] = 2           # serán el índice 1 y el índice 3 - 1 = 2
print(list_2)           # Se muestran el elementos de la lista


my_list = [10, 8, 6, 4, 2]
new_list = my_list[1:3]
print(new_list)


# Copiando la lista completa
list_1 = [1]
list_2 = list_1[:]
list_1[0] = 2
print(list_2)


list_1 = [1, 8, 4]
list_2 = list_1[:]  #se crea otra lista donde sus elementos serán el índice 1 y el índice 3 - 1 = 2
list_1[0] = 2
print(list_2)


# Copiando parte de la lista
my_list = [10, 8, 6, 4, 2]
new_list = my_list[1:3]
print(new_list)

my_list = [10, 8, 6, 4, 2] # Crea una lista con 5 elementos.
new_list = my_list[:3]     # Se crea otra lista con los elementos del índice 0 al índice 2
                           #seran el indice 1 y indice 3 - 1 = 2

print(new_list)           #se muestran los elementos de la lista