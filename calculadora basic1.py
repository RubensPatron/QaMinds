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


def sumar_n_numeros():
    cantidad = int(input("¿Cuántos números deseas sumar?: "))
    if cantidad <= 0:
        return "Error: La cantidad debe ser mayor que 0"

    acumulado = 0
    for i in range(1, cantidad + 1):
        valor = float(input(f"Ingresa el número {i}: "))
        acumulado += valor

    return acumulado


print("Calculadora básica")
print("Operaciones disponibles: +, -, *, /, n+")

try:
    operacion = input("Ingresa la operación que deseas realizar: ").strip()

    if operacion == "n+":
        resultado = sumar_n_numeros()
    else:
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
    