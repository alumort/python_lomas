'''Generar una lista con los números enteros del 1 al 100.
Declarar una función lambda que, usando REDUCE, me devuelva la sumatoria de todos
los elementos que integran la primera lista.'''

from functools import reduce

lista = []
def cargarLista ():
    for i in range(100):
        lista.append(i)
    
    return lista

lista = cargarLista()
print("lista original: ", lista)

lista2 = reduce(lambda x, y: x + y, lista)
print("lista con la sumatoria de todos los numeros: ", lista2) 