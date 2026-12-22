# Prédiction du prix des logements en Californie

Ce projet prédit la **valeur médiane des logements d'un quartier californien** à partir de ses caractéristiques (revenu, position, âge des logements, taille du quartier). C'est un problème de régression traité avec un pipeline scikit-learn et une régression Ridge, servi dans une application Streamlit.

![Carte des prix](images/carte_prix.png)

## Données

**California Housing Prices** (Kaggle, recensement américain de 1990) : 20 640 quartiers, 10 colonnes, cible `median_house_value`.

- 9 variables numériques et une variable catégorielle (`ocean_proximity`)
- 207 valeurs manquantes dans `total_bedrooms`, imputées dans le pipeline
- 965 quartiers plafonnés à 500 001 $ retirés : leur vraie valeur est inconnue

Source : https://www.kaggle.com/datasets/camnugent/california-housing-prices

## Résultats

Modèle final : **Ridge (alpha = 100)**, réglé par validation croisée sur le train. Scores sur le jeu de test, utilisé une seule fois :

| Modèle | RMSE ($) | MAE ($) | R² |
|---|---|---|---|
| Ridge (alpha = 100) | 58 251 | 42 971 | 0,633 |

Le modèle se trompe en moyenne de 43 000 $ sur la valeur médiane d'un quartier.

## Structure du dépôt

```
Projet_python/
├── app/
│   ├── app.py                  # application Streamlit
│   └── ratios.py               # calcul des ratios, utilisé par le pipeline
├── data/
│   ├── raw/housing.csv         # données d'origine
│   └── processed/              # train.csv, val.csv, test.csv
├── images/                     # graphiques des notebooks
├── models/
│   └── pipeline.joblib         # pipeline entraîné (prétraitement + modèle)
├── notebooks/
│   ├── 01_Exploration.ipynb
│   ├── 02_Preprocessing.ipynb
│   ├── 03_Model.ipynb
│   └── 04_explicabilite.ipynb
├── Rapport_Python.pdf
├── presentation_python.pptx
├── requirements.txt
└── README.md
```

## Installation

Python 3.10 ou plus récent est nécessaire.

```bash
git clone https://github.com/Fourkhoub/Projet_python
cd Projet_python
python -m venv venv
```

Activer l'environnement virtuel :

- Windows : `venv\Scripts\activate`
- macOS / Linux : `source venv/bin/activate`

Puis installer les bibliothèques :

```bash
pip install -r requirements.txt
```

## Lancement de l'application

Depuis la racine du projet, avec l'environnement virtuel activé :

```bash
streamlit run app/app.py
```

L'application s'ouvre dans le navigateur (http://localhost:8501). Renseignez les caractéristiques du quartier, puis cliquez sur **Prédire** pour obtenir la valeur estimée.

![Application](images/app.png)

L'application charge le pipeline enregistré et ne réentraîne jamais le modèle.

## Notebooks

À exécuter dans l'ordre, depuis le dossier `notebooks/` :

| Notebook | Contenu |
|---|---|
| `01_Exploration.ipynb` | Exploration, valeurs manquantes, plafond de la cible, carte, corrélations, choix des ratios |
| `02_Preprocessing.ipynb` | Retrait du plafond, découpage stratifié 70 / 15 / 15 (graine 42) |
| `03_Model.ipynb` | Pipeline, réglage de alpha par GridSearchCV, évaluation sur le test, sauvegarde |
| `04_explicabilite.ipynb` | Coefficients de Ridge et explications SHAP |

## Pipeline

![Pipeline](images/pipeline.png)

1. Ajout de trois ratios : pièces par foyer, chambres par pièce, personnes par foyer
2. Colonnes numériques : imputation par la médiane, puis standardisation
3. `ocean_proximity` : encodage one-hot, qui ignore les catégories inconnues
4. Modèle Ridge

## Limites

- Données de 1990 : les prix ne reflètent pas le marché actuel.
- Le modèle n'est valable que pour des quartiers valant moins de 500 000 $.
- Un modèle linéaire ne capte pas finement l'effet de la position : les quartiers chers de la côte sont souvent sous-estimés.
- Les quartiers très peu peuplés ont des ratios extrêmes et des prédictions peu fiables.

## Vidéo de démonstration

https://youtu.be/Q52xnek5zP4

## Équipe

-Rayane : exploration et préparation des données
-Moussa 2 : modèle et explicabilité
-Lounes 3 : application
