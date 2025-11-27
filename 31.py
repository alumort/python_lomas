'''Crear y llenar una lista con los números enteros del 50 al 200.
Declarar una función lambda que, usando MAP, cargue en otra lista, el cuadrado de cada
uno de los elementos de la primera lista.'''

lista = []
def cargarLista():
    for i in range (50, 201):
        lista.append(i)
        
    return lista
    
lista = cargarLista()

print("lista original: ", lista)

lista2 = list(map(lambda x : x ** 2, lista))

print("lista al cuadrado: ", lista2)