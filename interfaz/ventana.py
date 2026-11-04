
"""
ventana principal del optimizador de carga del camion
"""

import tkinter as tk
import csv
from pathlib import Path

from tkinter import ttk, filedialog, messagebox

from modelos.lector_csv import cargar_paquetes

from algoritmos.fuerza_bruta import fuerza_bruta
from algoritmos.programacion_dinamica import programacion_dinamica
from algoritmos.voraz import voraz


def iniciar_aplicacion():

    # creamos la ventana principal
    ventana = tk.Tk()
    ventana.title("Optimizador de carga del camion")
    ventana.geometry("1050x750")
    ventana.minsize(900, 650)

    # guardamos los paquetes cargados
    paquetes = []

    # guardamos los resultados de la ultima ejecucion
    resultados_actuales = []

    # creamos el contenedor principal
    contenedor = ttk.Frame(ventana, padding=15)
    contenedor.pack(fill="both", expand=True)

    # mostramos el titulo de la aplicacion
    titulo = ttk.Label(
        contenedor,
        text="Optimizador de carga del camion",
        font=("Segoe UI", 18, "bold"),
    )
    titulo.pack(anchor="w", pady=(0, 5))

    # mostramos una breve descripcion
    descripcion = ttk.Label(
        contenedor,
        text="Selecciona paquetes para maximizar el beneficio sin superar la capacidad",
    )
    descripcion.pack(anchor="w", pady=(0, 15))

    # creamos el espacio para configurar el camion
    marco_configuracion = ttk.LabelFrame(
        contenedor,
        text="Configuracion del camion",
        padding=10,
    )
    marco_configuracion.pack(fill="x", pady=5)

    # mostramos la etiqueta de capacidad
    etiqueta_capacidad = ttk.Label(
        marco_configuracion,
        text="Capacidad maxima",
    )
    etiqueta_capacidad.grid(row=0, column=0, padx=5, pady=5)

    # creamos una variable para guardar la capacidad
    capacidad_var = tk.StringVar(value="50")

    # creamos la entrada para escribir la capacidad
    entrada_capacidad = ttk.Entry(
        marco_configuracion,
        textvariable=capacidad_var,
        width=15,
    )
    entrada_capacidad.grid(row=0, column=1, padx=5, pady=5)

    # mostramos el nombre del archivo cargado
    archivo_var = tk.StringVar(value="ningun archivo cargado")

    etiqueta_archivo = ttk.Label(
        marco_configuracion,
        textvariable=archivo_var,
    )
    etiqueta_archivo.grid(
        row=1,
        column=0,
        columnspan=3,
        padx=5,
        pady=5,
    )

    # creamos el espacio para mostrar los paquetes
    marco_paquetes = ttk.LabelFrame(
        contenedor,
        text="Paquetes disponibles",
        padding=10,
    )
    marco_paquetes.pack(fill="both", expand=True, pady=10)

    # definimos las columnas de la tabla
    columnas = ("id", "peso", "beneficio")

    # creamos la tabla de paquetes
    tabla_paquetes = ttk.Treeview(
        marco_paquetes,
        columns=columnas,
        show="headings",
        height=7,
    )

    # configuramos los encabezados
    tabla_paquetes.heading("id", text="Identificador")
    tabla_paquetes.heading("peso", text="Peso")
    tabla_paquetes.heading("beneficio", text="Beneficio")

    # configuramos el ancho de las columnas
    tabla_paquetes.column("id", width=150, anchor="center")
    tabla_paquetes.column("peso", width=150, anchor="center")
    tabla_paquetes.column("beneficio", width=150, anchor="center")

    # creamos una barra para desplazarse por la tabla
    barra_tabla = ttk.Scrollbar(
        marco_paquetes,
        orient="vertical",
        command=tabla_paquetes.yview,
    )

    # conectamos la barra con la tabla
    tabla_paquetes.configure(
        yscrollcommand=barra_tabla.set
    )

    # colocamos la tabla y su barra
    tabla_paquetes.pack(side="left", fill="both", expand=True)
    barra_tabla.pack(side="right", fill="y")

    # creamos el espacio para seleccionar el algoritmo
    marco_algoritmo = ttk.LabelFrame(
        contenedor,
        text="Seleccion de algoritmo",
        padding=10,
    )
    marco_algoritmo.pack(fill="x", pady=5)

    # guardamos el algoritmo seleccionado
    algoritmo_var = tk.StringVar(
        value="programacion dinamica"
    )

    # guardamos las opciones disponibles
    opciones_algoritmos = [
        "fuerza bruta",
        "programacion dinamica",
        "voraz",
        "comparar todos",
    ]

    # creamos la lista desplegable
    selector_algoritmo = ttk.Combobox(
        marco_algoritmo,
        textvariable=algoritmo_var,
        values=opciones_algoritmos,
        state="readonly",
        width=25,
    )
    selector_algoritmo.pack(side="left", padx=5)

    # creamos el boton para ejecutar los algoritmos
    boton_ejecutar = ttk.Button(
        marco_algoritmo,
        text="Ejecutar algoritmo",
    )
    boton_ejecutar.pack(side="left", padx=10)

    # creamos el boton para exportar los resultados
    boton_exportar = ttk.Button(
        marco_algoritmo,
        text="Guardar resultados CSV",
    )
    boton_exportar.pack(side="left", padx=10)

    # creamos el espacio para mostrar los resultados
    marco_resultados = ttk.LabelFrame(
        contenedor,
        text="Resultados de los algoritmos",
        padding=10,
    )
    marco_resultados.pack(fill="both", expand=True, pady=5)

    # creamos el espacio de texto para los resultados
    texto_resultados = tk.Text(
        marco_resultados,
        height=12,
        wrap="word",
        font=("Consolas", 10),
        state="disabled",
    )

    # creamos una barra para desplazarse por los resultados
    barra_resultados = ttk.Scrollbar(
        marco_resultados,
        orient="vertical",
        command=texto_resultados.yview,
    )

    # conectamos la barra con el texto
    texto_resultados.configure(
        yscrollcommand=barra_resultados.set
    )

    # colocamos el texto y su barra
    texto_resultados.pack(side="left", fill="both", expand=True)
    barra_resultados.pack(side="right", fill="y")

    # creamos una funcion para cargar el archivo csv
    def seleccionar_archivo():

        # abrimos la ventana para buscar archivos
        ruta = filedialog.askopenfilename(
            title="seleccionar archivo de paquetes",
            filetypes=[
                ("archivos csv", "*.csv"),
                ("todos los archivos", "*.*"),
            ],
        )

        # comprobamos si se selecciono un archivo
        if not ruta:
            return

        try:

            # cargamos y validamos los paquetes del archivo
            nuevos_paquetes = cargar_paquetes(ruta)

            # guardamos los paquetes cargados
            paquetes.clear()
            paquetes.extend(nuevos_paquetes)

            # limpiamos la tabla anterior
            for elemento in tabla_paquetes.get_children():
                tabla_paquetes.delete(elemento)

            # mostramos los paquetes en la tabla
            for paquete in paquetes:
                tabla_paquetes.insert(
                    "",
                    "end",
                    values=(
                        paquete.identificador,
                        paquete.peso,
                        paquete.beneficio,
                    ),
                )

            # mostramos la cantidad de paquetes encontrados
            archivo_var.set(
                f"archivo cargado  paquetes encontrados  {len(paquetes)}"
            )

            # limpiamos los resultados anteriores
            resultados_actuales.clear()

            texto_resultados.config(state="normal")
            texto_resultados.delete("1.0", "end")
            texto_resultados.config(state="disabled")

            # avisamos que la carga fue correcta
            messagebox.showinfo(
                "archivo cargado",
                "los paquetes se cargaron correctamente",
            )

        except (ValueError, OSError, KeyError, csv.Error) as error:

            # mostramos el error si el archivo no se puede leer
            messagebox.showerror(
                "error al cargar",
                str(error),
            )

    # creamos una funcion para ejecutar los algoritmos
    def ejecutar_algoritmo():

        # comprobamos que existan paquetes cargados
        if not paquetes:
            messagebox.showwarning(
                "sin paquetes",
                "primero debes cargar un archivo csv",
            )
            return

        try:

            # convertimos la capacidad a un numero entero
            capacidad = int(capacidad_var.get())

            # comprobamos que la capacidad no sea negativa
            if capacidad < 0:
                raise ValueError

        except ValueError:

            # avisamos que la capacidad no es valida
            messagebox.showerror(
                "capacidad invalida",
                "la capacidad debe ser un entero no negativo",
            )
            return

        # guardamos los algoritmos disponibles
        funciones = {
            "fuerza bruta": fuerza_bruta,
            "programacion dinamica": programacion_dinamica,
            "voraz": voraz,
        }

        # obtenemos la opcion elegida por el usuario
        seleccion = algoritmo_var.get()

        # guardamos los resultados de la ejecucion
        resultados = []

        # limpiamos los resultados de la ejecucion anterior
        resultados_actuales.clear()

        try:

            # comprobamos si se quieren comparar todos los algoritmos
            if seleccion == "comparar todos":

                # ejecutamos cada algoritmo con los mismos paquetes
                for funcion in funciones.values():
                    resultado = funcion(paquetes, capacidad)
                    resultados.append(resultado)

            else:

                # ejecutamos solamente el algoritmo seleccionado
                resultado = funciones[seleccion](
                    paquetes,
                    capacidad,
                )
                resultados.append(resultado)

        except (ValueError, MemoryError) as error:

            # mostramos un mensaje si no se pudo completar el calculo
            messagebox.showerror(
                "error al ejecutar",
                str(error),
            )
            return

        # guardamos los resultados para poder exportarlos
        resultados_actuales.extend(resultados)

        # activamos el espacio de texto para modificarlo
        texto_resultados.config(state="normal")

        # borramos los resultados anteriores
        texto_resultados.delete("1.0", "end")

        # recorremos los resultados de los algoritmos
        for resultado in resultados:

            # mostramos el nombre del algoritmo
            texto_resultados.insert(
                "end",
                f"algoritmo  {resultado['algoritmo']}\n",
            )

            # mostramos los paquetes seleccionados
            texto_resultados.insert(
                "end",
                "paquetes seleccionados\n",
            )

            for paquete in resultado["seleccionados"]:
                texto_resultados.insert(
                    "end",
                    f"  {paquete.identificador}  "
                    f"peso  {paquete.peso}  "
                    f"beneficio  {paquete.beneficio}\n",
                )

            # mostramos los datos totales de la carga
            texto_resultados.insert(
                "end",
                f"peso total  {resultado['peso_total']}\n",
            )

            texto_resultados.insert(
                "end",
                f"beneficio total  {resultado['beneficio_total']}\n",
            )

            texto_resultados.insert(
                "end",
                f"capacidad restante  "
                f"{resultado['capacidad_restante']}\n",
            )

            # mostramos el tiempo de ejecucion
            texto_resultados.insert(
                "end",
                f"tiempo  {resultado['tiempo_segundos']:.8f} segundos\n",
            )

            # mostramos si garantiza el resultado optimo
            texto_resultados.insert(
                "end",
                f"garantia de optimalidad  "
                f"{resultado['garantia_optimalidad']}\n",
            )

            # agregamos una separacion entre algoritmos
            texto_resultados.insert(
                "end",
                "\n----------------------------------------\n\n",
            )

        # desactivamos el espacio para evitar cambios manuales
        texto_resultados.config(state="disabled")

        # movemos la vista al inicio de los resultados
        texto_resultados.see("1.0")

    # creamos una funcion para guardar los resultados en csv
    def exportar_resultados():

        # comprobamos que existan resultados
        if not resultados_actuales:
            messagebox.showwarning(
                "sin resultados",
                "primero debes ejecutar un algoritmo",
            )
            return

        try:

            # creamos la carpeta resultados si no existe
            carpeta_resultados = Path("resultados")
            carpeta_resultados.mkdir(exist_ok=True)

            # definimos la ruta del archivo csv
            ruta_csv = carpeta_resultados / "resultados_camion.csv"

            # abrimos el archivo para escribir los resultados
            with open(
                ruta_csv,
                "w",
                newline="",
                encoding="utf-8-sig",
            ) as archivo:

                # creamos el escritor de archivos csv
                escritor = csv.writer(archivo)

                # escribimos los encabezados del archivo
                escritor.writerow([
                    "algoritmo",
                    "paquete",
                    "peso_paquete",
                    "beneficio_paquete",
                    "peso_total",
                    "beneficio_total",
                    "capacidad_restante",
                    "tiempo_segundos",
                    "garantia_optimalidad",
                ])

                # recorremos los resultados guardados
                for resultado in resultados_actuales:

                    # comprobamos si existen paquetes seleccionados
                    if resultado["seleccionados"]:

                        # recorremos los paquetes seleccionados
                        for paquete in resultado["seleccionados"]:

                            # escribimos una fila por cada paquete
                            escritor.writerow([
                                resultado["algoritmo"],
                                paquete.identificador,
                                paquete.peso,
                                paquete.beneficio,
                                resultado["peso_total"],
                                resultado["beneficio_total"],
                                resultado["capacidad_restante"],
                                resultado["tiempo_segundos"],
                                resultado["garantia_optimalidad"],
                            ])

                    else:

                        # guardamos una fila aunque no haya paquetes elegidos
                        escritor.writerow([
                            resultado["algoritmo"],
                            "sin paquetes seleccionados",
                            0,
                            0,
                            resultado["peso_total"],
                            resultado["beneficio_total"],
                            resultado["capacidad_restante"],
                            resultado["tiempo_segundos"],
                            resultado["garantia_optimalidad"],
                        ])

            # avisamos que el archivo se guardo correctamente
            messagebox.showinfo(
                "exportacion completa",
                "los resultados se guardaron correctamente en\n\n"
                f"{ruta_csv}",
            )

        except OSError as error:

            # mostramos el error si no se pudo guardar el archivo
            messagebox.showerror(
                "error al exportar",
                str(error),
            )

    # conectamos el boton de carga con su funcion
    boton_cargar = ttk.Button(
        marco_configuracion,
        text="Cargar paquetes CSV",
        command=seleccionar_archivo,
    )
    boton_cargar.grid(row=0, column=2, padx=10, pady=5)

    # conectamos el boton de ejecucion con su funcion
    boton_ejecutar.config(
        command=ejecutar_algoritmo
    )

    # conectamos el boton de exportacion con su funcion
    boton_exportar.config(
        command=exportar_resultados
    )

    # iniciamos la ventana principal
    ventana.mainloop()
