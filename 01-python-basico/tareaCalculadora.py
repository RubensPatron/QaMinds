# ====================================================================================================================
# CAMBIOS A REALIZAR :
# 1. Aceptar mas de 2 números para las operaciones. Que significa esto?
# - Preguntarle al usuario cuantos números quiere ingresar para la operación.
# - Hacer un ciclo para pedir los números al usuario.
# - Guardar los números en una lista.
# - Modificar las funciones de las operaciones para que acepten una lista de números y realicen la operación correspondiente.
# 2. Agregar opción de salir del programa. Que significa esto?
# - La opción 5 será salir del programa.
# - Si no se selecciona la opción 5, volver a mostrar el menú de operaciones.

# ====================================================================================================================

while True:
    operacion = int(
        input(
            "Que operacion quieres realizar? (1: Sumar, 2: Restar, 3: Multiplicar, 4: Dividir 5: Salir) "
        )
    )

    if operacion <= 5:
        if operacion not in [1, 2, 3, 4, 5]:
            print("Operacion inválida")
            continue
        elif operacion == 5:
            exit()

    cant_numeros = float(input("¿Cuantos números quieres ingresar? "))
    numeros = []
    for i in range(int(cant_numeros)):
        try:
            numero = float(input(f"Ingresa el número {i + 1}: ").strip())
            numeros.append(numero)
        except ValueError:
            print(f"El número {i + 1} no es válido")
            exit()

    match operacion:

        case 1:
            print("Resultado: ", (numeros[0] + sum(numeros[1:])))
        case 2:
            print("Resultado: ", (numeros[0] - sum(numeros[1:])))
        case 3:
            resultado = 1
            for numero in numeros:
                resultado *= numero
            print("Resultado: ", resultado)
        case 4:
            resultado = numeros[0]
            for numero in numeros[1:]:
                resultado /= numero
            print("Resultado: ", resultado)
