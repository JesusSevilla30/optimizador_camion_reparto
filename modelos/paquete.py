

# modelo de datos para los paquetes del camion de reparto
# define que información tiene cada paquete
# la validacion completa del archivo CSV se implementara
# posteriormente en el modulo encargado de importar los datos



class Paquete:
    # Representa un paquete que puede cargarse en el camión

    def __init__(self, identificador, peso, beneficio):
        # Guardamos el identificador como texto para conservar
        # valores como "001" y distinguir paquetes diferentes.
        self.identificador = str(identificador).strip()

        # Guardamos el peso del paquete en la unidad elegida
        # para el proyecto, por ejemplo, kilogramos.
        self.peso = peso

        # El beneficio es una puntuación numérica que representa
        # la importancia o utilidad de entregar este paquete.
        self.beneficio = beneficio

    def __repr__(self):
        
        # Devuelve una representación legible del paquete.
        # Resulta útil al depurar el programa y revisar las pruebas.
        
        return (
            f"Paquete(id={self.identificador!r}, "
            f"peso={self.peso}, "
            f"beneficio={self.beneficio})"
        )

# se guarda de la siguiente manera:
# paquete = Paquete("A", 10, 60)

# # Consultamos los datos almacenados.
# print(paquete.identificador)  # A
# print(paquete.peso)           # 10
# print(paquete.beneficio)      # 60