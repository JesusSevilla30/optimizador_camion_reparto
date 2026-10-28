
"""
algoritmo voraz para seleccionar paquetes del camion
"""

import time


def voraz(paquetes, capacidad):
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

    # ordenamos los paquetes por beneficio respecto a su peso
    # los paquetes con mejor relacion se revisan primero
    paquetes_ordenados = sorted(
        paquetes,
        key=lambda paquete: (
            paquete.beneficio / paquete.peso,
            paquete.beneficio,
            -paquete.peso,
        ),
        reverse=True,
    )

    # guardamos los paquetes elegidos
    seleccionados = []

    # guardamos el peso que llevamos cargado
    peso_total = 0

    # revisamos cada paquete en el orden calculado
    for paquete in paquetes_ordenados:
        # comprobamos si el paquete cabe en el camion
        if peso_total + paquete.peso <= capacidad:
            # agregamos el paquete a la carga
            seleccionados.append(paquete)

            # actualizamos el peso utilizado
            peso_total += paquete.peso

    # calculamos el beneficio total de la carga
    beneficio_total = sum(
        paquete.beneficio for paquete in seleccionados
    )

    # calculamos la capacidad que queda libre
    capacidad_restante = capacidad - peso_total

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
    }
