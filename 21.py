'''Escribir una función que al ser invocada, cargue una lista con 50 números al azar entre 1 y
10 y devuelva el número que mas veces se repite.'''

from random import randint

def cargar_lista ():
    lista = []
    for i in range (0, 49):
        num = randint(1, 10)
        lista.append(num)
    print(lista)
    return lista

lista = cargar_lista()
def numero_mas_repetido(lista):
    """Encuentra el número más repetido sin usar Counter"""
    if not lista:
        return None
    
    numero_max = None
    repeticiones_max = 0
    
    for num in set(lista): 
        repeticiones = lista.count(num)
        if repeticiones > repeticiones_max:
            repeticiones_max = repeticiones
            numero_max = num
    
    return numero_max, repeticiones_max

numero, repeticiones = numero_mas_repetido(lista)
print("numero mas repetido", numero)
print("cantidad de repeticiones: ", repeticiones)

