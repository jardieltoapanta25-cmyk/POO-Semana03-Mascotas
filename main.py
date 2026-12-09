# Tarea semana 3 - Programacion orientada a objetos
# Programa 2: sistema de mascotas con PROGRAMACION ORIENTADA A OBJETOS 
# Este archivo es le programa principal. Importa la clase Mascota desde mascota.py y crea objetos a partir de ella 

# Se importa la clase desde el otro archivo (mascota.py)
from mascota import Mascota


def main():
    # Creación de objetos: cada uno es una mascota distinta
    # hecha con el mismo molde (la clase Mascota)
    mascota1 = Mascota("Firulais", "Perro", 3)
    mascota2 = Mascota("Michi", "Gato", 2)

    # Uso de los métodos de cada objeto
    print("=== Mascota 1 ===")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    print("-" * 33)

    print("=== Mascota 2 ===")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
    print("-" * 33)

    # Tercer objeto con datos ingresados por teclado (opcional)
    print("=== Registre su propia mascota ===")
    nombre = input("Nombre: ")
    especie = input("Especie: ")
    edad = input("Edad (en años): ")
    while not edad.isdigit():
        edad = input("La edad debe ser un número entero. Intente de nuevo: ")

    mascota3 = Mascota(nombre, especie, int(edad))
    print()
    print("=== Mascota 3 ===")
    mascota3.mostrar_informacion()
    mascota3.hacer_sonido()


# Punto de inicio del programa
if __name__ == "__main__":
    main()
