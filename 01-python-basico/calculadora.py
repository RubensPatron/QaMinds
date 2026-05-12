# Cambios a realizar:
# 1. Aceptar mas de 2 numeros para las operaciones. Que significa esto?
#    - Preguntarle al usuario cuantos numeros quiere ingresar para la operacion.
#    - Hacer un ciclo para pedir los numeros al usuario.
#    - Guardar los numeros en una lista.
#    - Modificar las funciones de las operaciones para que acepten una lista de numeros
#      y realicen la operacion correspondiente.
# 2. Agregar opcion de salir del programa. Que significa esto?
#    - La opcion 5 sera salir del programa.
#    - Si no se selecciona la opcion 5, volver a mostrar el menu de operaciones.
# Operaciones aritméticas básicas (+, -, *, /)

def numeros_a_operar():
    numeros = []
    cantidad = int(input("¿Cuántos números deseas operar?: "))

    i = 0
    while i < cantidad:
        n = int(input("Ingresa un número: "))
        numeros.append(n)
        i += 1
    return numeros


def sumar(numeros):
    return sum(numeros)


def restar(numeros):
    resultado = numeros[0]
    for n in numeros[1:]:
        resultado -= n
    return resultado


def multiplicar(numeros):
    resultado = 1
    for n in numeros:
        resultado *= n
    return resultado


def dividir(numeros):
    resultado = numeros[0]
    for n in numeros[1:]:
        if n == 0:
            print("No se puede dividir entre cero")
            return None
        resultado /= n
    return resultado
    # Opcion 2
    # try:
    #    return a / b
    # except ZeroDivisionError:
    #    print("No se puede dividir entre cero")


# Interfaz de menú interactiva
operacion = int(input(
    "Que operacion quieres realizar? (1: Sumar, 2: Restar, 3: Multiplicar, 4: Dividir, 5: Salir): ").strip())
while operacion not in [1, 2, 3, 4, 5]:
    print("Operacion inválida, ingrese una opción válida entre: 1, 2, 3, 4 o 5")
    operacion = int(input(
        "Que operacion quieres realizar? (1: Sumar, 2: Restar, 3: Multiplicar, 4: Dividir, 5: Salir): ").strip())
if operacion == 5:
    print("Gracias por usar la calculadora, hasta luego!")
    exit()

# Manejo de errores (entradas inválidas) de a y b
# Si a no es numero, mandar un mensaje
try:
    numeros = numeros_a_operar()
except ValueError:
    print("Uno de los números ingresados no es válido")
    exit()


# Opcion 1
match operacion:
    case 1:
        print("Resultado: ", sumar(numeros))
    case 2:
        print("Resultado: ", restar(numeros))
    case 3:
        print("Resultado: ", multiplicar(numeros))
    case 4:
        print("Resultado: ", dividir(numeros))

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
