
"""
Algoritmo de fuerza bruta para seleccionar paquetes.
Incluye conteo de operaciones básicas.
"""

import time
from itertools import combinations


def fuerza_bruta(paquetes, capacidad):

    inicio = time.perf_counter()

    # Validar capacidad.
    if type(capacidad) is not int or capacidad < 0:
        raise ValueError(
            "La capacidad debe ser un entero no negativo"
        )

    # Validar paquetes.
    for paquete in paquetes:

        if type(paquete.peso) is not int or paquete.peso <= 0:
            raise ValueError(
                "El peso debe ser un entero positivo"
            )

        if type(paquete.beneficio) is not int or paquete.beneficio < 0:
            raise ValueError(
                "El beneficio debe ser un entero no negativo"
            )

    # Contadores de operaciones.
    subconjuntos_generados = 0
    paquetes_revisados = 0
    sumas = 0
    comparaciones = 0

    # Mejor solución encontrada.
    mejor_beneficio = 0
    mejor_peso = 0
    mejores_paquetes = []

    # Revisar todas las cantidades posibles.
    for cantidad in range(len(paquetes) + 1):

        for combinacion in combinations(paquetes, cantidad):

            subconjuntos_generados += 1

            # Calcular peso.
            peso_total = 0

            for paquete in combinacion:
                peso_total += paquete.peso
                paquetes_revisados += 1
                sumas += 1

            # Comprobar capacidad.
            comparaciones += 1

            if peso_total > capacidad:
                continue

            # Calcular beneficio.
            beneficio_total = 0

            for paquete in combinacion:
                beneficio_total += paquete.beneficio
                paquetes_revisados += 1
                sumas += 1

            # Comparar con el mejor beneficio.
            comparaciones += 1

            if beneficio_total > mejor_beneficio:

                mejor_beneficio = beneficio_total
                mejor_peso = peso_total
                mejores_paquetes = list(combinacion)

    # Calcular capacidad restante.
    capacidad_restante = capacidad - mejor_peso

    # Calcular tiempo.
    tiempo_segundos = time.perf_counter() - inicio

    # Total de operaciones contabilizadas.
    operaciones = (
        subconjuntos_generados
        + paquetes_revisados
        + sumas
        + comparaciones
    )

    return {
        "algoritmo": "fuerza bruta",
        "seleccionados": mejores_paquetes,
        "peso_total": mejor_peso,
        "beneficio_total": mejor_beneficio,
        "capacidad_restante": capacidad_restante,
        "tiempo_segundos": tiempo_segundos,
        "subconjuntos_generados": subconjuntos_generados,
        "paquetes_revisados": paquetes_revisados,
        "sumas": sumas,
        "comparaciones": comparaciones,
        "operaciones": operaciones,
        "estado": "optima",
        "garantia_optimalidad": True,
    }
