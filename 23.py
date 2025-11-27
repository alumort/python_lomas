'''Escribir un programa que pida al usuario, que ingrese una frase por teclado.
El programa deberá tener dos funciones, una que reciba la frase y devuelva solo las
vocales de dicha frase y otra función que reciba la misma frase pero que devuelva solo las
consonantes.
Mostrar por pantalla la frase original ingresada por el usuario, las vocales y las
consonantes devueltas por sus respectivas funciones.'''

print("¡Escriba una hermosa frase para analizar!")
frase = input()

def obtener_vocales(frase):
    """Extrae las vocales de una frase"""
    vocales = ""
    for caracter in frase:
        if caracter.lower() in "aeiou":
            vocales += caracter
    return vocales

def obtener_consonantes(frase):
    """Extrae las consonantes de una frase"""
    consonantes = ""
    for caracter in frase:
        if caracter.isalpha() and caracter.lower() not in "aeiou":
            consonantes += caracter
    return consonantes

vocales = obtener_vocales(frase)
consonantes = obtener_consonantes(frase)

print("la frase original es:", frase)
print("las vocales son: ", vocales, " cantidad total: ", len(vocales))
print("las consonantes son: ", consonantes, " cantidad total: ", len(consonantes))