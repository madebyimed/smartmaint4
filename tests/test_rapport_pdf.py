"""Tests du rapport PDF : génération, contenu, mention des résultats simulés, glyphes."""

import datetime as dt
import io
import warnings

import pytest

import referentiel as R
import rapport_pdf as P
import scoring as S
from cas_fictifs import CAS_FICTIFS

pypdf = pytest.importorskip("pypdf")
JOUR = dt.date(2026, 11, 28)


def generer(cle, cas=True, profil=None):
    reponses = CAS_FICTIFS[cle]["reponses"]
    ev, route = S.evaluer(reponses, 4), S.feuille_de_route(reponses, 4)
    profil = profil or {"nom": CAS_FICTIFS[cle]["nom"], "responsable": "Démonstration (cas fictif)",
                        "taille": CAS_FICTIFS[cle]["taille"], "secteur": CAS_FICTIFS[cle]["secteur"]}
    with warnings.catch_warnings(record=True) as alertes:
        warnings.simplefilter("always")
        data = P.generer_rapport(ev, route, S.recommandations(reponses, 4), profil, cle if cas else None, JOUR)
    texte = "\n".join(page.extract_text() for page in pypdf.PdfReader(io.BytesIO(data)).pages)
    return data, " ".join(texte.split()), alertes


def test_pdf_valide_et_sans_glyphe_manquant():
    data, _, alertes = generer("A")
    assert data[:5] == b"%PDF-"
    assert not [a for a in alertes if "glyph" in str(a.message).lower()]


def test_dix_sections_et_contenu_cas_a():
    _, texte, _ = generer("A")
    for section in P.SECTIONS:
        assert section in texte, section
    assert "Entreprise A" in texte
    assert "1,9" in texte and "Basique" in texte
    assert "Cas fictif A" in texte and "simulés" in texte
    assert "Made with precision by Imed" in texte
    assert "28 novembre 2026" in texte


def test_pas_de_mention_simulee_hors_cas_fictif():
    profil = {"nom": "Mécanique de Précision SAS", "responsable": "Claire Martin",
              "taille": "10 à 249 salariés (PME)", "secteur": None}
    _, texte, _ = generer("B", cas=False, profil=profil)
    assert "Mécanique de Précision SAS" in texte
    assert "simulés" not in texte and "Cas fictif" not in texte


def test_aucune_source_citee():
    _, texte, _ = generer("B")
    for ref in R.REFERENCES:
        auteur = ref["cle"].split(",")[0].split(" ")[0]
        if auteur not in ("IEC", "ISO", "AFNOR"):
            assert auteur not in texte, auteur
