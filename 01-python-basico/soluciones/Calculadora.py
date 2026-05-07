"""Calculadora básica con menú interactivo."""


def sumar(a, b):
    """Suma dos números."""
    return a + b


def restar(a, b):
    """Resta dos números."""
    return a - b


def multiplicar(a, b):
    """Multiplica dos números."""
    return a * b


def dividir(a, b):
    """Divide dos números."""
    if b == 0:
        raise ValueError("No se puede dividir entre cero")
    return a / b


def mostrar_menu():
    """Muestra las operaciones disponibles."""
    print("\n=== CALCULADORA ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")


def obtener_numero(mensaje):
    """Solicita un número válido al usuario."""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Ingresa un número válido.")


def calculadora():
    """Ejecuta la calculadora interactiva."""
    operaciones = {
        "1": ("Suma", sumar),
        "2": ("Resta", restar),
        "3": ("Multiplicación", multiplicar),
        "4": ("División", dividir),
    }

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-5): ").strip()

        if opcion == "5":
            print("Hasta luego.")
            break

        if opcion not in operaciones:
            print("Opción inválida. Intenta de nuevo.")
            continue

        num1 = obtener_numero("Ingresa el primer número: ")
        num2 = obtener_numero("Ingresa el segundo número: ")

        nombre_operacion, funcion = operaciones[opcion]

        try:
            resultado = funcion(num1, num2)
            print(f"{nombre_operacion}: {num1} y {num2} = {resultado}")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    calculadora()
