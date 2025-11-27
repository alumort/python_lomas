'''luego muestre los dos números que más se repiten.
En caso de haber dos o más números con la misma cantidad de apariciones, mostrarlos a
todos. Por ejemplo, el número más repetido es el 5, mostramos el 5, pero en segundo lugar
aparecen los números 2 y 4 con la misma cantidad de repeticiones, mostrarlos a ambos,
además de mostrar el 5'''

import random
from collections import Counter

numeros_random = []
for i in range (20):
    random_integer = random.randint(1, 5)
    numeros_random.append(random_integer)

contador = Counter(numeros_random)
max_repeticiones = max(contador.values())
numeros_mas_repetidos = [num for num, rep in contador.items() if rep == max_repeticiones]

print("Lista de números generados:", numeros_random)
print("Los números más repetidos son:", numeros_mas_repetidos)
print("Cantidad de repeticiones:", max_repeticiones)
