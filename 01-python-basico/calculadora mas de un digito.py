def sumar(numeros):
    return sum(numeros)

def restar(numeros):
    resultado = numeros[0]
    for n in numeros[1:]:
        resultado -= n
    return resultado

def multiplicar(numeros):
    resultado = 1
    for n in numeros:
        resultado *= n
    return resultado

def dividir(numeros):
    if 0 in numeros[1:]:
        print("No se puede dividir entre cero")
        return None
    resultado = numeros[0]
    for n in numeros[1:]:
        resultado /= n
    return resultado

def pedir_numeros():
    try:
        cantidad = int(input("¿Cuántos números quieres ingresar? "))
    except ValueError:
        print("Cantidad inválida")
        return None  # ← termina la función inmediatamente

    numeros = []
    for i in range(cantidad):
        try:
            n = float(input(f"Ingresa el número {i+1}: ").strip())
            numeros.append(n)
        except ValueError:
            print(f"El número {i+1} no es válido")
            break  # ← solo sale del for, NO de la función
        
    return numeros  # ← se ejecuta igual, devolviendo la lista incompleta

while True:
    try:
        operacion = int(input("¿Qué operación quieres realizar? (1: Sumar, 2: Restar, 3: Multiplicar, 4: Dividir, 5: Salir) "))
    except ValueError:
        print("Operación inválida")
        continue

    if operacion == 5:
        print("Saliendo...")
        break
    elif operacion not in [1, 2, 3, 4]:
        print("Operación inválida")
        continue

    numeros = pedir_numeros()
    if numeros is None:
        continue

    match operacion:
        case 1:
            print("Resultado:", sumar(numeros))
        case 2:
            print("Resultado:", restar(numeros))
        case 3:
            print("Resultado:", multiplicar(numeros))
        case 4:
            print("Resultado:", dividir(numeros))