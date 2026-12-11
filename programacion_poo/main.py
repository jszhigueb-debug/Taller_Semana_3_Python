
# Programa de gestion de mascotas
# Enfoque: Programacion Orientada a Objetos

# Importar la clase Mascota desde el archivo mascota.py
from mascota import Mascota


# Funcion principal del programa
def main():

    print("====================================")
    print("   SISTEMA DE GESTION DE MASCOTAS")
    print("   PROGRAMACION ORIENTADA A OBJETOS")
    print("====================================")

    # Crear el primer objeto de la clase Mascota
    mascota1 = Mascota("Max", "Perro", 3)

    # Crear el segundo objeto de la clase Mascota
    mascota2 = Mascota("Michi", "Gato", 2)

    # Mostrar la informacion de la primera mascota
    mascota1.mostrar_informacion()

    # Mostrar el sonido de la primera mascota
    mascota1.hacer_sonido()

    # Mostrar la informacion de la segunda mascota
    mascota2.mostrar_informacion()

    # Mostrar el sonido de la segunda mascota
    mascota2.hacer_sonido()


# Ejecutar el programa principal
if __name__ == "__main__":
    main()
