
"""
algoritmo voraz para seleccionar paquetes del camion
"""

import time


def voraz(paquetes, capacidad):
    # guardamos el momento en que empieza el algoritmo
    inicio = time.perf_counter()

    # contadores de operaciones
    paquetes_revisados = 0
    divisiones = 0
    comparaciones_ordenamiento = 0
    comparaciones_capacidad = 0
    sumas_peso = 0
    paquetes_seleccionados = 0
    sumas_beneficio = 0

    # revisamos que la capacidad sea un entero no negativo
    if type(capacidad) is not int or capacidad < 0:
        raise ValueError("la capacidad debe ser un entero no negativo")

    # revisamos que los datos de los paquetes sean validos
    for paquete in paquetes:
        if type(paquete.peso) is not int or paquete.peso <= 0:
            raise ValueError("el peso debe ser un entero positivo")

        if type(paquete.beneficio) is not int or paquete.beneficio < 0:
            raise ValueError("el beneficio debe ser un entero no negativo")

        paquetes_revisados += 1

    # calculamos la relacion beneficio/peso de cada paquete
    relaciones = []

    for paquete in paquetes:
        relacion = paquete.beneficio / paquete.peso
        divisiones += 1

        relaciones.append((paquete, relacion))

    # contamos las comparaciones realizadas durante el ordenamiento
    # sorted utiliza Timsort, por lo que se cuenta mediante comparador
    from functools import cmp_to_key

    def comparar(a, b):
        nonlocal comparaciones_ordenamiento

        comparaciones_ordenamiento += 1

        paquete_a, relacion_a = a
        paquete_b, relacion_b = b

        # primero comparamos la relacion beneficio/peso
        if relacion_a != relacion_b:
            return -1 if relacion_a > relacion_b else 1

        # en empate, preferimos mayor beneficio
        if paquete_a.beneficio != paquete_b.beneficio:
            return -1 if paquete_a.beneficio > paquete_b.beneficio else 1

        # finalmente, preferimos menor peso
        if paquete_a.peso != paquete_b.peso:
            return -1 if paquete_a.peso < paquete_b.peso else 1

        return 0

    paquetes_ordenados = sorted(
        relaciones,
        key=cmp_to_key(comparar)
    )

    # guardamos los paquetes elegidos
    seleccionados = []

    # guardamos el peso que llevamos cargado
    peso_total = 0

    # revisamos cada paquete en el orden calculado
    for paquete, relacion in paquetes_ordenados:

        # comprobamos si el paquete cabe en el camion
        comparaciones_capacidad += 1
        sumas_peso += 1

        if peso_total + paquete.peso <= capacidad:

            # agregamos el paquete a la carga
            seleccionados.append(paquete)
            paquetes_seleccionados += 1

            # actualizamos el peso utilizado
            peso_total += paquete.peso

    # calculamos el beneficio total de la carga
    beneficio_total = 0

    for paquete in seleccionados:
        beneficio_total += paquete.beneficio
        sumas_beneficio += 1

    # calculamos la capacidad que queda libre
    capacidad_restante = capacidad - peso_total

    # total de operaciones contabilizadas
    operaciones = (
        paquetes_revisados
        + divisiones
        + comparaciones_ordenamiento
        + comparaciones_capacidad
        + sumas_peso
        + paquetes_seleccionados
        + sumas_beneficio
    )

    # medimos el tiempo utilizado por el algoritmo
    tiempo_segundos = time.perf_counter() - inicio

    # devolvemos la solucion y sus resultados
    return {
        "algoritmo": "voraz",
        "seleccionados": seleccionados,
        "peso_total": peso_total,
        "beneficio_total": beneficio_total,
        "capacidad_restante": capacidad_restante,
        "tiempo_segundos": tiempo_segundos,
        "estado": "factible sin garantia de optimalidad",
        "garantia_optimalidad": False,

        # metricas de rendimiento
        "paquetes_revisados": paquetes_revisados,
        "divisiones": divisiones,
        "comparaciones_ordenamiento": comparaciones_ordenamiento,
        "comparaciones_capacidad": comparaciones_capacidad,
        "sumas_peso": sumas_peso,
        "paquetes_seleccionados": paquetes_seleccionados,
        "sumas_beneficio": sumas_beneficio,
        "operaciones": operaciones,
    }
