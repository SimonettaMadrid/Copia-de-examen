# home.py

import streamlit as st
import pandas as pd
from utils.data_loader import load_all_data


# CARGA DE DATOS
df = load_all_data()

###limpieza de startdate por si acaso
df["StartDate"] = pd.to_datetime(df["StartDate"])

##la sidebar
st.sidebar.header("Filtros")

# Estado 
## se hace una seleccion de todos como opcion igual en la categoria 
estado_opciones = ["Todos"] + sorted(df["State"].dropna().unique().tolist())
estado_sel = st.sidebar.selectbox("Estado", estado_opciones)

# Categoría
cat_opciones = ["Todas"] + sorted(df["Category"].dropna().unique().tolist())
categoria_sel = st.sidebar.selectbox("Categoría", cat_opciones)

# Avance mínimo (%)
min_avance = st.sidebar.slider(
    "Avance mínimo (%)",
    min_value=0,
    max_value=100,
    value=0,
    step=1
)

# Manager
### lo mismo de la opcion de todos 
manager_opciones = ["Todos"] + sorted(df["Manager"].dropna().unique().tolist())
manager_sel = st.sidebar.selectbox("Manager", manager_opciones)


# APLICAR FILTROS
### la copia por si la regamos lol y de ahi se filta lo hice con el ! por que asi se me hace mas facil para no escribirlo todo 

df_filtrado = df.copy()

if estado_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado["State"] == estado_sel]

if categoria_sel != "Todas":
    df_filtrado = df_filtrado[df_filtrado["Category"] == categoria_sel]

df_filtrado = df_filtrado[df_filtrado["PercentComplete"] >= min_avance]

if manager_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado["Manager"] == manager_sel]

# TÍTULO (para que se vea asi cool y centrado)

st.markdown(
    "<h1 style='text-align: center;'>Dashboard principal de proyectos</h1>",
    unsafe_allow_html=True
)


# MÉTRICAS (KPIs)
col1, col2, col3, col4 = st.columns(4)

total_proyectos = len(df_filtrado)
prom_avance = df_filtrado["PercentComplete"].mean() if not df_filtrado.empty else 0
managers_unicos = df_filtrado["Manager"].nunique() if not df_filtrado.empty else 0
presupuesto_medio = df_filtrado["BudgetThousands"].mean() if not df_filtrado.empty else 0

with col1:
    st.metric("Total Proyectos", total_proyectos)

with col2:
    st.metric("Promedio avance (%)", f"{prom_avance:.1f}")

with col3:
    st.metric("Managers únicos", managers_unicos)

with col4:
    
    st.metric("Presupuesto medio", f"{presupuesto_medio:.1f}K")

st.markdown("-------------------------------------------")

# TABLA DE PROYECTOS

# Ordenamos por ID para que se vea bonito
df_filtrado = df_filtrado.sort_values("ProjectID")

st.dataframe(
    df_filtrado,
    use_container_width=True,
)
