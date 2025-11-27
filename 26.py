'''Agregar una nueva opción para que el programa funcione permanentemente hasta que el
usuario la seleccione y el programa finalice su ejecución.'''

def menu():
    print("\n--------- MENÚ ----------")
    print("----- opciones: ---------")
    print("--- suma -------------")
    print("--- resta ------------")
    print("--- división ---------")
    print("--- multiplicación ---")
    print("--- salir ------------")
    print("\nElije una opcion:")
    opcion = input().lower()
    return opcion

def cuentas(opcion):
    if opcion == 'suma' or opcion == '1':
        print("\n--- SUMA ---")
        a = int(input("Ingrese primer numero: "))
        b = int(input("Ingrese segundo numero: ")) 
        suma = a + b
        print(f"La suma de {a} y {b} es: {suma}")

    elif opcion == 'resta' or opcion == '2':
        print("\n--- RESTA ---")
        a = int(input("Ingrese primer numero: "))
        b = int(input("Ingrese segundo numero: ")) 
        resta = a - b
        print(f"La resta de {a} y {b} es: {resta}")
    
    elif opcion == 'multiplicación' or opcion == 'multiplicacion' or opcion == '4':
        print("\n--- MULTIPLICACIÓN ---")
        a = int(input("Ingrese primer numero: "))
        b = int(input("Ingrese segundo numero: "))  
        multi = a * b
        print(f"La multiplicación de {a} y {b} es: {multi}")
    
    elif opcion == 'división' or opcion == 'division' or opcion == '3':
        print("\n--- DIVISIÓN ---") 
        a = int(input("Ingrese primer numero: "))
        b = int(input("Ingrese segundo numero: "))  
        while b == 0:  
            print("No se puede dividir por 0. Ingrese otro numero:")
            b = int(input())
        divis = a / b
        print(f"La división de {a} y {b} es: {divis}")
    
    else:
        print("Opción no válida")

while True:
    opcion = menu()
    
    if opcion == 'salir' or opcion == '5':
        print("\n¡Hasta luego!")
        break  
    
    cuentas(opcion)