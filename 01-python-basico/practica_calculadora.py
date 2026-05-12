### Calculadora de operaciones aritméticas básicas (+, -, *, /) ###


def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        raise ValueError("No se puede dividir entre cero")
    return a / b


def obtener_operacion():
    try:
        operacion = int(
            input(
                "Seleccione la operación a realizar? "
                "(1. Suma, 2. Resta, 3. Multiplicación, 4. División, 5. Salir): "
            ).strip()
        )
        if operacion not in [1, 2, 3, 4, 5]:
            print("Operación no válida")
            return obtener_operacion()
        if operacion == 5:
            print("¡Hasta pronto Lid!")
            exit()
        return operacion
    except ValueError:
        print("Error: Debes ingresar 1, 2, 3, 4 o 5")
        return obtener_operacion()


def obtener_cantidad_numeros():
    try:
        cantidad = int(input("¿Cuántos números deseas ingresar?: ").strip())
        if cantidad < 2:
            print("Debes ingresar al menos 2 números")
            return obtener_cantidad_numeros()
        return cantidad
    except ValueError:
        print("Error: Debes ingresar un número entero válido")
        return obtener_cantidad_numeros()


def obtener_numeros(cantidad):
    numeros = []

    for indice in range(cantidad):
        try:
            numero = float(input(f"Ingrese el número {indice + 1}: ").strip())
            numeros.append(numero)
        except ValueError:
            print("Error: Entrada no válida")
            return obtener_numeros(cantidad)

    return numeros


def aplicar_operacion(operacion, numeros):
    resultado = numeros[0]

    for numero in numeros[1:]:
        match operacion:
            case 1:
                resultado = sumar(resultado, numero)
            case 2:
                resultado = restar(resultado, numero)
            case 3:
                resultado = multiplicar(resultado, numero)
            case 4:
                resultado = dividir(resultado, numero)

    return resultado


def main():
    operacion = obtener_operacion()
    cantidad = obtener_cantidad_numeros()
    numeros = obtener_numeros(cantidad)

    try:
        resultado = aplicar_operacion(operacion, numeros)
        print("Números ingresados:", numeros)
        print("Resultado:", resultado)
        main() # Se vuelve a llamar así mismo para hacerlo recursivo hasta que el usuario elija '5. Salir'
    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()

