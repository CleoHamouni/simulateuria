import streamlit as st
import pandas as pd

# 1. Configuration
st.set_page_config(page_title="Simulateur IA", layout="wide")

# 2. Sidebar
with st.sidebar:
    st.header("⚙️ Paramètres")
    marge_cible = st.slider("Objectif Marge (%)", 10, 60, 40)
    coeff_charges = st.number_input("Coeff. Charges", value=1.50)
    jours_an = st.number_input("Jours ouvrés / an", value=218)

st.title("💰 Simulateur de Rentabilité")

# 3. Inputs
col1, col2 = st.columns(2)
with col1:
    tjm = st.number_input("TJM Client (€)", value=600)
    jours_mission = st.number_input("Durée mission (jours)", value=100)
with col2:
    salaire_candidat = st.number_input("Salaire Brut Candidat (€)", value=45000)

# 4. Calculs (Vérifie bien cette partie)
cjm_max = tjm * (1 - (marge_cible / 100))
salaire_max = (cjm_max * jours_an) / coeff_charges

cjm_reel = (salaire_candidat * coeff_charges) / jours_an
marge_reelle = ((tjm - cjm_reel) / tjm) * 100
profit_total = (tjm - cjm_reel) * jours_mission

# 5. Affichage
st.divider()
c1, c2 = st.columns(2)
with c1:
    delta = salaire_max - salaire_candidat
    st.metric("Salaire Max Proposable", f"{int(salaire_max)} €", f"Ecart: {int(delta)} €")
with c2:
    st.metric("Marge Réelle", f"{marge_reelle:.1f} %", f"{marge_reelle - marge_cible:.1f} %")

st.subheader("Bilan Mission")
st.write(f"**CA Total :** {tjm * jours_mission:,.0f} €")
st.write(f"**Marge Brute :** {profit_total:,.0f} €")
