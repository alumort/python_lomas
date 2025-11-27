'''Escribir una función en Python para calcular el factorial de un número entero positivo.
Basarse en la siguiente definición:
El factorial de un número entero positivo n, se define como el producto de todos los
números enteros positivos menores o iguales a n.
El factorial de cero es 1.
Por ejemplo, el factorial de 4 será 4x3x2x1 = 24.
No utilizar ninguna función ni módulo matemático, solo lo visto en clase.
'''
def pedir_numero():
    print("Ingrese el número del que quiere saber factorial (debe ser positivo y entero)")
    num = int(input())
    while num < 0:
        print("No se permite número negativo. Ingrese otro número")
        num = int(input())
    return num

def factorial(num):
    if num == 0 or num == 1:
        resultado = 1
    else:
        resultado = 1
        for i in range(2, num + 1):
            resultado *= i
    print(f"El factorial de {num} es {resultado}")

num = pedir_numero()
factorial(num)