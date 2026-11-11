
"""
Modulo para generar graficas de rendimiento de los algoritmos.

Analiza los diferentes conjuntos de datos:
- Casos verificables.
- Crecimiento de entrada.
- Capacidad variable.
- Composicion de beneficios.
- Fallo del algoritmo voraz.
"""

import csv
import statistics
from pathlib import Path

import matplotlib.pyplot as plt


# --------------------------------------------------
# RUTAS DEL PROYECTO
# --------------------------------------------------

CARPETA_PROYECTO = Path(__file__).resolve().parent.parent

CARPETA_RESULTADOS = CARPETA_PROYECTO / "resultados"

ARCHIVO_EXPERIMENTOS = CARPETA_RESULTADOS / "experimentos.csv"


ALGORITMOS = [
    "fuerza bruta",
    "programacion dinamica",
    "voraz",
]


# --------------------------------------------------
# CARGAR RESULTADOS
# --------------------------------------------------

def cargar_resultados():

    resultados = []

    with open(
        ARCHIVO_EXPERIMENTOS,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as archivo:

        lector = csv.DictReader(archivo)

        for fila in lector:

            # Excluimos ejecuciones omitidas o con error.
            estado = fila.get("estado", "").strip().lower()

            if estado in ("omitido_por_costo", "error"):
                continue

            # Comprobamos que existan los datos numericos.
            if (
                not fila.get("tiempo_segundos")
                or not fila.get("beneficio_total")
                or not fila.get("peso_total")
            ):
                continue

            try:
                fila["cantidad_paquetes"] = int(
                    fila["cantidad_paquetes"]
                )

                fila["capacidad"] = int(
                    fila["capacidad"]
                )

                fila["beneficio_total"] = int(
                    fila["beneficio_total"]
                )

                fila["peso_total"] = int(
                    fila["peso_total"]
                )

                fila["tiempo_segundos"] = float(
                    fila["tiempo_segundos"]
                )

                fila["operaciones"] = int(
                    fila["operaciones"]
                )

                fila["memoria_kb"] = float(
                    fila["memoria_kb"]
                )

            except (ValueError, TypeError):
                continue

            resultados.append(fila)

    return resultados


# --------------------------------------------------
# CALCULAR MEDIANAS
# --------------------------------------------------

def calcular_mediana(
    resultados,
    algoritmo,
    conjunto,
    capacidad,
    columna
):

    valores = []

    for fila in resultados:

        if (
            fila["algoritmo"] == algoritmo
            and fila["conjunto_datos"] == conjunto
            and fila["capacidad"] == capacidad
        ):

            valores.append(fila[columna])

    if not valores:
        return None

    return statistics.median(valores)


# --------------------------------------------------
# GRAFICA 1:
# CASOS VERIFICABLES
# --------------------------------------------------

def generar_grafica_tiempo_paquetes(resultados):

    cantidades = [10, 15, 20]

    plt.figure(figsize=(10, 6))

    for algoritmo in ALGORITMOS:

        tiempos = []

        for cantidad in cantidades:

            conjunto = f"verificable_{cantidad}.csv"

            mediana = calcular_mediana(
                resultados,
                algoritmo,
                conjunto,
                500,
                "tiempo_segundos"
            )

            tiempos.append(mediana)

        plt.plot(
            cantidades,
            tiempos,
            marker="o",
            label=algoritmo
        )

    plt.title("Tiempo de ejecucion: casos verificables")
    plt.xlabel("Cantidad de paquetes")
    plt.ylabel("Tiempo de ejecucion (segundos)")
    plt.xticks(cantidades)

    plt.legend()
    plt.grid(True)

    archivo = CARPETA_RESULTADOS / "grafica_tiempo_paquetes.png"

    plt.savefig(archivo, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Grafica generada: {archivo}")


# --------------------------------------------------
# GRAFICA 2:
# BENEFICIO EN CASOS VERIFICABLES
# --------------------------------------------------

def generar_grafica_beneficio(resultados):

    cantidades = [10, 15, 20]

    plt.figure(figsize=(10, 6))

    for algoritmo in ALGORITMOS:

        beneficios = []

        for cantidad in cantidades:

            conjunto = f"verificable_{cantidad}.csv"

            mediana = calcular_mediana(
                resultados,
                algoritmo,
                conjunto,
                500,
                "beneficio_total"
            )

            beneficios.append(mediana)

        plt.plot(
            cantidades,
            beneficios,
            marker="o",
            label=algoritmo
        )

    plt.title("Beneficio obtenido: casos verificables")
    plt.xlabel("Cantidad de paquetes")
    plt.ylabel("Beneficio total")
    plt.xticks(cantidades)

    plt.legend()
    plt.grid(True)

    archivo = CARPETA_RESULTADOS / "grafica_beneficio.png"

    plt.savefig(archivo, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Grafica generada: {archivo}")


# --------------------------------------------------
# GRAFICA 3:
# CAPACIDAD VARIABLE
# --------------------------------------------------

def generar_grafica_tiempo_capacidad(resultados):

    capacidades = [100, 500, 2000]

    plt.figure(figsize=(10, 6))

    for algoritmo in ALGORITMOS:

        tiempos = []

        for capacidad in capacidades:

            mediana = calcular_mediana(
                resultados,
                algoritmo,
                "capacidad_variable.csv",
                capacidad,
                "tiempo_segundos"
            )

            tiempos.append(mediana)

        plt.plot(
            capacidades,
            tiempos,
            marker="o",
            label=algoritmo
        )

    plt.title("Tiempo de ejecucion segun capacidad")
    plt.xlabel("Capacidad del camion")
    plt.ylabel("Tiempo de ejecucion (segundos)")
    plt.xticks(capacidades)

    plt.legend()
    plt.grid(True)

    archivo = CARPETA_RESULTADOS / "grafica_tiempo_capacidad.png"

    plt.savefig(archivo, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Grafica generada: {archivo}")


# --------------------------------------------------
# GRAFICA 4:
# CRECIMIENTO DE LA ENTRADA
# --------------------------------------------------

def generar_grafica_crecimiento(resultados):

    cantidades = [50, 100, 200]

    plt.figure(figsize=(10, 6))

    for algoritmo in ALGORITMOS:

        tiempos = []

        for cantidad in cantidades:

            conjunto = f"crecimiento_{cantidad}.csv"

            mediana = calcular_mediana(
                resultados,
                algoritmo,
                conjunto,
                500,
                "tiempo_segundos"
            )

            tiempos.append(mediana)

        plt.plot(
            cantidades,
            tiempos,
            marker="o",
            label=algoritmo
        )

    plt.title("Tiempo de ejecucion segun crecimiento de entrada")
    plt.xlabel("Cantidad de paquetes")
    plt.ylabel("Tiempo de ejecucion (segundos)")
    plt.xticks(cantidades)

    plt.legend()
    plt.grid(True)

    archivo = CARPETA_RESULTADOS / "grafica_crecimiento_entrada.png"

    plt.savefig(archivo, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Grafica generada: {archivo}")


# --------------------------------------------------
# GRAFICA 5:
# COMPOSICION Y FALLO DE VORAZ
# --------------------------------------------------

def generar_grafica_composicion(resultados):

    conjuntos = [
        ("beneficios_aleatorios.csv", 500, "Aleatorios"),
        ("beneficios_correlacionados.csv", 500, "Correlacionados"),
        ("fallo_voraz.csv", 50, "Fallo de voraz"),
    ]

    etiquetas = [
        elemento[2]
        for elemento in conjuntos
    ]

    posiciones = list(range(len(etiquetas)))

    ancho = 0.25

    plt.figure(figsize=(11, 6))

    for indice, algoritmo in enumerate(ALGORITMOS):

        beneficios = []

        for nombre_archivo, capacidad, etiqueta in conjuntos:

            mediana = calcular_mediana(
                resultados,
                algoritmo,
                nombre_archivo,
                capacidad,
                "beneficio_total"
            )

            beneficios.append(
                mediana if mediana is not None else 0
            )

        posiciones_algoritmo = [
            posicion + indice * ancho
            for posicion in posiciones
        ]

        plt.bar(
            posiciones_algoritmo,
            beneficios,
            width=ancho,
            label=algoritmo
        )

    plt.title("Comparacion del beneficio segun composicion")
    plt.xlabel("Tipo de conjunto de datos")
    plt.ylabel("Beneficio total")

    plt.xticks(
        [
            posicion + ancho
            for posicion in posiciones
        ],
        etiquetas
    )

    plt.legend()
    plt.grid(axis="y")

    archivo = CARPETA_RESULTADOS / "grafica_composicion.png"

    plt.savefig(archivo, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Grafica generada: {archivo}")


# --------------------------------------------------
# GRAFICA 9: OPERACIONES SEGUN CANTIDAD DE PAQUETES
# --------------------------------------------------

def generar_grafica_operaciones(resultados):

    cantidades = [50, 100, 200]

    plt.figure(figsize=(10, 6))

    for algoritmo in ALGORITMOS:

        operaciones = []

        for cantidad in cantidades:

            conjunto = f"crecimiento_{cantidad}.csv"

            mediana = calcular_mediana(
                resultados,
                algoritmo,
                conjunto,
                500,
                "operaciones"
            )

            operaciones.append(mediana)

        plt.plot(
            cantidades,
            operaciones,
            marker="o",
            label=algoritmo
        )

    plt.title("Operaciones segun cantidad de paquetes")
    plt.xlabel("Cantidad de paquetes")
    plt.ylabel("Numero de operaciones")
    plt.xticks(cantidades)

    plt.legend()
    plt.grid(True)

    archivo = (
        CARPETA_RESULTADOS /
        "grafica_operaciones.png"
    )

    plt.savefig(archivo, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Grafica generada: {archivo}")


# --------------------------------------------------
# GRAFICA 10: MEMORIA SEGUN CANTIDAD DE PAQUETES
# --------------------------------------------------

def generar_grafica_memoria(resultados):

    cantidades = [50, 100, 200]

    plt.figure(figsize=(10, 6))

    for algoritmo in ALGORITMOS:

        memorias = []

        for cantidad in cantidades:

            conjunto = f"crecimiento_{cantidad}.csv"

            mediana = calcular_mediana(
                resultados,
                algoritmo,
                conjunto,
                500,
                "memoria_kb"
            )

            memorias.append(mediana)

        plt.plot(
            cantidades,
            memorias,
            marker="o",
            label=algoritmo
        )

    plt.title("Consumo de memoria segun cantidad de paquetes")
    plt.xlabel("Cantidad de paquetes")
    plt.ylabel("Memoria utilizada (KB)")
    plt.xticks(cantidades)

    plt.legend()
    plt.grid(True)

    archivo = (
        CARPETA_RESULTADOS /
        "grafica_memoria.png"
    )

    plt.savefig(archivo, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Grafica generada: {archivo}")


# --------------------------------------------------
# GRAFICAS DE RESULTADOS MANUALES
# --------------------------------------------------

def generar_graficas_manuales(resultados):

    if not resultados:
        raise ValueError(
            "Primero debes ejecutar al menos un algoritmo."
        )

    CARPETA_RESULTADOS.mkdir(
        parents=True,
        exist_ok=True
    )

    algoritmos = []
    beneficios = []
    pesos = []
    tiempos = []

    for resultado in resultados:

        algoritmos.append(resultado["algoritmo"])
        beneficios.append(resultado["beneficio_total"])
        pesos.append(resultado["peso_total"])
        tiempos.append(resultado["tiempo_segundos"])

    # ----------------------------------------------
    # GRAFICA 6: BENEFICIO TOTAL
    # ----------------------------------------------

    plt.figure(figsize=(9, 5))

    barras = plt.bar(algoritmos, beneficios)

    plt.title("Comparacion de beneficio: datos manuales")
    plt.xlabel("Algoritmo")
    plt.ylabel("Beneficio total")
    plt.grid(axis="y")

    for barra, valor in zip(barras, beneficios):
        plt.text(
            barra.get_x() + barra.get_width() / 2,
            barra.get_height(),
            str(valor),
            ha="center",
            va="bottom"
        )

    archivo = (
        CARPETA_RESULTADOS /
        "grafica_manual_beneficio.png"
    )

    plt.savefig(archivo, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Grafica generada: {archivo}")

    # ----------------------------------------------
    # GRAFICA 7: PESO TOTAL
    # ----------------------------------------------

    plt.figure(figsize=(9, 5))

    barras = plt.bar(algoritmos, pesos)

    plt.title("Comparacion de peso: datos manuales")
    plt.xlabel("Algoritmo")
    plt.ylabel("Peso total")
    plt.grid(axis="y")

    for barra, valor in zip(barras, pesos):
        plt.text(
            barra.get_x() + barra.get_width() / 2,
            barra.get_height(),
            str(valor),
            ha="center",
            va="bottom"
        )

    archivo = (
        CARPETA_RESULTADOS /
        "grafica_manual_peso.png"
    )

    plt.savefig(archivo, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Grafica generada: {archivo}")

    # ----------------------------------------------
    # GRAFICA 8: TIEMPO DE EJECUCION
    # ----------------------------------------------

    plt.figure(figsize=(9, 5))

    barras = plt.bar(algoritmos, tiempos)

    plt.title("Comparacion de tiempo: datos manuales")
    plt.xlabel("Algoritmo")
    plt.ylabel("Tiempo de ejecucion (segundos)")
    plt.grid(axis="y")

    for barra, valor in zip(barras, tiempos):
        plt.text(
            barra.get_x() + barra.get_width() / 2,
            barra.get_height(),
            f"{valor:.8f}",
            ha="center",
            va="bottom",
            fontsize=8
        )

    archivo = (
        CARPETA_RESULTADOS /
        "grafica_manual_tiempo.png"
    )

    plt.savefig(archivo, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Grafica generada: {archivo}")

    print("\nLas tres graficas manuales se generaron correctamente.")

# --------------------------------------------------
# EJECUTAR TODAS LAS GRAFICAS
# --------------------------------------------------

def generar_graficas():

    if not ARCHIVO_EXPERIMENTOS.exists():

        print("Error: no se encontro experimentos.csv")
        return

    CARPETA_RESULTADOS.mkdir(
        parents=True,
        exist_ok=True
    )

    resultados = cargar_resultados()

    if not resultados:

        print("Error: no existen resultados validos.")
        return

    print(f"\nRegistros validos: {len(resultados)}")

    generar_grafica_tiempo_paquetes(resultados)

    generar_grafica_beneficio(resultados)

    generar_grafica_tiempo_capacidad(resultados)

    generar_grafica_crecimiento(resultados)

    generar_grafica_composicion(resultados)

    generar_grafica_operaciones(resultados)

    generar_grafica_memoria(resultados)

    print("\nTodas las graficas se generaron correctamente.")


if __name__ == "__main__":
    generar_graficas()
