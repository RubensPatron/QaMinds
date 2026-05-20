#Operaciones aritméticas básicas (+, -, *, /)
#Interfaz de menú interactiva
#Manejo de errores (división por cero, entradas inválidas)
#Validación de entrada del usuario

#Gil


# Operaciones aritméticas básicas (+, -, *, /)

def sumar (a , b)
    return a + b
def restar (a, b)
    return a - b
def multiplicar (a , b)
    return a * b
def dividir (a, b)
    try:
         return a / b
    except ZeroDivisionError:
        print ("No se puede dividir entre cero"))

#Interfaz de menu interactiva
operacion = int (input ("Que operacion quieres realizar? (1: Sumar, 2: Restar, 3: Multiplicar, 4: Dividir)")) 
if operacion not in (1, 2, 3, 4):
    print ("Operacion inválida")
    exit()

#Manejo de errores

