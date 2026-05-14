# Operaciones aritméticas básicas (+, -, *, /)

def sumar (a , b)
    return a + b
def restar (a, b)
    return a - b
def multiplicar (a , b)
    return a * b
def dividir (a, b)
    #Opción 1
    if b == 0:
        print ("No se puede dividr ebtre cero")
        return None
    else: 
        return a / b
    #Opción 2
    #try 
    #return a / b
    #except ZeroDivisionError:
    #    Print ("No se puede dividri entre cero")

#Interfaz de menu interactiva
operacion = int (input ("Que operacion quieres realizar? (1: Sumar, 2: Restar, 3: Multiplicar, 4: Dividir)")) 
if operacion not in (1, 2, 3, 4):
    print ("Operacion inválida")
    exit()

#Manejo de errores
try;
    a = float (input ("Ingresar el primer numero:").strip())
except ValueError:
    print("El primer numero no es valido")
    exit ()

try;
    b = float (input ("Ingresar el segundo numero:").strip())
except ValueError:
    print("El segundo numero no es valido")
    exit ()

#Opción 1
match operacion:
    case 1:
        print ("Resultado: ", sumar(a, b))
    case 2:
        print ("Resultado: ", restar(a, b))
    case 3:
        print ("Resultado: ", multiplicar(a, b))
    case 4:
        print ("Resultado: ", dividir(a, b))    
    case _:
        print ("Resultado: ", sumar(a, b))

git status

