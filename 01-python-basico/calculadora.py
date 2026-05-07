# Operaciones aritméticas básicas (+, -, *, /)
def sumar(numeros):
    return sum(numeros)

def restar(numeros):
    resultado = numeros[0]
    for numero in numeros[1:]:
        resultado -= numero
    return resultado

def multiplicar(numeros):
    resultado = 1
    for numero in numeros:
        resultado *= numero
    return resultado

def dividir(numeros):
    resultado = numeros[0]
    for numero in numeros[1:]:
        if numero == 0:
           raise ZeroDivisionError
        resultado /= numero
    return resultado

while  True:
   
    try:
        operacion = int(input("Que operacion quieres realizar? (1: Sumar, 2: Restar, 3: Multiplicar, 4: Dividir, 5: Salir)"))
    except ValueError:
        print("Operacion no valida. Ingresa un numero del 1 al 5.\n")
        continue    
    if operacion == 5:
        print("Saliendo de la calculadora...")
        break
    if operacion not in [1, 2, 3, 4]:
        print("Operacion no valida. Ingresa un numero del 1 al 5.\n")
        continue

    try:

        cantidad = int(input("Cuantos números quieres ingresar en tu operación? ").strip())
    except ValueError:
        print("Cantidad no valida. Ingresa un numero entero.\n")
        continue
    if cantidad < 2:
        print("Cantidad no valida. Ingresa un numero entero mayor o igual a 2.\n")
        continue        
    numeros = []
  #  entrada_invalida = False
    for i in range(cantidad):
        numero_valido = False
        while not numero_valido:
            try:
                numero = float(input(f"Ingresa el numero {i+1}: ").strip())
                numeros.append(numero)
                numero_valido = True
            except ValueError:
                print("Entrada no valida. Ingresa un numero.\n")
          #  entrada_invalida = True
          #  break
    

   # if entrada_invalida:
 #       continue         
    
    match operacion:
        case 1:
            print("Resultado: ", sumar(numeros ))
        case 2:
            print("Resultado: ", restar(numeros))
        case 3:
            print("Resultado: ", multiplicar(numeros))
        case 4:
            try:
                print("Resultado: ", dividir(numeros))
            except ZeroDivisionError:
                print("Error: División por cero no es permitida.\n")        
    


# Opcion 2
# if operacion == 1:
#     print("Resultado: ", sumar(a, b))
# elif operacion == 2:
#     print("Resultado: ", restar(a, b))
# elif operacion == 3:
#     print("Resultado: ", multiplicar(a, b))
# elif operacion == 4:
#     print("Resultado: ", dividir(a, b))
# else:
#     # Manejo de errores (entradas inválidas)
#     print("Operacion inválida")