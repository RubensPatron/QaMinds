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



def inicio_calculadora():
    while True:
        #Menu de opciones
        operacion = int(input("Qué operación quieres realizar?\n" \
                            "1: Suma, 2: Resta, 3: Multiplicación, 4: División, 5: Salir\n"))
        if operacion not in [1, 2, 3, 4, 5]:
            print("Operacion inválida, por favor captura un número del 1 al 5")
            continue
        
        if operacion == 5:
            print("Saliendo del programa...")
            exit()

        cantidad_numeros = int(input("Cuántos números quieres capturar?\n"))
        numeros = []

        for i in range(cantidad_numeros):
            while True:
                try:
                    numero = valida_entradas_numericas(input(f"Captura el número {i+1}: ").strip())
                    if numero is not None:
                        numeros.append(numero)
                        break
                except ValueError:
                    print("El número no es válido.")
                    continue

        resultado = None

        match operacion:
            case 1:
                resultado = sumar(numeros)
            case 2:
                resultado = restar(numeros)
            case 3:                         
                resultado = multiplicar(numeros)
            case 4:
                resultado = dividir(numeros)
            case default:
                continue

        print("Resultado: ", resultado)

inicio_calculadora()
