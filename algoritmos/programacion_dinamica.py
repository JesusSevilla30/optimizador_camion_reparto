
"""
algoritmo de programacion dinamica para seleccionar paquetes
"""

import time


def programacion_dinamica(paquetes, capacidad):
    # guardamos el momento en que empieza el algoritmo
    inicio = time.perf_counter()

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

    # creamos una tabla para guardar los mejores beneficios
    # cada fila representa los paquetes que podemos considerar
    # cada columna representa una capacidad disponible
    tabla = [
        [0] * (capacidad + 1)
        for _ in range(cantidad + 1)
    ]

    # revisamos los paquetes uno por uno
    for i in range(1, cantidad + 1):
        # obtenemos el paquete que estamos analizando
        paquete = paquetes[i - 1]

        # guardamos su peso y su beneficio
        peso = paquete.peso
        beneficio = paquete.beneficio

        # revisamos cada capacidad posible
        for c in range(capacidad + 1):
            # guardamos el mejor resultado sin elegir este paquete
            sin_paquete = tabla[i - 1][c]

            # empezamos con la opcion de no elegirlo
            tabla[i][c] = sin_paquete

            # revisamos si el paquete cabe en la capacidad disponible
            if peso <= c:
                # calculamos el beneficio si elegimos este paquete
                con_paquete = (
                    tabla[i - 1][c - peso] + beneficio
                )

                # guardamos la opcion que da mayor beneficio
                if con_paquete > sin_paquete:
                    tabla[i][c] = con_paquete

    # guardamos la capacidad completa para reconstruir la solucion
    capacidad_actual = capacidad

    # guardamos los paquetes elegidos
    seleccionados = []

    # recorremos la tabla desde el ultimo paquete
    for i in range(cantidad, 0, -1):
        # revisamos si el resultado cambia al incluir este paquete
        if tabla[i][capacidad_actual] != tabla[i - 1][capacidad_actual]:
            # obtenemos el paquete que forma parte de la solucion
            paquete = paquetes[i - 1]

            # agregamos el paquete a la seleccion
            seleccionados.append(paquete)

            # reducimos la capacidad disponible
            capacidad_actual -= paquete.peso

    # ordenamos los paquetes como aparecian en el archivo original
    seleccionados.reverse()

    # calculamos el peso total de los paquetes elegidos
    peso_total = sum(
        paquete.peso for paquete in seleccionados
    )

    # calculamos el beneficio total de la seleccion
    beneficio_total = sum(
        paquete.beneficio for paquete in seleccionados
    )

    # calculamos cuanto espacio queda libre en el camion
    capacidad_restante = capacidad - peso_total

    # medimos el tiempo utilizado por el algoritmo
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
    }
