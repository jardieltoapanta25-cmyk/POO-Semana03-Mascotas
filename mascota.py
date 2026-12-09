# Tarea semana 3 - Programacion orientada a objetos
# Programa 2 con la clase Mascota
# Abstracion: de una mascota solo tomamos lo que necesita el sistema y las acciones que nos interesan no se guarda el color, peso,etc.



class Mascota:
    """Molde (clase) que representa a una mascota."""

    def __init__(self, nombre, especie, edad):
        # Atributos: las características de cada objeto Mascota
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Método que muestra los datos de la mascota."""
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} año(s)")

    def hacer_sonido(self):
        """Método que muestra el sonido según la especie de la mascota."""
        especie = self.especie.lower()
        if especie == "perro":
            sonido = "¡Guau guau!"
        elif especie == "gato":
            sonido = "¡Miau!"
        elif especie == "pájaro" or especie == "pajaro":
            sonido = "¡Pío pío!"
        else:
            sonido = "(hace un sonido)"
        print(f"{self.nombre} dice: {sonido}")
