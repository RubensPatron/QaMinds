# Clase simple
class Mascota:
    # Variable de clase (compartida por todas las instancias)
    especie = "Mi Mascota"

    # Constructor
    def __init__(self, nombre, raza, tamano):
        # Variables de instancia
        self.nombre = nombre
        self.raza = raza
        self.tamano = tamano
        self._privado = "No accesible desde fuera"  # Convención para privado

    # Métodos de instancia
    def presentarse(self):
        print (f"Hola, soy {self.nombre} y soy de raza {self.raza} con un tamaño {self.tamano}.")
    
    def ladrar(self):
        print(f"{self.nombre} está ladrando.")
        return "¡Guau!"

    def comer(self):
        print(f"{self.nombre} está comiendo.")

    # Método estático
    @staticmethod
    def es_coker(raza):
        return raza == "coker"

# Uso de la clase
mascota1 = Mascota("Firulais", "coker", "mediano")
mascota2 = Mascota("Luna", "labrador", "grande")
mascota3 = Mascota("Max", "beagle", "pequeño")
mascota4 = Mascota("Fiona", "coker", "pequeño")

# Presentarse
mascota1.presentarse()
print(mascota1.ladrar())
mascota2.presentarse()
print(mascota2.ladrar())
mascota3.presentarse()
print(mascota3.ladrar())
mascota4.presentarse()
print(mascota4.ladrar())

# Ladrar




