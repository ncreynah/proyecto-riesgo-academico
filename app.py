
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ---------------------------------------
# CONFIGURACIÓN DE LA PÁGINA
# ---------------------------------------

st.set_page_config(
    page_title="Identificación del Riesgo Académico",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Identificación del Riesgo Académico")
st.write(
    "Aplicación de aprendizaje automático para identificar "
    "el nivel de riesgo académico de los estudiantes."
)

st.info(
    "Ingrese las características académicas del estudiante "
    "para obtener una clasificación de riesgo."
)

# ---------------------------------------
# CARGAR EL MODELO ENTRENADO
# ---------------------------------------

@st.cache_resource
def cargar_modelo():
    ruta = Path(__file__).parent / "modelo_riesgo_academico.pkl"
    return joblib.load(ruta)

try:
    modelo = cargar_modelo()
except Exception as e:
    st.error(
        "No se pudo cargar el modelo. "
        "Verifique que modelo_riesgo_academico.pkl "
        "esté en la misma carpeta que app.py."
    )
    st.stop()

# ---------------------------------------
# FORMULARIO DE DATOS ACADÉMICOS
# ---------------------------------------

st.subheader("Datos académicos del estudiante")

with st.form("formulario_riesgo"):

    promedio = st.number_input(
        "Promedio académico del ciclo actual",
        min_value=0.0,
        value=12.0,
        step=0.1
    )

    matriculados = st.number_input(
        "Cursos matriculados en el ciclo actual",
        min_value=0,
        value=5,
        step=1
    )

    aprobados = st.number_input(
        "Cursos aprobados en el ciclo actual",
        min_value=0,
        value=4,
        step=1
    )

    desaprobados = st.number_input(
        "Cursos desaprobados en el ciclo actual",
        min_value=0,
        value=1,
        step=1
    )

    creditos_aprobados = st.number_input(
        "Créditos aprobados acumulados",
        min_value=0,
        value=80,
        step=1
    )

    creditos_totales = st.number_input(
        "Créditos totales del plan de estudios",
        min_value=0,
        value=200,
        step=1
    )

    asistencia = st.number_input(
        "Porcentaje de asistencia",
        min_value=0.0,
        max_value=100.0,
        value=85.0,
        step=1.0
    )

    trabajos = st.number_input(
        "Porcentaje de trabajos presentados",
        min_value=0.0,
        max_value=100.0,
        value=80.0,
        step=1.0
    )

    repetidos = st.number_input(
        "Cursos repetidos durante toda la carrera",
        min_value=0,
        value=0,
        step=1
    )

    enviar = st.form_submit_button(
        "Identificar nivel de riesgo académico"
    )

# ---------------------------------------
# REALIZAR LA PREDICCIÓN
# ---------------------------------------

if enviar:

    # Verificar coherencia de los datos
    if aprobados + desaprobados != matriculados:
        st.error(
            "La suma de cursos aprobados y desaprobados "
            "debe coincidir con los cursos matriculados."
        )

    elif creditos_aprobados > creditos_totales:
        st.error(
            "Los créditos aprobados no pueden superar "
            "los créditos totales del plan de estudios."
        )

    else:

        # Crear los datos en el mismo orden del entrenamiento
        datos = pd.DataFrame([{
            "promedio_academico_ciclo_actual": promedio,
            "cursos_matriculados_ciclo_actual": matriculados,
            "cursos_aprobados_ciclo_actual": aprobados,
            "cursos_desaprobados_ciclo_actual": desaprobados,
            "creditos_aprobados_acumulados": creditos_aprobados,
            "creditos_totales_plan_estudios": creditos_totales,
            "porcentaje_asistencia_ciclo_actual": asistencia,
            "porcentaje_trabajos_presentados_ciclo_actual": trabajos,
            "cursos_repetidos_toda_la_carrera": repetidos
        }])

        # Obtener la predicción
        prediccion = modelo.predict(datos)[0]

        st.subheader("Resultado de la clasificación")

        if str(prediccion).strip().lower() == "alto":
            st.error(f"Nivel de riesgo académico: {prediccion}")

        elif str(prediccion).strip().lower() == "medio":
            st.warning(f"Nivel de riesgo académico: {prediccion}")

        else:
            st.success(f"Nivel de riesgo académico: {prediccion}")

        st.caption(
            "El resultado es una estimación del modelo y debe "
            "ser utilizado como apoyo para el seguimiento académico."
        )

st.divider()

st.caption(
    "Proyecto de investigación: Implementación de aprendizaje "
    "automático para la identificación del nivel de riesgo "
    "académico de estudiantes, Trujillo, 2026."
)
