"""Tests du moteur de calcul : règles validées et résultats des cas fictifs (refonte v2, 20 questions)."""

import pytest

import referentiel as R
import scoring as S
from cas_fictifs import CAS_FICTIFS

A = CAS_FICTIFS["A"]["reponses"]
B = CAS_FICTIFS["B"]["reponses"]


# --- Arrondis et niveaux ----------------------------------------------------

@pytest.mark.parametrize("score, niveau", [
    (1.0, 1), (1.4, 1), (1.45, 2), (1.5, 2), (2.44, 2), (2.47, 3), (2.5, 3),
    (3.44, 3), (3.49, 4), (3.5, 4), (4.44, 4), (4.45, 5), (4.5, 5), (5.0, 5),
])
def test_niveau_depuis_score(score, niveau):
    assert S.niveau_depuis_score(score) == niveau


def test_score_affiche_et_niveau_concordent():
    # 37/15 = 2,4667 s'affiche « 2,5 » et doit donner Intermédiaire (3).
    score = 37 / 15
    assert S.format_fr(score) == "2,5"
    assert S.niveau_depuis_score(score) == 3


def test_arrondi_demi_vers_le_haut():
    assert S.arrondi_1(1.35) == 1.4
    assert S.arrondi_1(2.25) == 2.3
    assert S.format_fr(2.0) == "2,0"


# --- Validation --------------------------------------------------------------

def test_reponses_manquantes():
    incompletes = dict(A)
    del incompletes["Q7"]
    with pytest.raises(ValueError, match="Q7"):
        S.evaluer(incompletes)


@pytest.mark.parametrize("valeur", [0, 6, None, "3", 2.5])
def test_reponse_invalide(valeur):
    reponses = dict(A, Q3=valeur)
    with pytest.raises(ValueError, match="Q3"):
        S.evaluer(reponses)


def test_question_inconnue():
    with pytest.raises(ValueError, match="Q99"):
        S.evaluer(dict(A, Q99=3))


def test_cible_invalide():
    with pytest.raises(ValueError):
        S.evaluer(A, cible=2)


def test_questions_manquantes_ordre():
    assert S.questions_manquantes({}) == [q["id"] for q in R.QUESTIONS]


# --- Cas fictifs (résultats de la refonte v2, 28/11/2026) ---------------------

def _resume(reponses):
    ev = S.evaluer(reponses, 4)
    return [(d["score_affiche"], d["libelle"]) for d in ev["dimensions"]], ev["global"]


def test_cas_a_scores():
    dims, glob = _resume(A)
    assert dims == [
        (1.3, "Initial"), (2.5, "Intermédiaire"), (1.8, "Basique"),
        (1.8, "Basique"), (2.0, "Basique"),
    ]
    assert glob["score_affiche"] == 1.9
    assert glob["libelle"] == "Basique"


def test_cas_b_scores():
    dims, glob = _resume(B)
    assert dims == [
        (2.8, "Intermédiaire"), (3.3, "Intermédiaire"), (2.3, "Basique"),
        (3.8, "Avancé"), (2.8, "Intermédiaire"),
    ]
    assert glob["score_affiche"] == 3.0
    assert glob["libelle"] == "Intermédiaire"


def test_score_global_egal_moyenne_des_20_reponses():
    # Pondération égale et 4 questions par dimension : moyenne des dimensions = moyenne des 20 réponses.
    assert S.score_global(A) == pytest.approx(sum(A.values()) / 20)


def test_cas_a_priorites():
    ev = S.evaluer(A, 4)
    hautes = [q["id"] for q in ev["questions"] if q["priorite"] == S.PRIORITE_HAUTE]
    moyennes = [q["id"] for q in ev["questions"] if q["priorite"] == S.PRIORITE_MOYENNE]
    assert hautes == [f"Q{i}" for i in range(1, 21) if i not in (6, 7)]
    assert moyennes == ["Q6", "Q7"]


def test_cas_b_priorites():
    ev = S.evaluer(B, 4)
    par_priorite = {}
    for q in ev["questions"]:
        par_priorite.setdefault(q["priorite"], []).append(q["id"])
    assert par_priorite[S.PRIORITE_HAUTE] == ["Q3", "Q10", "Q11", "Q12", "Q20"]
    assert par_priorite[S.PRIORITE_MOYENNE] == ["Q1", "Q2", "Q4", "Q5", "Q7", "Q8", "Q9",
                                                "Q16", "Q17", "Q18", "Q19"]
    assert par_priorite[S.PRIORITE_ATTEINT] == ["Q6", "Q13", "Q14", "Q15"]


def test_cas_a_feuille_de_route():
    route = S.feuille_de_route(A, 4)
    assert S.synthese_feuille_de_route(route) == {"court": 20, "moyen": 18, "long": 5, "total": 43}
    premiers = [e["question_id"] for e in route["court"] if e["a_lancer_en_premier"]]
    assert premiers == ["Q1", "Q2", "Q3", "Q4", "Q5"]
    # Les deux priorités moyennes ferment la liste de court terme.
    assert [e["question_id"] for e in route["court"][-2:]] == ["Q6", "Q7"]


def test_cas_b_feuille_de_route():
    route = S.feuille_de_route(B, 4)
    assert S.synthese_feuille_de_route(route) == {"court": 16, "moyen": 5, "long": 0, "total": 21}
    assert [e["question_id"] for e in route["court"][:5]] == ["Q3", "Q10", "Q11", "Q12", "Q20"]
    assert [e["question_id"] for e in route["moyen"]] == ["Q3", "Q10", "Q11", "Q12", "Q20"]


# --- Règles générales de la feuille de route -----------------------------------

def test_etapes_consecutives_jusqu_a_la_cible():
    reponses = dict(A, Q2=1)
    etapes = [e for e in S.recommandations(reponses, 5) if e["question_id"] == "Q2"]
    assert [(e["de"], e["vers"], e["horizon"]) for e in etapes] == [
        (1, 2, "court"), (2, 3, "moyen"), (3, 4, "long"), (4, 5, "long"),
    ]
    assert etapes[0]["action"] == R.QUESTION_PAR_ID["Q2"]["actions"][1][0]


def test_aucune_action_si_cible_atteinte():
    tout_a_5 = {q["id"]: 5 for q in R.QUESTIONS}
    for cible in S.CIBLES_POSSIBLES:
        assert S.recommandations(tout_a_5, cible) == []


def test_cible_3_ecart_negatif_atteint():
    ev = S.evaluer(B, 3)
    q6 = next(q for q in ev["questions"] if q["id"] == "Q6")
    assert q6["ecart"] == -1
    assert q6["priorite"] == S.PRIORITE_ATTEINT


def test_nombre_total_d_actions_egal_somme_des_ecarts():
    for reponses in (A, B):
        for cible in S.CIBLES_POSSIBLES:
            attendu = sum(max(0, cible - v) for v in reponses.values())
            assert len(S.recommandations(reponses, cible)) == attendu


def test_au_plus_cinq_actions_a_lancer_en_premier():
    for reponses in (A, B):
        route = S.feuille_de_route(reponses, 5)
        marquees = [e for h in route.values() for e in h if e["a_lancer_en_premier"]]
        assert len(marquees) == min(5, len(route["court"]))
        assert all(e["horizon"] == "court" for e in marquees)


def test_ecart_affiche_coherent_avec_le_score_affiche():
    # Score 1,25 affiché « 1,3 » : l'écart affiché vaut 4 − 1,3 = 2,7 (et non 2,8).
    assert S.ecart_affiche(4, 1.25) == 2.7
    assert S.ecart_affiche(4, 1.85) == 2.1
    assert S.ecart_affiche(3, 3.75) == 0.0
