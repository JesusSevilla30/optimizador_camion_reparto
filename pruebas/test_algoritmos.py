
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

        self.capacidad = 50

        self.algoritmos = [
            fuerza_bruta,
            programacion_dinamica,
            voraz,
        ]

    # comprobamos que los algoritmos exactos encuentren el mejor beneficio
    def test_resultado_optimo(self):
        resultado_fuerza = fuerza_bruta(
            self.paquetes, self.capacidad
        )

        resultado_dinamica = programacion_dinamica(
            self.paquetes, self.capacidad
        )

        self.assertEqual(resultado_fuerza["beneficio_total"], 220)
        self.assertEqual(resultado_dinamica["beneficio_total"], 220)

        self.assertTrue(
            resultado_fuerza["garantia_optimalidad"]
        )

        self.assertTrue(
            resultado_dinamica["garantia_optimalidad"]
        )

    # comprobamos que ninguna seleccion supere la capacidad
    def test_capacidad_maxima(self):
        for funcion in self.algoritmos:
            resultado = funcion(self.paquetes, self.capacidad)

            self.assertLessEqual(
                resultado["peso_total"], self.capacidad
            )

            self.assertEqual(
                resultado["capacidad_restante"],
                self.capacidad - resultado["peso_total"],
            )

    # comprobamos que una capacidad de cero no permita cargar paquetes
    def test_capacidad_cero(self):
        for funcion in self.algoritmos:
            resultado = funcion(self.paquetes, 0)

            self.assertEqual(resultado["seleccionados"], [])
            self.assertEqual(resultado["peso_total"], 0)
            self.assertEqual(resultado["beneficio_total"], 0)

    # comprobamos que una lista vacia produzca una solucion vacia
    def test_lista_vacia(self):
        for funcion in self.algoritmos:
            resultado = funcion([], 50)

            self.assertEqual(resultado["seleccionados"], [])
            self.assertEqual(resultado["peso_total"], 0)
            self.assertEqual(resultado["beneficio_total"], 0)

    # comprobamos que una capacidad negativa no sea aceptada
    def test_capacidad_negativa(self):
        for funcion in self.algoritmos:
            with self.assertRaises(ValueError):
                funcion(self.paquetes, -1)

    # comprobamos que los identificadores no se repitan
    def test_identificadores_sin_repetir(self):
        for funcion in self.algoritmos:
            resultado = funcion(self.paquetes, self.capacidad)

            identificadores = [
                paquete.identificador
                for paquete in resultado["seleccionados"]
            ]

            self.assertEqual(
                len(identificadores),
                len(set(identificadores)),
            )

    # comprobamos que no se seleccionen paquetes demasiado pesados
    def test_paquetes_mayores_a_capacidad(self):
        paquetes = [
            Paquete("A", 100, 500),
            Paquete("B", 200, 800),
        ]

        for funcion in self.algoritmos:
            resultado = funcion(paquetes, 50)

            self.assertEqual(resultado["seleccionados"], [])
            self.assertEqual(resultado["peso_total"], 0)
            self.assertEqual(resultado["beneficio_total"], 0)

    # comprobamos que se seleccionen todos los paquetes cuando caben
    def test_todos_los_paquetes_caben(self):
        paquetes = [
            Paquete("A", 10, 20),
            Paquete("B", 15, 30),
            Paquete("C", 20, 40),
        ]

        capacidad = 100

        for funcion in self.algoritmos:
            resultado = funcion(paquetes, capacidad)

            self.assertEqual(
                resultado["beneficio_total"], 90
            )

            self.assertEqual(
                resultado["peso_total"], 45
            )

    # comprobamos que los beneficios iguales a cero sean validos
    def test_beneficios_cero(self):
        paquetes = [
            Paquete("A", 10, 0),
            Paquete("B", 20, 0),
        ]

        for funcion in self.algoritmos:
            resultado = funcion(paquetes, 30)

            self.assertEqual(resultado["beneficio_total"], 0)

            self.assertLessEqual(
                resultado["peso_total"], 30
            )

    # comprobamos que los pesos invalidos sean rechazados
    def test_peso_invalido(self):
        paquetes = [
            Paquete("A", -10, 50),
        ]

        for funcion in self.algoritmos:
            with self.assertRaises(ValueError):
                funcion(paquetes, 50)

    # comprobamos que los beneficios negativos sean rechazados
    def test_beneficio_negativo(self):
        paquetes = [
            Paquete("A", 10, -50),
        ]

        for funcion in self.algoritmos:
            with self.assertRaises(ValueError):
                funcion(paquetes, 50)

    # comprobamos que cada algoritmo informe su garantia correctamente
    def test_garantia_optimalidad(self):
        resultado_fuerza = fuerza_bruta(
            self.paquetes, self.capacidad
        )

        resultado_dinamica = programacion_dinamica(
            self.paquetes, self.capacidad
        )

        resultado_voraz = voraz(
            self.paquetes, self.capacidad
        )

        self.assertTrue(
            resultado_fuerza["garantia_optimalidad"]
        )

        self.assertTrue(
            resultado_dinamica["garantia_optimalidad"]
        )

        self.assertFalse(
            resultado_voraz["garantia_optimalidad"]
        )


# ejecutamos las pruebas cuando abrimos este archivo directamente
if __name__ == "__main__":
    unittest.main()

# ejecutar con:
# python -m unittest pruebas.test_algoritmos -v
