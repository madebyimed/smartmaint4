# SmartMaint 4.0

Outil d'évaluation de la maturité et de la préparation des entreprises industrielles à la transition vers la **maintenance prédictive intelligente**. Démonstrateur académique (niveau Master).

L'outil évalue la situation actuelle (15 questions, 5 dimensions), calcule un score de préparation et un niveau de maturité, analyse les écarts au niveau visé, propose des recommandations sourcées et une feuille de route à court, moyen et long terme.

> SmartMaint 4.0 est un outil d'aide à la décision. Il ne prédit pas les pannes et ne remplace pas un audit. Le questionnaire est une adaptation opérationnelle simplifiée d'un cadre existant de maturité et de préparation à l'Industrie 4.0 pour la maintenance (Liyanage & Onyeme, 2023) ; il n'est pas validé en entreprise. Aucune donnée n'est conservée après la session.

## Contenu du dossier

| Fichier | Rôle |
|---|---|
| `app.py` | Interface Streamlit (8 pages) |
| `referentiel.py` | Contenu validé : dimensions, questions, descripteurs, 60 recommandations, références |
| `scoring.py` | Calculs : scores, niveaux, écarts, priorités, feuille de route |
| `rapport.py` | Graphique radar, exports CSV et rapport HTML imprimable |
| `cas_fictifs.py` | Deux entreprises fictives de démonstration (résultats simulés) |
| `tests/` | Tests automatiques (calculs, contenu, exports, interface) |
| `requirements.txt` | Bibliothèques nécessaires |
| `.streamlit/config.toml` | Thème de l'interface |

## Lancer l'application sur son ordinateur

Prérequis : Python 3.11 ou plus récent (testé avec Python 3.13).

```bash
pip install -r requirements.txt
streamlit run app.py
```

L'application s'ouvre dans le navigateur à l'adresse http://localhost:8501.

## Lancer les tests

```bash
pip install pytest
python -m pytest
```

## Méthode de calcul (résumé)

- Score d'une question : 1 à 5 ; score d'une dimension : moyenne de ses 3 questions ; score global : moyenne des 5 dimensions (pondération égale, choix de conception).
- Niveau : score arrondi à une décimale, puis à l'entier le plus proche (1 Initial, 2 Basique, 3 Intermédiaire, 4 Avancé, 5 Intelligent / Optimisé).
- Écart = niveau cible − niveau de la question ; priorité haute si l'écart est d'au moins 2, moyenne s'il est de 1.
- Feuille de route : 1re étape de chaque question à court terme (0–6 mois), 2e à moyen terme (6–18 mois), suivantes à long terme (18–36 mois).

Le détail de la méthode, ses limites et les références figurent dans la page « Méthodologie » de l'application.
