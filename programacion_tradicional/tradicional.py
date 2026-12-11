
# Programa de gestion de mascotas
# Enfoque: Programacion Tradicional

# Funcion para registrar los datos de una mascota
def registrar_mascota():
    print("\n--- REGISTRO DE MASCOTA ---")

    # Solicitar los datos mediante teclado
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (Perro, Gato, etc.): ")
    edad = input("Ingrese la edad de la mascota: ")

    # Retornar los datos registrados
    return nombre, especie, edad


# Funcion para mostrar la informacion de la mascota
def mostrar_informacion(nombre, especie, edad):
    print("\n===== INFORMACION DE LA MASCOTA =====")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")
    print("=====================================")


# Funcion principal del programa
def main():
    print("SISTEMA DE GESTION DE MASCOTAS")

    # Registrar una mascota
    nombre, especie, edad = registrar_mascota()

    # Mostrar los datos registrados
    mostrar_informacion(nombre, especie, edad)


# Ejecutar el programa
if __name__ == "__main__":
    main()
    
