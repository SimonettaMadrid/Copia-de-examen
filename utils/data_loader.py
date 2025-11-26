import streamlit as st
import pandas as pd

@st.cache_resource
def load_all_data():
    datos = pd.read_csv("datos/exam_data.csv")
    return datos