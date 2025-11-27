#Escribir un programa que solicite al usuario una cantidad de minutos y los transforme en
#días/horas/minutos/segundos.

print("ingrese una cantidad de minutos ")
minutos = float(input())

dias = minutos // (24 * 60)
minutos_restantes = minutos % (24 * 60)
horas = minutos_restantes // 60
minutos_restantes = minutos_restantes % 60
segundos = minutos_restantes

print(" dias: ", dias, " horas: ", horas, " minutos: ", minutos_restantes, " segundos: ", segundos )