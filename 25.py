'''Crear una lista con 10 números enteros y mostrarlos por pantalla.
Luego reemplazar todos los números pares por la palabra PAR y volver a mostrar la lista
por pantalla.
'''
numeritos = []
def numeros():
    for i in range (10):
        print("ingresa un numero")
        numero = int(input())
        numeritos.append(numero)
    return numeritos

numeritos = numeros()
print("lista sin cambios: ", numeritos)

def cambiarPares():
    for i in range (10):
        if numeritos[i] % 2 == 0:
            numeritos[i] = "PAR"
    return numeritos

numeritos = cambiarPares()
print("lista cambiada: ", numeritos)
