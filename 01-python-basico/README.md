# 🐍 Módulo 1: Python Básico ✅ COMPLETADO

## Fundamentos Completos de Programación en Python

> **Estado**: ✅ **MÓDULO COMPLETADO** - Todos los ejercicios y ejemplos están implementados y verificados.
> **Progreso del Curso**: 1/8 módulos principales | 🎯 Parte de la ruta completa de aprendizaje Python

### 📖 Objetivos de Aprendizaje

Al completar este módulo, serás capaz de:

- ✅ Escribir programas Python usando sintaxis correcta
- ✅ Manipular diferentes tipos de datos y estructuras
- ✅ Crear y usar funciones con diferentes tipos de argumentos
- ✅ Implementar programación orientada a objetos básica
- ✅ Manejar archivos y excepciones de forma segura
- ✅ Aplicar mejores prácticas de código Python

### 🎯 ¿Por qué Python

Python es uno de los lenguajes más populares porque:

- **Sintaxis clara y legible** - fácil de aprender y mantener
- **Versatilidad** - web, data science, automatización, AI
- **Gran ecosistema** - miles de librerías disponibles
- **Comunidad activa** - soporte y recursos abundantes

## ⚠️ CONFIGURACIÓN RÁPIDA

**Si ya ejecutaste `python scripts/setup_inicial.py`, tu ambiente virtual está listo. ¡Puedes empezar directamente!**

**Para activar tu ambiente virtual (si aún no está activo):**

```bash
# Verificar si está activo
python -c "import sys; print('✅ Ambiente virtual activo' if sys.prefix != sys.base_prefix else '❌ SIN ambiente virtual')"

# Si no está activo, activarlo:
source venv/bin/activate  # Windows: venv\Scripts\activate
```

**¿No has ejecutado el setup aún? ¡Hazlo ahora!**

```bash
# Volver al directorio principal y ejecutar setup
cd ..
python scripts/setup_inicial.py
```

**🚫 NUNCA instales paquetes sin ambiente virtual activo**

---

## 📚 Contenido Detallado

### 1.1 Sintaxis Básica de Python

#### Variables y Asignación

En Python, las variables se crean simplemente asignándoles un valor:

```python
# Asignación básica
nombre = "María"
edad = 25
altura = 1.65
es_estudiante = True

# Asignación múltiple
x, y, z = 1, 2, 3
a = b = c = 0

# Intercambio de variables
a, b = b, a
```

#### Tipos de Datos Fundamentales

```python
# Números
entero = 42
flotante = 3.14159
complejo = 3 + 4j

# Texto
cadena = "Hola mundo"
cadena_multiple = """
Texto en
múltiples líneas
"""

# Booleanos
verdadero = True
falso = False

# Verificar tipo
print(type(entero))  # <class 'int'>
print(isinstance(flotante, float))  # True
```

#### Operadores Principales

```python
# Aritméticos
suma = 5 + 3        # 8
resta = 10 - 4      # 6
multiplicacion = 3 * 7  # 21
division = 15 / 4   # 3.75
division_entera = 15 // 4  # 3
modulo = 15 % 4     # 3
potencia = 2 ** 3   # 8

# Comparación
igual = (5 == 5)        # True
diferente = (5 != 3)    # True
mayor = (10 > 5)        # True
menor_igual = (3 <= 5)  # True

# Lógicos
and_logico = True and False  # False
or_logico = True or False    # True
not_logico = not True        # False

# Pertenencia
lista = [1, 2, 3, 4, 5]
en_lista = 3 in lista        # True
no_en_lista = 6 not in lista # True
```

#### Estructuras de Control

**Condicionales:**

```python
# if básico
edad = 18
if edad >= 18:
    print("Eres mayor de edad")
elif edad >= 13:
    print("Eres adolescente")
else:
    print("Eres menor de edad")

# Operador ternario
estado = "adulto" if edad >= 18 else "menor"

# Match-case (Python 3.10+)
def procesar_calificacion(nota):
    match nota:
        case 'A':
            return "Excelente"
        case 'B':
            return "Bueno"
        case 'C':
            return "Regular"
        case _:  # default
            return "No válida"
```

**Bucles:**

```python
# for con range
for i in range(5):          # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 6):       # 1, 2, 3, 4, 5
    print(i)

for i in range(0, 10, 2):   # 0, 2, 4, 6, 8
    print(i)

# for con listas
frutas = ["manzana", "banana", "naranja"]
for fruta in frutas:
    print(fruta)

# enumerate para índice y valor
for indice, fruta in enumerate(frutas):
    print(f"{indice}: {fruta}")

# while
contador = 0
while contador < 5:
    print(contador)
    contador += 1

# Control de bucles
for i in range(10):
    if i == 3:
        continue  # Saltar iteración
    if i == 7:
        break     # Salir del bucle
    print(i)
```

### 1.2 Estructuras de Datos

#### Listas (Mutables)

```python
# Creación
lista_vacia = []
numeros = [1, 2, 3, 4, 5]
mixta = [1, "texto", True, 3.14]

# Acceso y modificación
primer_elemento = numeros[0]    # 1
ultimo_elemento = numeros[-1]   # 5
numeros[0] = 10                 # Modificar elemento

# Slicing (rebanadas)
sublista = numeros[1:4]         # Elementos del índice 1 al 3
inicio = numeros[:3]            # Primeros 3 elementos
final = numeros[3:]             # Desde índice 3 hasta el final
copia = numeros[:]              # Copia completa
reversa = numeros[::-1]         # Lista reversa

# Métodos útiles
numeros.append(6)               # Agregar al final
numeros.insert(0, 0)            # Insertar en posición
numeros.remove(3)               # Eliminar primera ocurrencia
ultimo = numeros.pop()          # Eliminar y retornar último
numeros.extend([7, 8, 9])       # Agregar múltiples elementos

# Búsqueda y conteo
indice = numeros.index(4)       # Índice de elemento
cantidad = numeros.count(1)     # Contar ocurrencias
existe = 5 in numeros           # Verificar existencia

# Ordenamiento
numeros.sort()                  # Ordenar in-place
numeros.sort(reverse=True)      # Orden descendente
ordenada = sorted(numeros)      # Nueva lista ordenada
```

#### Tuplas (Inmutables)

```python
# Creación
tupla_vacia = ()
coordenadas = (3, 4)
colores = ("rojo", "verde", "azul")
tupla_un_elemento = (42,)       # Nota la coma

# Acceso (igual que listas, pero no se pueden modificar)
x, y = coordenadas              # Desempaquetado
primer_color = colores[0]

# Métodos
indice = colores.index("verde")
cantidad = colores.count("rojo")

# Uso común: retorno múltiple de funciones
def obtener_nombre_edad():
    return ("Ana", 23)

nombre, edad = obtener_nombre_edad()
```

#### Diccionarios (Mapas clave-valor)

```python
# Creación
diccionario_vacio = {}
estudiante = {
    "nombre": "Carlos",
    "edad": 20,
    "carrera": "Ingeniería",
    "materias": ["Matemáticas", "Física"]
}

# Acceso y modificación
nombre = estudiante["nombre"]           # Acceso directo
edad = estudiante.get("edad", 0)        # Acceso seguro con default
estudiante["semestre"] = 3              # Agregar nueva clave
estudiante["edad"] = 21                 # Modificar valor existente

# Métodos útiles
claves = estudiante.keys()              # Obtener claves
valores = estudiante.values()           # Obtener valores
items = estudiante.items()              # Obtener pares clave-valor

# Iteración
for clave in estudiante:
    print(f"{clave}: {estudiante[clave]}")

for clave, valor in estudiante.items():
    print(f"{clave}: {valor}")

# Operaciones
del estudiante["carrera"]               # Eliminar clave
semestre = estudiante.pop("semestre")   # Eliminar y retornar
estudiante.update({"grado": "A"})       # Actualizar/agregar múltiples
```

#### Conjuntos (Sets)

```python
# Creación
conjunto_vacio = set()
numeros = {1, 2, 3, 4, 5}
letras = set("abcdef")

# Operaciones
numeros.add(6)                  # Agregar elemento
numeros.remove(1)               # Eliminar (error si no existe)
numeros.discard(10)             # Eliminar sin error

# Operaciones matemáticas
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

union = A | B                   # {1, 2, 3, 4, 5, 6}
interseccion = A & B            # {3, 4}
diferencia = A - B              # {1, 2}
diferencia_simetrica = A ^ B    # {1, 2, 5, 6}

# Verificaciones
es_subconjunto = {1, 2} <= A    # True
es_superconjunto = A >= {1, 2}  # True
son_disjuntos = A.isdisjoint({7, 8})  # True
```

#### Comprensiones (List/Dict/Set Comprehensions)

```python
# Lista de cuadrados
cuadrados = [x**2 for x in range(10)]
# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# Lista con condición
pares = [x for x in range(20) if x % 2 == 0]
# [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# Transformación de strings
palabras = ["python", "java", "javascript"]
mayusculas = [palabra.upper() for palabra in palabras]

# Comprensión anidada
matriz = [[i*j for j in range(3)] for i in range(3)]
# [[0, 0, 0], [0, 1, 2], [0, 2, 4]]

# Comprensión de diccionario
cuadrados_dict = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# Comprensión de conjunto
vocales_unicas = {char for char in "programming" if char in "aeiou"}
# {'a', 'o', 'i'}
```

### 1.3 Funciones

#### Definición y Llamada Básica

```python
# Función simple
def saludar():
    print("¡Hola!")

saludar()  # Llamada

# Función con parámetros
def saludar_persona(nombre):
    print(f"¡Hola, {nombre}!")

saludar_persona("Ana")

# Función con retorno
def sumar(a, b):
    return a + b

resultado = sumar(5, 3)  # 8

# Función con múltiples retornos
def dividir_con_resto(dividendo, divisor):
    cociente = dividendo // divisor
    resto = dividendo % divisor
    return cociente, resto

q, r = dividir_con_resto(17, 5)  # q=3, r=2
```

#### Argumentos Avanzados

```python
# Argumentos por defecto
def presentar(nombre, edad=18, ciudad="No especificada"):
    print(f"Soy {nombre}, tengo {edad} años y vivo en {ciudad}")

presentar("Luis")                           # Usa valores por defecto
presentar("María", 25)                     # Sobrescribe edad
presentar("Carlos", ciudad="Madrid")        # Argumentos con nombre

# Argumentos variables (*args)
def sumar_todos(*numeros):
    return sum(numeros)

print(sumar_todos(1, 2, 3, 4, 5))         # 15
print(sumar_todos())                        # 0

# Argumentos con nombre variables (**kwargs)
def crear_perfil(**datos):
    for clave, valor in datos.items():
        print(f"{clave}: {valor}")

crear_perfil(nombre="Ana", edad=25, profesion="Doctora")

# Combinación completa
def funcion_completa(obligatorio, por_defecto="default", *args, **kwargs):
    print(f"Obligatorio: {obligatorio}")
    print(f"Por defecto: {por_defecto}")
    print(f"Args adicionales: {args}")
    print(f"Kwargs: {kwargs}")

funcion_completa("valor", "custom", 1, 2, 3, extra="info", debug=True)
```

#### Funciones Lambda y de Orden Superior

```python
# Funciones lambda (anónimas)
cuadrado = lambda x: x**2
print(cuadrado(5))  # 25

suma = lambda x, y: x + y
print(suma(3, 4))   # 7

# Uso con funciones de orden superior
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# map() - aplicar función a cada elemento
cuadrados = list(map(lambda x: x**2, numeros))
# [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# filter() - filtrar elementos
pares = list(filter(lambda x: x % 2 == 0, numeros))
# [2, 4, 6, 8, 10]

# sorted() con key personalizada
palabras = ["python", "java", "c", "javascript"]
por_longitud = sorted(palabras, key=lambda x: len(x))
# ['c', 'java', 'python', 'javascript']

# Función que retorna función
def crear_multiplicador(factor):
    return lambda x: x * factor

duplicar = crear_multiplicador(2)
triplicar = crear_multiplicador(3)

print(duplicar(5))   # 10
print(triplicar(5))  # 15
```

#### Decoradores Básicos

```python
# Decorador simple
def mi_decorador(func):
    def wrapper():
        print("Antes de ejecutar la función")
        func()
        print("Después de ejecutar la función")
    return wrapper

@mi_decorador
def saludar():
    print("¡Hola!")

saludar()
# Output:
# Antes de ejecutar la función
# ¡Hola!
# Después de ejecutar la función

# Decorador con argumentos
def cronometrar(func):
    import time
    def wrapper(*args, **kwargs):
        inicio = time.time()
        resultado = func(*args, **kwargs)
        fin = time.time()
        print(f"{func.__name__} tardó {fin - inicio:.4f} segundos")
        return resultado
    return wrapper

@cronometrar
def operacion_lenta():
    import time
    time.sleep(1)
    return "Completado"

resultado = operacion_lenta()
```

### 1.4 Programación Orientada a Objetos

#### Clases y Objetos Básicos

```python
# Clase simple
class Persona:
    # Variable de clase (compartida por todas las instancias)
    especie = "Homo sapiens"

    # Constructor
    def __init__(self, nombre, edad):
        # Variables de instancia
        self.nombre = nombre
        self.edad = edad
        self._privado = "No accesible desde fuera"  # Convención para privado

    # Métodos de instancia
    def presentarse(self):
        return f"Hola, soy {self.nombre} y tengo {self.edad} años"

    def cumplir_anos(self):
        self.edad += 1
        print(f"¡Feliz cumpleaños! Ahora tienes {self.edad} años")

    # Método de clase
    @classmethod
    def desde_string(cls, datos_string):
        nombre, edad = datos_string.split('-')
        return cls(nombre, int(edad))

    # Método estático
    @staticmethod
    def es_mayor_edad(edad):
        return edad >= 18

# Uso de la clase
persona1 = Persona("Ana", 25)
persona2 = Persona("Luis", 17)

print(persona1.presentarse())           # Hola, soy Ana y tengo 25 años
persona1.cumplir_anos()                 # ¡Feliz cumpleaños! Ahora tienes 26 años

# Método de clase
persona3 = Persona.desde_string("Carlos-30")

# Método estático
print(Persona.es_mayor_edad(17))        # False
print(Persona.es_mayor_edad(25))        # True
```

#### Herencia

```python
# Clase padre
class Animal:
    def __init__(self, nombre, especie):
        self.nombre = nombre
        self.especie = especie

    def hacer_sonido(self):
        return "Algún sonido..."

    def dormir(self):
        return f"{self.nombre} está durmiendo"

# Clase hija
class Perro(Animal):
    def __init__(self, nombre, raza):
        super().__init__(nombre, "Canino")  # Llamar constructor padre
        self.raza = raza

    # Sobrescribir método padre
    def hacer_sonido(self):
        return "¡Guau guau!"

    # Método específico de la clase hija
    def mover_cola(self):
        return f"{self.nombre} está moviendo la cola"

class Gato(Animal):
    def __init__(self, nombre, color):
        super().__init__(nombre, "Felino")
        self.color = color

    def hacer_sonido(self):
        return "¡Miau!"

    def ronronear(self):
        return f"{self.nombre} está ronroneando"

# Uso de herencia
mi_perro = Perro("Rocky", "Labrador")
mi_gato = Gato("Whiskers", "Negro")

print(mi_perro.hacer_sonido())      # ¡Guau guau!
print(mi_perro.mover_cola())        # Rocky está moviendo la cola
print(mi_perro.dormir())            # Rocky está durmiendo (heredado)

print(mi_gato.hacer_sonido())       # ¡Miau!
print(mi_gato.ronronear())          # Whiskers está ronroneando

# Verificar herencia
print(isinstance(mi_perro, Animal))  # True
print(isinstance(mi_perro, Perro))   # True
print(issubclass(Perro, Animal))     # True
```

#### Métodos Especiales (Dunder Methods)

```python
class Libro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    # Representación para desarrolladores
    def __repr__(self):
        return f"Libro('{self.titulo}', '{self.autor}', {self.paginas})"

    # Representación para usuarios
    def __str__(self):
        return f"'{self.titulo}' por {self.autor}"

    # Comparaciones
    def __eq__(self, otro):
        if isinstance(otro, Libro):
            return self.titulo == otro.titulo and self.autor == otro.autor
        return False

    def __lt__(self, otro):
        return self.paginas < otro.paginas

    # Longitud
    def __len__(self):
        return self.paginas

    # Hacer el objeto iterable (simulando páginas)
    def __iter__(self):
        return iter(range(1, self.paginas + 1))

# Uso de métodos especiales
libro1 = Libro("1984", "George Orwell", 328)
libro2 = Libro("Animal Farm", "George Orwell", 144)

print(str(libro1))          # '1984' por George Orwell
print(repr(libro1))         # Libro('1984', 'George Orwell', 328)
print(len(libro1))          # 328
print(libro1 > libro2)      # True (328 > 144 páginas)

# Iterar sobre las "páginas"
for pagina in libro2:
    if pagina > 3:  # Solo primeras 3 páginas
        break
    print(f"Página {pagina}")
```

### 1.5 Manejo de Archivos y Excepciones

#### Trabajo con Archivos

```python
# Escritura básica
with open("mi_archivo.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Primera línea\n")
    archivo.write("Segunda línea\n")

# Lectura básica
with open("mi_archivo.txt", "r", encoding="utf-8") as archivo:
    contenido = archivo.read()
    print(contenido)

# Lectura línea por línea
with open("mi_archivo.txt", "r", encoding="utf-8") as archivo:
    for numero_linea, linea in enumerate(archivo, 1):
        print(f"Línea {numero_linea}: {linea.strip()}")

# Modos de archivo
# "r" - lectura (default)
# "w" - escritura (sobrescribe)
# "a" - append (agregar al final)
# "x" - creación exclusiva (falla si existe)
# "b" - modo binario (rb, wb, ab)
# "+" - lectura/escritura (r+, w+, a+)

# Trabajar con JSON
import json

datos = {
    "nombre": "María",
    "edad": 30,
    "hobbies": ["lectura", "natación", "cocina"]
}

# Escribir JSON
with open("datos.json", "w", encoding="utf-8") as archivo:
    json.dump(datos, archivo, indent=2, ensure_ascii=False)

# Leer JSON  
with open("datos.json", "r", encoding="utf-8") as archivo:
    datos_leidos = json.load(archivo)
    print(datos_leidos)

# Trabajar con CSV
import csv

# Escribir CSV
estudiantes = [
    ["Nombre", "Edad", "Carrera"],
    ["Ana", 20, "Ingeniería"],
    ["Luis", 22, "Medicina"],
    ["María", 21, "Derecho"]
]

with open("estudiantes.csv", "w", newline="", encoding="utf-8") as archivo:
    writer = csv.writer(archivo)
    writer.writerows(estudiantes)

# Leer CSV
with open("estudiantes.csv", "r", encoding="utf-8") as archivo:
    reader = csv.reader(archivo)
    for fila in reader:
        print(fila)
```

#### Manejo de Excepciones

```python
# Try-except básico
try:
    numero = int(input("Ingresa un número: "))
    resultado = 10 / numero
    print(f"Resultado: {resultado}")
except ValueError:
    print("Error: No ingresaste un número válido")
except ZeroDivisionError:
    print("Error: No se puede dividir por cero")

# Capturar múltiples excepciones
try:
    # Código que puede fallar
    archivo = open("archivo_inexistente.txt", "r")
    contenido = archivo.read()
except (FileNotFoundError, PermissionError) as e:
    print(f"Error de archivo: {e}")

# Try-except-else-finally completo
def procesar_archivo(nombre_archivo):
    archivo = None
    try:
        archivo = open(nombre_archivo, "r", encoding="utf-8")
        datos = archivo.read()
        numero = int(datos)
    except FileNotFoundError:
        print("El archivo no existe")
        return None
    except ValueError:
        print("El contenido del archivo no es un número válido")
        return None
    except Exception as e:
        print(f"Error inesperado: {e}")
        return None
    else:
        # Se ejecuta solo si no hay excepciones
        print("Archivo procesado correctamente")
        return numero * 2
    finally:
        # Siempre se ejecuta
        if archivo and not archivo.closed:
            archivo.close()
            print("Archivo cerrado")

# Crear y lanzar excepciones personalizadas
class EdadInvalidaError(Exception):
    """Excepción personalizada para edad inválida"""
    def __init__(self, edad, mensaje="Edad inválida"):
        self.edad = edad
        self.mensaje = mensaje
        super().__init__(self.mensaje)

def validar_edad(edad):
    if edad < 0:
        raise EdadInvalidaError(edad, "La edad no puede ser negativa")
    if edad > 150:
        raise EdadInvalidaError(edad, "La edad no puede ser mayor a 150")
    return True

# Uso de excepción personalizada
try:
    validar_edad(-5)
except EdadInvalidaError as e:
    print(f"Error de validación: {e.mensaje} (edad: {e.edad})")
```

#### Context Managers

```python
# Context manager básico con with
with open("archivo.txt", "w") as f:
    f.write("Contenido")
# El archivo se cierra automáticamente

# Context manager personalizado
class MiContextManager:
    def __enter__(self):
        print("Entrando al contexto")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Saliendo del contexto")
        if exc_type is not None:
            print(f"Se produjo una excepción: {exc_value}")
        return False  # No suprimir la excepción

# Uso del context manager personalizado
with MiContextManager() as cm:
    print("Dentro del contexto")
    # raise ValueError("Error de prueba")  # Descomenta para probar manejo de errores

# Context manager usando contextlib
from contextlib import contextmanager

@contextmanager
def temporizador():
    import time
    inicio = time.time()
    print("Iniciando cronómetro...")
    try:
        yield
    finally:
        fin = time.time()
        print(f"Tiempo transcurrido: {fin - inicio:.2f} segundos")

# Uso del temporizador
with temporizador():
    import time
    time.sleep(1)
    print("Operación completada")
```

---

## 🛠️ Ejercicios Prácticos

### Ejercicio 1: Calculadora Básica (`ejercicio_calculadora.py`)

**Objetivo**: Aplicar funciones, manejo de entrada del usuario y excepciones.

**Funcionalidades**:

- ✅ Operaciones aritméticas básicas (+, -, *, /)
- ✅ Interfaz de menú interactiva
- ✅ Manejo de errores (división por cero, entradas inválidas)
- ✅ Validación de entrada del usuario

**Conceptos practicados**:

- Definición de funciones
- Diccionarios para mapear operaciones
- Bucles while para interfaz continua
- Manejo de excepciones ValueError y ZeroDivisionError

### Ejercicio 2: Gestor de Tareas (`ejercicio_tareas.py`)

**Objetivo**: Implementar programación orientada a objetos y persistencia de datos.

**Funcionalidades**:

- ✅ Crear, listar, completar y eliminar tareas
- ✅ Categorización por prioridad (alta, normal, baja)
- ✅ Persistencia en archivos JSON
- ✅ Búsqueda de tareas por término
- ✅ Interfaz de línea de comandos

**Conceptos practicados**:

- Clases y objetos
- Métodos de instancia y clase
- Serialización JSON
- Manejo de archivos
- Type hints

### Ejercicio 3: Analizador de Texto (`ejercicio_texto.py`)

**Objetivo**: Manipulación avanzada de strings y estructuras de datos.

**Funcionalidades**:

- 📊 Contar palabras, caracteres y líneas
- 🔍 Encontrar palabras más frecuentes
- 📈 Análisis de legibilidad básico
- 🗂️ Procesamiento de múltiples archivos
- 📋 Generación de reportes

**Conceptos practicados**:

- Manipulación de strings
- Diccionarios y contadores
- Expresiones regulares básicas
- Comprensión de listas
- Funciones de orden superior

### Ejercicio 4: Sistema de Biblioteca (`ejercicio_biblioteca.py`)

**Objetivo**: Sistema completo con múltiples clases y relaciones.

**Funcionalidades**:

- 📚 Gestión de libros (título, autor, ISBN, disponibilidad)
- 👥 Gestión de usuarios (miembros de la biblioteca)
- 🔄 Sistema de préstamos y devoluciones
- 📅 Control de fechas límite
- 💰 Sistema de multas por retraso
- 📊 Reportes estadísticos

**Conceptos practicados**:

- Múltiples clases con relaciones
- Herencia y composición
- Manejo de fechas con datetime
- Validaciones complejas
- Sistema de persistencia robusto

### Ejercicio 5: Quiz Interactivo (`quiz.py`)

**Objetivo**: Evaluación de conocimientos adquiridos.

**Funcionalidades**:

- ❓ Preguntas de múltiple opción aleatorias
- ⏱️ Sistema de tiempo límite
- 📊 Calificación automática
- 📈 Estadísticas de rendimiento
- 🏆 Ranking de mejores puntuaciones

**Conceptos practicados**:

- Todos los conceptos del módulo
- Programación con tiempo (threading básico)
- Aleatorización de datos
- Validación de entrada robusta

---

## 🎯 Proyecto Final del Módulo

### Sistema de Gestión de Estudiantes

**Descripción**: Aplicación completa para manejar información académica.

**Requisitos mínimos**:

1. **Clase Estudiante**:
   - Datos personales (nombre, ID, email)
   - Historial académico
   - Cálculo de promedio

2. **Clase Curso**:
   - Información del curso (código, nombre, créditos)
   - Lista de estudiantes inscritos
   - Gestión de calificaciones

3. **Clase SistemaAcademico**:
   - Base de datos en memoria de estudiantes y cursos
   - Inscripción y baja de estudiantes
   - Generación de reportes

4. **Persistencia**:
   - Guardar/cargar datos en JSON
   - Backup automático

5. **Interfaz de usuario**:
   - Menú interactivo
   - Validación robusta de entrada

**Rúbrica de evaluación**:

- ⭐ (40%) Implementación correcta de clases
- ⭐ (25%) Manejo de archivos y persistencia
- ⭐ (20%) Interfaz de usuario funcional
- ⭐ (15%) Manejo de errores y validaciones

---

## 📚 Mejores Prácticas de Python

### Estilo y Convenciones (PEP 8)

```python
# ✅ Buenos nombres de variables
estudiantes_activos = []
numero_de_cursos = 0
es_valido = True

# ❌ Malos nombres
x = []
n = 0
flag = True

# ✅ Funciones con nombres descriptivos
def calcular_promedio_ponderado(calificaciones, pesos):
    """Calcula el promedio ponderado de calificaciones."""
    pass

# ❌ Función con nombre vago
def calc(data):
    pass

# ✅ Constantes en mayúsculas
MAX_ESTUDIANTES = 100
RUTA_ARCHIVO_CONFIG = "config.json"

# ✅ Clases en CamelCase
class GestorEstudiantes:
    pass

# ✅ Importaciones organizadas
# Estándar
import json
import datetime
from pathlib import Path

# Terceros
import requests

# Locales
from mi_modulo import MiClase
```

### Documentación y Comentarios

```python
def calcular_promedio(calificaciones: list[float]) -> float:
    """
    Calcula el promedio aritmético de una lista de calificaciones.

    Args:
        calificaciones: Lista de calificaciones numéricas.

    Returns:
        Promedio aritmético de las calificaciones.

    Raises:
        ValueError: Si la lista está vacía.
        TypeError: Si alguna calificación no es numérica.

    Example:
        >>> calcular_promedio([8.5, 9.0, 7.5])
        8.333333333333334
    """
    if not calificaciones:
        raise ValueError("La lista de calificaciones no puede estar vacía")

    return sum(calificaciones) / len(calificaciones)
```

### Manejo de Errores Robusto

```python
def leer_archivo_seguro(nombre_archivo: str) -> str:
    """Lee un archivo de forma segura con manejo de errores completo."""
    try:
        with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
            return archivo.read()
    except FileNotFoundError:
        print(f"❌ Archivo '{nombre_archivo}' no encontrado")
        return ""
    except PermissionError:
        print(f"❌ Sin permisos para leer '{nombre_archivo}'")
        return ""
    except UnicodeDecodeError:
        print(f"❌ Error de codificación en '{nombre_archivo}'")
        return ""
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return ""
```

### Validación de Datos

```python
def validar_email(email: str) -> bool:
    """Valida formato básico de email."""
    import re
    patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(patron, email))

def validar_edad(edad: int) -> bool:
    """Valida que la edad esté en rango razonable."""
    return isinstance(edad, int) and 0 <= edad <= 150

def sanitizar_entrada(texto: str) -> str:
    """Limpia entrada del usuario."""
    return texto.strip().lower()
```

---

## 📝 Lista de Verificación del Módulo

### Fundamentos

- [ ] Comprendo la sintaxis básica de Python
- [ ] Puedo crear y usar variables de diferentes tipos
- [ ] Manejo operadores aritméticos, lógicos y de comparación
- [ ] Uso estructuras de control (if, for, while) correctamente

### Estructuras de Datos

- [ ] Trabajo con listas: acceso, modificación, métodos
- [ ] Uso tuplas para datos inmutables
- [ ] Manejo diccionarios para mapear clave-valor
- [ ] Aplico conjuntos (sets) para elementos únicos
- [ ] Creo comprensiones de listas, diccionarios y conjuntos

### Funciones

- [ ] Defino funciones con diferentes tipos de argumentos
- [ ] Uso *args y **kwargs apropiadamente
- [ ] Creo funciones lambda para operaciones simples
- [ ] Entiendo el concepto de scope (alcance) de variables
- [ ] Aplico decoradores básicos

### Programación Orientada a Objetos

- [ ] Creo clases con atributos y métodos
- [ ] Implemento herencia entre clases
- [ ] Uso métodos especiales (**init**, **str**, etc.)
- [ ] Entiendo encapsulación y principios OOP
- [ ] Aplico polimorfismo básico

### Manejo de Archivos y Errores

- [ ] Leo y escribo archivos de texto
- [ ] Trabajo con formatos JSON y CSV
- [ ] Uso context managers (with statement)
- [ ] Manejo excepciones con try-except-finally
- [ ] Creo excepciones personalizadas

### Mejores Prácticas

- [ ] Sigo convenciones de PEP 8
- [ ] Escribo código legible y documentado
- [ ] Uso type hints para claridad
- [ ] Valido entrada del usuario
- [ ] Manejo errores de forma robusta

---

## ⏱️ Cronograma Sugerido

### Semana 1: Fundamentos

- **Días 1-2**: Sintaxis básica y tipos de datos
- **Días 3-4**: Estructuras de control y bucles
- **Días 5-7**: Estructuras de datos (listas, tuplas, diccionarios)

### Semana 2: Funciones y OOP

- **Días 8-10**: Funciones y argumentos
- **Días 11-12**: Programación orientada a objetos
- **Días 13-14**: Herencia y métodos especiales

### Semana 3: Archivos y Práctica

- **Días 15-16**: Manejo de archivos y excepciones
- **Días 17-19**: Ejercicios prácticos 1-3
- **Días 20-21**: Ejercicios 4-5 y proyecto final

## 🔗 Recursos Adicionales

### Documentación Oficial

- [Tutorial oficial de Python](https://docs.python.org/3/tutorial/)
- [Referencia del lenguaje](https://docs.python.org/3/reference/)
- [PEP 8 - Guía de estilo](https://www.python.org/dev/peps/pep-0008/)

### Herramientas Útiles

- [Python Tutor](http://pythontutor.com/) - Visualización de ejecución
- [Repl.it](https://replit.com/) - Editor online
- [PyCharm Community](https://www.jetbrains.com/pycharm/) - IDE gratuito

### Práctica Adicional

- [HackerRank Python](https://www.hackerrank.com/domains/python)
- [LeetCode](https://leetcode.com/) - Problemas de algoritmos
- [Codewars](https://www.codewars.com/) - Desafíos de programación

---

**Próximo Módulo**: [02-ambientes-virtuales](../02-ambientes-virtuales/README.md)

**¡Completa todos los ejercicios antes de avanzar al siguiente módulo!** 🚀

## 💡 Soluciones de referencia

Cuando hayas intentado resolver los ejercicios por tu cuenta (¡o te hayas
implementación de referencia con notas de diseño, errores comunes y
enlaces para profundizar.

> ⚠️ Evita leerlas antes de intentar. El aprendizaje real está en el proceso
> de equivocarse, no en copiar la respuesta correcta.
