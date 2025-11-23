import streamlit as st

st.set_page_config(page_title="Ruta de decisión estadística", layout="centered")

st.title("🧠 Ruta de decisión para elegir pruebas estadísticas")
st.write("Selecciona las características de tu estudio para obtener una recomendación:")

# Entradas del usuario
tipo_datos = st.selectbox("¿Qué tipo de datos tienes?", ["Cuantitativos", "Categóricos"])
n_grupos = st.selectbox("¿Cuántos grupos estás comparando?", ["1", "2", "3 o más"])
relacion_grupos = st.selectbox("¿Los grupos están relacionados?", ["Sí", "No"])
normalidad = st.selectbox("¿Tus datos cumplen normalidad?", ["Sí", "No"])
nivel_medición = st.selectbox("¿Cuál es el nivel de medición?", ["Nominal", "Ordinal", "Intervalo/Razón"])

# Lógica de decisión
def recomendar_prueba(tipo_datos, n_grupos, relacion_grupos, normalidad, nivel_medición):
    if tipo_datos == "Cuantitativos":
        if n_grupos == "2":
            if relacion_grupos == "Sí":
                return "t de Student para muestras relacionadas" if normalidad == "Sí" else "Prueba de Wilcoxon"
            else:
                return "t de Student para muestras independientes" if normalidad == "Sí" else "U de Mann Whitney"
        elif n_grupos == "3 o más":
            return "ANOVA de un factor" if normalidad == "Sí" else "Kruskal-Wallis"
        else:
            return "Regresión lineal simple o análisis descriptivo"
    elif tipo_datos == "Categóricos":
        return "Chi-cuadrada"
    else:
        return "Consulta con un experto para casos especiales"

# Mostrar recomendación
if st.button("Recomendar prueba"):
    recomendacion = recomendar_prueba(tipo_datos, n_grupos, relacion_grupos, normalidad, nivel_medición)
    st.success(f"✅ Prueba recomendada: {recomendacion}")

st.caption("Desarrollado por inteligencia artificial para apoyar decisiones estadísticas en psicología organizacional.")
