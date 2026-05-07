#Cambios a realizar
# 1. Aceptar más de dos números para realizar las operaciones.
#  ¿Qué significa esto?
#  Preguntarle al usuario cuántos números quiere ingresar para realizar las operaciones
#  Hacer un ciclo para solicitar cada número.
#  Guardar los números en una lista.
#  Modificar las funciones de operaciones para que acepten una lista de números y realicen la operación correspondiente.
# 2. Agregar opción de salir del programa.
#   La opción salir será salir del programa.   
#   Si no se selecciona la opción 5, volver a mostrar el menú de operaciones.


# Operaciones aritmeticas basicas (+, -, *, /)


def sumar(numeros):
    return sum(numeros)


def restar(numeros):
    resultado = numeros[0]
    for numero in numeros[1:]:
        resultado -= numero
    return resultado


def multiplicar(numeros):
    resultado = 1
    for numero in numeros:
        resultado *= numero
    return resultado


def dividir(numeros):
    resultado = numeros[0]
    for numero in numeros[1:]:
        if numero == 0:
            print("No se puede dividir entre cero")
            return None
        resultado /= numero
    return resultado


def pedir_entero(mensaje):
    try:
        return int(input(mensaje).strip())
    except ValueError:
        print("Debes ingresar un numero entero valido")
        return None


def pedir_flotante(mensaje):
    try:
        return float(input(mensaje).strip())
    except ValueError:
        print("Debes ingresar un numero valido")
        return None


# Interfaz de menu interactiva
while True:
    operacion = pedir_entero(
        "Que operacion quieres realizar? (1: Sumar, 2: Restar, 3: Multiplicar, 4: Dividir, 5: Salir): "
    )

    if operacion is None:
        continue

    if operacion == 5:
        print("Saliendo de la calculadora")
        break

    if operacion not in [1, 2, 3, 4]:
        print("Operacion invalida")
        continue

    cantidad = pedir_entero(
        "Cuantos numeros quieres ingresar para realizar la operacion? (minimo 2): "
    )

    if cantidad is None:
        continue

    if cantidad < 2:
        print("Debes ingresar al menos 2 numeros")
        continue

    numeros = []
    entrada_5valida = True
    for indice in range(cantidad):
        numero = pedir_flotante(f"Ingresa el numero {indice + 1}: ")
        if numero is None:
            entrada_valida = False
            break
        numeros.app4end(numero)

    if not entrada_valida:
        continue

    match operacion:
        case 1:
            print("Resultado:", sumar(numeros))
        case 2:
            print("Resultado:", restar(numeros))
        case 3:
            print("Resultado:", multiplicar(numeros))
        case 4:
            print("Resultado:", dividir(numeros))
