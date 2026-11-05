
"""
modulo para ejecutar experimentos y comparar algoritmos
"""

import csv
import random
import time
from pathlib import Path

from modelos.paquete import Paquete

from algoritmos.fuerza_bruta import fuerza_bruta
from algoritmos.programacion_dinamica import programacion_dinamica
from algoritmos.voraz import voraz


# obtenemos la carpeta principal del proyecto
CARPETA_PROYECTO = Path(__file__).resolve().parent.parent

# definimos donde se guardaran los resultados
CARPETA_RESULTADOS = CARPETA_PROYECTO / "resultados"


# generamos paquetes aleatorios para los experimentos
def generar_paquetes(cantidad, semilla):
    generador = random.Random(semilla)

    paquetes = []

    for i in range(cantidad):
        peso = generador.randint(1, 100)
        beneficio = generador.randint(1, 200)

        paquete = Paquete(
            f"P{i + 1}",
            peso,
            beneficio
        )

        paquetes.append(paquete)

    return paquetes


# ejecutamos un algoritmo y medimos su tiempo
def ejecutar_medicion(algoritmo, paquetes, capacidad):
    inicio = time.perf_counter()

    resultado = algoritmo(paquetes, capacidad)

    tiempo = time.perf_counter() - inicio

    return resultado, tiempo


# guardamos las mediciones en un archivo csv
def guardar_resultados(resultados):

    # creamos la carpeta si todavia no existe
    CARPETA_RESULTADOS.mkdir(exist_ok=True)

    # definimos el archivo de salida
    archivo = CARPETA_RESULTADOS / "experimentos.csv"

    # definimos las columnas del archivo
    columnas = [
        "algoritmo",
        "cantidad_paquetes",
        "capacidad",
        "semilla",
        "repeticion",
        "estado",
        "factible",
        "beneficio_total",
        "peso_total",
        "tiempo_segundos",
        "garantia_optimalidad",
    ]

    # escribimos los resultados
    with open(
        archivo,
        "w",
        newline="",
        encoding="utf-8"
    ) as csvfile:

        escritor = csv.DictWriter(
            csvfile,
            fieldnames=columnas
        )

        escritor.writeheader()
        escritor.writerows(resultados)

    print(f"\nresultados guardados en: {archivo}")


# ejecutamos todos los experimentos
def ejecutar_experimentos():

    algoritmos = [
        ("fuerza bruta", fuerza_bruta),
        ("programacion dinamica", programacion_dinamica),
        ("voraz", voraz),
    ]

    # definimos las cantidades de paquetes
    cantidades = [10, 15, 20]

    # definimos las capacidades del camion
    capacidades = [50, 100, 200]

    # utilizamos tres semillas diferentes
    semillas = [11, 22, 33]

    # definimos las repeticiones por experimento
    repeticiones = 5

    # guardamos todos los resultados
    resultados = []

    # recorremos las cantidades de paquetes
    for cantidad in cantidades:

        # recorremos las capacidades del camion
        for capacidad in capacidades:

            # recorremos las semillas
            for semilla in semillas:

                # generamos los paquetes de esta instancia
                paquetes = generar_paquetes(
                    cantidad,
                    semilla
                )

                # repetimos las mediciones
                for repeticion in range(1, repeticiones + 1):

                    # ejecutamos cada algoritmo
                    for nombre, algoritmo in algoritmos:

                        resultado, tiempo = ejecutar_medicion(
                            algoritmo,
                            paquetes,
                            capacidad
                        )

                        # comprobamos que la solucion sea factible
                        factible = (
                            resultado["peso_total"] <= capacidad
                        )

                        # guardamos la informacion obtenida
                        resultados.append({
                            "algoritmo": nombre,
                            "cantidad_paquetes": cantidad,
                            "capacidad": capacidad,
                            "semilla": semilla,
                            "repeticion": repeticion,
                            "estado": resultado["estado"],
                            "factible": factible,
                            "beneficio_total":
                                resultado["beneficio_total"],
                            "peso_total":
                                resultado["peso_total"],
                            "tiempo_segundos": tiempo,
                            "garantia_optimalidad":
                                resultado["garantia_optimalidad"],
                        })

    # guardamos los resultados en el archivo csv
    guardar_resultados(resultados)


# ejecutamos los experimentos al abrir este archivo
if __name__ == "__main__":
    ejecutar_experimentos()
