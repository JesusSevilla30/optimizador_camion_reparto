
"""
modulo para generar graficas de rendimiento de los algoritmos
"""

import csv
import statistics
from pathlib import Path

import matplotlib.pyplot as plt


# obtenemos la carpeta principal del proyecto
CARPETA_PROYECTO = Path(__file__).resolve().parent.parent

# definimos las carpetas de entrada y salida
CARPETA_RESULTADOS = CARPETA_PROYECTO / "resultados"

# definimos el archivo con las mediciones
ARCHIVO_EXPERIMENTOS = CARPETA_RESULTADOS / "experimentos.csv"


# leemos los resultados de los experimentos
def cargar_resultados():

    resultados = []

    with open(
        ARCHIVO_EXPERIMENTOS,
        "r",
        newline="",
        encoding="utf-8"
    ) as archivo:

        lector = csv.DictReader(archivo)

        for fila in lector:

            fila["cantidad_paquetes"] = int(
                fila["cantidad_paquetes"]
            )

            fila["capacidad"] = int(
                fila["capacidad"]
            )

            fila["beneficio_total"] = int(
                fila["beneficio_total"]
            )

            fila["tiempo_segundos"] = float(
                fila["tiempo_segundos"]
            )

            resultados.append(fila)

    return resultados


# calculamos la mediana de los tiempos de ejecucion
def calcular_mediana_tiempo(
    resultados,
    algoritmo,
    cantidad,
    capacidad
):

    tiempos = []

    for fila in resultados:

        if (
            fila["algoritmo"] == algoritmo
            and fila["cantidad_paquetes"] == cantidad
            and fila["capacidad"] == capacidad
        ):

            tiempos.append(
                fila["tiempo_segundos"]
            )

    if not tiempos:
        return None

    return statistics.median(tiempos)


# calculamos la mediana de los beneficios obtenidos
def calcular_mediana_beneficio(
    resultados,
    algoritmo,
    cantidad,
    capacidad
):

    beneficios = []

    for fila in resultados:

        if (
            fila["algoritmo"] == algoritmo
            and fila["cantidad_paquetes"] == cantidad
            and fila["capacidad"] == capacidad
        ):

            beneficios.append(
                fila["beneficio_total"]
            )

    if not beneficios:
        return None

    return statistics.median(beneficios)


# generamos la primera grafica
# tiempo de ejecucion respecto a la cantidad de paquetes
def generar_grafica_tiempo_paquetes(resultados):

    algoritmos = [
        "fuerza bruta",
        "programacion dinamica",
        "voraz",
    ]

    cantidades = [10, 15, 20]

    capacidad = 100

    plt.figure(figsize=(10, 6))

    for algoritmo in algoritmos:

        tiempos = []

        for cantidad in cantidades:

            mediana = calcular_mediana_tiempo(
                resultados,
                algoritmo,
                cantidad,
                capacidad
            )

            tiempos.append(mediana)

        plt.plot(
            cantidades,
            tiempos,
            marker="o",
            label=algoritmo
        )

    plt.title("Tiempo de ejecucion segun cantidad de paquetes")
    plt.xlabel("Cantidad de paquetes")
    plt.ylabel("Tiempo de ejecucion (segundos)")

    plt.legend()
    plt.grid(True)

    archivo = CARPETA_RESULTADOS / "grafica_tiempo_paquetes.png"

    plt.savefig(
        archivo,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print(f"grafica generada: {archivo}")


# generamos la segunda grafica
# beneficio obtenido respecto a la cantidad de paquetes
def generar_grafica_beneficio(resultados):

    algoritmos = [
        "fuerza bruta",
        "programacion dinamica",
        "voraz",
    ]

    cantidades = [10, 15, 20]

    capacidad = 100

    plt.figure(figsize=(10, 6))

    for algoritmo in algoritmos:

        beneficios = []

        for cantidad in cantidades:

            mediana = calcular_mediana_beneficio(
                resultados,
                algoritmo,
                cantidad,
                capacidad
            )

            beneficios.append(mediana)

        plt.plot(
            cantidades,
            beneficios,
            marker="o",
            label=algoritmo
        )

    plt.title("Beneficio obtenido segun cantidad de paquetes")
    plt.xlabel("Cantidad de paquetes")
    plt.ylabel("Beneficio total")

    plt.legend()
    plt.grid(True)

    archivo = CARPETA_RESULTADOS / "grafica_beneficio.png"

    plt.savefig(
        archivo,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print(f"grafica generada: {archivo}")


# generamos la tercera grafica
# tiempo de ejecucion respecto a la capacidad
def generar_grafica_tiempo_capacidad(resultados):

    algoritmos = [
        "fuerza bruta",
        "programacion dinamica",
        "voraz",
    ]

    capacidades = [50, 100, 200]

    cantidad = 15

    plt.figure(figsize=(10, 6))

    for algoritmo in algoritmos:

        tiempos = []

        for capacidad in capacidades:

            mediana = calcular_mediana_tiempo(
                resultados,
                algoritmo,
                cantidad,
                capacidad
            )

            tiempos.append(mediana)

        plt.plot(
            capacidades,
            tiempos,
            marker="o",
            label=algoritmo
        )

    plt.title("Tiempo de ejecucion segun capacidad del camion")
    plt.xlabel("Capacidad del camion")
    plt.ylabel("Tiempo de ejecucion (segundos)")

    plt.legend()
    plt.grid(True)

    archivo = CARPETA_RESULTADOS / "grafica_tiempo_capacidad.png"

    plt.savefig(
        archivo,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print(f"grafica generada: {archivo}")


# ejecutamos todas las graficas
def generar_graficas():

    # comprobamos que exista el archivo de experimentos
    if not ARCHIVO_EXPERIMENTOS.exists():

        print("error: no se encontro el archivo experimentos.csv")
        return

    # cargamos los resultados
    resultados = cargar_resultados()

    # generamos las graficas
    generar_grafica_tiempo_paquetes(resultados)

    generar_grafica_beneficio(resultados)

    generar_grafica_tiempo_capacidad(resultados)

    print("\nse generaron todas las graficas correctamente")


# ejecutamos las graficas al abrir este archivo
if __name__ == "__main__":
    generar_graficas()
