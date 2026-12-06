# TP8 – Responsible AI

## 1. Présentation du projet

Ce projet porte sur les principes de l'**Intelligence Artificielle Responsable (Responsible AI)** à travers l'étude d'un modèle de prédiction de l'échec scolaire.

L'objectif est d'analyser les aspects éthiques et techniques d'un système d'apprentissage automatique, notamment :

- L'équité algorithmique (*Fairness*).
- L'explicabilité des modèles (*Explainable AI*).
- La protection de la vie privée (*Privacy*).
- L'évaluation des risques liés à l'utilisation de l'IA.

Le projet s'appuie sur des expérimentations Python permettant d'étudier les biais, d'expliquer les prédictions et d'évaluer différentes techniques de protection des données.

## 2. Objectifs pédagogiques

Les principaux objectifs sont :

- Identifier les disparités entre différents groupes d'individus.
- Évaluer l'équité d'un modèle de classification.
- Appliquer des techniques de mitigation des biais.
- Interpréter les prédictions à l'aide de méthodes d'explicabilité.
- Comprendre les mécanismes de confidentialité différentielle.
- Évaluer les risques éthiques et techniques d'un système d'IA.

## 3. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage de programmation |
| NumPy | Calcul numérique |
| Pandas | Manipulation des données |
| Matplotlib | Visualisation |
| Seaborn | Visualisation statistique |
| Scikit-learn | Entraînement et évaluation des modèles |
| Fairlearn | Évaluation et mitigation des biais |
| SHAP | Explicabilité des prédictions |
| diffprivlib | Confidentialité différentielle |
| Jupyter Notebook | Environnement expérimental |

## 4. Structure du projet

```text
TP8/
│
├── TP8_donnees.py
│
├── notebooks/
│   └── TP8.ipynb
│
├── docs/
│   └── responsible-ai/
│       ├── fairness-report.md
│       ├── xai-report.md
│       ├── privacy-assessment.md
│       ├── model-card.md
│       └── risk-assessment.md
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 5. Description des expérimentations

### A. Fairness – Équité algorithmique

Cette partie étudie les différences de performances et de décisions du modèle entre plusieurs groupes.

Les expérimentations comprennent :

- L'analyse des taux d'échec selon le milieu socio-économique.
- L'étude de la corrélation entre certaines variables.
- L'évaluation des métriques d'équité avec Fairlearn.
- L'application de `ThresholdOptimizer` pour réduire les disparités.

Les métriques étudiées comprennent notamment le taux de sélection, le True Positive Rate (TPR), le False Positive Rate (FPR) et la précision positive (PPV).

### B. Explainable AI – Explicabilité

Cette partie vise à comprendre les facteurs qui influencent les prédictions du modèle.

Les méthodes utilisées comprennent :

- La permutation importance pour mesurer l'importance des variables.
- SHAP pour analyser les contributions des caractéristiques aux prédictions individuelles.
- L'étude de cas de prédictions correctes et incorrectes.

Les variables étudiées incluent notamment les notes du premier semestre, l'assiduité, les heures passées sur la plateforme et la zone du lycée.

### C. Privacy – Protection de la vie privée

Cette partie étudie les mécanismes permettant de limiter la divulgation d'informations sensibles.

Les expérimentations comprennent :

- L'ajout de bruit avec le mécanisme de Laplace.
- L'étude de la composition séquentielle et parallèle du budget de confidentialité.
- L'entraînement d'une régression logistique différentiellement privée avec `diffprivlib`.
- La comparaison des performances selon différentes valeurs d'epsilon.

### D. Model Card

La Model Card présente les caractéristiques du modèle, son utilisation prévue, ses performances, ses limites et les considérations éthiques associées.

### E. Risk Assessment

Cette partie identifie les principaux risques liés à l'utilisation du modèle et propose des mesures de réduction et de prévention.

## 6. Installation et configuration

### Prérequis

- Python 3.10 ou version compatible avec les dépendances.
- Jupyter Notebook.
- pip.

### Installation

Cloner le dépôt :

```bash
git clone <URL_DU_DEPOT>
cd TP8-Responsible-AI
```

Créer un environnement virtuel :

```bash
python -m venv .venv
```

Activer l'environnement sous Windows :

```powershell
.venv\Scripts\Activate.ps1
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

Lancer Jupyter Notebook :

```bash
jupyter notebook
```

Ouvrir ensuite `tp8.ipynb` et exécuter les cellules dans l'ordre.

## 7. Rapports générés

Le projet comprend cinq documents complémentaires :

| Fichier | Description |
|---|---|
| `fairness-report.md` | Analyse de l'équité et des biais algorithmiques |
| `xai-report.md` | Analyse de l'explicabilité des prédictions |
| `privacy-assessment.md` | Évaluation des mécanismes de confidentialité |
| `model-card.md` | Documentation du modèle et de son utilisation |
| `risk-assessment.md` | Identification et évaluation des risques |

## 8. Conclusion

Ce TP permet de mettre en pratique plusieurs dimensions essentielles de l'Intelligence Artificielle Responsable.

À travers l'analyse de l'équité, l'explicabilité et la confidentialité, il montre qu'un modèle ne doit pas être évalué uniquement selon ses performances prédictives.

La prise en compte des biais, la compréhension des décisions et la protection des données sont également indispensables pour concevoir des systèmes d'IA fiables, transparents et responsables.