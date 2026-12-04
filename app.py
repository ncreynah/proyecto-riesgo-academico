import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ---------------------------------------
# CONFIGURACIÓN DE LA PÁGINA
# ---------------------------------------
st.set_page_config(
    page_title="Sistema de Riesgo Académico",
    page_icon="🎓",
    layout="wide"
)

# ---------------------------------------
# ESTILOS VISUALES Y FONDO PERSONALIZADO
# ---------------------------------------
st.markdown("""
    <style>
    /* Fondo con imagen universitaria difuminada y degradado oscuro elegante */
    .stApp {
        background-image: linear-gradient(rgba(15, 23, 42, 0.88), rgba(15, 23, 42, 0.94)), 
                          url("https://unsplash.com");
        background-size: cover;
        background-attachment: fixed;
        background-position: center;
    }

    /* Encabezado principal colorido */
    .banner-header {
        background: linear-gradient(135deg, #2563eb 0%, #7c3aed 100%);
        padding: 25px 30px;
        border-radius: 16px;
        color: white;
        box-shadow: 0 10px 25px rgba(37, 99, 235, 0.35);
        margin-bottom: 25px;
    }
    .banner-header h1 {
        color: white !important;
        margin: 0;
        font-size: 2.2rem;
    }
    .banner-header p {
        color: #e0e7ff;
        margin: 8px 0 0 0;
        font-size: 1.05rem;
    }

    /* Tarjetas semi-transparentes para el formulario */
    div[data-testid="stForm"] {
        background-color: rgba(30, 41, 59, 0.75);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 16px;
        padding: 25px;
    }

    /* Botón principal degradado */
    div[data-testid="stFormSubmitButton"] button {
        background: linear-gradient(90deg, #06b6d4 0%, #3b82f6 100%);
        color: white;
        font-weight: bold;
        border: none;
        border-radius: 10px;
        padding: 0.65rem 1.5rem;
        width: 100%;
        font-size: 1.05rem;
        transition: transform 0.2s ease;
    }
    div[data-testid="stFormSubmitButton"] button:hover {
        transform: scale(1.01);
        color: white;
    }

    /* Tarjetas de resultado según riesgo */
    .resultado-card {
        padding: 25px;
        border-radius: 16px;
        text-align: center;
        color: white;
        margin-top: 10px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.3);
    }
    .riesgo-alto {
        background: linear-gradient(135deg, #dc2626 0%, #991b1b 100%);
        border: 2px solid #fca5a5;
    }
    .riesgo-medio {
        background: linear-gradient(135deg, #d97706 0%, #b45309 100%);
        border: 2px solid #fde047;
    }
    .riesgo-bajo {
        background: linear-gradient(135deg, #059669 0%, #047857 100%);
        border: 2px solid #6ee7b7;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------------------------------
# BARRA LATERAL CON IMAGEN E INFO
# ---------------------------------------
with st.sidebar:
    ruta_logo = Path(__file__).parent / "logo_unt.png"
    if ruta_logo.exists():
        st.image(str(ruta_logo), use_container_width=True
                )
    st.markdown("### 🏫 Acerca del Sistema")
    st.write(
        "Esta herramienta utiliza algoritmos de **Machine Learning** "
        "para detectar tempranamente el riesgo académico y apoyar la toma de decisiones."
    )
    st.info("📍 **Sede:** Trujillo, Perú\n\n📅 **Año:** 2026")

# ---------------------------------------
# ENCABEZADO PRINCIPAL
# ---------------------------------------
st.markdown("""
    <div class="banner-header">
        <h1>🎓 Identificación del Riesgo Académico</h1>
        <p>Sistema inteligente de predicción y seguimiento del rendimiento estudiantil</p>
    </div>
""", unsafe_allow_html=True)

# ---------------------------------------
# CARGAR EL MODELO ENTRENADO
# ---------------------------------------
@st.cache_resource
def cargar_modelo():
    ruta = Path(__file__).parent / "modelo_riesgo_academico.pkl"
    return joblib.load(ruta)

try:
    modelo = cargar_modelo()
except Exception:
    st.error(
        "No se pudo cargar el modelo. Verifique que modelo_riesgo_academico.pkl "
        "esté en la misma carpeta que app.py."
    )
    st.stop()

# ---------------------------------------
# FORMULARIO EN COLUMNAS COLORIDAS
# ---------------------------------------
with st.form("formulario_riesgo"):
    st.markdown("### 📋 Ingrese los datos académicos del estudiante")
    
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("#### 📘 Rendimiento del Ciclo")
        promedio = st.number_input(
            "Promedio académico actual (0 - 20)",
            min_value=0.0,
            max_value=20.0,
            value=12.0,
            step=0.1
        )
        asistencia = st.slider(
            "Porcentaje de asistencia (%)",
            min_value=0,
            max_value=100,
            value=85
        )
        trabajos = st.slider(
            "Trabajos presentados (%)",
            min_value=0,
            max_value=100,
            value=80
        )

    with col2:
        st.markdown("#### 📚 Cursos del Ciclo")
        matriculados = st.number_input(
            "Cursos matriculados",
            min_value=0,
            value=5,
            step=1
        )
        aprobados = st.number_input(
            "Cursos aprobados",
            min_value=0,
            value=4,
            step=1
        )
        desaprobados = st.number_input(
            "Cursos desaprobados",
            min_value=0,
            value=1,
            step=1
        )

    with col3:
        st.markdown("#### 🏅 Historial de Carrera")
        creditos_aprobados = st.number_input(
            "Créditos aprobados acumulados",
            min_value=0,
            value=80,
            step=1
        )
        creditos_totales = st.number_input(
            "Créditos totales del plan",
            min_value=1,
            value=200,
            step=1
        )
        repetidos = st.number_input(
            "Cursos repetidos en la carrera",
            min_value=0,
            value=0,
            step=1
        )

    st.markdown("<br>", unsafe_allow_html=True)
    enviar = st.form_submit_button("🔍 Analizar Nivel de Riesgo Académico")

# ---------------------------------------
# REALIZAR LA PREDICCIÓN Y MOSTRAR RESULTADOS
# ---------------------------------------
if enviar:
    if aprobados + desaprobados != matriculados:
        st.error(
            "⚠️ La suma de cursos aprobados y desaprobados "
            "debe coincidir con los cursos matriculados."
        )
    elif creditos_aprobados > creditos_totales:
        st.error(
            "⚠️ Los créditos aprobados no pueden superar "
            "los créditos totales del plan de estudios."
        )
    else:
        datos = pd.DataFrame([{
            "promedio_academico_ciclo_actual": promedio,
            "cursos_matriculados_ciclo_actual": matriculados,
            "cursos_aprobados_ciclo_actual": aprobados,
            "cursos_desaprobados_ciclo_actual": desaprobados,
            "creditos_aprobados_acumulados": creditos_aprobados,
            "creditos_totales_plan_estudios": creditos_totales,
            "porcentaje_asistencia_ciclo_actual": float(asistencia),
            "porcentaje_trabajos_presentados_ciclo_actual": float(trabajos),
            "cursos_repetidos_toda_la_carrera": repetidos
        }])

        prediccion = modelo.predict(datos)[0]
        nivel = str(prediccion).strip().lower()

        st.markdown("---")
        st.markdown("### 📊 Diagnóstico y Métricas del Estudiante")

        # Tarjetas de resumen rápido (KPIs)
        avance_carrera = round((creditos_aprobados / creditos_totales) * 100, 1)
        tasa_aprobacion = round((aprobados / matriculados) * 100, 1) if matriculados > 0 else 0.0

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Promedio Actual", f"{promedio:.2f} / 20")
        m2.metric("Tasa Aprobación Ciclo", f"{tasa_aprobacion}%")
        m3.metric("Avance de Carrera", f"{avance_carrera}%")
        m4.metric("Asistencia", f"{asistencia}%")

        # Tarjeta de resultado colorido según el nivel
        if nivel == "alto":
            st.markdown(f"""
                <div class="resultado-card riesgo-alto">
                    <h2>🚨 NIVEL DE RIESGO ACADÉMICO: {str(prediccion).upper()}</h2>
                    <p>Se recomienda tutoría académica inmediata, seguimiento personalizado y plan de nivelación.</p>
                </div>
            """, unsafe_allow_html=True)
        elif nivel == "medio":
            st.markdown(f"""
                <div class="resultado-card riesgo-medio">
                    <h2>⚠️ NIVEL DE RIESGO ACADÉMICO: {str(prediccion).upper()}</h2>
                    <p>Se sugiere monitoreo preventivo, refuerzo en cursos críticos y control de asistencia.</p>
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
                <div class="resultado-card riesgo-bajo">
                    <h2>✅ NIVEL DE RIESGO ACADÉMICO: {str(prediccion).upper()}</h2>
                    <p>El estudiante mantiene un desempeño favorable. Continuar con el seguimiento regular.</p>
                </div>
            """, unsafe_allow_html=True)

        st.caption(
            "Nota: El resultado es una estimación generada por inteligencia artificial "
            "y sirve como apoyo para la orientación académica."
        )

# ---------------------------------------
# PIE DE PÁGINA
# ---------------------------------------
st.divider()
st.caption(
    "🎓 Proyecto de investigación: Implementación de aprendizaje automático "
    "para la identificación del nivel de riesgo académico de estudiantes • Trujillo, 2026."
)
