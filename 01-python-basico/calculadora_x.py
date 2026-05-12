#ejercicio calculadora may 

# Cambios a realizar:
# 1. Aceptar mas de 2 numeros para las operaciones. Que significa esto?
#    - Preguntarle al usuario cuantos numeros quiere ingresar para la operacion.
#    - Hacer un ciclo para pedir los numeros al usuario.
#    - Guardar los numeros en una lista.
#    - Modificar las funciones de las operaciones para que acepten una lista de numeros
#      y realicen la operacion correspondiente.
# 2. Agregar opcion de salir del programa. Que significa esto?
#    - La opcion 5 sera salir del programa.
#    - Si no se selecciona la opcion 5, volver a mostrar el menu de operaciones.


while True:

    print("--- CALCULADORA ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

    opcion = input("Selecciona una opción: ")

    # Validar opción
    if opcion not in ["1", "2", "3", "4", "5"]:
        print("Opción inválida")
        continue

    # Salir
    if opcion == "5":
        print("Gracias por usar la calculadora")
        break

    # Pedir cantidad de números
    while True:
        try:
            cantidad = int(input("Cuantos numeros quieres ingresar (minimo 2): "))
            if cantidad < 2:
                print("Debes ingresar al menos 2 números")
                continue
            break
        except ValueError:
            print("Debes ingresar un número entero válido")

    # Pedir primer número
    while True:
        try:
            a = int(input("Ingresa el primer número: "))
            break
        except ValueError:
            print("Debes ingresar un número válido")

    # Ciclo para seguir agregando números
    continuar = "si"

    while continuar == "si":

        # Validar número
        while True:
            try:
                b = int(input("Ingresa otro número: "))

                # Validar división entre cero
                if opcion == "4" and b == 0:
                    print("No se puede dividir entre cero")
                    continue

                break

            except ValueError:
                print("Entrada inválida")

        # Operaciones
        if opcion == "1":
            #a += b
            a = a + b

        elif opcion == "2":
            a = a - b

        elif opcion == "3":
            a = a * b

        elif opcion == "4":
            a = a / b

        # Preguntar si desea continuar
        continuar = input("¿Deseas agregar otro número? (si/no): ").lower()

        while continuar not in ["si", "no"]:
            continuar = input("Escribe solo 'si' o 'no': ").lower()

    print("Resultado final:", a)
    

