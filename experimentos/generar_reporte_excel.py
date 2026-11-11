from pathlib import Path


"""
Modulo para generar reportes de experimentos en Excel.

Incluye:
- Resultados completos.
- Resumen estadistico por conjunto de datos.
- Siete graficas de rendimiento.
- Reporte de resultados manuales.
"""

import csv
import statistics
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.drawing.image import Image as ExcelImage
from openpyxl.utils import get_column_letter


# --------------------------------------------------
# RUTAS DEL PROYECTO
# --------------------------------------------------

CARPETA_PROYECTO = Path(__file__).resolve().parent.parent
CARPETA_RESULTADOS = CARPETA_PROYECTO / "resultados"
ARCHIVO_CSV = CARPETA_RESULTADOS / "experimentos.csv"
ARCHIVO_EXCEL = CARPETA_RESULTADOS / "reporte_experimentos.xlsx"


# --------------------------------------------------
# GRAFICAS EXPERIMENTALES
# --------------------------------------------------

GRAFICAS = [
    "grafica_tiempo_paquetes.png",
    "grafica_beneficio.png",
    "grafica_tiempo_capacidad.png",
    "grafica_crecimiento_entrada.png",
    "grafica_composicion.png",
    "grafica_operaciones.png",
    "grafica_memoria.png",
]


# --------------------------------------------------
# CARGAR RESULTADOS
# --------------------------------------------------

def convertir_numero(valor, tipo):
    """Convierte un valor solamente cuando contiene informacion."""
    if valor is None or valor == "":
        return None

    return tipo(valor)


def cargar_resultados():
    """Lee los resultados del archivo CSV."""
    resultados = []

    with open(
        ARCHIVO_CSV,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as archivo:

        lector = csv.DictReader(archivo)

        for fila in lector:
            fila["cantidad_paquetes"] = convertir_numero(
                fila.get("cantidad_paquetes"), int
            )
            fila["capacidad"] = convertir_numero(
                fila.get("capacidad"), int
            )
            fila["semilla"] = convertir_numero(
                fila.get("semilla"), int
            )
            fila["repeticion"] = convertir_numero(
                fila.get("repeticion"), int
            )
            fila["beneficio_total"] = convertir_numero(
                fila.get("beneficio_total"), int
            )
            fila["peso_total"] = convertir_numero(
                fila.get("peso_total"), int
            )
            fila["tiempo_segundos"] = convertir_numero(
                fila.get("tiempo_segundos"), float
            )
            fila["operaciones"] = convertir_numero(
                fila.get("operaciones"), int
            )
            fila["memoria_kb"] = convertir_numero(
                fila.get("memoria_kb"), float
            )

            resultados.append(fila)

    return resultados


# --------------------------------------------------
# FORMATO DE ENCABEZADOS
# --------------------------------------------------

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
            horizontal="center",
            vertical="center"
        )

    hoja.row_dimensions[1].height = 25


# --------------------------------------------------
# AJUSTAR COLUMNAS
# --------------------------------------------------

def ajustar_columnas(hoja):
    for columna in hoja.columns:
        longitud = 0
        letra = get_column_letter(columna[0].column)

        for celda in columna:
            if celda.value is not None:
                longitud = max(
                    longitud,
                    len(str(celda.value))
                )

        hoja.column_dimensions[letra].width = min(
            longitud + 3,
            45
        )


# --------------------------------------------------
# HOJA 1: RESULTADOS COMPLETOS
# --------------------------------------------------

def crear_hoja_resultados(libro, resultados):
    hoja = libro.active
    hoja.title = "Resultados completos"

    if not resultados:
        hoja.append(["Sin resultados disponibles"])
        return

    encabezados = list(resultados[0].keys())
    hoja.append(encabezados)

    for fila in resultados:
        hoja.append([
            fila.get(columna)
            for columna in encabezados
        ])

    aplicar_formato_encabezado(hoja)
    hoja.freeze_panes = "A2"
    hoja.auto_filter.ref = hoja.dimensions
    ajustar_columnas(hoja)


# --------------------------------------------------
# HOJA 2: RESUMEN ESTADISTICO
# --------------------------------------------------

def crear_hoja_resumen(libro, resultados):
    """Genera el resumen estadistico de los experimentos."""
    hoja = libro.create_sheet("Resumen")

    encabezados = [
        "conjunto_datos",
        "tipo_experimento",
        "algoritmo",
        "cantidad_paquetes",
        "capacidad",
        "mediana_tiempo_segundos",
        "mediana_beneficio",
        "mediana_peso",
        "mediana_operaciones",
        "mediana_memoria_kb",
        "ejecuciones",
        "garantia_optimalidad",
    ]

    hoja.append(encabezados)
    grupos = {}

    # Agrupamos unicamente las ejecuciones completas.
    for fila in resultados:
        if fila["estado"] in ("omitido_por_costo", "error"):
            continue

        # No incluimos registros incompletos.
        if (
            fila["tiempo_segundos"] is None
            or fila["beneficio_total"] is None
            or fila["peso_total"] is None
            or fila["operaciones"] is None
            or fila["memoria_kb"] is None
        ):
            continue

        clave = (
            fila["conjunto_datos"],
            fila["tipo_experimento"],
            fila["algoritmo"],
            fila["cantidad_paquetes"],
            fila["capacidad"],
        )

        if clave not in grupos:
            grupos[clave] = {
                "tiempos": [],
                "beneficios": [],
                "pesos": [],
                "operaciones": [],
                "memorias": [],
                "garantias": [],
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
        grupos[clave]["operaciones"].append(
            fila["operaciones"]
        )
        grupos[clave]["memorias"].append(
            fila["memoria_kb"]
        )
        grupos[clave]["garantias"].append(
            fila["garantia_optimalidad"]
        )

    # Calculamos las medianas de cada grupo.
    for clave, datos in grupos.items():
        (
            conjunto,
            tipo,
            algoritmo,
            cantidad,
            capacidad,
        ) = clave

        garantia = datos["garantias"][0]

        hoja.append([
            conjunto,
            tipo,
            algoritmo,
            cantidad,
            capacidad,
            statistics.median(datos["tiempos"]),
            statistics.median(datos["beneficios"]),
            statistics.median(datos["pesos"]),
            statistics.median(datos["operaciones"]),
            statistics.median(datos["memorias"]),
            len(datos["tiempos"]),
            garantia,
        ])

    aplicar_formato_encabezado(hoja)
    hoja.freeze_panes = "A2"
    hoja.auto_filter.ref = hoja.dimensions
    ajustar_columnas(hoja)


# --------------------------------------------------
# HOJA 3: GRAFICAS EXPERIMENTALES
# --------------------------------------------------

def crear_hoja_graficas(libro):
    hoja = libro.create_sheet("Graficas")
    hoja["A1"] = "REPORTE GRAFICO DE RENDIMIENTO"

    hoja["A1"].font = Font(
        bold=True,
        size=16,
        color="1F4E78"
    )

    fila_actual = 3

    for nombre in GRAFICAS:
        archivo_imagen = CARPETA_RESULTADOS / nombre

        if not archivo_imagen.exists():
            print(
                f"Advertencia: no se encontro {nombre}"
            )
            continue

        # Colocamos el nombre de la grafica.
        hoja.cell(
            row=fila_actual,
            column=1,
            value=nombre.replace(
                ".png", ""
            ).replace(
                "_", " "
            ).title()
        )

        hoja.cell(
            row=fila_actual,
            column=1
        ).font = Font(
            bold=True,
            size=12
        )

        fila_actual += 1

        imagen = ExcelImage(str(archivo_imagen))
        imagen.width = 640
        imagen.height = 380

        hoja.add_image(
            imagen,
            f"A{fila_actual}"
        )

        fila_actual += 22

    hoja.column_dimensions["A"].width = 45


# --------------------------------------------------
# GENERAR REPORTE EXPERIMENTAL
# --------------------------------------------------

def generar_reporte():
    # Comprobamos que exista el archivo CSV.
    if not ARCHIVO_CSV.exists():
        print("Error: no se encontro experimentos.csv")
        return

    # Comprobamos que existan las graficas.
    faltantes = []

    for nombre in GRAFICAS:
        archivo = CARPETA_RESULTADOS / nombre

        if not archivo.exists():
            faltantes.append(nombre)

    if faltantes:
        print("\nError: faltan algunas graficas.")

        for nombre in faltantes:
            print(f"- {nombre}")

        print("\nPrimero ejecuta la generacion de graficas.")
        return

    # Cargamos los resultados.
    resultados = cargar_resultados()

    if not resultados:
        print("Error: el archivo CSV no contiene resultados.")
        return

    # Creamos el libro.
    libro = Workbook()

    # Generamos las tres hojas.
    crear_hoja_resultados(libro, resultados)
    crear_hoja_resumen(libro, resultados)
    crear_hoja_graficas(libro)

    # Guardamos el reporte.
    libro.save(ARCHIVO_EXCEL)

    print("\nReporte experimental generado correctamente.")
    print(f"Total de registros: {len(resultados)}")
    print(f"Archivo guardado en: {ARCHIVO_EXCEL}")

    return ARCHIVO_EXCEL


# --------------------------------------------------
# REPORTE DE RESULTADOS MANUALES
# --------------------------------------------------

GRAFICAS_MANUALES = [
    "grafica_manual_beneficio.png",
    "grafica_manual_peso.png",
    "grafica_manual_tiempo.png",
]


def generar_reporte_manual(resultados):
    if not resultados:
        raise ValueError(
            "No existen resultados manuales para exportar."
        )

    CARPETA_RESULTADOS.mkdir(
        parents=True,
        exist_ok=True
    )

    libro = Workbook()

    # ----------------------------------------------
    # HOJA 1: RESUMEN DE ALGORITMOS
    # ----------------------------------------------

    hoja = libro.active
    hoja.title = "Resumen"

    encabezados = [
        "Algoritmo",
        "Paquetes seleccionados",
        "Peso total",
        "Beneficio total",
        "Capacidad restante",
        "Tiempo segundos",
        "Operaciones",
        "Memoria KB",
        "Garantia de optimalidad",
    ]

    hoja.append(encabezados)

    for resultado in resultados:
        identificadores = ", ".join(
            paquete.identificador
            for paquete in resultado["seleccionados"]
        )

        hoja.append([
            resultado["algoritmo"],
            identificadores or "Ninguno",
            resultado["peso_total"],
            resultado["beneficio_total"],
            resultado["capacidad_restante"],
            resultado["tiempo_segundos"],
            resultado.get("operaciones"),
            resultado.get("memoria_kb"),
            resultado["garantia_optimalidad"],
        ])

    aplicar_formato_encabezado(hoja)
    ajustar_columnas(hoja)
    hoja.freeze_panes = "A2"

    # ----------------------------------------------
    # HOJA 2: DETALLE DE PAQUETES
    # ----------------------------------------------

    hoja_paquetes = libro.create_sheet(
        "Paquetes seleccionados"
    )

    hoja_paquetes.append([
        "Algoritmo",
        "Identificador",
        "Peso",
        "Beneficio",
    ])

    for resultado in resultados:
        for paquete in resultado["seleccionados"]:
            hoja_paquetes.append([
                resultado["algoritmo"],
                paquete.identificador,
                paquete.peso,
                paquete.beneficio,
            ])

    aplicar_formato_encabezado(hoja_paquetes)
    ajustar_columnas(hoja_paquetes)
    hoja_paquetes.freeze_panes = "A2"

    # ----------------------------------------------
    # HOJA 3: GRAFICAS MANUALES
    # ----------------------------------------------

    hoja_graficas = libro.create_sheet("Graficas")

    hoja_graficas["A1"] = (
        "COMPARACION DE RESULTADOS MANUALES"
    )

    hoja_graficas["A1"].font = Font(
        bold=True,
        size=16,
        color="1F4E78"
    )

    fila_actual = 3
    graficas_encontradas = 0

    for nombre in GRAFICAS_MANUALES:
        archivo_imagen = CARPETA_RESULTADOS / nombre

        if not archivo_imagen.exists():
            continue

        hoja_graficas.cell(
            row=fila_actual,
            column=1,
            value=nombre.replace(
                ".png", ""
            ).replace(
                "_", " "
            ).title()
        )

        hoja_graficas.cell(
            row=fila_actual,
            column=1
        ).font = Font(
            bold=True,
            size=12
        )

        fila_actual += 1

        imagen = ExcelImage(str(archivo_imagen))
        imagen.width = 640
        imagen.height = 380

        hoja_graficas.add_image(
            imagen,
            f"A{fila_actual}"
        )

        fila_actual += 22
        graficas_encontradas += 1

    hoja_graficas.column_dimensions["A"].width = 45

    if graficas_encontradas == 0:
        hoja_graficas["A3"] = (
            "No se encontraron graficas manuales."
        )

    # ----------------------------------------------
    # GUARDAR ARCHIVO
    # ----------------------------------------------

    archivo_excel = (
        CARPETA_RESULTADOS / "reporte_manual.xlsx"
    )

    libro.save(archivo_excel)

    print("\nReporte manual generado correctamente.")
    print(f"Archivo guardado en: {archivo_excel}")

    return archivo_excel


# --------------------------------------------------
# EJECUCION PRINCIPAL
# --------------------------------------------------

if __name__ == "__main__":
    generar_reporte()