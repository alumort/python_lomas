'''Escribir un programa que solicite al usuario el ingreso de un número entero, y muestre por
pantalla un triángulo rectángulo similar al siguiente:
*
**
***
****
*****'''

print("ingresa un numero entero")
num = int(input())
if num < 0:
    while num <0:
        print("ese no es un numero entero pendejo!! ingresa un numero entero")
        num = int(input())

for i in range(1, num + 1):
    print("*" * i)