import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind
from pathlib import Path

# Configuración de la página
st.set_page_config(
    page_title="IBM HR Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("Dashboard de análisis del abandono laboral")
st.write("IBM HR Analytics – Employee Attrition & Performance")

sns.set_theme(style="whitegrid")

# Carga de datos
@st.cache_data
def cargar_datos():
    ruta = Path(__file__).parent / "WA_Fn-UseC_-HR-Employee-Attrition.csv"
    return pd.read_csv(ruta)

try:
    df = cargar_datos()
except Exception as error:
    st.error(f"No fue posible cargar el dataset: {error}")
    st.stop()

# Valores iniciales de los filtros
minimo = int(df["MonthlyIncome"].min())
maximo = int(df["MonthlyIncome"].max())

def restablecer_filtros():
    st.session_state.abandono = "Todos"
    st.session_state.ingresos = (minimo, maximo)

# Filtros interactivos
st.sidebar.header("Filtros interactivos")

abandono = st.sidebar.selectbox(
    "Abandono laboral",
    ["Todos", "Sí", "No"],
    key="abandono"
)

rango_ingresos = st.sidebar.slider(
    "Rango de ingresos mensuales",
    min_value=minimo,
    max_value=maximo,
    value=(minimo, maximo),
    key="ingresos"
)

st.sidebar.button(
    "Restablecer filtros",
    on_click=restablecer_filtros
)

st.sidebar.info(
    "Utiliza los filtros para explorar diferentes grupos de empleados."
)

# Aplicación de filtros
mascara = df["MonthlyIncome"].between(
    rango_ingresos[0],
    rango_ingresos[1]
)

if abandono == "Sí":
    mascara &= df["Attrition"] == "Yes"
elif abandono == "No":
    mascara &= df["Attrition"] == "No"

df_filtrado = df.loc[mascara]

# Exploración de datos
st.header("1. Exploración de datos")

col1, col2, col3, col4 = st.columns(4)

media = df_filtrado["MonthlyIncome"].mean()
desviacion = df_filtrado["MonthlyIncome"].std()

porcentaje = (
    df_filtrado["Attrition"] == "Yes"
).mean() * 100

col1.metric(
    "Cantidad de empleados",
    len(df_filtrado)
)

col2.metric(
    "Ingreso promedio",
    f"{media:,.2f}" if pd.notna(media) else "Sin datos"
)

col3.metric(
    "Desviación estándar",
    f"{desviacion:,.2f}" if pd.notna(desviacion) else "Sin datos"
)

col4.metric(
    "Abandono laboral",
    f"{porcentaje:.2f}%" if pd.notna(porcentaje) else "Sin datos"
)

st.caption(
    "La desviación estándar indica cuánto varían los ingresos "
    "respecto al promedio. Un valor mayor representa "
    "una mayor dispersión de los ingresos."
)

st.caption(
    "Los indicadores corresponden únicamente a los empleados "
    "que coinciden con los filtros seleccionados."
)

st.dataframe(df_filtrado)

# Visualizaciones
st.header("2. Visualizaciones")

if df_filtrado.empty:

    st.warning(
        "No hay empleados que coincidan con los filtros."
    )

else:

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Abandono laboral")

        fig1, ax1 = plt.subplots(figsize=(7, 5))

        sns.countplot(
            data=df_filtrado,
            x="Attrition",
            order=["No", "Yes"],
            color="steelblue",
            ax=ax1
        )

        ax1.set_xlabel("Abandono laboral")
        ax1.set_ylabel("Cantidad de empleados")
        ax1.set_xticks([0, 1])
        ax1.set_xticklabels(
            ["Permanecieron", "Abandonaron"]
        )

        fig1.tight_layout()

        st.pyplot(fig1)
        plt.close(fig1)

        st.caption(
            "Compara la cantidad de empleados que "
            "permanecieron y abandonaron la empresa."
        )

    with col2:

        st.subheader("Distribución de ingresos")

        fig2, ax2 = plt.subplots(figsize=(7, 5))

        sns.boxplot(
            data=df_filtrado,
            x="MonthlyIncome",
            color="steelblue",
            ax=ax2
        )

        ax2.set_xlabel("Ingreso mensual")

        fig2.tight_layout()

        st.pyplot(fig2)
        plt.close(fig2)

        st.caption(
            "Permite identificar cómo se distribuyen "
            "los ingresos y detectar valores extremos."
        )

    st.subheader("Relación entre nivel del cargo e ingresos")

    fig3, ax3 = plt.subplots(figsize=(10, 5))

    sns.scatterplot(
        data=df_filtrado,
        x="JobLevel",
        y="MonthlyIncome",
        alpha=0.5,
        color="steelblue",
        ax=ax3
    )

    ax3.set_xlabel("Nivel del cargo")
    ax3.set_ylabel("Ingresos mensuales")
    ax3.set_xticks([1, 2, 3, 4, 5])

    fig3.tight_layout()

    st.pyplot(fig3)
    plt.close(fig3)

    st.caption(
        "Permite observar la relación entre los niveles "
        "de cargo y los ingresos de los empleados."
    )

# Validación estadística
st.header("3. Validación estadística")

st.caption(
    "Resultados del dataset completo, independientes "
    "de los filtros seleccionados."
)

@st.cache_data
def calcular_estadistica(datos):

    salarios_no = datos[
        datos["Attrition"] == "No"
    ]["MonthlyIncome"]

    salarios_si = datos[
        datos["Attrition"] == "Yes"
    ]["MonthlyIncome"]

    t, p = ttest_ind(
        salarios_no,
        salarios_si,
        equal_var=False
    )

    return (
        t,
        p,
        salarios_no.mean(),
        salarios_si.mean()
    )

t, p, promedio_no, promedio_si = calcular_estadistica(df)

st.subheader("Comparación de ingresos mensuales")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Permanecieron",
    f"{promedio_no:,.2f}"
)

col2.metric(
    "Abandonaron",
    f"{promedio_si:,.2f}"
)

col3.metric(
    "Diferencia salarial",
    f"{promedio_no - promedio_si:,.2f}"
)

st.subheader("Resultados de la prueba t de Welch")

col1, col2 = st.columns(2)

col1.metric("Estadístico t", f"{t:.4f}")
col2.metric("Valor p", f"{p:.4e}")

if p < 0.05:

    st.success(
        "Existe una diferencia estadísticamente significativa "
        "entre los ingresos promedio de ambos grupos."
    )

else:

    st.info(
        "No existe evidencia suficiente para afirmar "
        "que los ingresos promedio sean diferentes."
    )

st.markdown("""
**Interpretación:**

Los empleados que permanecieron en la empresa presentan
ingresos promedio superiores a los de quienes abandonaron
la organización.

Sin embargo, estos resultados no demuestran que el salario
sea la causa directa del abandono laboral.
""")

# Narrativa analítica
st.header("4. Hallazgos y recomendaciones")

st.caption("Hallazgos del conjunto completo de datos.")

st.markdown("""
### ¿Qué analicé?

Se analizaron los datos de 1.470 empleados del conjunto
IBM HR Analytics, considerando sus ingresos mensuales,
el nivel del cargo y la permanencia dentro de la empresa.
El propósito fue identificar patrones relacionados con
el abandono laboral.

### ¿Qué encontré?

De los 1.470 empleados analizados, 237 abandonaron
la organización, lo que representa aproximadamente
el 16,1 % del total.

Los empleados que permanecieron presentaron ingresos
promedio superiores a los de aquellos que abandonaron
la empresa. También se observa que los cargos de mayor
nivel generalmente presentan ingresos más elevados.

### ¿Qué significa?

Los resultados muestran diferencias salariales entre
los grupos estudiados. Esta información puede ayudar
al departamento de recursos humanos a identificar
aspectos que merecen mayor atención.

Sin embargo, no se puede afirmar que los ingresos sean
la causa directa del abandono laboral, debido a que
pueden intervenir otros factores personales y laborales.

### ¿Qué se recomendaría?

Se recomienda revisar las políticas salariales,
comparar los ingresos entre empleados de cargos similares,
fortalecer las oportunidades de crecimiento profesional
y realizar encuestas de satisfacción laboral.

También sería conveniente estudiar las condiciones
laborales y el ambiente de trabajo antes de implementar
estrategias de retención del personal.
""")

# Interpretación corregida del ejercicio T4-C
st.subheader("Relación entre el nivel del cargo y los ingresos")

st.markdown("""
Los datos muestran que los empleados con cargos de mayor
nivel suelen recibir ingresos mensuales más elevados.

Este resultado permite identificar un patrón salarial
dentro de la organización, pero no demuestra que el nivel
del cargo sea la causa directa de las diferencias salariales.

Se recomienda que el departamento de recursos humanos
compare los ingresos de empleados con cargos similares,
revise los rangos salariales de cada nivel y evalúe las
oportunidades de crecimiento profesional.
""")

# Visualizaciones de los hallazgos
col1, col2 = st.columns(2)

with col1:

    st.subheader("Permanencia de los empleados")

    cantidades = df["Attrition"].value_counts()
    cantidades = cantidades.reindex(
        ["No", "Yes"], fill_value=0
    )

    cantidades.index = [
        "Permanecieron",
        "Abandonaron"
    ]

    st.bar_chart(cantidades)

with col2:

    st.subheader("Ingresos promedio por grupo")

    ingresos = df.groupby("Attrition")["MonthlyIncome"].mean()
    ingresos = ingresos.reindex(["No", "Yes"])

    ingresos.index = [
        "Permanecieron",
        "Abandonaron"
    ]

    st.bar_chart(ingresos)

st.divider()

st.caption(
    "Daniel Andrés Forero Jurado | Grupo 33 | "
    "UNAD | Programación para el análisis de datos | 2026"
)