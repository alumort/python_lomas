print("ingrese la primera nota, debe ser entre 1 a 10")
nota1 = int(input())
if nota1 >1 or nota1 < 10:
    while nota1 < 1 or nota1 > 10:
        print("no es una nota valida, por favor ingrese una nota entre 1 a 10")
        nota1 = int(input())
print("ingrese la segunda nota, debe ser entre 1 a 10")
nota2 = int(input())
if nota2 >1 or nota2 < 10:
    while nota2 < 1 or nota2 > 10:
        print("no es una nota valida, por favor ingrese una nota entre 1 a 10")
        nota2 = int(input())

print("ingrese la tercera nota, debe ser entre 1 a 10")
nota3 = int(input())
if nota3 >1 or nota3 < 10:
    while nota3 < 1 or nota3 > 10:
        print("no es una nota valida, por favor ingrese una nota entre 1 a 10")
        nota3 = int(input())

promedio = (nota1 + nota2 + nota3) / 3
print("el promedio de ", nota1, ", ", nota2, " y ", nota3, "es igual a: ", promedio)
if promedio >= 7:
    print("promocionaste!!")

if promedio >= 4 and promedio < 7:
    print("rendis final")

if promedio < 4:
    print("recursas :C")