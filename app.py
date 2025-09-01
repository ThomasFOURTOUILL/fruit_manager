import streamlit as st
from fruit_manager import *

st.title("dashboard plantation")

inventaire = ouvrir_inventaire()
tresorerie = ouvrir_tresorerie()
prix = ouvrir_prix()

st.header("Tresorerie")
st.metric(label="Montant disponible", value=f"{tresorerie['tresorerie']} €")

st.header("Inventaire")
st.table(inventaire)
