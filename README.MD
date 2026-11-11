
# Optimizador de carga de camión de reparto

## Descripción

Este proyecto consiste en una aplicación desarrollada en Python que permite optimizar la carga de un camión de reparto mediante la selección de paquetes, buscando obtener el mayor beneficio posible sin superar la capacidad máxima del vehículo.

El problema se resuelve mediante tres algoritmos diferentes, cuyos resultados pueden compararse para analizar su rendimiento y calidad de solución.

## Objetivo

Implementar y comparar diferentes estrategias algorítmicas para resolver el problema de la mochila 0/1, evaluando su tiempo de ejecución, número de operaciones, consumo de memoria y garantía de optimalidad.

## Características principales

- Interfaz gráfica desarrollada con Tkinter.
- Carga de paquetes mediante archivos CSV.
- Definición de la capacidad máxima del camión.
- Ejecución individual de los algoritmos.
- Comparación de resultados entre algoritmos.
- Visualización de paquetes seleccionados, peso y beneficio total.
- Medición del tiempo de ejecución.
- Conteo de operaciones.
- Medición del consumo de memoria.
- Ejecución de experimentos con diferentes conjuntos de datos.
- Generación de gráficas de rendimiento.
- Exportación de resultados a archivos Excel.

## Algoritmos implementados

### Fuerza bruta
Evalúa todas las combinaciones posibles de paquetes para encontrar la solución óptima. Su costo computacional aumenta considerablemente conforme crece la cantidad de paquetes.

### Programación dinámica
Resuelve el problema utilizando una tabla de resultados parciales. Garantiza encontrar una solución óptima y evita repetir ciertos cálculos.

### Algoritmo voraz
Selecciona los paquetes siguiendo un criterio de beneficio respecto al peso. Es una estrategia rápida, pero no garantiza encontrar siempre la solución óptima.

## Estructura del proyecto

```text
optimizador_camion_reparto/
│
├── algoritmos/
│   ├── fuerza_bruta.py
│   ├── programacion_dinamica.py
│   └── voraz.py
│
├── datos/
│
├── experimentos/
│   ├── ejecutar_experimentos.py
│   ├── generar_graficas.py
│   └── generar_reporte_excel.py
│
├── interfaz/
│   ├── __init__.py
│   └── ventana.py
│
├── modelos/
│   ├── __init__.py
│   ├── lector_csv.py
│   └── paquete.py
│
├── pruebas/
│   └── test_algoritmos.py
│
├── resultados/
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

Las carpetas `datos/` y `resultados/` se utilizan localmente para almacenar conjuntos de datos, gráficas y reportes generados. Su contenido no se incluye en el repositorio de GitHub.

## Requisitos

- Python 3.10 o superior.
- Tkinter.
- Matplotlib.
- Openpyxl.

## Instalación

1. Descargar o clonar el repositorio:

```bash
git clone URL_DEL_REPOSITORIO
```

2. Entrar a la carpeta del proyecto:

```bash
cd optimizador_camion_reparto
```

3. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

Para iniciar la aplicación, ejecutar:

```bash
python main.py
```

La aplicación abrirá la interfaz gráfica desde la cual se pueden cargar paquetes, definir la capacidad del camión y ejecutar los algoritmos.

## Formato de los archivos CSV

Los archivos de entrada deben contener tres columnas:

| id | peso | beneficio |
|---|---:|---:|
| P1 | 10 | 60 |
| P2 | 20 | 100 |
| P3 | 30 | 120 |

- `id`: identificador único del paquete.
- `peso`: peso del paquete, expresado como entero positivo.
- `beneficio`: beneficio asociado al paquete, expresado como entero no negativo.

La primera fila debe contener los encabezados.

## Experimentos y reportes

El proyecto permite ejecutar experimentos para comparar el comportamiento de los algoritmos bajo diferentes condiciones.

Para ejecutar los experimentos:

```bash
python -m experimentos.ejecutar_experimentos
```

Para generar las gráficas:

```bash
python -m experimentos.generar_graficas
```

Para generar el reporte Excel:

```bash
python -m experimentos.generar_reporte_excel
```

Los archivos generados se guardan en la carpeta `resultados/`.

## Pruebas

Para ejecutar las pruebas automatizadas:

```bash
python -m unittest discover -s pruebas -v
```

## Tecnologías utilizadas

- Python.
- Tkinter.
- Matplotlib.
- Openpyxl.
- Git y GitHub.

## Autores

Proyecto académico desarrollado como parte de la asignatura Diseño y Análisis de Algoritmos.

## Licencia

Proyecto académico. No se ha definido una licencia de distribución.
