""""
Objetivo: Aplicar funciones, manejo de entrada del usuario y excepciones.
Interfaz de menú interactiva
Manejo de errores (división por cero, entradas inválidas)
Validación de entrada del usuario """""

#  Operaciones aritméticas básicas (+, -, *, /)
def sumar(a, b):
    return a + b
def restar(a, b):
    return a - b
def multiplicar(a, b):
    return a * b        
def dividir(a, b):
    if b == 0:
        print ("Error: No se puede dividir por cero,Por favor, ingresa un divisor diferente de cero.")
        return None
    return a / b
def main():
    print("Bienvenido a la Calculadora Gil")
    print("¿Qué operación quieres realizar? (1: Sumar, 2: Restar, 3: Multiplicar, 4: Dividir)")
    operacion = input("Ingresa el número de la operación que deseas realizar: ")
    
    if operacion not in ['1', '2', '3', '4']:
        print("Operación inválida. Por favor, ingresa un número entre 1 y 4.")
        return
    
    try:
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))
    except ValueError:
        print("Entrada inválida. Por favor, ingresa números válidos.")
        return
    
    if operacion == '1':
        resultado = sumar(num1, num2)
        print(f"El resultado de {num1} + {num2} es: {resultado}")
    elif operacion == '2':
        resultado = restar(num1, num2)
        print(f"El resultado de {num1} - {num2} es: {resultado}")
    elif operacion == '3':
        resultado = multiplicar(num1, num2)cd 
        print(f"El resultado de {num1} * {num2} es: {resultado}")
    elif operacion == '4':
        resultado = dividir(num1, num2)
        if resultado is not None:
            print(f"El resultado de {num1} / {num2} es: {resultado}")
if __name__ == "__main__":
    main()

    #.......Final del código el bueno.dwd......"