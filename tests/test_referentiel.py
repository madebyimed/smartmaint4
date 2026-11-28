"""Tests d'intégrité du référentiel : structure complète et sources traçables."""

import referentiel as R
from cas_fictifs import CAS_FICTIFS

CLES_REFERENCES = {ref["cle"] for ref in R.REFERENCES}


def _citations(texte_sources):
    return [s.strip() for s in texte_sources.split(";") if s.strip()]


def test_cinq_dimensions_de_quatre_questions():
    assert [d["id"] for d in R.DIMENSIONS] == ["D1", "D2", "D3", "D4", "D5"]
    assert all(len(d["questions"]) == 4 for d in R.DIMENSIONS)
    assert [q["id"] for q in R.QUESTIONS] == [f"Q{i}" for i in range(1, 21)]


def test_cinq_descripteurs_et_quatre_actions_par_question():
    for q in R.QUESTIONS:
        assert sorted(q["descripteurs"]) == [1, 2, 3, 4, 5], q["id"]
        assert all(q["descripteurs"][n].strip() for n in range(1, 6)), q["id"]
        assert sorted(q["actions"]) == [1, 2, 3, 4], q["id"]
        for texte, source in q["actions"].values():
            assert texte.strip() and source.strip(), q["id"]


def test_quatre_vingts_actions():
    assert sum(len(q["actions"]) for q in R.QUESTIONS) == 80


def test_chaque_source_figure_dans_les_references():
    for q in R.QUESTIONS:
        for _, source in q["actions"].values():
            for citation in _citations(source):
                assert citation in CLES_REFERENCES, f"{q['id']} : {citation}"
    for d in R.DIMENSIONS:
        for citation in d["references"]:
            assert citation in CLES_REFERENCES, f"{d['id']} : {citation}"


def test_references_triees_et_uniques():
    cles = [ref["cle"] for ref in R.REFERENCES]
    assert len(cles) == len(set(cles))
    assert cles == sorted(cles, key=str.casefold)


def test_echelle_et_horizons():
    assert sorted(R.NIVEAUX) == [1, 2, 3, 4, 5]
    assert sorted(R.INTERPRETATION_NIVEAUX) == [1, 2, 3, 4, 5]
    assert list(R.HORIZONS) == ["court", "moyen", "long"]


def test_cas_fictifs_complets():
    ids = {q["id"] for q in R.QUESTIONS}
    for cas in CAS_FICTIFS.values():
        assert set(cas["reponses"]) == ids
        assert all(v in (1, 2, 3, 4, 5) for v in cas["reponses"].values())
