"""Tests de l'interface (exécution sans navigateur avec streamlit.testing)."""

from streamlit.testing.v1 import AppTest

import referentiel as R
from cas_fictifs import CAS_FICTIFS

PAGES = ["Accueil", "Profil et objectif", "Questionnaire", "Résultats",
         "Écarts et recommandations", "Feuille de route", "Export", "Méthodologie"]


def lancer():
    at = AppTest.from_file("../app.py", default_timeout=60)
    at.run()
    assert not at.exception
    return at


def aller(at, page):
    at.sidebar.radio(key="page").set_value(page).run()
    assert not at.exception, f"Erreur sur la page {page} : {at.exception}"
    return at


def valeurs_metriques(at):
    return [m.value for m in at.metric]


def test_toutes_les_pages_sans_reponse():
    at = lancer()
    for page in PAGES:
        aller(at, page)
    # Sans réponse, les pages de résultats invitent à remplir le questionnaire.
    aller(at, "Résultats")
    assert any("Répondez aux 15 questions" in i.value for i in at.info)


def test_cas_a_de_bout_en_bout():
    at = lancer()
    aller(at, "Profil et objectif")
    at.button(key="charger_A").click().run()
    assert not at.exception
    assert at.session_state["page"] == "Résultats"
    assert valeurs_metriques(at) == ["1,8 / 5", "Basique", "33"]
    assert any("Cas fictif A" in w.value for w in at.warning)
    for page in PAGES:
        aller(at, page)
    aller(at, "Feuille de route")
    assert [m.value for m in at.metric] == ["15 action(s)", "13 action(s)", "5 action(s)"]


def test_cas_b_et_changement_de_cible():
    at = lancer()
    aller(at, "Profil et objectif")
    at.button(key="charger_B").click().run()
    assert valeurs_metriques(at) == ["2,9 / 5", "Intermédiaire", "16"]
    aller(at, "Profil et objectif")
    at.radio(key="w_cible").set_value(5).run()
    assert at.session_state["cible"] == 5
    aller(at, "Résultats")
    # Somme des écarts à la cible 5 : 75 - 44 = 31 actions.
    assert valeurs_metriques(at) == ["2,9 / 5", "Intermédiaire", "31"]


def test_reponses_au_questionnaire_conservees_entre_pages():
    at = lancer()
    aller(at, "Questionnaire")
    reponses = CAS_FICTIFS["A"]["reponses"]
    for q in R.QUESTIONS:
        at.radio(key=f"w_{q['id']}").set_value(reponses[q["id"]])
    at.run()
    assert not at.exception
    assert at.session_state["reponses"] == reponses
    aller(at, "Méthodologie")
    aller(at, "Questionnaire")
    assert at.radio(key="w_Q5").value == 3
    aller(at, "Résultats")
    assert valeurs_metriques(at)[0] == "1,8 / 5"


def test_modifier_une_reponse_retire_le_bandeau_cas_fictif():
    at = lancer()
    aller(at, "Profil et objectif")
    at.button(key="charger_A").click().run()
    aller(at, "Questionnaire")
    at.radio(key="w_Q1").set_value(5).run()
    assert at.session_state["reponses"]["Q1"] == 5
    aller(at, "Résultats")
    assert not any("Cas fictif" in w.value for w in at.warning)


def test_reinitialiser():
    at = lancer()
    aller(at, "Profil et objectif")
    at.button(key="charger_B").click().run()
    aller(at, "Profil et objectif")
    at.button(key="reinitialiser").click().run()
    assert at.session_state["reponses"] == {}
    assert at.session_state["cible"] == 4
