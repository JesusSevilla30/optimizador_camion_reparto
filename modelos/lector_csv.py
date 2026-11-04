
"""
lector de archivos csv para los paquetes del camion
"""

import csv

from modelos.paquete import Paquete


def cargar_paquetes(ruta_archivo):
    # guardamos los paquetes que se van leyendo
    paquetes = []

    # guardamos los identificadores para evitar que se repitan
    identificadores = set()

    # abrimos el archivo csv para leer sus datos
    with open(ruta_archivo, "r", encoding="utf-8-sig", newline="") as archivo:

        # usamos el encabezado para identificar las columnas
        lector = csv.DictReader(archivo)

        # comprobamos que existan las columnas necesarias
        columnas = {"id", "peso", "beneficio"}

        if lector.fieldnames is None or not columnas.issubset(
            set(lector.fieldnames)
        ):
            raise ValueError(
                "el archivo debe tener las columnas id peso y beneficio"
            )

        # recorremos cada fila del archivo
        for numero_fila, fila in enumerate(lector, start=2):

            # obtenemos el identificador del paquete
            identificador = fila["id"].strip()

            # comprobamos que el identificador no este vacio
            if not identificador:
                raise ValueError(
                    f"el identificador esta vacio en la fila {numero_fila}"
                )

            # comprobamos que el identificador no se repita
            if identificador in identificadores:
                raise ValueError(
                    f"el identificador {identificador} esta repetido"
                )

            # guardamos el identificador para futuras comprobaciones
            identificadores.add(identificador)

            try:
                # convertimos el peso y el beneficio a numeros enteros
                peso = int(fila["peso"])
                beneficio = int(fila["beneficio"])

            except (ValueError, TypeError):
                raise ValueError(
                    f"el peso y el beneficio deben ser enteros "
                    f"en la fila {numero_fila}"
                )

            # comprobamos que el peso sea positivo
            if peso <= 0:
                raise ValueError(
                    f"el peso debe ser positivo en la fila {numero_fila}"
                )

            # comprobamos que el beneficio no sea negativo
            if beneficio < 0:
                raise ValueError(
                    f"el beneficio no puede ser negativo "
                    f"en la fila {numero_fila}"
                )

            # creamos el objeto que representa al paquete
            paquete = Paquete(
                identificador,
                peso,
                beneficio,
            )

            # agregamos el paquete a nuestra lista
            paquetes.append(paquete)

    # devolvemos todos los paquetes que se leyeron
    return paquetes
