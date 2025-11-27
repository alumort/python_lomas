''' Escribir un programa que pida ingresar un número entero mayor que cero por teclado.
Verificar si el número ingresado es múltiplo de 2, 3, 4, 5, 6, 7,8 o 9.
Armar una lista con los números encontrados (por ejemplo, si el número ingresado es
múltiplo de 3,6 y 7, armamos una lista que contenga estos tres números).
Mostrar la lista por pantalla, ordenada de mayor a menor.
En caso de que el número ingresado no sea múltiplo de estos números, mostrar por
pantalla el mensaje “No se encontraron divisores exactos” '''

print("ingrese un numero mayor a 0")
num = float(input())
if num == 0 or num > 0:
    while num <= 0:
        print("ese no es un numero mayor a 0. ingrese un numero mayor a 0")
        num = float(input())

divisores = []

if num % 2 == 0:
    divisores.append(2)
if num % 3 == 0:
    divisores.append(3)
if num % 4 == 0:
    divisores.append(4)
if num % 5 == 0:
    divisores.append(5)
if num % 6 == 0:
    divisores.append(6)
if num % 7 == 0:
    divisores.append(7)
if num % 8 == 0:
    divisores.append(8)
if num % 9 == 0:
    divisores.append(9)

if len(divisores) > 0:
    divisores.sort(reverse=True)
    print(divisores)
else:    
    print("ese numero no tiene divisores :c")

