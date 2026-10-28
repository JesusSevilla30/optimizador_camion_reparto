
"""
pruebas para comprobar los algoritmos de seleccion de paquetes
"""

import unittest

from modelos.paquete import Paquete
from algoritmos.fuerza_bruta import fuerza_bruta
from algoritmos.programacion_dinamica import programacion_dinamica
from algoritmos.voraz import voraz


class PruebasAlgoritmos(unittest.TestCase):
    # preparamos los paquetes que usaremos en las pruebas
    def setUp(self):
        self.paquetes = [
            Paquete("A", 10, 60),
            Paquete("B", 20, 100),
            Paquete("C", 30, 120),
        ]

        # guardamos la capacidad maxima del camion
        self.capacidad = 50

    # comprobamos que los algoritmos exactos encuentren el mejor beneficio
    def test_resultado_optimo(self):
        resultado_fuerza = fuerza_bruta(
            self.paquetes, self.capacidad
        )

        resultado_dinamica = programacion_dinamica(
            self.paquetes, self.capacidad
        )

        # comprobamos que ambos metodos encuentren el beneficio esperado
        self.assertEqual(resultado_fuerza["beneficio_total"], 220)
        self.assertEqual(resultado_dinamica["beneficio_total"], 220)

    # comprobamos que ninguna seleccion supere la capacidad del camion
    def test_capacidad_maxima(self):
        funciones = [
            fuerza_bruta,
            programacion_dinamica,
            voraz,
        ]

        for funcion in funciones:
            resultado = funcion(self.paquetes, self.capacidad)

            # el peso nunca debe superar la capacidad disponible
            self.assertLessEqual(
                resultado["peso_total"], self.capacidad
            )

            # la capacidad restante debe ser correcta
            self.assertEqual(
                resultado["capacidad_restante"],
                self.capacidad - resultado["peso_total"],
            )

    # comprobamos que una capacidad de cero no permita cargar paquetes
    def test_capacidad_cero(self):
        for funcion in (
            fuerza_bruta,
            programacion_dinamica,
            voraz,
        ):
            resultado = funcion(self.paquetes, 0)

            self.assertEqual(resultado["seleccionados"], [])
            self.assertEqual(resultado["peso_total"], 0)
            self.assertEqual(resultado["beneficio_total"], 0)

    # comprobamos que una lista vacia produzca una solucion vacia
    def test_lista_vacia(self):
        for funcion in (
            fuerza_bruta,
            programacion_dinamica,
            voraz,
        ):
            resultado = funcion([], 50)

            self.assertEqual(resultado["seleccionados"], [])
            self.assertEqual(resultado["peso_total"], 0)
            self.assertEqual(resultado["beneficio_total"], 0)

    # comprobamos que los pesos negativos no sean aceptados
    def test_capacidad_negativa(self):
        for funcion in (
            fuerza_bruta,
            programacion_dinamica,
            voraz,
        ):
            with self.assertRaises(ValueError):
                funcion(self.paquetes, -1)

    # comprobamos que los paquetes no se repitan en una seleccion
    def test_identificadores_sin_repetir(self):
        for funcion in (
            fuerza_bruta,
            programacion_dinamica,
            voraz,
        ):
            resultado = funcion(self.paquetes, self.capacidad)

            identificadores = [
                paquete.identificador
                for paquete in resultado["seleccionados"]
            ]

            self.assertEqual(
                len(identificadores),
                len(set(identificadores)),
            )


# ejecutamos las pruebas cuando abrimos este archivo directamente
if __name__ == "__main__":
    unittest.main()

# python -m unittest pruebas.test_algoritmos -v
# comando para pruebas detalladas