# Operaciones basicas de una calculadora (+,-,*,/)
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
#def mostrar_menu():
    """Muestra el menú de opciones"""
    print("\n=== CALCULADORA ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

#Interfaz de menú interactiva
operacion = int (input ("¿Que operación deseas realizar? \n 1. Sumar \n 2. Restar \n 3. Multiplicar \n 4. Dividir \n"))
a = float (input ("Ingresa el primer número: "))
b = float (input ("Ingresa el segundo número: "))       
if operacion == 1:
    print (f"El resultado de la suma es: {sumar(a, b)}")    
elif operacion == 2:
    print (f"El resultado de la resta es: {restar(a, b)}")
elif operacion == 3:
    print (f"El resultado de la multiplicación es: {multiplicar(a, b)}")
elif operacion == 4:
    try:
        print (f"El resultado de la división es: {dividir(a, b)}")
    except ValueError as e:
        print(e)    
else:
    print("Opción no válida. Por favor elige una opción del 1 al 4.")
#Manej de errores (entradas invalidas)
# Si a no es numero mandar mensaje
try:
    a = float (input ("Ingresa el primer número: "))
except ValueError:
    print("Por favor ingresa un número válido para el primer número.")
# Si b no es numero mandar mensaje  
try:
    b = float (input ("Ingresa el segundo número: "))
except ValueError:
    print("Por favor ingresa un número válido para el segundo número.")

