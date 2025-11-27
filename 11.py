#Solicitar al usuario que ingrese tres valores numéricos por teclado.
#Mostrar por pantalla los valores ordenados de mayor a menor y de menor a mayor.
#Hacerlo de dos maneras, la primera sin usar listas y la segunda usando listas y sus
#métodos.

print("ingresa el primer numero")
numA = int(input())

print("ingresa el segundo numero")
numB = int(input())

print("ingresa el tercer numero")
numC = int(input())

valores = [numA, numB, numC]

print("ordenando mayor a menor sin listas...")

if numA > numB and numA > numC and numB > numC:
    print(numA, numB, numC)

if numA > numB and numA > numC and numC > numB:
    print(numA, numC, numB)

if numB > numC and numB > numA and numA > numC:
    print(numB, numA, numC)

if numB > numC and numB > numA and numC > numA:
    print(numB, numC, numA)

if numC > numA and numC > numB and numA > numB:
    print(numC, numA, numB)

if numC > numA and numC > numB and numB > numA:
    print(numC, numB, numA)

print("ordenando menor a mayor sin listas...")
if numA < numB and numA < numC and numB < numC:
    print(numA, numB, numC)

if numA < numB and numA < numC and numC < numB:
    print(numA, numC, numB)

if numB < numC and numB < numA and numA < numC:
    print(numB, numA, numC)

if numB < numC and numB < numA and numC < numA:
    print(numB, numC, numA)

if numC < numA and numC < numB and numA < numB:
    print(numC, numA, numB)

if numC < numA and numC < numB and numB < numA:
    print(numC, numB, numA)

print("ordenando menor a mayor con listas...")
valores.sort()
print(valores)


print("ordenando mayor a menor con listas...")
valores.sort(reverse=True)
print(valores)