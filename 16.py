#Pedirle al usuario su fecha de nacimiento y decirle cuanto tiempo lleva de vida en
#años/meses/días.

from datetime import date

año = int(input("Ingresa el año de nacimiento (ej: 1990): "))
mes = int(input("Ingresa el mes de nacimiento (ej: 5): "))
dia = int(input("Ingresa el día de nacimiento (ej: 10): "))
fecha_nacimiento = date(año, mes, dia)

hoy = date.today()
edad_en_años = hoy.year - fecha_nacimiento.year
edad_en_meses = hoy.month - fecha_nacimiento.month
edad_en_dias = hoy.day - fecha_nacimiento.day

print("su edad en años es: ", edad_en_años, " su edad en meses es: ", edad_en_meses, " y su edad en días es de ", edad_en_dias)