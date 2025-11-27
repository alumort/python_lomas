# Si creamos tres listas. La primera contiene 4 números, la segunda contiene 5 letras y en la
# tercera le cargamos como elementos las dos listas anteriores.
# Cuántos elementos contendrá la tercera lista? Demostrar mediante un breve código

numeros = [1, 2, 3, 4]
letras = ["H", "O", "L", "I", "S"]

numtras = [numeros, letras]

print(numtras)
print("la cantidad de elementos de la combinacion de las listas de numeros y letras es:")
print(len(numtras))