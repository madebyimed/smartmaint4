"""Moteur de calcul de SmartMaint 4.0 (fonctions pures, sans interface).

Règles validées (Milestone 0 et M1, 27/11/2026) :
- score d'une question : 1 à 5 ;
- score d'une dimension : moyenne de ses trois questions ;
- score global : moyenne des cinq scores de dimension (pondération égale) ;
- niveau : score arrondi à une décimale, puis à l'entier le plus proche
  (0,5 arrondi vers le haut), pour que le score affiché et le niveau concordent ;
- écart = niveau cible − niveau de la question ; priorité haute si écart ≥ 2,
  moyenne si écart = 1, objectif atteint si écart ≤ 0 ;
- feuille de route : 1re étape de chaque question à court terme, 2e à moyen
  terme, suivantes à long terme ; tri par priorité puis ordre du questionnaire ;
  les 5 premières actions de court terme sont « à lancer en premier ».
"""

from decimal import Decimal, ROUND_HALF_UP

import referentiel as R

CIBLES_POSSIBLES = (3, 4, 5)
CIBLE_PAR_DEFAUT = 4
NB_A_LANCER_EN_PREMIER = 5

PRIORITE_HAUTE = "Haute"
PRIORITE_MOYENNE = "Moyenne"
PRIORITE_ATTEINT = "Objectif atteint"
RANG_PRIORITE = {PRIORITE_HAUTE: 0, PRIORITE_MOYENNE: 1, PRIORITE_ATTEINT: 2}


# ---------------------------------------------------------------------------
# Arrondis et niveaux
# ---------------------------------------------------------------------------

def arrondi_1(valeur: float) -> float:
    """Arrondi à une décimale, 0,05 arrondi vers le haut (et non à l'arrondi bancaire)."""
    return float(Decimal(repr(valeur)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def niveau_depuis_score(score: float) -> int:
    """Niveau de maturité (1 à 5) correspondant à un score moyen."""
    score_affiche = Decimal(repr(score)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    niveau = int(score_affiche.quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    return max(1, min(5, niveau))


def ecart_affiche(cible: int, score: float) -> float:
    """Écart entre la cible et le score affiché (arrondi), pour que score + écart = cible à l'écran."""
    return max(0.0, arrondi_1(cible - arrondi_1(score)))


def format_fr(valeur: float) -> str:
    """Score au format français, une décimale : 2.7 -> « 2,7 »."""
    return f"{arrondi_1(valeur):.1f}".replace(".", ",")


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------

def valider_cible(cible: int) -> None:
    if cible not in CIBLES_POSSIBLES:
        raise ValueError(f"Niveau cible invalide : {cible!r} (attendu : 3, 4 ou 5).")


def questions_manquantes(reponses: dict) -> list:
    """Identifiants des questions sans réponse valide, dans l'ordre du questionnaire."""
    return [q["id"] for q in R.QUESTIONS if reponses.get(q["id"]) not in (1, 2, 3, 4, 5)]


def valider_reponses(reponses: dict) -> None:
    inconnues = sorted(set(reponses) - set(R.QUESTION_PAR_ID))
    if inconnues:
        raise ValueError(f"Questions inconnues : {', '.join(inconnues)}.")
    manquantes = questions_manquantes(reponses)
    if manquantes:
        raise ValueError(f"Réponses manquantes ou invalides : {', '.join(manquantes)}.")


# ---------------------------------------------------------------------------
# Scores
# ---------------------------------------------------------------------------

def priorite(ecart: int) -> str:
    if ecart >= 2:
        return PRIORITE_HAUTE
    if ecart == 1:
        return PRIORITE_MOYENNE
    return PRIORITE_ATTEINT


def scores_dimensions(reponses: dict) -> dict:
    valider_reponses(reponses)
    return {
        d["id"]: sum(reponses[q["id"]] for q in d["questions"]) / len(d["questions"])
        for d in R.DIMENSIONS
    }


def score_global(reponses: dict) -> float:
    scores = scores_dimensions(reponses)
    return sum(scores.values()) / len(scores)


def evaluer(reponses: dict, cible: int = CIBLE_PAR_DEFAUT) -> dict:
    """Évaluation complète : global, dimensions et questions (écarts, priorités)."""
    valider_reponses(reponses)
    valider_cible(cible)

    scores = scores_dimensions(reponses)
    dimensions = []
    for d in R.DIMENSIONS:
        score = scores[d["id"]]
        niveau = niveau_depuis_score(score)
        dimensions.append({
            "id": d["id"],
            "nom": d["nom"],
            "nom_court": d["nom_court"],
            "score": score,
            "score_affiche": arrondi_1(score),
            "niveau": niveau,
            "libelle": R.NIVEAUX[niveau],
            "ecart": ecart_affiche(cible, score),
        })

    questions = []
    for q in R.QUESTIONS:
        niveau = reponses[q["id"]]
        ecart = cible - niveau
        d = R.DIMENSION_DE_QUESTION[q["id"]]
        questions.append({
            "id": q["id"],
            "titre": q["titre"],
            "dimension_id": d["id"],
            "dimension": d["nom"],
            "niveau": niveau,
            "libelle": R.NIVEAUX[niveau],
            "descripteur": q["descripteurs"][niveau],
            "cible": cible,
            "ecart": ecart,
            "priorite": priorite(ecart),
        })

    global_score = sum(scores.values()) / len(scores)
    niveau_global = niveau_depuis_score(global_score)
    return {
        "cible": cible,
        "global": {
            "score": global_score,
            "score_affiche": arrondi_1(global_score),
            "niveau": niveau_global,
            "libelle": R.NIVEAUX[niveau_global],
        },
        "dimensions": dimensions,
        "questions": questions,
    }


# ---------------------------------------------------------------------------
# Recommandations et feuille de route
# ---------------------------------------------------------------------------

def horizon_de_l_etape(etape: int) -> str:
    """1re étape → court terme, 2e → moyen terme, suivantes → long terme."""
    if etape == 1:
        return "court"
    if etape == 2:
        return "moyen"
    return "long"


def recommandations(reponses: dict, cible: int = CIBLE_PAR_DEFAUT) -> list:
    """Toutes les étapes, du niveau actuel au niveau cible, pour chaque question en écart.

    Résultat dans l'ordre du questionnaire, puis des étapes.
    """
    valider_reponses(reponses)
    valider_cible(cible)
    etapes = []
    for q in R.QUESTIONS:
        niveau = reponses[q["id"]]
        ecart = cible - niveau
        if ecart <= 0:
            continue
        d = R.DIMENSION_DE_QUESTION[q["id"]]
        for rang, depart in enumerate(range(niveau, cible), start=1):
            texte, source = q["actions"][depart]
            etapes.append({
                "question_id": q["id"],
                "titre": q["titre"],
                "dimension_id": d["id"],
                "dimension": d["nom"],
                "de": depart,
                "vers": depart + 1,
                "etape": rang,
                "horizon": horizon_de_l_etape(rang),
                "action": texte,
                "source": source,
                "priorite": priorite(ecart),
                "a_lancer_en_premier": False,
            })
    return etapes


def feuille_de_route(reponses: dict, cible: int = CIBLE_PAR_DEFAUT) -> dict:
    """Actions regroupées par horizon, triées par priorité puis ordre du questionnaire."""
    etapes = recommandations(reponses, cible)

    def cle_tri(e):
        return (RANG_PRIORITE[e["priorite"]], R.ORDRE_QUESTION[e["question_id"]], e["de"])

    route = {h: sorted((e for e in etapes if e["horizon"] == h), key=cle_tri) for h in R.HORIZONS}
    for e in route["court"][:NB_A_LANCER_EN_PREMIER]:
        e["a_lancer_en_premier"] = True
    return route


def synthese_feuille_de_route(route: dict) -> dict:
    """Nombre d'actions par horizon et au total."""
    compte = {h: len(actions) for h, actions in route.items()}
    compte["total"] = sum(compte[h] for h in R.HORIZONS)
    return compte
