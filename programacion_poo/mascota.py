# Archivo que define la clase Mascota.

class Mascota:
    """Clase que representa una mascota (abstracción de una mascota real)."""

    def __init__(self, nombre, especie, edad):
        # Atributos del objeto
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Método que muestra los datos de la mascota."""
        print("\n--- INFORMACIÓN DE LA MASCOTA ---")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} años")

    def hacer_sonido(self):
        """Método que muestra el sonido según la especie."""
        if self.especie.lower() == "perro":
            print(f"{self.nombre} dice: ¡Guau guau!")
        elif self.especie.lower() == "gato":
            print(f"{self.nombre} dice: ¡Miau!")
        else:
            print(f"{self.nombre} hace un sonido.")