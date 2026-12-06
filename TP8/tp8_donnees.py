"""TP8 Chapitre8 (IA Responsable) : données synthétiques.

Génère un jeu de données reproductible (graine 42) pour le système d'alerte
« risque d'échec ». Colonnes :
  note_s1, assiduite, heures_plateforme, salarie, zone_lycee   -> variables explicatives
  milieu_defavorise                                            -> attribut sensible A (à exclure des features)
  echec                                                        -> cible Y (1 = étudiant en difficulté)
"""
import numpy as np, pandas as pd

def generer_etudiants(n=4000, seed=42):
    rng = np.random.default_rng(seed)
    defav = rng.binomial(1, 0.35, n)                       # attribut sensible A
    zone = np.where(rng.random(n) < 0.8, defav, 1 - defav) # proxy : corrélé à A à 80 %
    salarie = rng.binomial(1, np.where(defav == 1, 0.45, 0.10))
    niveau = rng.normal(0, 1, n) - 0.3 * defav             # aptitude latente
    note_s1 = np.clip(11 + 2.5 * niveau + rng.normal(0, 1.5, n), 0, 20)
    assiduite = np.clip(0.85 + 0.05 * niveau - 0.15 * salarie
                        + rng.normal(0, 0.08, n), 0, 1)    # biais de mesure
    heures_plateforme = np.clip(8 + 2 * niveau - 3 * salarie
                                + rng.normal(0, 2, n), 0, None)
    logit = -1.4 - 1.3 * niveau - 4.0 * (assiduite - 0.8) \
            + 0.7 * defav + 0.5 * salarie
    echec = rng.binomial(1, 1 / (1 + np.exp(-logit)))
    return pd.DataFrame({
        "note_s1": note_s1.round(1), "assiduite": assiduite.round(3),
        "heures_plateforme": heures_plateforme.round(1),
        "salarie": salarie, "zone_lycee": zone,
        "milieu_defavorise": defav, "echec": echec})
