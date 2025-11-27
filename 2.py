print("¿cuantos partidos gano el club?")
ganados = int(input())
puntosganados = ganados * 3

print("¿cuantos partidos empato el club?")
empatados = int(input())
puntosempate = empatados * 1

print("por ultimo, ¿cuantos partidos perdio el club?")
perdidos = int(input())

puntostotal = puntosganados + puntosempate

print("el club gano ", ganados, " partidos, lo que da ", puntosganados, " puntos")
print("el club empato ", empatados, " partidos, lo que da ", puntosempate, " puntos")
print("el club perdio ", perdidos, " lo que no suma ningun punto")
print("en total el club gano ", puntostotal, " puntos")