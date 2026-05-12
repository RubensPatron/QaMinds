#Operaciones aritmméticas básicas

import re


def sumar(numeros):
    return sum(numeros)

def restar(numeros):
    resultado = numeros[0]
    for num in numeros[1:]:
        resultado -= num
    return resultado

def multiplicar(numeros):
    resultado = 1
    for num in numeros:
        resultado *= num
    return resultado

def dividir(numeros):
    if 0 in numeros[1:]:
        print("No se puede dividir por cero")
        return None
    else:
        resultado = numeros[0]
        for num in numeros[1:]:
            resultado /= num
        return resultado

def valida_entradas_numericas(valor_entrada):
    patron = r"^-?\d+(\.\d+)?$"
    if re.match(patron, valor_entrada):
        return float(valor_entrada)
    else:
        print("Entrada no válida")
        return None

while True:
    #Menu de opciones
    operacion = int(input("Que operacion quieres realizar?\n" \
                        "1: Suma, 2: Resta, 3: Multiplicacion, 4: Division, 5: Salir\n"))
    if operacion not in [1, 2, 3, 4, 5]:
        print("Operacion inválida, por favor ingresa un numero del 1 al 5")
        continue
    
    if operacion == 5:
        print("Saliendo del programa...")
        exit()
    #Manejo de errores (entradas inválidas) de a y b

    cantidad_numeros = int(input("Cuántos números quieres ingresar?\n"))
    numeros = []

    for i in range(cantidad_numeros):
        while True:
            try:
                numeros.append(float(input(f"Ingresa el numero {i+1}: ").strip()))
                break
            except ValueError:
                print("El número no es válido.")
                continue

    
    resultado = None

    match operacion:
        case 1:
            resultado = sumar (numeros)
        case 2:
             resultado = restar (numeros)
        case 3:                         
             resultado = multiplicar (numeros)
        case 4:
            resultado = dividir (numeros)

    print("Resultado: ", resultado)
