"""Cas fictifs de démonstration (validés en M1, 27/11/2026).

Les deux entreprises sont inventées : leurs résultats sont simulés et doivent
être présentés comme tels.
"""

CAS_FICTIFS = {
    "A": {
        "nom": "Entreprise A — PME d'usinage de précision",
        "secteur": "Industrie manufacturière — mécanique",
        "taille": "10 à 249 salariés (PME)",
        "effectif": "≈ 60 salariés",
        "description": (
            "Tradition de maintenance préventive, mais aucune démarche numérique : "
            "relevés en rondes, suivi sur tableur, ni stratégie ni budget dédiés."
        ),
        "reponses": {
            "Q1": 2, "Q2": 1, "Q3": 1,
            "Q4": 2, "Q5": 3, "Q6": 3,
            "Q7": 2, "Q8": 1, "Q9": 2,
            "Q10": 2, "Q11": 2, "Q12": 1,
            "Q13": 2, "Q14": 2, "Q15": 1,
        },
    },
    "B": {
        "nom": "Entreprise B — ETI agroalimentaire",
        "secteur": "Agroalimentaire",
        "taille": "250 à 4 999 salariés (ETI)",
        "effectif": "≈ 350 salariés",
        "description": (
            "Capteurs et GMAO achetés projet par projet, avec un intégrateur, sans "
            "feuille de route ; équipes peu formées et peu associées."
        ),
        "reponses": {
            "Q1": 3, "Q2": 3, "Q3": 2,
            "Q4": 3, "Q5": 4, "Q6": 3,
            "Q7": 3, "Q8": 2, "Q9": 2,
            "Q10": 4, "Q11": 4, "Q12": 3,
            "Q13": 3, "Q14": 3, "Q15": 2,
        },
    },
}
