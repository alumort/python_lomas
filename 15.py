#Pedir el ingreso de una palabra y mostrarla 10 veces por pantalla.
#Hacerlo de dos maneras, la primera sin usar un bucle o estructura de repetición, y la
#segunda usándolo.

print("ingresa una palabra")
palabra = input()

print("mostrando palabra con un bucle For... ")
for i in range (0, 9):
    print(palabra)

print("mostrando sin bucle ni repetición...")
print(palabra, palabra, palabra, palabra, palabra, palabra, palabra, palabra, palabra, palabra)