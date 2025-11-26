import streamlit as st
import plotly.io as pio

### pagina pricipal 
st.set_page_config(
    page_title="Dashbord Principal de Proyectos",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="expanded"
)


### Definición de páginas
pg_inicio = st.Page("paginas/home.py", title="home", icon="🏡")
pg_tablas = st.Page("paginas/analisis_de_proyectos.py", title="Analisis de Proyectos",icon="📈")



# Agrupar por secciones
nav = st.navigation({
    "Inicio": [pg_inicio],
    "Visualización": [pg_tablas],
})

nav.run()