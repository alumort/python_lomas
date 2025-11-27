#Desarrollar un programa que solicite al usuario los lados de un rectángulo y calcule su
#perímetro y su superficie.
#Informar ambos resultados por pantalla

print("¿cual es el tamaño de 2 lados del rectangulo?")
ladoA = float(input())

print("ahora indique el tamaño de los otros 2 lados del rectangulo")
ladoB = float(input())

perimetro = (2 * ladoA) + ( 2 * ladoB)
area = ladoA * ladoB

print("con dos lados midiendo ", ladoA, " y los otros dos lados midiendo ", ladoB, " el perimetro del rectangulo es ", perimetro, " y la superficie es ", area )