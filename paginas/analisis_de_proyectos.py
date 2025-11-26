import streamlit as st
import pandas as pd
import plotly.express as px
from utils.data_loader import load_all_data

df = load_all_data()

# corregimos para que todo jale por que no vi que tipo de dato tenia 
df["PercentComplete"] = pd.to_numeric(df["PercentComplete"], errors="coerce")
df["BudgetThousands"] = pd.to_numeric(df["BudgetThousands"], errors="coerce")

###filtro
st.sidebar.header("Filtros")

# Filtro por manager el multiselect 
managers = sorted(df["Manager"].dropna().unique().tolist())
manager_sel = st.sidebar.multiselect(
    "Seleccione Manager",
    options=managers,
    default=managers
)

# Filtro por categoría
cat_opciones = ["Todas"] + sorted(df["Category"].dropna().unique().tolist())
categoria_sel = st.sidebar.selectbox("Filtrar por categoría", cat_opciones)

# APLICAR FILTROS

df_filtrado = df.copy()

if manager_sel:
    df_filtrado = df_filtrado[df_filtrado["Manager"].isin(manager_sel)]

if categoria_sel != "Todas":
    df_filtrado = df_filtrado[df_filtrado["Category"] == categoria_sel]

# TÍTULO

st.markdown(
    "<h1 style='text-align: center;'>Visualizaciones y comparación</h1>",
    unsafe_allow_html=True
)

st.markdown("### Avance vs Presupuesto (K$)")

# GRÁFICA DE DISPERSIÓN

if df_filtrado.empty:
    st.warning("No hay proyectos que cumplan con los filtros seleccionados.")
else:
    fig = px.scatter(
        df_filtrado,
        x="BudgetThousands",
        y="PercentComplete",
        color="State",
        hover_data=["ProjectID", "ProjectName", "Manager", "Category", "Country"],
        labels={
            "BudgetThousands": "Presupuesto (K$)",
            "PercentComplete": "Avance (%)",
            "State": "Estado"
        }
    )

    fig.update_layout(
        legend_title_text="Estado",
        margin=dict(l=40, r=40, t=40, b=40)
    )

    st.plotly_chart(fig, use_container_width=True)

