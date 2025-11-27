'''Escribir un programa que le pida al usuario que ingrese un número por teclado, lo eleve al
cubo y muestre el resultado por pantalla. El programa deberá seguir funcionando hasta
que el usuario ingrese el número cero'''

print("ingrese un numero")
numero = int(input())

while numero != 0 :
    cubo = numero ** 3
    print("el numero ", numero, " elevado al cubo es ", cubo)
    print("ingrese un numero")
    numero = int(input())

print("adiós! :3")