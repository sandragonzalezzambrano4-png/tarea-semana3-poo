# Programa 1: Programación Tradicional
# Solo se usan variables y funciones (sin clases ni objetos).

def registrar_mascota():
    """Solicita los datos de la mascota por teclado y los devuelve."""
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (perro, gato, etc.): ")
    edad = input("Ingrese la edad de la mascota (años): ")
    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra la información registrada de forma organizada."""
    print("\n--- INFORMACIÓN DE LA MASCOTA ---")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} años")


# Programa principal
nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
mostrar_informacion(nombre_mascota, especie_mascota, edad_mascota)