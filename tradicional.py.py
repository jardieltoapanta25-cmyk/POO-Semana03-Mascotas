#Tarea semana 3 - Prpgramacion orientada a objetos
 
#Programa 1: Sistema de gestion de autos con PROGRAMACION TRADICIONAL
#En este programa no se utiliza clases ni objetos
#La informacion se guarda en variables y el trabajo se reparte en funciones



def registrar_mascota():

    print("===Registro de Mascotas===")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    print("Ingrese la edad de la mascota:")
    

    #Validaremos que la edad y el peso sean numeros enteros
    while True:
        edad_text = input("ingrese la edad(en años): ")
        if edad_text.isdigit():
            edad = int(edad_text)
            break
        print("Error: La edad debe ser un número entero. Intente nuevamente.")

    #La funcion debuelve los tres datos de la mascota por separado

    return nombre, especie, edad

def mostrar_mascota(nombre, especie, edad):
    """Muestra de forma organisada los datos resividos como parametros"""
    print()
    print("===Mascotas Registradas===")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} año(s)")
    print("-" * 32)


def main():
    "Funcion prinsipal: Controlar el orden del programa"
    # 1. Registrar: Los datos quedan guardados en variables sueltas
    nombre, especie, edad = registrar_mascota()
    # 2. Mostrar: Hay que pasar cada variable en la funcion 
    mostrar_mascota(nombre, especie, edad)

# Mostrar el inicio del programa 
if __name__ == "__main__":
    main()


    
