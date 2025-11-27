#Escribir un programa que permita al usuario ingresar por teclado tantos números enteros
#como desee. Cuando no quiera ingresar más números, deberá ingresar el cero.
#A continuación, determinar cuál de los números ingresados es el mayor y cuál es el menor.
#Mostrar ambos por pantalla.

mayor = 0
menor = 0

print("ingrese un numero")
num = int(input())

while num != 0:
    if mayor == 0:
        mayor = num
    if num > mayor:
        mayor = num

    if menor == 0:
        menor = num
    if num < menor:
        menor = num
    print("ingrese un numero")
    num = int(input())

print("el menor es ", menor, " y el mayor es ", mayor)
