"""
Ejercicio 1: Calculadora Básica
===============================
Crea una calculadora que pueda realizar operaciones básicas.
Objetivos:Usar funciones, Manejo de entrada del usuario, Estructuras de control,Manejo de excepciones
Cambios a realizar:
1. Aceptar mas de 2 numeros para las operaciones.
-Preguntarle al usuario cuantos numeros desea ingresar para la operacion y luego pedirle esos numeros. 
- hacer un ciclo para pdir los numeros al usuario.
- Guardar los numeros en una lista.
- Modificar las funciones de las operaciones para que acepten una lista de numeros y realice la operacion correspondiente.
2. Agregar opcion de salir del programa
- Si no se selecciona la opción 5, volver a moestrar el menú de operaciones
"""
# Operaciones basicas de una calculadora (+,-,*,/)
#Suma
def sumar(numeros):
    resultado = numeros[0]
    for n in numeros[1:]:
        resultado += n
    return resultado

#Resta
def restar(numeros):
    resultado = numeros[0]
    for n in numeros[1:]:
        resultado -= n
    return resultado

#Multiplicación
def multiplicar(numeros):
    resultado = numeros[0]
    for n in numeros[1:]:
        resultado *= n
    return resultado

#División
def dividir(numeros):
    resultado = numeros[0]
    for n in numeros[1:]:
        if n == 0:
            raise ValueError("No se puede dividir entre cero")
        resultado /= n
    return resultado

def mostrar_menu():
    """Muestra el menú de opciones"""
    print("\n=== CALCULADORA ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. SALIR   =P")

def pedir_numeros():
    #Pide al usuario cuántos números ingresar 
    while True:
        try:
            cantidad = int(input("¿Cuántos números deseas ingresar? "))
            if cantidad < 2:
                print("Debes ingresar al menos 2 números.")
                continue
            break
        except ValueError:
            print("Por favor ingresa un número entero válido.")

    numeros = []
    for i in range(1, cantidad + 1):
        while True:
            try:
                n = float(input(f"Ingresa el número {i}: "))
                numeros.append(n)
                break
            except ValueError:
                print("Ingresa un número válido.")
    return numeros

# Opción SALIR
while True:
    mostrar_menu()
    try:
        operacion = int(input("¿Qué operación deseas realizar? "))
    except ValueError:
        print("Esa opción no es válida. Elige una opción del 1 al 5.")
        continue

    if operacion < 1 or operacion > 5:
        print("Esa opción no es válida. Elige una opción del 1 al 5.")
        continue

    if operacion == 5:
        print("¡Adios, vuelva prontito =P!")
        break
    elif operacion in (1, 2, 3, 4):
        numeros = pedir_numeros()
        try:
            if operacion == 1:
                print(f"La suma es: {sumar(numeros)}")
            elif operacion == 2:
                print(f"La resta es: {restar(numeros)}")
            elif operacion == 3:
                print(f"La multiplicación es: {multiplicar(numeros)}")
            elif operacion == 4:
                print(f"La división es: {dividir(numeros)}")
        except ValueError as e:
            print(e)

