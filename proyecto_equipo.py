# FUNCIONES DE OPERACIONES

def sumar(lista):
    return sum(lista)

def restar(lista):
    resultado = lista[0]
    for num in lista[1:]:
        resultado -= num
    return resultado

def multiplicar(lista):
    resultado = 1
    for num in lista:
        resultado *= num
    return resultado

def dividir(lista):
    resultado = lista[0]
    for num in lista[1:]:
        if num == 0:
            return "Error: no se puede dividir entre 0"
        resultado /= num
    return resultado


# FUNCION PARA PEDIR NUMEROS

def pedir_numeros():
    while True:
        try:
            cantidad = int(input("¿Cuantos numeros quieres ingresar?: "))
            if cantidad >= 0:
                break
            else:
                print("Debe ser mayor a 0")
        except:
            print("Error: ingresa un numero valido")

    numeros = []

    for i in range(cantidad):
        while True:
            try:
                num = float(input(f"Ingrese el numero {i+1}: "))
                numeros.append(num)
                break
            except:
                print("Error: ingresa un numero valido")

    return numeros


# MENU PRINCIPAL

def menu():
    while True:
        print("\n=== CALCULADORA ===")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Salir")

        opcion = input("Elige una opcion: ")

        if opcion == "5":
            print("Saliendo...")
            break

        elif opcion in ["1", "2", "3", "4"]:

            numeros = pedir_numeros()

            if len(numeros) == 0:
                print("No se ingresaron numeros")
                continue

            if opcion == "1":
                print("Resultado:", sumar(numeros))

            elif opcion == "2":
                print("Resultado:", restar(numeros))

            elif opcion == "3":
                print("Resultado:", multiplicar(numeros))

            elif opcion == "4":
                print("Resultado:", dividir(numeros))

        else:
            print("Opcion invalida")


# EJECUTAR PROGRAMA
if __name__ == "__main__":
    menu()