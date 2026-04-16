# Synthetic Survey Data Generator

> Générateur de données synthétiques simulant les réponses à une enquête sur les profils et pratiques d'apprenants en formation IA/Data.

Projet réalisé dans le cadre d'un **stage Data Scientist** (Gowet, 2025). L'objectif était de produire un jeu de données réaliste pour entraîner et tester des modèles de segmentation comportementale d'apprenants, en l'absence de données réelles disponibles.

---

## Contexte

La plateforme de formation avait besoin de tester des algorithmes de recommandation et de segmentation (clustering) avant de disposer d'un volume suffisant de vraies réponses. Ce générateur produit des données synthétiques **statistiquement cohérentes** : les corrélations entre âge, expérience et revenu reflètent des distributions réalistes du marché du travail français.

Les données générées ont servi de base à une analyse exploratoire complète (nettoyage, corrélations, segmentation par Random Forest) et à la conception de supports pédagogiques sur les mathématiques pour la data.

---

## Fonctionnalités

- **71 variables** couvrant le profil socio-démographique, le parcours professionnel, les habitudes d'apprentissage et la satisfaction vis-à-vis de la formation
- **Corrélations métier intégrées** : âge → expérience, diplôme + hiérarchie → revenu
- **Champs multi-valeurs** : équipements, outils d'étude, barrières à la réussite, etc.
- **CLI complète** : nombre de lignes, nom du fichier, graine aléatoire pour la reproductibilité
- **Rapport de validation automatique** à chaque exécution

---

## Installation

```bash
git clone https://github.com/Jelo51/Macro-dashboard.git
cd synthetic-survey-generator
pip install pandas numpy
```

---

## Usage

```bash
# 100 réponses (défaut)
python simulateur_reponses.py

# 500 réponses dans un fichier personnalisé
python simulateur_reponses.py --n 500 --output mon_dataset.csv

# Avec graine aléatoire pour la reproductibilité
python simulateur_reponses.py --n 200 --seed 42
```

### Exemple de sortie

```
Génération de 100 réponses...
Fichier exporté : eduinnov_survey_responses.csv

── Rapport de validation ──────────────────────────────
  Lignes générées       : 100
  Colonnes              : 71
  Valeurs manquantes    : 0
  Âge moyen             : 44.8 ans
  Expérience moyenne    : 14.6 ans
  Revenu médian         : 3 424 €/mois
  Revenu moyen          : 3 386 €/mois

  Corrélation âge / expérience    : 0.548  (attendu > 0.5)
  Corrélation expérience / revenu : 0.568  (attendu > 0.3)
───────────────────────────────────────────────────────
```

---

## Structure du projet

```
synthetic-survey-generator/
├── simulateur_reponses.py   # Script principal
├── README.md
└── requirements.txt
```

---

## Variables générées (extrait)

| Catégorie | Variables |
|---|---|
| Profil démographique | `age`, `sexe`, `situation_familiale`, `nationalite`, `nb_enfants` |
| Formation | `niveau_education`, `specialisation`, `annee_diplome`, `formation_continue_5ans` |
| Emploi | `statut_emploi`, `secteur_activite`, `poste`, `type_contrat`, `revenu_mensuel` |
| Géographie | `ville`, `region`, `type_residence`, `transport_principal` |
| Apprentissage | `style_apprentissage`, `temps_etude_hebdo`, `outils_etude`, `organisation_etude` |
| Évaluation | `difficulte_parcours`, `progression_satisfaction`, `recommandation` |

Liste complète des 71 variables disponible dans le script (`CHOICES`).

---

## Corrélations implémentées

| Variable source | Variable cible | Logique |
|---|---|---|
| `age` | `annees_experience` | Expérience ≤ âge − 18 |
| `annees_experience` | `niveau_hierarchique` | Seuils à 3, 7 et 15 ans |
| `niveau_education` + `niveau_hierarchique` | `revenu_mensuel` | Bonus cumulatifs + variation aléatoire |
| `annees_experience` | `annees_poste_actuel` | Ancienneté ≤ expérience totale |

---

## Dépendances

```
pandas>=1.5.0
numpy>=1.23.0
```

---

*Projet portfolio — [Loïs-Jérémie Mounkala](https://online-cv-lois.vercel.app)*