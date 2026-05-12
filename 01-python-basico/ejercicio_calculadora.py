"""
Ejercicio 1: Calculadora Básica
===============================

Crea una calculadora que pueda realizar operaciones básicas.

Objetivos:
- Usar funciones
- Manejo de entrada del usuario
- Estructuras de control
- Manejo de excepciones
Cambios a realizar:
1. Aceptar mas de 2 numero para las operaciones.
-Preguntarle al usuario cuantos numeros desea ingresar para la operacion y luego pedirle esos numeros. 
- hacer un ciclo para pdir los numeros al usuario.
- Guardar los numeros en una lista.
- Modificar las funciones de las operaciones para que acepten una lista de numeros y realicenla operacion correspondiente.
2. Agregar opcion de salir del programa
- Si no se selecciona la opción 5, volver a moestrar el menú de operaciones
"""


def sumar(a, b):
    """Suma dos números"""
    return a + b


def restar(a, b):
    """Resta dos números"""
    return a - b


def multiplicar(a, b):
    """Multiplica dos números"""
    return a * b


def dividir(a, b):
    """Divide dos números"""
    if b == 0:
        raise ValueError("No se puede dividir por cero")
    return a / b


def mostrar_menu():
    """Muestra el menú de opciones"""
    print("\n=== CALCULADORA ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")


def obtener_numeros():
    """Obtiene dos números del usuario"""
    try:
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))
        return num1, num2
    except ValueError:
        print("Por favor ingresa números válidos")
        return obtener_numeros()


def calculadora():
    """Función principal de la calculadora"""
    operaciones = {
        "1": ("Suma", sumar),
        "2": ("Resta", restar),
        "3": ("Multiplicación", multiplicar),
        "4": ("División", dividir),
    }

    while True:
        mostrar_menu()
        opcion = input("Elige una opción (1-5): ")

        if opcion == "5":
            print("¡Hasta luego!")
            break

        if opcion in operaciones:
            nombre_op, funcion = operaciones[opcion]
            try:
                num1, num2 = obtener_numeros()
                resultado = funcion(num1, num2)
                print(f"\n{nombre_op}: {num1} y {num2} = {resultado}")
            except ValueError as e:
                print(f"Error: {e}")
        else:
            print("Opción no válida. Por favor elige 1-5.")


# TODO: Completar la función calculadora()
# 1. Implementa el bucle principal
# 2. Agrega manejo de errores
# 3. Permite operaciones continuas

if __name__ == "__main__":
    calculadora()
