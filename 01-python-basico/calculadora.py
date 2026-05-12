""" Cambios a realizar:
 1. Aceptar mas de 2 numeros para las operaciones. Que significa esto?
 - Preguntarle al usuario cuantos numeros quiere ingresar para la operacion.
 - Hacer un ciclo para pedir los numeros al usuario.
 - Guardar los numeros en una lista.
 - Modificar las funciones de las operaciones para que acepten una lista de numeros y realicen la operacion correspondiente.
2. Agregar opcion de salir del programa. Que significa esto?
 - La opcion 5 sera salir del programa.
 - Si no se selecciona la opcion 5, volver a mostrar el menu de operaciones.
"""

# Operaciones aritméticas básicas (+, -, *, /)

def sumar(*args):
    resultado = args[0]
    for n in args[1:]:
        resultado += n
    return resultado

def restar(*args):
    resultado = args[0]
    for n in args[1:]:
        resultado -= n
    return resultado

def multiplicar(*args):
    resultado = args[0]
    for n in args[1:]:
        resultado *= n
    return resultado

def dividir(*args):
    resultado = args[0]
    for n in args[1:]:
        if n == 0:
            print("No se puede dividir entre cero")
            return None
        resultado /= n
    return resultado

# Manejo de errores (entradas inválidas)
def obtener_numeros():
    try:
        numeros = []
        cantidad = int(input("¿Cuántos números quieres ingresar? (mínimo 2): "))
        if cantidad < 2:
            print("Debes ingresar al menos 2 números.")
            return obtener_numeros()
        for i in range(1, cantidad + 1):
            num = float(input(f"Ingresa el número {i}: ").strip())
            numeros.append(num)
        return numeros
    except ValueError:
        print("Entrada no válida. Por favor ingresa números.")
        exit()

# Interfaz de menú interactiva
while True:
    operacion = int(input("Que operacion quieres realizar? (1: Sumar, 2: Restar, 3: Multiplicar, 4: Dividir, 5: Salir)"))
    if operacion not in [1, 2, 3, 4, 5]:
        print("Operacion inválida")
        continue

    if operacion == 5:
        print("Saliendo del programa...")
        break

    numeros = obtener_numeros()

    match operacion:
        case 1:
            print("Resultado: ", sumar(*numeros))
        case 2:
            print("Resultado: ", restar(*numeros))
        case 3:
            print("Resultado: ", multiplicar(*numeros))
        case 4:
            print("Resultado: ", dividir(*numeros))




# Opcion 2
# if operacion == 1:
#     print("Resultado: ", sumar(a, b))
# elif operacion == 2:
#     print("Resultado: ", restar(a, b))
# elif operacion == 3:
#     print("Resultado: ", multiplicar(a, b))
# elif operacion == 4:
#     print("Resultado: ", dividir(a, b))
# else:
#     # Manejo de errores (entradas inválidas)
#     print("Operacion inválida")
