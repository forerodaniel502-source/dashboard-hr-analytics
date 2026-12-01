# Dashboard de análisis del abandono laboral

## Descripción del proyecto

Este proyecto presenta un dashboard interactivo desarrollado
en Streamlit para analizar el abandono laboral de los empleados,
utilizando el dataset IBM HR Analytics – Employee Attrition
& Performance.

El dashboard permite explorar los ingresos mensuales, el nivel
del cargo y la permanencia laboral mediante filtros interactivos,
indicadores estadísticos y visualizaciones.

Su objetivo es comunicar los resultados del análisis exploratorio
de la Tarea 3 a gerentes y profesionales de recursos humanos,
utilizando un lenguaje claro y accesible.

## Dataset

IBM HR Analytics – Employee Attrition & Performance.

- 1.470 registros.
- 35 variables.
- Variables principales: Attrition, MonthlyIncome y JobLevel.

## Principales hallazgos

- El 16,12 % de los empleados abandonaron la empresa.
- Los empleados que permanecieron presentan ingresos promedio superiores.
- Existe una relación positiva fuerte entre el nivel del cargo y los ingresos.
- La prueba t de Welch muestra diferencias significativas entre los ingresos de ambos grupos.
- Los resultados no permiten establecer relaciones directas de causalidad.

## Tecnologías utilizadas

- Python
- Streamlit
- Pandas
- Matplotlib
- Seaborn
- SciPy

## Instalación y ejecución local

1. Descargar los archivos del repositorio.
2. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

3. Ejecutar la aplicación:

```bash
streamlit run app.py
```

4. Abrir el navegador en http://localhost:8501.

## Captura del dashboard

![Dashboard interactivo](captura_dashboard.png)

## Dashboard publicado

El dashboard se encuentra disponible públicamente en:

[Acceder al dashboard interactivo](https://dashboard-hr-analytics-daniel.streamlit.app/)

## Autor

- Estudiante: Daniel Andrés Forero Jurado
- Grupo: 33
- Curso: Programación para el análisis de datos
- Código del curso: 203008069
- Universidad: UNAD
- Fecha: Diciembre de 2026
