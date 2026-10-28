
"""
algoritmo de fuerza bruta para seleccionar paquetes
"""

import time
from itertools import combinations


def fuerza_bruta(paquetes, capacidad):
    # guardamos el momento en que empieza el algoritmo
    inicio = time.perf_counter()

    # revisamos que la capacidad sea un entero no negativo
    if type(capacidad) is not int or capacidad < 0:
        raise ValueError("la capacidad debe ser un entero no negativo")

    # revisamos que los datos de los paquetes sean validos
    for paquete in paquetes:
        if type(paquete.peso) is not int or paquete.peso <= 0:
            raise ValueError("el peso debe ser un entero positivo")

        if type(paquete.beneficio) is not int or paquete.beneficio < 0:
            raise ValueError("el beneficio debe ser un entero no negativo")

    # guardamos el mejor beneficio encontrado
    mejor_beneficio = 0

    # guardamos el peso de la mejor seleccion
    mejor_peso = 0

    # guardamos los paquetes de la mejor seleccion
    mejores_paquetes = []

    # revisamos todas las cantidades posibles de paquetes
    for cantidad in range(len(paquetes) + 1):
        # generamos todas las combinaciones de esa cantidad
        for combinacion in combinations(paquetes, cantidad):
            # calculamos el peso de la combinacion actual
            peso_total = sum(
                paquete.peso for paquete in combinacion
            )

            # descartamos las combinaciones que superan la capacidad
            if peso_total > capacidad:
                continue

            # calculamos el beneficio de la combinacion actual
            beneficio_total = sum(
                paquete.beneficio for paquete in combinacion
            )

            # guardamos la combinacion si mejora el resultado
            if beneficio_total > mejor_beneficio:
                mejor_beneficio = beneficio_total
                mejor_peso = peso_total
                mejores_paquetes = list(combinacion)

    # calculamos la capacidad que queda libre
    capacidad_restante = capacidad - mejor_peso

    # medimos el tiempo utilizado por el algoritmo
    tiempo_segundos = time.perf_counter() - inicio

    # devolvemos la mejor seleccion encontrada
    return {
        "algoritmo": "fuerza bruta",
        "seleccionados": mejores_paquetes,
        "peso_total": mejor_peso,
        "beneficio_total": mejor_beneficio,
        "capacidad_restante": capacidad_restante,
        "tiempo_segundos": tiempo_segundos,
        "estado": "optima",
        "garantia_optimalidad": True,
    }
