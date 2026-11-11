
"""
Modulo para ejecutar experimentos y comparar algoritmos
de optimizacion de carga de camion.

Genera diferentes archivos CSV y ejecuta:
- Fuerza bruta
- Programacion dinamica
- Voraz
"""

import csv
import random
import time
import tracemalloc
from pathlib import Path

from modelos.paquete import Paquete

from algoritmos.fuerza_bruta import fuerza_bruta
from algoritmos.programacion_dinamica import programacion_dinamica
from algoritmos.voraz import voraz


# --------------------------------------------------
# RUTAS DEL PROYECTO
# --------------------------------------------------

CARPETA_PROYECTO = Path(__file__).resolve().parent.parent
CARPETA_DATOS = CARPETA_PROYECTO / "datos"
CARPETA_RESULTADOS = CARPETA_PROYECTO / "resultados"


# --------------------------------------------------
# GENERACION DE CONJUNTOS DE DATOS
# --------------------------------------------------

def crear_csv(nombre, paquetes):
    """Guarda una lista de paquetes en un archivo CSV."""

    CARPETA_DATOS.mkdir(parents=True, exist_ok=True)

    ruta = CARPETA_DATOS / nombre

    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)

        escritor.writerow(["id", "peso", "beneficio"])

        for paquete in paquetes:
            escritor.writerow([
                paquete["id"],
                paquete["peso"],
                paquete["beneficio"]
            ])

    print(f"CSV creado: {ruta.name}")


def generar_datos_aleatorios(cantidad, semilla):
    """Genera pesos y beneficios aleatorios."""

    rng = random.Random(semilla)
    paquetes = []

    for i in range(cantidad):
        paquetes.append({
            "id": f"P{i + 1}",
            "peso": rng.randint(1, 50),
            "beneficio": rng.randint(1, 200)
        })

    return paquetes


def generar_datos_correlacionados(cantidad, semilla):
    """Genera beneficios relacionados con el peso."""

    rng = random.Random(semilla)
    paquetes = []

    for i in range(cantidad):
        peso = rng.randint(1, 50)
        beneficio = peso * 3 + rng.randint(0, 30)

        paquetes.append({
            "id": f"P{i + 1}",
            "peso": peso,
            "beneficio": beneficio
        })

    return paquetes


def generar_datos_fallo_voraz():
    """
    Caso diseñado para mostrar que voraz no siempre
    encuentra la solucion optima.

    Capacidad: 50
    Optimo: P2 + P3 = beneficio 220
    Voraz: P1 + P2 = beneficio 160
    """

    return [
        {"id": "P1", "peso": 10, "beneficio": 60},
        {"id": "P2", "peso": 20, "beneficio": 100},
        {"id": "P3", "peso": 30, "beneficio": 120},
    ]


def preparar_datasets():
    """Crea todos los CSV necesarios para los experimentos."""

    print("\nGENERANDO CONJUNTOS DE DATOS")
    print("-" * 45)

    # 1. Casos verificables: 10, 15 y 20 paquetes.
    for cantidad in [10, 15, 20]:
        paquetes = generar_datos_aleatorios(
            cantidad,
            semilla=100 + cantidad
        )

        crear_csv(
            f"verificable_{cantidad}.csv",
            paquetes
        )

    # 2. Crecimiento de entrada: 50, 100 y 200.
    for cantidad in [50, 100, 200]:
        paquetes = generar_datos_aleatorios(
            cantidad,
            semilla=200 + cantidad
        )

        crear_csv(
            f"crecimiento_{cantidad}.csv",
            paquetes
        )

    # 3. Capacidad variable: una misma lista de 50 paquetes.
    paquetes = generar_datos_aleatorios(
        50,
        semilla=350
    )

    crear_csv("capacidad_variable.csv", paquetes)

    # 4. Composicion distinta.
    crear_csv(
        "beneficios_aleatorios.csv",
        generar_datos_aleatorios(50, 401)
    )

    crear_csv(
        "beneficios_correlacionados.csv",
        generar_datos_correlacionados(50, 402)
    )

    crear_csv(
        "fallo_voraz.csv",
        generar_datos_fallo_voraz()
    )

    print("\nTodos los conjuntos de datos fueron creados.")


# --------------------------------------------------
# LECTURA DE ARCHIVOS CSV
# --------------------------------------------------

def leer_paquetes_csv(nombre):
    """Lee y valida los paquetes de un archivo CSV."""

    ruta = CARPETA_DATOS / nombre

    paquetes = []
    identificadores = set()

    with open(ruta, "r", newline="", encoding="utf-8-sig") as archivo:
        lector = csv.DictReader(archivo)

        columnas = {"id", "peso", "beneficio"}

        if not lector.fieldnames or not columnas.issubset(lector.fieldnames):
            raise ValueError(
                f"El archivo {nombre} debe contener id, peso y beneficio."
            )

        for numero, fila in enumerate(lector, start=2):
            identificador = fila["id"].strip()

            if not identificador:
                raise ValueError(f"ID vacio en la fila {numero}.")

            if identificador in identificadores:
                raise ValueError(f"ID duplicado: {identificador}")

            peso = int(fila["peso"])
            beneficio = int(fila["beneficio"])

            if peso <= 0:
                raise ValueError(f"Peso invalido en la fila {numero}.")

            if beneficio < 0:
                raise ValueError(
                    f"Beneficio negativo en la fila {numero}."
                )

            identificadores.add(identificador)

            paquetes.append(
                Paquete(identificador, peso, beneficio)
            )

    return paquetes


# --------------------------------------------------
# MEDICION DE ALGORITMOS
# --------------------------------------------------

def ejecutar_medicion(algoritmo, paquetes, capacidad):
    """Mide el tiempo, las operaciones y la memoria de un algoritmo."""

    # 1. Medimos el tiempo sin activar tracemalloc
    inicio = time.perf_counter()

    resultado = algoritmo(paquetes, capacidad)

    tiempo = time.perf_counter() - inicio

    # 2. Medimos la memoria en una segunda ejecucion
    tracemalloc.start()

    try:
        algoritmo(paquetes, capacidad)

        memoria_actual, memoria_pico = tracemalloc.get_traced_memory()

    finally:
        tracemalloc.stop()

    # Convertimos los bytes a kilobytes
    memoria_kb = memoria_pico / 1024

    # Obtenemos el contador total de operaciones
    operaciones = resultado.get("operaciones", 0)

    return resultado, tiempo, operaciones, memoria_kb

# --------------------------------------------------
# REGISTRO DE RESULTADOS
# --------------------------------------------------

def guardar_resultados(resultados):

    CARPETA_RESULTADOS.mkdir(parents=True, exist_ok=True)

    archivo = CARPETA_RESULTADOS / "experimentos.csv"

    columnas = [
        "conjunto_datos",
        "tipo_experimento",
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
        "operaciones",
        "memoria_kb",
    ]

    with open(archivo, "w", newline="", encoding="utf-8") as csvfile:
        escritor = csv.DictWriter(
            csvfile,
            fieldnames=columnas
        )

        escritor.writeheader()
        escritor.writerows(resultados)

    print(f"\nResultados guardados en: {archivo}")


# --------------------------------------------------
# DEFINICION DE EXPERIMENTOS
# --------------------------------------------------

def obtener_experimentos():

    experimentos = []

    # Casos verificables.
    for cantidad in [10, 15, 20]:
        experimentos.append({
            "archivo": f"verificable_{cantidad}.csv",
            "tipo": "casos_verificables",
            "capacidades": [500],
            "semilla": 100 + cantidad
        })

    # Crecimiento de la entrada.
    for cantidad in [50, 100, 200]:
        experimentos.append({
            "archivo": f"crecimiento_{cantidad}.csv",
            "tipo": "crecimiento_entrada",
            "capacidades": [500],
            "semilla": 200 + cantidad
        })

    # Capacidad variable.
    experimentos.append({
        "archivo": "capacidad_variable.csv",
        "tipo": "capacidad_variable",
        "capacidades": [100, 500, 2000],
        "semilla": 350
    })

    # Composicion distinta.
    experimentos.append({
        "archivo": "beneficios_aleatorios.csv",
        "tipo": "beneficios_aleatorios",
        "capacidades": [500],
        "semilla": 401
    })

    experimentos.append({
        "archivo": "beneficios_correlacionados.csv",
        "tipo": "beneficios_correlacionados",
        "capacidades": [500],
        "semilla": 402
    })

    experimentos.append({
        "archivo": "fallo_voraz.csv",
        "tipo": "caso_fallo_voraz",
        "capacidades": [50],
        "semilla": 0
    })

    return experimentos


# --------------------------------------------------
# EJECUCION GENERAL
# --------------------------------------------------

def ejecutar_experimentos():

    preparar_datasets()

    algoritmos = [
        ("fuerza bruta", fuerza_bruta),
        ("programacion dinamica", programacion_dinamica),
        ("voraz", voraz),
    ]

    repeticiones = 5
    resultados = []

    experimentos = obtener_experimentos()

    print("\nINICIANDO EXPERIMENTOS")
    print("-" * 45)

    for experimento in experimentos:

        nombre_archivo = experimento["archivo"]
        tipo = experimento["tipo"]

        paquetes = leer_paquetes_csv(nombre_archivo)
        cantidad = len(paquetes)

        print(f"\nArchivo: {nombre_archivo}")
        print(f"Paquetes: {cantidad}")

        for capacidad in experimento["capacidades"]:

            print(f"Capacidad: {capacidad}")

            for repeticion in range(1, repeticiones + 1):

                for nombre, algoritmo in algoritmos:

                    # Fuerza bruta se limita a 20 paquetes.
                    if nombre == "fuerza bruta" and cantidad > 20:

                        resultados.append({
                            "conjunto_datos": nombre_archivo,
                            "tipo_experimento": tipo,
                            "algoritmo": nombre,
                            "cantidad_paquetes": cantidad,
                            "capacidad": capacidad,
                            "semilla": experimento["semilla"],
                            "repeticion": repeticion,
                            "estado": "omitido_por_costo",
                            "factible": "",
                            "beneficio_total": "",
                            "peso_total": "",
                            "tiempo_segundos": "",
                            "garantia_optimalidad": True,
                            "operaciones": "",
                            "memoria_kb": "",
                        })

                        continue

                    try:
                        resultado, tiempo, operaciones, memoria_kb = ejecutar_medicion(
                            algoritmo,
                            paquetes,
                            capacidad
                            )

                        factible = (
                            resultado["peso_total"] <= capacidad
                        )

                        resultados.append({
                            "conjunto_datos": nombre_archivo,
                            "tipo_experimento": tipo,
                            "algoritmo": nombre,
                            "cantidad_paquetes": cantidad,
                            "capacidad": capacidad,
                            "semilla": experimento["semilla"],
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
                            "operaciones": operaciones,
                            "memoria_kb": memoria_kb,
                        })

                        print(
                            f"  {nombre}: "
                            f"beneficio={resultado['beneficio_total']}, "
                            f"tiempo={tiempo:.6f}s"
                            f"operaciones={operaciones}, "
                            f"memoria={memoria_kb:.2f} KB"
                        )

                    except Exception as error:
                        print(f"Error en {nombre}: {error}")

                        resultados.append({
                            "conjunto_datos": nombre_archivo,
                            "tipo_experimento": tipo,
                            "algoritmo": nombre,
                            "cantidad_paquetes": cantidad,
                            "capacidad": capacidad,
                            "semilla": experimento["semilla"],
                            "repeticion": repeticion,
                            "estado": "error",
                            "factible": "",
                            "beneficio_total": "",
                            "peso_total": "",
                            "tiempo_segundos": "",
                            "garantia_optimalidad": "",
                            "operaciones": "",
                            "memoria_kb": "",
                        })

    guardar_resultados(resultados)

    print("\nEXPERIMENTOS FINALIZADOS")


if __name__ == "__main__":
    ejecutar_experimentos()
