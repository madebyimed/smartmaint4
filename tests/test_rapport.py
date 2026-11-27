"""Tests des exports : CSV lisibles, rapport HTML complet et sans injection."""

import csv
import datetime as dt
import io

import rapport
import scoring as S
from cas_fictifs import CAS_FICTIFS

A = CAS_FICTIFS["A"]["reponses"]


def _donnees():
    return S.evaluer(A, 4), S.feuille_de_route(A, 4)


def test_csv_resultats():
    ev, _ = _donnees()
    contenu = rapport.csv_resultats(ev).decode("utf-8-sig")
    lignes = list(csv.DictReader(io.StringIO(contenu), delimiter=";"))
    assert len(lignes) == 15
    assert lignes[0]["Question"] == "Q1"
    assert lignes[0]["Score de la dimension"] == "1,3"


def test_csv_feuille_de_route():
    _, route = _donnees()
    contenu = rapport.csv_feuille_de_route(route).decode("utf-8-sig")
    lignes = list(csv.DictReader(io.StringIO(contenu), delimiter=";"))
    assert len(lignes) == 33
    assert sum(1 for l in lignes if l["À lancer en premier"] == "Oui") == 5


def test_rapport_html_contenu_et_echappement():
    ev, route = _donnees()
    profil = {"nom": "<script>alert(1)</script>", "secteur": None, "taille": None}
    page = rapport.rapport_html(ev, route, profil, cas_fictif="A", date=dt.date(2026, 11, 27))
    assert "<script>alert(1)</script>" not in page
    assert "&lt;script&gt;" in page
    assert "1,8 / 5" in page
    assert "Cas fictif A — résultats simulés" in page
    assert "27/11/2026" in page
    assert "Liyanage, K., &amp; Onyeme, C. (2023)" in page


def test_rapport_html_autonome():
    # Le rapport ne dépend d'aucune ressource externe (lisible hors ligne et à l'impression).
    ev, route = _donnees()
    page = rapport.rapport_html(ev, route, {"nom": "", "secteur": None, "taille": None})
    assert "<script" not in page
    assert "http://cdn" not in page and "https://cdn" not in page
    assert "<svg" in page and "Organisation" in page


def test_figure_radar():
    ev, _ = _donnees()
    fig = rapport.figure_radar(ev)
    assert len(fig.data) == 2
    actuel = fig.data[1]
    assert list(actuel.r) == [1.3, 2.7, 1.7, 1.7, 1.7, 1.3]
