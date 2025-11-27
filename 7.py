#Pedirle al usuario que ingrese dos números enteros por teclado y contar cuantos números
#pares hay entre ambos valores ingresados.

pares = 0
print("ingrese primer numero")
inicio = int(input())

print("ingrese ultimo numero")
final = int(input())

for i in range (inicio, final):
    if i % 2 == 0:
        pares = pares + 1

print("entre ", inicio, " y ", final, " hay: ", pares, " de numeros pares")