'''Escribir una función lambda que permita la generación de listas de números enteros en
base a dos números usados como argumento (desde/hasta).'''


desde = int(input("ingrese el primer numero(desde): "))
hasta = int(input("ingrese el segundo numero(hasta): "))

generadorRandom = lambda desde, hasta:  [i for i in range(desde, hasta + 1)]
print(generadorRandom(desde, hasta))
