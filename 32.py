'''Generar una lista con los números enteros del 2000 al 3000.
Declarar una función lambda que, usando FILTER, genere una nueva lista solo con los
números primos dentro de la primera lista.
'''
lista = []
def cargarLista ():
    for i in range(2000, 3001):
        lista.append(i)
    
    return lista

lista = cargarLista()
print("lista original: ", lista)

lista2 = list(filter(lambda n: n > 1 and all(n % i != 0 for i in range(2, int(n**0.5) + 1)), lista))
print("lista solo con numeros primos: ", lista2)