import os
import joblib
import pandas as pd
import streamlit as st

# Chemin du modèle, calculé à partir de ce fichier : l'application marche d'où qu'on la lance
DOSSIER_PROJET = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHEMIN_MODELE = os.path.join(DOSSIER_PROJET, 'models', 'pipeline.joblib')


@st.cache_resource
def charger_modele():
    # Chargé une seule fois : l'application ne réentraîne jamais le modèle
    return joblib.load(CHEMIN_MODELE)


modele = charger_modele()

st.title("Estimer la valeur des logements d'un quartier californien")
st.write("Renseignez les caractéristiques du quartier, puis cliquez sur **Prédire**.")

col1, col2 = st.columns(2)

with col1:
    ocean_proximity = st.selectbox("Proximité de l'océan",
                                   ['<1H OCEAN', 'INLAND', 'ISLAND', 'NEAR BAY', 'NEAR OCEAN'])
    longitude = st.number_input("Longitude", min_value=-124.4, max_value=-114.3, value=-118.5)
    latitude = st.number_input("Latitude", min_value=32.5, max_value=42.0, value=34.3)
    housing_median_age = st.number_input("Âge médian des logements (années)", min_value=1, max_value=52, value=29)
    median_income = st.number_input("Revenu médian (en dizaines de milliers de $)",
                                    min_value=0.5, max_value=15.0, value=3.5)

with col2:
    total_rooms = st.number_input("Nombre total de pièces", min_value=1, max_value=40000, value=2100)
    total_bedrooms = st.number_input("Nombre total de chambres", min_value=1, max_value=6500, value=430)
    population = st.number_input("Population", min_value=1, max_value=36000, value=1170)
    households = st.number_input("Nombre de foyers", min_value=1, max_value=6100, value=410)

if st.button("Prédire"):
    # Une ligne avec exactement les colonnes du train, dans le même ordre
    quartier = pd.DataFrame([{
        'longitude': longitude,
        'latitude': latitude,
        'housing_median_age': housing_median_age,
        'total_rooms': total_rooms,
        'total_bedrooms': total_bedrooms,
        'population': population,
        'households': households,
        'median_income': median_income,
        'ocean_proximity': ocean_proximity,
    }])

    prix = modele.predict(quartier)[0]

    st.success(f"Valeur médiane estimée des logements : **{prix:,.0f} $**".replace(",", " "))
    st.caption("Erreur moyenne du modèle sur le test : environ 43 000 $. "
               "Le modèle a été entraîné sur des quartiers valant moins de 500 000 $ (recensement de 1990).")