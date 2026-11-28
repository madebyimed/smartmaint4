"""Tests de l'interface v2 (exécution sans navigateur avec streamlit.testing).

Parcours complet : accueil, écran 01 (validation, retour sans perte, niveau cible),
écran 02, évaluation page par page, récapitulatif, résultats, recommandations,
rapport PDF, états vides et pied de page. Le chargement d'un cas fictif par la
fenêtre est vérifié dans un vrai navigateur (contrôle visuel).
"""

from streamlit.testing.v1 import AppTest

import referentiel as R
from cas_fictifs import CAS_FICTIFS

A = CAS_FICTIFS["A"]["reponses"]
B = CAS_FICTIFS["B"]["reponses"]
PROFIL = {"nom": "Mécanique de Précision SAS", "responsable": "Claire Martin",
          "taille": "10 à 249 salariés (PME)", "secteur": None}


def lancer(etape=None, reponses=None, profil=None):
    at = AppTest.from_file("../app.py", default_timeout=90)
    if etape is not None:
        at.session_state["etape"] = etape
    if reponses is not None:
        at.session_state["reponses"] = dict(reponses)
    if profil is not None:
        at.session_state["profil"] = dict(profil)
    at.run()
    assert not at.exception, at.exception
    return at


def cliquer(at, cle):
    at.button(key=cle).click().run()
    assert not at.exception, at.exception
    return at


def textes(at):
    return " ".join(m.value for m in at.markdown)


def remplir_entreprise(at):
    at.text_input(key="w_nom").set_value(PROFIL["nom"])
    at.text_input(key="w_responsable").set_value(PROFIL["responsable"])
    at.selectbox(key="w_taille").set_value(PROFIL["taille"])
    at.run()
    assert not at.exception
    return at


# --- Accueil et écran 01 -----------------------------------------------------

def test_accueil_puis_ecran_01():
    at = lancer()
    assert at.session_state.etape == "accueil"
    assert "Êtes-vous prêt à passer à la maintenance prédictive intelligente" in textes(at)
    cliquer(at, "cta_accueil")
    assert at.session_state.etape == 1
    assert "Parlez-nous de votre entreprise." in textes(at) and "Étape 01" in textes(at)


def test_champs_obligatoires():
    at = cliquer(lancer(), "cta_accueil")
    cliquer(at, "suivant_e1")
    assert at.session_state.etape == 1
    assert at.session_state.erreurs_profil == ["nom", "responsable", "taille"]
    assert "Ce champ est obligatoire." in textes(at)


def test_saisie_valide_et_retour_sans_perte():
    at = remplir_entreprise(cliquer(lancer(), "cta_accueil"))
    cliquer(at, "suivant_e1")
    assert at.session_state.etape == 2
    assert at.session_state.profil["nom"] == PROFIL["nom"]
    assert PROFIL["nom"] in textes(at)  # en-tête
    cliquer(at, "retour_e2")
    assert at.session_state.etape == 1
    assert at.text_input(key="w_nom").value == PROFIL["nom"]
    assert at.selectbox(key="w_taille").value == PROFIL["taille"]


def test_niveau_cible_par_defaut():
    at = cliquer(lancer(), "cta_accueil")
    assert at.session_state.cible == 4
    assert "Niveau 4 · Avancé" in textes(at)


def test_fenetre_cas_fictif():
    at = cliquer(lancer(), "cta_accueil")
    cliquer(at, "ouvrir_cas")
    assert {b.key for b in at.button} >= {f"charger_{cle}" for cle in CAS_FICTIFS}


# --- Écrans 02 et 03 ------------------------------------------------------------

def test_ecran_02_presentation():
    at = lancer(etape=2, profil=PROFIL)
    page = textes(at)
    assert "Les cinq dimensions évaluées" in page and "Avant de commencer" in page
    assert all(d["nom"].replace("'", "&#x27;") in page or d["nom"] in page for d in R.DIMENSIONS)
    cliquer(at, "suivant_e2")
    assert at.session_state.etape == 3


def test_evaluation_complete_page_par_page():
    at = lancer(etape=3, profil=PROFIL)
    for i, d in enumerate(R.DIMENSIONS):
        assert f"Dimension {i + 1} sur 5" in textes(at)
        assert len(at.radio) == 4
        for q in d["questions"]:
            at.radio(key=f"w_{q['id']}").set_value(B[q["id"]])
        at.run()
        cliquer(at, f"suivant_e3_{i}")
        assert at.session_state.navigation > 0
    assert at.session_state.page_eval == 5
    assert "Récapitulatif de votre évaluation" in textes(at)
    assert at.session_state.reponses == B
    assert not at.button(key="suivant_e3_recap").disabled
    cliquer(at, "suivant_e3_recap")
    assert at.session_state.etape == 4
    assert "Score global de préparation" in textes(at) and "3,0" in textes(at)


def test_evaluation_incomplete_bloque_les_resultats():
    incompletes = {k: v for k, v in A.items() if k != "Q7"}
    at = lancer(etape=3, reponses=incompletes, profil=PROFIL)
    at.session_state["page_eval"] = 5
    at.run()
    assert at.button(key="suivant_e3_recap").disabled
    assert "Q7" in textes(at)
    for etape in (4, 5, 6):
        at.session_state["etape"] = etape
        at.run()
        assert not at.exception
        assert "19 / 20 réponses enregistrées" in textes(at)


def test_retour_dans_l_evaluation_conserve_les_reponses():
    at = lancer(etape=3, reponses=A, profil=PROFIL)
    assert at.radio(key="w_Q1").value == A["Q1"]
    cliquer(at, "suivant_e3_0")
    cliquer(at, "retour_e3_1")
    assert at.session_state.page_eval == 0
    assert at.radio(key="w_Q3").value == A["Q3"]


# --- Écrans 04 à 06 ----------------------------------------------------------------

def test_resultats_cas_a():
    at = lancer(etape=4, reponses=A, profil=PROFIL)
    page = textes(at)
    assert "1,9" in page and "Basique" in page
    assert "Dimension la moins avancée" in page and "Organisation" in page
    # Écart affiché cohérent avec le score affiché : 4 − 1,9 = 2,1 (global), 4 − 1,3 = 2,7 (Organisation).
    assert "2,1 <small>point(s)" in page
    assert "<td>2,7</td>" in page
    assert len(at.get("plotly_chart")) == 1


def test_recommandations_cas_a():
    at = lancer(etape=5, reponses=A, profil=PROFIL)
    page = textes(at)
    assert '<div class="val">43</div>' in page          # actions recommandées
    assert '<div class="val">18</div>' in page          # priorité haute
    assert "Rédiger une stratégie de maintenance" in page
    assert "À lancer en premier" in page
    assert R.TEXTE_REEVALUATION.replace("'", "&#x27;") in page or R.TEXTE_REEVALUATION in page


def test_rapport_genere_un_pdf():
    at = lancer(etape=6, reponses=B, profil=PROFIL)
    assert "Complète · 20 / 20" in textes(at)
    cliquer(at, "generer_pdf")
    assert bytes(at.session_state.pdf[:5]) == b"%PDF-"
    assert len(at.get("download_button")) == 1
    # Une modification des réponses invalide le rapport déjà généré.
    at.session_state["reponses"] = dict(B, Q1=1)
    at.run()
    assert at.session_state.pdf is None


def test_nouvelle_evaluation_remet_a_zero():
    at = lancer(etape=6, reponses=B, profil=PROFIL)
    cliquer(at, "nouvelle_evaluation")
    assert at.session_state.etape == "accueil"
    assert at.session_state.reponses == {}


def test_pied_de_page_sur_chaque_ecran():
    for etape in ("accueil", 1, 2, 3, 4, 5, 6):
        at = lancer(etape=etape, reponses=A, profil=PROFIL)
        assert "Made with precision by Imed" in textes(at), etape
