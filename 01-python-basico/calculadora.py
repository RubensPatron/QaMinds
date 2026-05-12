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

def sumar(numeros):
    return sum(numeros)
    # resultado = 0
    # for num in numeros:
    #     resultado += num # resultado = resultado + num
    # return resultado

def restar(numeros):
    resultado = numeros[0]
    for num in numeros[1:]:
        resultado -= num
    return resultado

def multiplicar(numeros):
    resultado = numeros[0]
    for num in numeros[1:]:
        resultado *= num
    return resultado

def dividir(numeros):
    # Manejo de errores (división por cero)
    resultado = numeros[0]
    for num in numeros[1:]:
        if num == 0:
            print("No se puede dividir entre cero")
            return None
        resultado /= num
    return resultado

while True:
    while True:
        # Interfaz de menú interactiva
        try:
            operacion = int(input("Que operacion quieres realizar?\n" \
                                "1: Sumar, 2: Restar, 3: Multiplicar, 4: Dividir, 5: Salir\n"))
            if operacion not in [1, 2, 3, 4, 5]:
                print("Operacion inválida. Por favor selecciona una opcion valida.")
                continue

            if operacion == 5:
                print("Saliendo del programa...")
                exit()

            break
        except ValueError:
            print("Operacion inválida. Por favor selecciona una opcion valida.")
            continue

    while True:
        try:
            cantidad_numeros = int(input("Cuantos numeros vas a ingresar?\n"))
            break
        except ValueError:
            print("Cantidad inválida. Por favor ingresa un numero entero.")
            continue

    numeros = []

    for i in range(cantidad_numeros):
        # Manejo de errores (entradas inválidas) de a y b
        # Si a no es numero, mandar un mensaje
        while True:
            try:
                numeros.append(float(input(f"Ingresa el numero {i+1}: ").strip()))
                break
            except ValueError:
                print("El numero no es valido.")

    # Opcion 1
    resultado = None

    match operacion:
        case 1:
            resultado = sumar(numeros)
        case 2:
            resultado = restar(numeros)
        case 3:
            resultado = multiplicar(numeros)
        case 4:
            resultado = dividir(numeros)

    print("Resultado: ", resultado)
