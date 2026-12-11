
# Clase Mascota
# Representa a una mascota mediante sus atributos y metodos.

class Mascota:

    # Metodo constructor: inicializa los atributos de cada mascota
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Metodo para mostrar la informacion de la mascota
    def mostrar_informacion(self):
        print("\n===== INFORMACION DE LA MASCOTA =====")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")
        print("=====================================")

    # Metodo para mostrar el sonido de la mascota
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print(self.nombre, "dice: ¡Guau guau!")
        elif self.especie.lower() == "gato":
            print(self.nombre, "dice: ¡Miau miau!")
        else:
            print(self.nombre, "hace un sonido caracteristico.")
