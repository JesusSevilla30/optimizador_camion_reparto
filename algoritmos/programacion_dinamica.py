
"""
algoritmo de programacion dinamica para seleccionar paquetes
"""

import time


def programacion_dinamica(paquetes, capacidad):
    # guardamos el momento en que empieza el algoritmo
    inicio = time.perf_counter()

    # contadores de operaciones
    celdas_inicializadas = 0
    celdas_evaluadas = 0
    comparaciones_capacidad = 0
    sumas_beneficio = 0
    comparaciones_beneficio = 0
    comparaciones_reconstruccion = 0
    paquetes_revisados_resultado = 0
    sumas_resultado = 0

    # revisamos que la capacidad sea un entero no negativo
    if type(capacidad) is not int or capacidad < 0:
        raise ValueError("la capacidad debe ser un entero no negativo")

    # revisamos que cada paquete tenga datos validos
    for paquete in paquetes:
        if type(paquete.peso) is not int or paquete.peso <= 0:
            raise ValueError("el peso debe ser un entero positivo")

        if type(paquete.beneficio) is not int or paquete.beneficio < 0:
            raise ValueError("el beneficio debe ser un entero no negativo")

    # guardamos la cantidad de paquetes disponibles
    cantidad = len(paquetes)

    # creamos la tabla para guardar los mejores beneficios
    tabla = [
        [0] * (capacidad + 1)
        for _ in range(cantidad + 1)
    ]

    # contamos las celdas inicializadas
    celdas_inicializadas = (cantidad + 1) * (capacidad + 1)

    # revisamos los paquetes uno por uno
    for i in range(1, cantidad + 1):

        # obtenemos el paquete que estamos analizando
        paquete = paquetes[i - 1]

        # guardamos su peso y su beneficio
        peso = paquete.peso
        beneficio = paquete.beneficio

        # revisamos cada capacidad posible
        for c in range(capacidad + 1):

            # contamos la celda que estamos evaluando
            celdas_evaluadas += 1

            # guardamos el mejor resultado sin elegir este paquete
            sin_paquete = tabla[i - 1][c]

            # empezamos con la opcion de no elegirlo
            tabla[i][c] = sin_paquete

            # revisamos si el paquete cabe
            comparaciones_capacidad += 1

            if peso <= c:

                # calculamos el beneficio si elegimos este paquete
                con_paquete = tabla[i - 1][c - peso] + beneficio
                sumas_beneficio += 1

                # comparamos las dos opciones
                comparaciones_beneficio += 1

                if con_paquete > sin_paquete:
                    tabla[i][c] = con_paquete

    # guardamos la capacidad para reconstruir la solucion
    capacidad_actual = capacidad

    # guardamos los paquetes elegidos
    seleccionados = []

    # recorremos la tabla desde el ultimo paquete
    for i in range(cantidad, 0, -1):

        # contamos la comparacion de reconstruccion
        comparaciones_reconstruccion += 1

        if tabla[i][capacidad_actual] != tabla[i - 1][capacidad_actual]:

            # obtenemos el paquete seleccionado
            paquete = paquetes[i - 1]

            # agregamos el paquete a la seleccion
            seleccionados.append(paquete)

            # reducimos la capacidad disponible
            capacidad_actual -= paquete.peso

    # ordenamos los paquetes como aparecian originalmente
    seleccionados.reverse()

    # calculamos el peso y beneficio total
    peso_total = 0
    beneficio_total = 0

    for paquete in seleccionados:
        paquetes_revisados_resultado += 1

        peso_total += paquete.peso
        beneficio_total += paquete.beneficio

        # contamos las dos sumas realizadas
        sumas_resultado += 2

    # calculamos cuanto espacio queda libre
    capacidad_restante = capacidad - peso_total

    # calculamos el total de operaciones
    operaciones = (
        celdas_inicializadas
        + celdas_evaluadas
        + comparaciones_capacidad
        + sumas_beneficio
        + comparaciones_beneficio
        + comparaciones_reconstruccion
        + paquetes_revisados_resultado
        + sumas_resultado
    )

    # medimos el tiempo utilizado
    tiempo_segundos = time.perf_counter() - inicio

    # devolvemos la solucion y sus resultados
    return {
        "algoritmo": "programacion dinamica",
        "seleccionados": seleccionados,
        "peso_total": peso_total,
        "beneficio_total": beneficio_total,
        "capacidad_restante": capacidad_restante,
        "tiempo_segundos": tiempo_segundos,
        "estado": "optima",
        "garantia_optimalidad": True,

        # metricas de rendimiento
        "celdas_inicializadas": celdas_inicializadas,
        "celdas_evaluadas": celdas_evaluadas,
        "comparaciones_capacidad": comparaciones_capacidad,
        "sumas_beneficio": sumas_beneficio,
        "comparaciones_beneficio": comparaciones_beneficio,
        "comparaciones_reconstruccion": comparaciones_reconstruccion,
        "paquetes_revisados_resultado": paquetes_revisados_resultado,
        "sumas_resultado": sumas_resultado,
        "operaciones": operaciones,
    }
