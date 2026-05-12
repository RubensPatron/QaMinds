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
persona4 = Persona("Eneyda", 42)

#Cumpeaños Eney
print(persona4.presentarse())
print(persona4.cumplir_anos())


print(persona1.presentarse())           # Hola, soy Ana y tengo 25 años
persona1.cumplir_anos()                 # ¡Feliz cumpleaños! Ahora tienes 26 años

# Método de clase
persona3 = Persona.desde_string("Carlos-30")

# Método estático
print(Persona.es_mayor_edad(17))        # False
print(Persona.es_mayor_edad(25))        # True
