'''escribir un programa similar al del ejercicio 8, pero que muestre un triángulo similar al
siguiente
1
31
531
7531
97531'''
print("ingresa un numero entero")
num = int(input())
if num < 0:
    while num <0:
        print("ese no es un numero entero pendejo!! ingresa un numero entero")
        num = int(input())


for i in range(1, num + 1):
    fila = ""
    for j in range(i, 0, -1):
        fila += str(2 * j - 1)
    print(fila)