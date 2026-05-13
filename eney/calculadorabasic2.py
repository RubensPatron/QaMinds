# Calculadora de operaciones


def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        return "Error: División por cero"
    return a / b


print("Calculadora básica")
print("Operaciones disponibles: +, -, *, /")

try:
    operacion = input("Ingresa la operación que deseas realizar: ").strip()
    numero_1 = float(input("Ingresa el primer número: "))
    numero_2 = float(input("Ingresa el segundo número: "))

    if operacion == "+":
        resultado = sumar(numero_1, numero_2)
    elif operacion == "-":
        resultado = restar(numero_1, numero_2)
    elif operacion == "*":
        resultado = multiplicar(numero_1, numero_2)
    elif operacion == "/":
        resultado = dividir(numero_1, numero_2)
    else:
        resultado = "Error: Operación no válida"

    print(f"El resultado es: {resultado}")
except ValueError:
    print("Error: Debes ingresar números válidos.")

print("Gracias por usar la calculadora.")
print("¡Hasta luego!")
