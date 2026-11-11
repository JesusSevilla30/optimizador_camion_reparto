
"""
ventana principal del optimizador de carga del camion
"""

import tkinter as tk
import csv
import threading
from pathlib import Path
from tkinter import ttk, filedialog, messagebox

from modelos.lector_csv import cargar_paquetes

from algoritmos.fuerza_bruta import fuerza_bruta
from algoritmos.programacion_dinamica import programacion_dinamica
from algoritmos.voraz import voraz

from experimentos.ejecutar_experimentos import ejecutar_experimentos
from experimentos.generar_graficas import (
    generar_graficas,
    generar_graficas_manuales
)
from experimentos.generar_reporte_excel import (
    generar_reporte,
    generar_reporte_manual
)


def iniciar_aplicacion():

    # creamos la ventana principal
    ventana = tk.Tk()
    ventana.title("Optimizador de carga del camion")
    ventana.geometry("1150x850")
    ventana.minsize(1000, 750)

    paquetes = []
    resultados_actuales = []

    # creamos el contenedor principal
    contenedor = ttk.Frame(ventana, padding=15)
    contenedor.pack(fill="both", expand=True)

    # mostramos el titulo
    titulo = ttk.Label(
        contenedor,
        text="Optimizador de carga del camion",
        font=("Segoe UI", 18, "bold"),
    )
    titulo.pack(anchor="w", pady=(0, 5))

    descripcion = ttk.Label(
        contenedor,
        text="Selecciona paquetes para maximizar el beneficio sin superar la capacidad",
    )
    descripcion.pack(anchor="w", pady=(0, 10))

    # configuracion del camion
    marco_configuracion = ttk.LabelFrame(
        contenedor,
        text="Configuracion del camion",
        padding=10,
    )
    marco_configuracion.pack(fill="x", pady=5)

    ttk.Label(
        marco_configuracion,
        text="Capacidad maxima",
    ).grid(row=0, column=0, padx=5, pady=5)

    capacidad_var = tk.StringVar(value="50")

    entrada_capacidad = ttk.Entry(
        marco_configuracion,
        textvariable=capacidad_var,
        width=15,
    )
    entrada_capacidad.grid(row=0, column=1, padx=5, pady=5)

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

    # tabla de paquetes
    marco_paquetes = ttk.LabelFrame(
        contenedor,
        text="Paquetes disponibles",
        padding=10,
    )
    marco_paquetes.pack(fill="both", expand=True, pady=5)

    columnas = ("id", "peso", "beneficio")

    tabla_paquetes = ttk.Treeview(
        marco_paquetes,
        columns=columnas,
        show="headings",
        height=6,
    )

    tabla_paquetes.heading("id", text="Identificador")
    tabla_paquetes.heading("peso", text="Peso")
    tabla_paquetes.heading("beneficio", text="Beneficio")

    tabla_paquetes.column("id", width=150, anchor="center")
    tabla_paquetes.column("peso", width=150, anchor="center")
    tabla_paquetes.column("beneficio", width=150, anchor="center")

    barra_tabla = ttk.Scrollbar(
        marco_paquetes,
        orient="vertical",
        command=tabla_paquetes.yview,
    )

    tabla_paquetes.configure(
        yscrollcommand=barra_tabla.set
    )

    tabla_paquetes.pack(side="left", fill="both", expand=True)
    barra_tabla.pack(side="right", fill="y")

    # seleccion de algoritmo y herramientas
    marco_algoritmo = ttk.LabelFrame(
        contenedor,
        text="Algoritmos y herramientas",
        padding=10,
    )
    marco_algoritmo.pack(fill="x", pady=5)

    algoritmo_var = tk.StringVar(
        value="programacion dinamica"
    )

    opciones_algoritmos = [
        "fuerza bruta",
        "programacion dinamica",
        "voraz",
        "comparar todos",
    ]

    selector_algoritmo = ttk.Combobox(
        marco_algoritmo,
        textvariable=algoritmo_var,
        values=opciones_algoritmos,
        state="readonly",
        width=22,
    )
    selector_algoritmo.pack(side="left", padx=5)

    # boton para ejecutar algoritmos
    boton_ejecutar = ttk.Button(
        marco_algoritmo,
        text="Ejecutar algoritmo",
    )
    boton_ejecutar.pack(side="left", padx=5)

    # boton para guardar csv
    boton_exportar = ttk.Button(
        marco_algoritmo,
        text="Guardar resultados CSV",
    )
    boton_exportar.pack(side="left", padx=5)

    # boton para ejecutar experimentos
    boton_experimentos = ttk.Button(
        marco_algoritmo,
        text="Ejecutar experimentos",
    )
    boton_experimentos.pack(side="left", padx=5)

    # boton para generar graficas
    boton_graficas = ttk.Button(
        marco_algoritmo,
        text="Generar graficas",
    )
    boton_graficas.pack(side="left", padx=5)

    # boton para exportar excel
    boton_excel = ttk.Button(
        marco_algoritmo,
        text="Exportar reporte Excel",
    )
    boton_excel.pack(side="left", padx=5)

    # resultados de los algoritmos
    marco_resultados = ttk.LabelFrame(
        contenedor,
        text="Resultados de los algoritmos",
        padding=10,
    )
    marco_resultados.pack(fill="both", expand=True, pady=5)

    texto_resultados = tk.Text(
        marco_resultados,
        height=10,
        wrap="word",
        font=("Consolas", 10),
        state="disabled",
    )

    barra_resultados = ttk.Scrollbar(
        marco_resultados,
        orient="vertical",
        command=texto_resultados.yview,
    )

    texto_resultados.configure(
        yscrollcommand=barra_resultados.set
    )

    texto_resultados.pack(side="left", fill="both", expand=True)
    barra_resultados.pack(side="right", fill="y")

    # estado de la aplicacion
    estado_var = tk.StringVar(value="listo para trabajar")

    etiqueta_estado = ttk.Label(
        contenedor,
        textvariable=estado_var,
        foreground="blue",
    )
    etiqueta_estado.pack(anchor="w", pady=5)

    # funcion para cargar el archivo csv
    def seleccionar_archivo():

        ruta = filedialog.askopenfilename(
            title="seleccionar archivo de paquetes",
            filetypes=[
                ("archivos csv", "*.csv"),
                ("todos los archivos", "*.*"),
            ],
        )

        if not ruta:
            return

        try:

            nuevos_paquetes = cargar_paquetes(ruta)

            paquetes.clear()
            paquetes.extend(nuevos_paquetes)

            for elemento in tabla_paquetes.get_children():
                tabla_paquetes.delete(elemento)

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

            archivo_var.set(
                f"archivo cargado  paquetes encontrados  {len(paquetes)}"
            )

            resultados_actuales.clear()

            texto_resultados.config(state="normal")
            texto_resultados.delete("1.0", "end")
            texto_resultados.config(state="disabled")

            messagebox.showinfo(
                "archivo cargado",
                "los paquetes se cargaron correctamente",
            )

        except (ValueError, OSError, KeyError, csv.Error) as error:

            messagebox.showerror(
                "error al cargar",
                str(error),
            )

    # funcion para ejecutar los algoritmos
    def ejecutar_algoritmo():

        if not paquetes:
            messagebox.showwarning(
                "sin paquetes",
                "primero debes cargar un archivo csv",
            )
            return

        try:

            capacidad = int(capacidad_var.get())

            if capacidad < 0:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "capacidad invalida",
                "la capacidad debe ser un entero no negativo",
            )
            return

        funciones = {
            "fuerza bruta": fuerza_bruta,
            "programacion dinamica": programacion_dinamica,
            "voraz": voraz,
        }

        seleccion = algoritmo_var.get()
        resultados = []

        try:

            if seleccion == "comparar todos":

                for funcion in funciones.values():
                    resultado = funcion(paquetes, capacidad)
                    resultados.append(resultado)

            else:

                resultado = funciones[seleccion](
                    paquetes,
                    capacidad,
                )
                resultados.append(resultado)

        except (ValueError, MemoryError) as error:

            messagebox.showerror(
                "error al ejecutar",
                str(error),
            )
            return

        resultados_actuales.clear()
        resultados_actuales.extend(resultados)

        texto_resultados.config(state="normal")
        texto_resultados.delete("1.0", "end")

        for resultado in resultados:

            texto_resultados.insert(
                "end",
                f"algoritmo  {resultado['algoritmo']}\n",
            )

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
                f"capacidad restante  {resultado['capacidad_restante']}\n",
            )

            texto_resultados.insert(
                "end",
                f"tiempo  {resultado['tiempo_segundos']:.8f} segundos\n",
            )

            texto_resultados.insert(
                "end",
                f"garantia de optimalidad  "
                f"{resultado['garantia_optimalidad']}\n",
            )

            texto_resultados.insert(
                "end",
                "\n----------------------------------------\n\n",
            )

        texto_resultados.config(state="disabled")
        texto_resultados.see("1.0")

    # funcion para exportar resultados csv
    def exportar_resultados():

        if not resultados_actuales:
            messagebox.showwarning(
                "sin resultados",
                "primero debes ejecutar un algoritmo",
            )
            return

        try:

            carpeta_resultados = Path("resultados")
            carpeta_resultados.mkdir(exist_ok=True)

            ruta_csv = carpeta_resultados / "resultados_camion.csv"

            with open(
                ruta_csv,
                "w",
                newline="",
                encoding="utf-8-sig",
            ) as archivo:

                escritor = csv.writer(archivo)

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

                for resultado in resultados_actuales:

                    if resultado["seleccionados"]:

                        for paquete in resultado["seleccionados"]:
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

            messagebox.showinfo(
                "exportacion completa",
                f"los resultados se guardaron en\n\n{ruta_csv}",
            )

        except OSError as error:

            messagebox.showerror(
                "error al exportar",
                str(error),
            )

    # funcion para activar o desactivar los botones
    def cambiar_estado_botones(estado):

        boton_experimentos.config(state=estado)
        boton_graficas.config(state=estado)
        boton_excel.config(state=estado)

    # funcion para mostrar errores de los procesos
    def mostrar_error(titulo, error):

        cambiar_estado_botones("normal")
        estado_var.set("ocurrio un error")

        messagebox.showerror(
            titulo,
            str(error),
        )

    # funcion para finalizar experimentos
    def finalizar_experimentos():

        cambiar_estado_botones("normal")
        estado_var.set("experimentos terminados correctamente")

        messagebox.showinfo(
            "experimentos terminados",
            "los experimentos se ejecutaron correctamente\n\n"
            "revisa la carpeta resultados",
        )

    # funcion para ejecutar experimentos en segundo plano
    def ejecutar_experimentos_interfaz():

        cambiar_estado_botones("disabled")
        estado_var.set("ejecutando experimentos, espera por favor")

        def proceso():

            try:

                ejecutar_experimentos()

                ventana.after(
                    0,
                    finalizar_experimentos,
                )

            except Exception as error:

                ventana.after(
                    0,
                    lambda error=error: mostrar_error(
                        "error en los experimentos",
                        error,
                    ),
                )

        hilo = threading.Thread(
            target=proceso,
            daemon=True,
        )
        hilo.start()

    # funcion para generar las graficas
        # funcion para generar las graficas
    def generar_graficas_interfaz():

        if resultados_actuales:
            try:
                generar_graficas_manuales(resultados_actuales)

                estado_var.set("graficas manuales generadas")

                messagebox.showinfo(
                    "graficas generadas",
                    "Las graficas de los resultados manuales "
                    "se guardaron en la carpeta resultados."
                )

            except Exception as error:
                mostrar_error("error al generar graficas", error)

        else:
            ruta_csv = Path("resultados") / "experimentos.csv"

            if not ruta_csv.exists():
                messagebox.showwarning(
                    "sin resultados",
                    "Primero ejecuta un algoritmo o los experimentos."
                )
                return

            try:
                generar_graficas()

                estado_var.set("graficas de experimentos generadas")

                messagebox.showinfo(
                    "graficas generadas",
                    "Las graficas de experimentacion "
                    "se guardaron en resultados."
                )

            except Exception as error:
                mostrar_error("error al generar graficas", error)

    # funcion para exportar el reporte excel
    
    # funcion para exportar el reporte excel
    def exportar_reporte_excel():

        try:

            # CASO 1: RESULTADOS MANUALES
            if resultados_actuales:

                # Generamos las graficas manuales.
                generar_graficas_manuales(
                    resultados_actuales
                )

                # Generamos el Excel manual.
                ruta_excel = generar_reporte_manual(
                    resultados_actuales
                )

                estado_var.set(
                    "reporte manual generado correctamente"
                )

                messagebox.showinfo(
                    "reporte generado",
                    "El reporte manual se guardo correctamente en\n\n"
                    f"{ruta_excel}"
                )

            # CASO 2: RESULTADOS EXPERIMENTALES
            else:

                ruta_csv = (
                    Path("resultados") / "experimentos.csv"
                )

                if not ruta_csv.exists():
                    messagebox.showwarning(
                        "sin resultados",
                        "Primero ejecuta un algoritmo o los experimentos."
                    )
                    return

                # Generamos las graficas experimentales.
                generar_graficas()

                # Generamos el Excel experimental.
                ruta_excel = generar_reporte()

                estado_var.set(
                    "reporte experimental generado correctamente"
                )

                messagebox.showinfo(
                    "reporte generado",
                    "El reporte experimental se guardo correctamente en\n\n"
                    "resultados/reporte_experimentos.xlsx"
                )

        except Exception as error:

            mostrar_error(
                "error al generar reporte excel",
                error
            )

        ruta_csv = Path("resultados") / "experimentos.csv"

        if not ruta_csv.exists():
            messagebox.showwarning(
                "sin experimentos",
                "primero debes ejecutar los experimentos",
            )
            return

        try:

            estado_var.set("generando reporte excel")

            # generamos las graficas antes de crear el reporte
            generar_graficas()

            # creamos el archivo excel con las graficas
            generar_reporte()

            ruta_excel = (
                Path("resultados") / "reporte_experimentos.xlsx"
            )

            estado_var.set("reporte excel generado correctamente")

            messagebox.showinfo(
                "reporte generado",
                "el reporte excel se guardo correctamente en\n\n"
                f"{ruta_excel}",
            )

        except Exception as error:

            mostrar_error(
                "error al generar reporte excel",
                error,
            )

    # creamos el boton para cargar paquetes
    boton_cargar = ttk.Button(
        marco_configuracion,
        text="Cargar paquetes CSV",
        command=seleccionar_archivo,
    )
    boton_cargar.grid(row=0, column=2, padx=10, pady=5)

    # conectamos los botones
    boton_ejecutar.config(
        command=ejecutar_algoritmo
    )

    boton_exportar.config(
        command=exportar_resultados
    )

    boton_experimentos.config(
        command=ejecutar_experimentos_interfaz
    )

    boton_graficas.config(
        command=generar_graficas_interfaz
    )

    boton_excel.config(
        command=exportar_reporte_excel
    )

    # iniciamos la ventana
    ventana.mainloop()
