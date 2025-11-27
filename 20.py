'''Escribir una función para determinar si un número entero, ingresado por teclado es un
número primo.
Un número primo es aquel que solo tiene como divisores enteros (resto igual a cero) al
número 1 y a sí mismo, por ejemplo, el número 5.
'''

def primo ():
    print("ingrese un numero para ver si es primo")
    num = float(input())
    if num < 1:
        return False
    for i in range(2, int(num **0.5) + 1):
        if num % i == 0:
            return False
    else:
        return True
    
print(primo())