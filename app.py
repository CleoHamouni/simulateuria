import streamlit as st
import pandas as pd

# 1. Configuration de l'apparence
st.set_page_config(page_title="Simulateur Business IA", page_icon="💰", layout="wide")

# Style CSS pour rendre l'interface plus pro
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    div[data-testid="stMetricValue"] { font-size: 1.8rem; color: #007bff; }
    .stTable { background-color: white; border-radius: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🚀 Cockpit de Recrutement IA")
st.markdown("---")

# 2. Paramètres dans la barre latérale (Sidebar)
with st.sidebar:
    st.header("⚙️ Paramètres Structure")
    marge_cible = st.slider("Objectif de Marge (%)", 10, 60, 40)
    coeff_charges = st.number_input("Coeff. Charges Patronales", value=1.50, step=0.05, help="Ex: 1.50 pour 50% de charges patronales sur le brut")
    jours_an = st.number_input("Jours ouvrés / an", value=218)
    st.info("Ces réglages impactent le calcul du salaire max proposable.")

# 3. Saisie des données de négociation
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Données Mission & TJM")
    tjm = st.number_input("TJM Client (€)", value=600, step=10)
    jours_mission = st.number_input("Durée de la mission (jours)", value=100)
    
with col2:
    st.subheader("👤 Profil Consultant")
    salaire_candidat = st.number_input("Salaire Brut Candidat (€)", value=45000, step=500)

# 4. Logique de calcul
# Calcul du plafond (Sens A)
cjm_max = tjm * (1 - (marge_cible / 100))
salaire_max = (cjm_max * jours_an) / coeff_charges

# Calcul du réel (Sens B)
cjm_reel = (salaire_candidat * coeff_charges) / jours_an
marge_reelle = ((tjm - cjm_