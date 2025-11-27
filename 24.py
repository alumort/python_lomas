def palabras():
    lista_palabras = []
    for i in range (10):
        print("ingrese una palabra")
        palabra = str(input())
        lista_palabras.append(palabra)
    
    return lista_palabras
lista = palabras()

print("ingrese otra palabrita más, a ver si está en la lista o no...")
palabra = str(input())


encontrada = False  
for i in range(10):
    if palabra == lista[i]:
        print("la palabra", palabra, "se repite en la posicion", i)
        encontrada = True
        break  

if not encontrada:
    print("la palabra no se repite :3")