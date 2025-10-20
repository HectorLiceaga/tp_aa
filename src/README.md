# Proyecto de Análisis Predictivo de Reincidencia - SNEEP

Este proyecto tiene como objetivo analizar el conjunto de datos del SNEEP (Sistema Nacional de Estadísticas sobre Ejecución de la Pena) para identificar patrones y construir un modelo predictivo de reincidencia.

---

## Estructura del Proyecto

- **/data**: Contiene los datos crudos y procesados.
- **/notebooks**: Contiene los notebooks de análisis y modelado.
- **/src**: Contiene scripts y funciones reutilizables.
- **requirements.txt**: Lista de dependencias de Python.

---

## Cómo Empezar

1.  **Clonar el repositorio:**
    `git clone <URL_DEL_PROYECTO>`

2.  **Crear y activar el entorno virtual:**
    `python3.11 -m venv .venv`
    `source .venv/bin/activate`

3.  **Instalar las dependencias:**
    `pip install -r requirements.txt`

4.  **Descargar los datos:**
    Ejecutar el notebook `notebooks/01_data_preparation.ipynb` por primera vez para descargar y procesar los datos iniciales.

---

## Flujo de Trabajo

1.  **`01_data_preparation.ipynb`**: Limpieza y preprocesamiento de los datos crudos.
2.  **`02_exploratory_data_analysis.ipynb`**: Análisis exploratorio y visualización de los datos limpios.
3.  **`03_feature_engineering.ipynb`**: 