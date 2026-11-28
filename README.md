# SmartMaint 4.0

Outil d'évaluation de la maturité et de la préparation des entreprises industrielles à la transition vers la **maintenance prédictive intelligente**. Démonstrateur académique (niveau Master), version 2.

Le parcours compte six étapes : informations sur l'entreprise, présentation de l'évaluation, questionnaire (20 questions, 5 dimensions), résultats et analyse des écarts, recommandations et feuille de route, rapport PDF téléchargeable.

> Outil d'aide à la décision : il ne prédit pas les pannes et ne remplace pas un audit. Les réponses ne sont conservées que pendant la session.

## Contenu du dossier

| Fichier | Rôle |
|---|---|
| `app.py` | Interface Streamlit : accueil et six écrans |
| `ui.py` | Identité visuelle et composants (en-tête, barre de progression, cartes, pied de page) |
| `referentiel.py` | Contenu validé : 5 dimensions, 20 questions, descripteurs, aides, 80 recommandations, références |
| `scoring.py` | Calculs : scores, niveaux, écarts, priorités, feuille de route |
| `graphiques.py` | Graphique radar (écran et rapport) |
| `rapport_pdf.py` | Rapport PDF (10 sections) |
| `cas_fictifs.py` | Deux entreprises fictives de démonstration (résultats simulés) |
| `static/` | Police Space Grotesk pour l'interface et icône de l'onglet |
| `assets/fonts/` | Police Space Grotesk pour le rapport PDF (licence OFL, fichier `OFL.txt`) |
| `.streamlit/config.toml` | Thème (couleurs, police, coins arrondis) |
| `tests/` | Tests automatiques (calculs, contenu, interface, rapport PDF) |
| `requirements.txt` | Bibliothèques nécessaires |

## Lancer l'application sur son ordinateur

Prérequis : Python 3.11 ou plus récent (testé avec Python 3.13).

```bash
pip install -r requirements.txt
streamlit run app.py
```

L'application s'ouvre dans le navigateur à l'adresse http://localhost:8501.

## Lancer les tests

```bash
pip install pytest pypdf
python -m pytest
```

## Méthode de calcul (résumé)

- Score d'une question : 1 à 5 ; score d'une dimension : moyenne de ses 4 questions ; score global : moyenne des 5 dimensions (pondération égale).
- Niveau : score arrondi à une décimale, puis à l'entier le plus proche (1 Initial, 2 Basique, 3 Intermédiaire, 4 Avancé, 5 Intelligent / Optimisé).
- Écart = niveau cible − niveau de la question ; priorité haute si l'écart est d'au moins 2, moyenne s'il est de 1.
- Feuille de route : 1re étape de chaque question à court terme (0–6 mois), 2e à moyen terme (6–18 mois), suivantes à long terme (18–36 mois).

Outil réalisé à des fins académiques ; il ne s'agit pas d'un produit fini ; Made with precision by Imed
