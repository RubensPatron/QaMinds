# Operaciones aritméticas básicas (+, -, *, /)

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    # Manejo de errores (división por cero)
    # Opcion 1
    if b == 0:
        print("No se puede dividir entre cero")
        return None
    else:
        return a / b
    # Opcion 2
    #try:
    #    return a / b
    #except ZeroDivisionError:
    #    print("No se puede dividir entre cero")

# Interfaz de menú interactiva
operacion = int(input("Que operacion quieres realizar? (1: Sumar, 2: Restar, 3: Multiplicar, 4: Dividir)"))
if operacion not in [1, 2, 3, 4]:
    print("Operacion inválida")
    exit()

# Manejo de errores (entradas inválidas) de a y b
# Si a no es numero, mandar un mensaje
try:
    a = float(input("Ingresa el primer numero: ").strip()) # 1, 29, 80.75, -5, 0.0001 ... a, ), @,
except ValueError:
    print("El primer numero no es valido")
    exit()

try:
    b = float(input("Ingresa el segundo numero: ").strip())
except ValueError:
    print("El segundo numero no es valido")
    exit()

# Opcion 1
match operacion:
    case 1:
        print("Resultado: ", sumar(a, b))
    case 2:
        print("Resultado: ", restar(a, b))
    case 3:
        print("Resultado: ", multiplicar(a, b))
    case 4:
        print("Resultado: ", dividir(a, b))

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
