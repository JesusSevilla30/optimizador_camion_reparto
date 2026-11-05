
"""
modulo para generar un reporte de experimentos en excel
"""

import csv
import statistics
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.drawing.image import Image as ExcelImage
from openpyxl.utils import get_column_letter


# obtenemos la carpeta principal del proyecto
CARPETA_PROYECTO = Path(__file__).resolve().parent.parent

# definimos las carpetas y archivos
CARPETA_RESULTADOS = CARPETA_PROYECTO / "resultados"

ARCHIVO_CSV = CARPETA_RESULTADOS / "experimentos.csv"

ARCHIVO_EXCEL = (
    CARPETA_RESULTADOS / "reporte_experimentos.xlsx"
)


# definimos los nombres de las graficas
GRAFICAS = [
    "grafica_tiempo_paquetes.png",
    "grafica_beneficio.png",
    "grafica_tiempo_capacidad.png",
]


# leemos los resultados del csv
def cargar_resultados():

    resultados = []

    with open(
        ARCHIVO_CSV,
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

            fila["semilla"] = int(
                fila["semilla"]
            )

            fila["repeticion"] = int(
                fila["repeticion"]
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

            resultados.append(fila)

    return resultados


# aplicamos formato a los encabezados
def aplicar_formato_encabezado(hoja):

    for celda in hoja[1]:

        celda.font = Font(
            bold=True,
            color="FFFFFF"
        )

        celda.fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78"
        )

        celda.alignment = Alignment(
            horizontal="center"
        )


# ajustamos el ancho de las columnas
def ajustar_columnas(hoja):

    for columna in hoja.columns:

        longitud = 0

        letra = get_column_letter(
            columna[0].column
        )

        for celda in columna:

            if celda.value is not None:

                longitud = max(
                    longitud,
                    len(str(celda.value))
                )

        hoja.column_dimensions[letra].width = (
            longitud + 3
        )


# creamos la hoja con todos los resultados del csv
def crear_hoja_resultados(libro, resultados):

    hoja = libro.active

    hoja.title = "Resultados completos"

    if not resultados:
        return

    encabezados = list(
        resultados[0].keys()
    )

    hoja.append(encabezados)

    for fila in resultados:

        hoja.append(
            list(fila.values())
        )

    aplicar_formato_encabezado(hoja)

    hoja.freeze_panes = "A2"

    hoja.auto_filter.ref = hoja.dimensions

    ajustar_columnas(hoja)


# creamos la hoja con el resumen estadistico
def crear_hoja_resumen(libro, resultados):

    hoja = libro.create_sheet(
        "Resumen"
    )

    encabezados = [
        "algoritmo",
        "cantidad_paquetes",
        "capacidad",
        "mediana_tiempo_segundos",
        "mediana_beneficio",
        "mediana_peso",
        "ejecuciones",
    ]

    hoja.append(encabezados)

    grupos = {}

    # agrupamos las mediciones por algoritmo e instancia
    for fila in resultados:

        clave = (
            fila["algoritmo"],
            fila["cantidad_paquetes"],
            fila["capacidad"],
        )

        if clave not in grupos:

            grupos[clave] = {
                "tiempos": [],
                "beneficios": [],
                "pesos": [],
            }

        grupos[clave]["tiempos"].append(
            fila["tiempo_segundos"]
        )

        grupos[clave]["beneficios"].append(
            fila["beneficio_total"]
        )

        grupos[clave]["pesos"].append(
            fila["peso_total"]
        )

    # calculamos las medianas de cada grupo
    for clave, datos in grupos.items():

        algoritmo, cantidad, capacidad = clave

        hoja.append([
            algoritmo,
            cantidad,
            capacidad,
            statistics.median(datos["tiempos"]),
            statistics.median(datos["beneficios"]),
            statistics.median(datos["pesos"]),
            len(datos["tiempos"]),
        ])

    aplicar_formato_encabezado(hoja)

    hoja.freeze_panes = "A2"

    hoja.auto_filter.ref = hoja.dimensions

    ajustar_columnas(hoja)


# insertamos las graficas en una hoja de excel
def crear_hoja_graficas(libro):

    hoja = libro.create_sheet(
        "Graficas"
    )

    hoja["A1"] = "Graficas de rendimiento"
    hoja["A1"].font = Font(
        bold=True,
        size=16,
        color="1F4E78"
    )

    fila_actual = 3

    for nombre in GRAFICAS:

        archivo_imagen = CARPETA_RESULTADOS / nombre

        # comprobamos que exista la imagen
        if not archivo_imagen.exists():

            print(
                f"advertencia: no se encontro {nombre}"
            )

            continue

        imagen = ExcelImage(
            str(archivo_imagen)
        )

        # ajustamos el tamano de la imagen
        imagen.width = 640
        imagen.height = 380

        # insertamos la imagen
        hoja.add_image(
            imagen,
            f"A{fila_actual}"
        )

        # avanzamos para colocar la siguiente grafica
        fila_actual += 22

    hoja.column_dimensions["A"].width = 30


# generamos el reporte completo
def generar_reporte():

    # comprobamos que exista el csv
    if not ARCHIVO_CSV.exists():

        print(
            "error: no se encontro experimentos.csv"
        )

        return

    # comprobamos que existan las graficas
    faltantes = []

    for nombre in GRAFICAS:

        archivo = CARPETA_RESULTADOS / nombre

        if not archivo.exists():
            faltantes.append(nombre)

    if faltantes:

        print(
            "error: primero debes generar las graficas"
        )

        for nombre in faltantes:
            print(f"- {nombre}")

        return

    # cargamos los resultados
    resultados = cargar_resultados()

    # creamos el libro de excel
    libro = Workbook()

    # creamos las hojas
    crear_hoja_resultados(
        libro,
        resultados
    )

    crear_hoja_resumen(
        libro,
        resultados
    )

    crear_hoja_graficas(
        libro
    )

    # guardamos el archivo
    libro.save(
        ARCHIVO_EXCEL
    )

    print("\nreporte generado correctamente")

    print(
        f"archivo guardado en: {ARCHIVO_EXCEL}"
    )


# ejecutamos el programa
if __name__ == "__main__":
    generar_reporte()
