"""Référentiel de contenu de SmartMaint 4.0.

Contenu validé : Milestone 0 (cadre d'évaluation) et M1 (recommandations,
cas fictifs), Discussion 4, 27/11/2026 ; refonte v2 (20 questions), 28/11/2026. Ce fichier ne contient que des données :
les calculs sont dans scoring.py, l'interface dans app.py.

Cadre de référence : adaptation opérationnelle simplifiée de
Liyanage & Onyeme (2023). Les définitions des dimensions, les questions, les
descripteurs et les recommandations sont une proposition propre au démonstrateur.
"""

NOM_OUTIL = "SmartMaint 4.0"

SOUS_TITRE = (
    "Évaluer la préparation d'une entreprise à la transition vers "
    "la maintenance prédictive intelligente"
)

FORMULATION_CADRE = (
    "Une adaptation opérationnelle simplifiée d'un cadre existant de maturité "
    "et de préparation à l'Industrie 4.0 pour la maintenance "
    "(Liyanage & Onyeme, 2023), développée pour le démonstrateur académique "
    "SmartMaint 4.0."
)

MENTION_PIED_DE_PAGE = (
    "Outil réalisé à des fins académiques ; il ne s'agit pas d'un produit fini ; "
    "Made with precision by Imed"
)

AVERTISSEMENT = (
    "SmartMaint 4.0 est un outil d'aide à la décision et un démonstrateur "
    "académique. Il ne prédit pas les pannes et ne remplace pas un audit. "
    "Le questionnaire est une adaptation simplifiée d'un modèle existant : "
    "il n'est pas validé en entreprise. Les résultats reposent sur des "
    "réponses déclaratives. Aucune donnée n'est conservée après la session."
)

# ---------------------------------------------------------------------------
# Échelle de maturité
# ---------------------------------------------------------------------------

NIVEAUX = {
    1: "Initial",
    2: "Basique",
    3: "Intermédiaire",
    4: "Avancé",
    5: "Intelligent / Optimisé",
}

INTERPRETATION_NIVEAUX = {
    1: "Capacité absente ou informelle ; pratiques réactives, dépendantes des personnes.",
    2: "Capacité amorcée : quelques pratiques formalisées, appliquées localement.",
    3: "Capacité formalisée et appliquée régulièrement, au moins sur les équipements critiques.",
    4: "Capacité systématique, intégrée et pilotée par des indicateurs.",
    5: "Capacité fondée sur les données, en partie automatisée, prédictive et améliorée en continu.",
}

# Correspondance indicative avec l'échelle d'origine (0 à 4) de Liyanage & Onyeme (2023).
CORRESPONDANCE_ECHELLE_ORIGINE = {1: "0", 2: "1", 3: "2", 4: "3", 5: "4"}

CONSIGNE = (
    "Répondez aux questions en vous basant sur la situation actuelle de votre organisation. "
    "L'objectif est d'obtenir une évaluation réaliste de votre niveau de préparation, et non "
    "de décrire une situation idéale."
)

TEXTE_REEVALUATION = (
    "Afin de suivre l'évolution de votre maturité industrielle, une nouvelle évaluation est "
    "recommandée tous les 6 à 12 mois."
)

REGLE_DE_REPONSE = (
    "Choisissez le descripteur le plus proche de la situation actuelle. "
    "En cas d'hésitation entre deux niveaux, retenez le niveau inférieur."
)

# ---------------------------------------------------------------------------
# Horizons de la feuille de route
# ---------------------------------------------------------------------------

HORIZONS = {
    "court": "Court terme (0–6 mois)",
    "moyen": "Moyen terme (6–18 mois)",
    "long": "Long terme (18–36 mois)",
}

AMELIORATION_CONTINUE = (
    "Réévaluer la préparation avec SmartMaint 4.0 tous les 6 à 12 mois, "
    "mesurer l'effet des actions engagées et ajuster la feuille de route. "
    "Cette boucle reprend les dernières étapes du cycle proposé par "
    "Liyanage & Onyeme (2023) : mesurer et suivre l'impact, puis adapter "
    "la démarche pour l'amélioration continue."
)

# ---------------------------------------------------------------------------
# Dimensions, questions, descripteurs et recommandations
# Refonte v2 (28/11/2026) : 20 questions, 4 par dimension.
# Les actions sont indexées par le niveau de départ n (passage n → n+1).
# « aide » : texte court affiché dans l'infobulle « ? » de la question (ou None).
# « origine », « justification », « references » et les sources des actions
# servent à la traçabilité (rapport académique) : ils ne sont pas affichés.
# ---------------------------------------------------------------------------

AIDE_GMAO = "GMAO : logiciel de gestion de la maintenance (demandes, ordres de travail, historique, pièces)."

DIMENSIONS = [
    {
        "id": "D1",
        "nom": "Organisation",
        "resume": "Stratégie, soutien de la direction, pilotage et partenariats.",
        "nom_court": "Organisation",
        "origine": "Organisation",
        "definition": (
            "Capacité de l'entreprise à orienter, soutenir et piloter la transition : "
            "stratégie et objectifs de maintenance, engagement de la direction et "
            "ressources, pilotage interne du projet, partenariats externes."
        ),
        "justification": (
            "Hoffmann & Lasch (2025) relèvent des freins organisationnels (maintenance "
            "perçue comme non stratégique, longs processus d'approbation, retour sur "
            "investissement incertain) et des facteurs de succès (équipes "
            "pluridisciplinaires, projets « phares », évaluation économique). Onyeme & "
            "Liyanage (2024) classent les contraintes budgétaires au 1er rang des freins "
            "et le manque de soutien de la direction au 3e. Kans et al. (2026) signalent "
            "l'intégration stratégique comme un défi. Q4 reprend la sous-dimension "
            "« partnership » du modèle d'origine : Bokrantz et al. (2020) font de "
            "l'intégration externe une dimension de la Smart Maintenance, et Hoffmann & "
            "Lasch (2025) citent comme facteurs externes de succès le transfert de "
            "technologie depuis la recherche, la coopération académique et la "
            "coopération entre entreprises."
        ),
        "references": [
            "Liyanage & Onyeme, 2023", "Hoffmann & Lasch, 2025", "Onyeme & Liyanage, 2024",
            "Bokrantz et al., 2020", "Kans et al., 2026", "Macchi & Fumagalli, 2013",
        ],
        "questions": [
            {
                "id": "Q1",
                "titre": "Stratégie et objectifs",
                "texte": (
                    "Comment sont définis la stratégie et les objectifs de la maintenance, "
                    "y compris pour la transition numérique ?"
                ),
                "aide": None,
                "origine": "strategy delivery, governance",
                "descripteurs": {
                    1: "Pas de stratégie ; gestion au jour le jour.",
                    2: "Objectifs généraux, non écrits ; numérique non abordé.",
                    3: "Stratégie écrite avec objectifs chiffrés ; numérique évoqué.",
                    4: "Objectifs numériques et prédictifs définis et suivis.",
                    5: "Maintenance reconnue comme levier stratégique ; objectifs révisés selon les résultats.",
                },
                "actions": {
                    1: ("Définir avec la direction 2 ou 3 objectifs généraux (disponibilité, coûts) et les communiquer.",
                        "Macchi & Fumagalli, 2013"),
                    2: ("Rédiger une stratégie de maintenance avec des objectifs chiffrés, incluant un axe numérique.",
                        "Hoffmann & Lasch, 2025"),
                    3: ("Fixer des objectifs prédictifs mesurables (périmètre, échéances), suivis en revue de direction.",
                        "Kans et al., 2026"),
                    4: ("Aligner la stratégie de maintenance sur celle de l'entreprise ; réviser les objectifs chaque année selon les gains.",
                        "Hoffmann & Lasch, 2025"),
                },
            },
            {
                "id": "Q2",
                "titre": "Soutien de la direction et ressources",
                "texte": "Comment la direction soutient-elle la transition vers la maintenance prédictive ?",
                "aide": None,
                "origine": "leadership, finance",
                "descripteurs": {
                    1: "Sujet absent des priorités de la direction.",
                    2: "Intérêt exprimé ; dépenses au cas par cas.",
                    3: "Budget dédié à un premier projet.",
                    4: "Sponsor désigné ; budget pluriannuel justifié économiquement.",
                    5: "Investissement continu, arbitré selon les gains mesurés.",
                },
                "actions": {
                    1: ("Présenter à la direction le coût des arrêts et les gains attendus du prédictif.",
                        "Onyeme & Liyanage, 2024"),
                    2: ("Obtenir un budget dédié à un premier essai sur un équipement critique.",
                        "Hoffmann & Lasch, 2025"),
                    3: ("Désigner un sponsor ; établir un budget pluriannuel fondé sur un calcul qui inclut les coûts indirects.",
                        "Hoffmann & Lasch, 2025"),
                    4: ("Arbitrer les investissements en continu à partir des gains mesurés.",
                        "Hoffmann & Lasch, 2025"),
                },
            },
            {
                "id": "Q3",
                "titre": "Pilotage de la transformation",
                "texte": "Comment la transition vers la maintenance prédictive est-elle organisée et pilotée ?",
                "aide": None,
                "origine": "communication, liaison",
                "descripteurs": {
                    1: "Aucune démarche engagée.",
                    2: "Initiatives individuelles, sans plan.",
                    3: "Projet pilote avec un responsable et un calendrier.",
                    4: "Feuille de route formalisée ; équipe pluridisciplinaire (maintenance, production, informatique).",
                    5: "Extension progressive après les pilotes ; retours d'expérience capitalisés.",
                },
                "actions": {
                    1: ("Désigner un référent qui recense les besoins et les priorités de maintenance.",
                        "Liyanage & Onyeme, 2023"),
                    2: ("Lancer un projet pilote avec un responsable, un calendrier et des critères de réussite.",
                        "Hoffmann & Lasch, 2025"),
                    3: ("Formaliser la feuille de route ; former une équipe maintenance–production–informatique.",
                        "Hoffmann & Lasch, 2025 ; Bokrantz et al., 2020"),
                    4: ("Étendre les solutions validées ; capitaliser les retours d'expérience ; réévaluer régulièrement.",
                        "Liyanage & Onyeme, 2023"),
                },
            },
            {
                "id": "Q4",
                "titre": "Partenariats externes",
                "texte": (
                    "Comment l'entreprise s'appuie-t-elle sur des partenaires externes "
                    "(fournisseurs, intégrateurs, écoles, centres techniques) pour sa transition ?"
                ),
                "aide": None,
                "origine": "partnership",
                "descripteurs": {
                    1: "Aucun partenaire ; pas de veille sur les solutions.",
                    2: "Contacts ponctuels avec des fournisseurs, au cas par cas.",
                    3: "Un partenaire accompagne un premier projet.",
                    4: "Partenaires choisis selon la feuille de route, avec des rôles et des objectifs définis.",
                    5: "Partenariats durables : projets communs avec la recherche et échanges avec d'autres entreprises.",
                },
                "actions": {
                    1: ("Faire une veille sur les solutions existantes et rencontrer quelques fournisseurs (capteurs, GMAO).",
                        "Hoffmann & Lasch, 2025"),
                    2: ("Choisir un fournisseur ou un intégrateur pour accompagner le projet pilote.",
                        "Hoffmann & Lasch, 2025"),
                    3: ("Définir les partenaires nécessaires à la feuille de route et fixer avec chacun des rôles et des objectifs.",
                        "Bokrantz et al., 2020"),
                    4: ("Engager des projets communs avec une école ou un centre de recherche ; échanger avec d'autres entreprises.",
                        "Hoffmann & Lasch, 2025"),
                },
            },
        ],
    },
    {
        "id": "D2",
        "nom": "Processus, opérations et maintenance",
        "resume": "Criticité, politique de maintenance, interventions et analyse des défaillances.",
        "nom_court": "Processus",
        "origine": "Process, Operations and Maintenance",
        "definition": (
            "Maturité des pratiques de maintenance : hiérarchisation des équipements, "
            "politique préventive et conditionnelle, organisation des interventions, "
            "analyse des défaillances et amélioration continue."
        ),
        "justification": (
            "Selon Tiddens et al. (2018), la sélection des candidats au prédictif commence "
            "par un filtrage sur la fréquence et l'impact des défaillances, puis examine "
            "la faisabilité technique et économique ; Hoffmann & Lasch (2025) recommandent "
            "un usage ciblé sur les systèmes critiques et l'IEC 60300-3-11 encadre la "
            "démarche RCM. Les niveaux de Q6 suivent la hiérarchie de la NF EN 13306 "
            "(corrective, systématique, conditionnelle, prévisionnelle). Tiddens et al. "
            "(2022) font de la prise de décision un élément de la mise en œuvre ; Onyeme & "
            "Liyanage (2024) classent parmi les freins la mauvaise exécution des plans de "
            "maintenance et l'absence de procédures. Q8 reprend la sous-dimension "
            "« Continuous Improvement » : l'AMDEC (IEC 60812:2018) formalise l'analyse des "
            "modes de défaillance, et Hoffmann & Lasch (2025) citent la base de "
            "connaissances et la documentation des défauts parmi les facteurs de succès."
        ),
        "references": [
            "Liyanage & Onyeme, 2023", "Tiddens et al., 2018", "Tiddens et al., 2022",
            "Hoffmann & Lasch, 2025", "IEC, 2009", "IEC, 2018", "AFNOR, 2018",
            "Onyeme & Liyanage, 2024", "Bokrantz et al., 2020",
        ],
        "questions": [
            {
                "id": "Q5",
                "titre": "Criticité des équipements",
                "texte": (
                    "Comment les équipements sont-ils hiérarchisés selon leur criticité "
                    "(sécurité, production, qualité, coûts) ?"
                ),
                "aide": (
                    "RCM (maintenance basée sur la fiabilité) : méthode qui choisit la stratégie de "
                    "maintenance de chaque équipement selon ses défaillances possibles et leurs conséquences."
                ),
                "origine": "Equipment and Process Readiness",
                "descripteurs": {
                    1: "Aucun classement ; priorités fixées au moment de la panne.",
                    2: "Équipements critiques connus de façon informelle.",
                    3: "Analyse de criticité formalisée (grille) sur les principaux équipements.",
                    4: "Criticité établie sur tout le parc, tenue à jour, qui fixe la stratégie par équipement (type RCM).",
                    5: "Criticité réévaluée avec les données ; candidats au prédictif choisis selon la faisabilité.",
                },
                "actions": {
                    1: ("Recenser les équipements dont la panne arrête la production ou menace la sécurité.",
                        "Hoffmann & Lasch, 2025"),
                    2: ("Construire une grille de criticité (sécurité, production, qualité, coûts) et l'appliquer.",
                        "IEC, 2009 ; Tiddens et al., 2018"),
                    3: ("Étendre l'analyse de criticité à tout le parc et en déduire une stratégie par équipement (type RCM).",
                        "IEC, 2009"),
                    4: ("Réévaluer la criticité avec les données ; choisir les candidats au prédictif selon la faisabilité.",
                        "Tiddens et al., 2018"),
                },
            },
            {
                "id": "Q6",
                "titre": "Politique préventive et conditionnelle",
                "texte": "Qu'est-ce qui déclenche principalement les interventions de maintenance ?",
                "aide": (
                    "Préventif systématique : intervention à date ou à compteur fixe. "
                    "Maintenance conditionnelle : intervention déclenchée par l'état mesuré de l'équipement."
                ),
                "origine": "Measurement and CM Techniques",
                "descripteurs": {
                    1: "La panne (correctif dominant).",
                    2: "Le calendrier ou les compteurs, sur quelques équipements (préventif systématique).",
                    3: "Des plans préventifs formalisés, complétés par des inspections d'état périodiques.",
                    4: "L'état mesuré (seuils) sur les équipements critiques.",
                    5: "La prévision de la dégradation ; stratégie différenciée selon la criticité.",
                },
                "actions": {
                    1: ("Instaurer un préventif systématique (calendrier, compteurs) sur les équipements les plus critiques.",
                        "AFNOR, 2018"),
                    2: ("Formaliser les plans préventifs des équipements critiques et y ajouter des inspections d'état.",
                        "AFNOR, 2018"),
                    3: ("Définir des seuils d'état qui déclenchent l'intervention sur les équipements critiques.",
                        "AFNOR, 2018 ; Jardine et al., 2006"),
                    4: ("Planifier à partir des prévisions de dégradation, là où c'est faisable et rentable.",
                        "Tiddens et al., 2018 ; Hoffmann & Lasch, 2025"),
                },
            },
            {
                "id": "Q7",
                "titre": "Organisation des interventions",
                "texte": "Comment les interventions de maintenance sont-elles planifiées, réalisées et enregistrées ?",
                "aide": None,
                "origine": "Services Integration",
                "descripteurs": {
                    1: "Interventions non planifiées, peu documentées.",
                    2: "Planification à court terme ; documentation partielle.",
                    3: "Processus formalisé : demandes, ordres de travail, historique.",
                    4: "Ordonnancement coordonné avec la production ; procédures pour les interventions courantes.",
                    5: "Chaîne intégrée : l'alerte crée l'ordre de travail, planifié selon la production et les pièces disponibles.",
                },
                "actions": {
                    1: ("Planifier les interventions à la semaine et consigner chacune (équipement, cause, action).",
                        "Onyeme & Liyanage, 2024"),
                    2: ("Formaliser les demandes, les ordres de travail, les procédures et l'historique par équipement.",
                        "Onyeme & Liyanage, 2024"),
                    3: ("Coordonner l'ordonnancement avec la production ; rédiger des procédures pour les interventions courantes.",
                        "Bokrantz et al., 2020 ; Onyeme & Liyanage, 2024"),
                    4: ("Relier alertes, ordres de travail et planification.",
                        "Tiddens et al., 2022"),
                },
            },
            {
                "id": "Q8",
                "titre": "Analyse des défaillances et amélioration continue",
                "texte": "Comment les défaillances sont-elles analysées pour éviter qu'elles se reproduisent ?",
                "aide": (
                    "AMDEC : analyse des modes de défaillance, de leurs effets et de leur criticité. "
                    "Elle recense comment un équipement peut tomber en panne et avec quelles conséquences, "
                    "pour prioriser les actions."
                ),
                "origine": "Continuous Improvement",
                "descripteurs": {
                    1: "Les pannes sont réparées sans analyse.",
                    2: "Analyse informelle des pannes les plus graves.",
                    3: "Analyse des causes formalisée pour les pannes importantes ; historique des défaillances exploité.",
                    4: "AMDEC sur les équipements critiques : modes de défaillance, causes et symptômes documentés ; actions suivies.",
                    5: "Connaissance des défaillances mise à jour avec les données ; elle guide le choix des mesures et des modèles de prédiction.",
                },
                "actions": {
                    1: ("Faire un point après chaque panne grave : cause probable, coût, durée d'arrêt.",
                        "Tiddens et al., 2018"),
                    2: ("Formaliser l'analyse des causes des pannes importantes ; tenir l'historique des défaillances par équipement.",
                        "Tiddens et al., 2018"),
                    3: ("Réaliser une AMDEC sur les équipements critiques : modes de défaillance, causes, symptômes et actions.",
                        "IEC, 2018"),
                    4: ("Mettre à jour la base de connaissances des défaillances avec les données ; s'en servir pour choisir les mesures et fixer les seuils.",
                        "Hoffmann & Lasch, 2025"),
                },
            },
        ],
    },
    {
        "id": "D3",
        "nom": "Personnes",
        "resume": "Compétences, formation et adhésion des équipes.",
        "nom_court": "Personnes",
        "origine": "People",
        "definition": (
            "Capacité humaine de l'entreprise : compétences en surveillance d'état, "
            "compétences numériques et d'analyse de données, dispositifs pour les "
            "développer, adhésion des équipes au changement."
        ),
        "justification": (
            "Bokrantz et al. (2020) font du capital humain l'une des quatre dimensions de "
            "la Smart Maintenance. Hoffmann & Lasch (2025) relèvent la pénurie de "
            "main-d'œuvre qualifiée, la réticence des employés et la dépendance à "
            "quelques experts, et recommandent formation et communication. Onyeme & "
            "Liyanage (2024) classent le manque de compétences au 4e rang des freins et "
            "proposent des programmes de formation et de sensibilisation. Kans et al. "
            "(2026) notent que les facteurs humains restent les moins bien compris. Q9 et "
            "Q10 séparent les compétences de surveillance d'état et les compétences "
            "numériques et d'analyse de données, qui peuvent progresser indépendamment."
        ),
        "references": [
            "Liyanage & Onyeme, 2023", "Bokrantz et al., 2020", "Hoffmann & Lasch, 2025",
            "Onyeme & Liyanage, 2024", "Kans et al., 2026",
        ],
        "questions": [
            {
                "id": "Q9",
                "titre": "Compétences en surveillance d'état",
                "texte": (
                    "Quelles compétences les équipes maîtrisent-elles en surveillance d'état "
                    "(mesure et interprétation) ?"
                ),
                "aide": (
                    "Surveillance d'état : suivi de l'état d'un équipement par des mesures "
                    "(vibrations, températures, analyse d'huile…). "
                    "Thermographie : mesure des températures par caméra infrarouge."
                ),
                "origine": "Knowledge, Skills and Competence Availability",
                "descripteurs": {
                    1: "Compétences de maintenance traditionnelles uniquement (mécanique, électricité).",
                    2: "Une ou deux personnes savent utiliser un appareil de mesure (vibrations, thermographie).",
                    3: "Plusieurs techniques de mesure maîtrisées en interne ; interprétation des cas simples.",
                    4: "Référents capables de diagnostiquer les défauts à partir des mesures.",
                    5: "Expertise interne complète : choix des techniques, diagnostic et transmission du savoir-faire.",
                },
                "actions": {
                    1: ("Faire l'inventaire des compétences ; former 1 ou 2 personnes à une technique de mesure.",
                        "Bokrantz et al., 2020"),
                    2: ("Maîtriser en interne plusieurs techniques de mesure (vibrations, thermographie, analyse d'huile).",
                        "Hoffmann & Lasch, 2025"),
                    3: ("Former des référents au diagnostic des défauts à partir des mesures.",
                        "Onyeme & Liyanage, 2024"),
                    4: ("Organiser la transmission du savoir-faire des experts ; maintenir l'expertise sur toutes les techniques utilisées.",
                        "Hoffmann & Lasch, 2025"),
                },
            },
            {
                "id": "Q10",
                "titre": "Compétences numériques et en analyse de données",
                "texte": "Quelles compétences les équipes maîtrisent-elles en outils numériques et en analyse de données ?",
                "aide": AIDE_GMAO,
                "origine": "Knowledge, Skills and Competence Availability",
                "descripteurs": {
                    1: "Usage très limité des outils numériques.",
                    2: "Outils de base (tableur, GMAO) maîtrisés par quelques personnes.",
                    3: "Outils numériques utilisés par toute l'équipe ; analyses simples (indicateurs, graphiques).",
                    4: "Référents « données » capables d'analyses de tendance et statistiques.",
                    5: "Équipe pluridisciplinaire maîtrisant l'analyse avancée et son usage pour décider.",
                },
                "actions": {
                    1: ("Former quelques personnes aux outils de base (tableur, GMAO).",
                        "Onyeme & Liyanage, 2024"),
                    2: ("Étendre l'usage des outils numériques à toute l'équipe ; former aux analyses simples (indicateurs, graphiques).",
                        "Onyeme & Liyanage, 2024"),
                    3: ("Développer les compétences en analyse de données ; désigner des référents « données ».",
                        "Kans et al., 2026"),
                    4: ("Constituer une équipe pluridisciplinaire maîtrisant l'analyse avancée.",
                        "Carvalho et al., 2019 ; Bokrantz et al., 2020"),
                },
            },
            {
                "id": "Q11",
                "titre": "Développement des compétences",
                "texte": "Comment les compétences liées à la maintenance 4.0 sont-elles développées ?",
                "aide": None,
                "origine": "Implementation Support",
                "descripteurs": {
                    1: "Aucune formation sur ces sujets.",
                    2: "Formations ponctuelles, à l'initiative individuelle.",
                    3: "Plan de formation annuel incluant ces thèmes.",
                    4: "Plan de compétences par poste, aligné sur la feuille de route.",
                    5: "Apprentissage continu : formation, partage de connaissances, évaluation régulière des compétences.",
                },
                "actions": {
                    1: ("Proposer une sensibilisation à la maintenance 4.0 aux techniciens volontaires.",
                        "Onyeme & Liyanage, 2024"),
                    2: ("Inscrire la surveillance d'état et les outils numériques au plan de formation annuel.",
                        "Onyeme & Liyanage, 2024"),
                    3: ("Établir un plan de compétences par poste, aligné sur la feuille de route.",
                        "Onyeme & Liyanage, 2024"),
                    4: ("Organiser l'apprentissage continu : partage de connaissances, évaluation régulière des compétences.",
                        "Hoffmann & Lasch, 2025"),
                },
            },
            {
                "id": "Q12",
                "titre": "Culture et adhésion au changement",
                "texte": "Comment les équipes sont-elles informées et associées à la transformation ?",
                "aide": None,
                "origine": "Culture of Change",
                "descripteurs": {
                    1: "Réticence au changement ; faible intérêt pour le sujet.",
                    2: "Information ponctuelle ; faible implication.",
                    3: "Communication régulière ; volontaires associés aux essais.",
                    4: "Équipes associées à la conception et aux tests des solutions.",
                    5: "Culture de la décision fondée sur les données ; équipes force de proposition.",
                },
                "actions": {
                    1: ("Expliquer aux équipes les objectifs de la démarche et ce qu'elle change pour leur travail.",
                        "Hoffmann & Lasch, 2025"),
                    2: ("Communiquer régulièrement sur l'avancement ; associer des volontaires aux essais.",
                        "Hoffmann & Lasch, 2025"),
                    3: ("Associer les équipes à la conception et aux tests des solutions.",
                        "Hoffmann & Lasch, 2025"),
                    4: ("Encourager la décision fondée sur les données ; valoriser les propositions des équipes.",
                        "Bokrantz et al., 2020"),
                },
            },
        ],
    },
    {
        "id": "D4",
        "nom": "Technologies de l'Industrie 4.0",
        "resume": "Capteurs, données, détection des dérives, diagnostic et pronostic.",
        "nom_court": "Technologies 4.0",
        "origine": "IT/IT Solutions (Industry 4.0 Solutions)",
        "definition": (
            "Moyens techniques de la chaîne de la maintenance prédictive intelligente : "
            "acquisition des données d'état, systèmes et infrastructure de données, "
            "détection automatique des dérives, diagnostic et pronostic."
        ),
        "justification": (
            "Les quatre questions suivent la chaîne de traitement de la norme ISO 13374-1 : "
            "acquisition des données (Q13), traitement et stockage (Q14), détection d'état "
            "(Q15), évaluation de l'état et pronostic (Q16) ; voir aussi la chaîne "
            "acquisition, traitement, décision de Jardine et al. (2006). Q13 s'appuie sur "
            "Pech et al. (2021) et s'inspire des niveaux de PwC & Mainnovation (2018, source "
            "professionnelle). Pour Q14, Hoffmann & Lasch (2025) citent comme freins la "
            "sécurité informatique, la compatibilité des systèmes et la couverture réseau. "
            "Pour Q15, Pech et al. (2021) attribuent aux capteurs intelligents un diagnostic "
            "automatique et décrivent des capteurs connectés qui émettent une alerte quand "
            "l'équipement s'écarte des paramètres définis, y compris pour la qualité des "
            "produits. Pour Q16, Carvalho et al. (2019) montrent que la performance dépend "
            "du choix de la méthode ; Bokrantz et al. (2020) font de la décision fondée sur "
            "les données une dimension à part entière. Le choix des technologies retenues "
            "s'appuie aussi sur Silvestri et al. (2020) et Zonta et al. (2020)."
        ),
        "references": [
            "Liyanage & Onyeme, 2023", "ISO, 2003", "Jardine et al., 2006", "Pech et al., 2021",
            "PwC & Mainnovation, 2018", "Silvestri et al., 2020", "Zonta et al., 2020",
            "Carvalho et al., 2019", "Bokrantz et al., 2020", "Hoffmann & Lasch, 2025",
        ],
        "questions": [
            {
                "id": "Q13",
                "titre": "Acquisition des données d'état",
                "texte": "Comment l'état des équipements critiques est-il mesuré ?",
                "aide": (
                    "Thermographie : mesure des températures par caméra infrarouge. "
                    "Analyse d'huile : analyse des lubrifiants pour détecter l'usure. "
                    "IoT : capteurs connectés qui transmettent leurs mesures en continu."
                ),
                "origine": "Internet of Things, Measurement and CM Techniques",
                "descripteurs": {
                    1: "Aucune mesure ; constat à la panne.",
                    2: "Inspections visuelles périodiques (rondes).",
                    3: "Mesures périodiques par instruments portables (vibrations, thermographie, analyse d'huile).",
                    4: "Capteurs permanents sur une partie des équipements critiques.",
                    5: "Capteurs connectés (IoT) sur tous les équipements critiques, en temps réel.",
                },
                "actions": {
                    1: ("Organiser des rondes d'inspection visuelle sur les équipements critiques, avec une fiche de relevé.",
                        "PwC & Mainnovation, 2018"),
                    2: ("Mesurer périodiquement avec des instruments portables (vibrations, thermographie, analyse d'huile).",
                        "PwC & Mainnovation, 2018 ; Jardine et al., 2006"),
                    3: ("Installer des capteurs permanents sur 1 ou 2 équipements critiques, dans le cadre du projet pilote.",
                        "Pech et al., 2021 ; Hoffmann & Lasch, 2025"),
                    4: ("Généraliser les capteurs connectés (IoT) à tous les équipements critiques.",
                        "Pech et al., 2021 ; Silvestri et al., 2020"),
                },
            },
            {
                "id": "Q14",
                "titre": "Systèmes et infrastructure de données",
                "texte": (
                    "Comment les données de maintenance (historique, interventions, mesures) "
                    "sont-elles enregistrées et gérées ?"
                ),
                "aide": AIDE_GMAO,
                "origine": "Systems Integration, Cloud Technologies, Cyber Security",
                "descripteurs": {
                    1: "Papier ou mémoire des techniciens.",
                    2: "Tableurs ou fichiers dispersés et incomplets.",
                    3: "GMAO pour les ordres de travail et l'historique ; mesures stockées à part.",
                    4: "Données GMAO et mesures centralisées ; qualité contrôlée ; accès sécurisé.",
                    5: "Plateforme intégrée capteurs–GMAO–systèmes de production.",
                },
                "actions": {
                    1: ("Remplacer le papier par un enregistrement numérique commun des interventions.",
                        "Kans et al., 2026"),
                    2: ("Déployer une GMAO pour les ordres de travail et l'historique.",
                        "Tiddens et al., 2022"),
                    3: ("Centraliser les données de la GMAO et les mesures ; contrôler leur qualité ; sécuriser l'accès.",
                        "Hoffmann & Lasch, 2025"),
                    4: ("Intégrer capteurs, GMAO et systèmes de production dans une plateforme commune.",
                        "Hoffmann & Lasch, 2025"),
                },
            },
            {
                "id": "Q15",
                "titre": "Détection automatique des dérives",
                "texte": (
                    "Comment les dérives des machines (dégradation de l'état, baisse de cadence "
                    "ou de qualité) sont-elles détectées ?"
                ),
                "aide": (
                    "Automate : automate programmable qui pilote la machine et enregistre ses données "
                    "de fonctionnement (cadence, arrêts). Capteur intelligent : capteur qui traite "
                    "lui-même ses mesures et signale les anomalies."
                ),
                "origine": "Internet of Things, Artificial Intelligence",
                "descripteurs": {
                    1: "À la panne, ou par hasard.",
                    2: "Par les opérateurs ou les techniciens (bruit, chaleur, ralentissements), sans outil.",
                    3: "Par comparaison manuelle des mesures ou des chiffres de production à des seuils, lors des relevés.",
                    4: "Par des alarmes automatiques sur seuils, issues des capteurs ou des automates, sur les équipements critiques.",
                    5: "Par des capteurs intelligents et une détection automatique des anomalies : tout écart au fonctionnement normal est signalé tôt aux équipes.",
                },
                "actions": {
                    1: ("Former les opérateurs à repérer et signaler les signes de dérive (bruit, chaleur, ralentissements).",
                        "Onyeme & Liyanage, 2024"),
                    2: ("Fixer des seuils pour les mesures et les chiffres de production des équipements critiques ; les comparer à chaque relevé.",
                        "Hoffmann & Lasch, 2025"),
                    3: ("Configurer des alarmes automatiques sur seuils à partir des capteurs ou des automates des équipements critiques.",
                        "ISO, 2003"),
                    4: ("Déployer des capteurs intelligents et une détection automatique des anomalies, avec envoi des alertes aux équipes.",
                        "Pech et al., 2021"),
                },
            },
            {
                "id": "Q16",
                "titre": "Diagnostic et pronostic",
                "texte": (
                    "Comment les données sont-elles analysées pour diagnostiquer l'état des "
                    "équipements et anticiper les pannes ?"
                ),
                "aide": (
                    "Durée de vie résiduelle : temps de fonctionnement estimé avant la défaillance. "
                    "Apprentissage automatique : méthodes qui apprennent à partir des données passées pour prévoir."
                ),
                "origine": "Big Data and Data Analytics, Artificial Intelligence",
                "descripteurs": {
                    1: "Aucune analyse des données.",
                    2: "Consultation ponctuelle des mesures, sans méthode établie.",
                    3: "Tableaux de bord de suivi des mesures et des indicateurs, consultés régulièrement.",
                    4: "Analyses de tendance et diagnostic statistique réguliers.",
                    5: "Modèles prédictifs (apprentissage automatique, durée de vie résiduelle) intégrés à la planification.",
                },
                "actions": {
                    1: ("Rassembler les mesures et l'historique des équipements critiques pour pouvoir les consulter.",
                        "Jardine et al., 2006"),
                    2: ("Mettre en place des tableaux de bord de suivi des mesures et des indicateurs.",
                        "Jardine et al., 2006"),
                    3: ("Analyser régulièrement les tendances pour diagnostiquer les dégradations.",
                        "Jardine et al., 2006"),
                    4: ("Développer des modèles prédictifs (durée de vie résiduelle) reliés à la planification.",
                        "Carvalho et al., 2019 ; Zonta et al., 2020"),
                },
            },
        ],
    },
    {
        "id": "D5",
        "nom": "Durabilité",
        "resume": "Fiabilité, ressources, énergie et environnement.",
        "nom_court": "Durabilité",
        "origine": "Environmental Sustainability",
        "definition": (
            "Contribution de la maintenance à une performance durable : fiabilité et "
            "efficacité des équipements (extension de la dimension d'origine), usage des "
            "ressources matérielles, énergie, prévention des atteintes à l'environnement."
        ),
        "justification": (
            "Franciosi et al. (2018) étudient le rôle de la maintenance dans une "
            "production durable dans le contexte de l'Industrie 4.0, un sujet encore peu "
            "traité. Q18 à Q20 reprennent une à une les trois sous-dimensions d'origine "
            "(Resource Conservation, Carbon Footprint, Preventive Environmental Damage) ; "
            "Q17 est une extension propre à SmartMaint. Hoffmann & Lasch (2025) relèvent "
            "des gains qui correspondent à ces questions (disponibilité accrue, moins de "
            "remplacements, stocks réduits, durée de vie prolongée, consommation d'énergie "
            "réduite, sécurité de l'environnement) et citent l'absence d'indicateurs adaptés "
            "comme un frein. Pech et al. (2021) décrivent des capteurs de consommation "
            "d'énergie utilisés pour la prévision et le diagnostic des défauts."
        ),
        "references": [
            "Liyanage & Onyeme, 2023", "Franciosi et al., 2018", "Hoffmann & Lasch, 2025",
            "Pech et al., 2021",
        ],
        "questions": [
            {
                "id": "Q17",
                "titre": "Fiabilité et efficacité",
                "texte": "Comment la fiabilité et la disponibilité des équipements sont-elles mesurées et utilisées ?",
                "aide": (
                    "MTBF : temps moyen de bon fonctionnement entre deux pannes. "
                    "MTTR : temps moyen de réparation. "
                    "TRS : taux de rendement synthétique (disponibilité × performance × qualité)."
                ),
                "origine": "Extension du cadre d'origine (pas de sous-dimension environnementale correspondante)",
                "descripteurs": {
                    1: "Aucun indicateur.",
                    2: "Quelques indicateurs (pannes, coûts), suivis irrégulièrement.",
                    3: "Indicateurs clés suivis régulièrement (disponibilité, MTBF, MTTR, arrêts non planifiés).",
                    4: "Indicateurs reliés à des objectifs (dont le TRS) et déclenchant des actions.",
                    5: "Indicateurs automatisés ; gains du prédictif mesurés pour orienter les investissements.",
                },
                "actions": {
                    1: ("Suivre quelques indicateurs simples : nombre de pannes, durée des arrêts, coûts.",
                        "Hoffmann & Lasch, 2025"),
                    2: ("Suivre régulièrement la disponibilité, le MTBF, le MTTR et les arrêts non planifiés des équipements critiques.",
                        "Hoffmann & Lasch, 2025"),
                    3: ("Relier les indicateurs (dont le TRS) à des objectifs et à des actions.",
                        "Hoffmann & Lasch, 2025"),
                    4: ("Automatiser le calcul des indicateurs ; mesurer les gains du prédictif pour orienter les investissements.",
                        "Hoffmann & Lasch, 2025"),
                },
            },
            {
                "id": "Q18",
                "titre": "Optimisation des ressources",
                "texte": "Comment les remplacements de composants et le stock de pièces sont-ils gérés ?",
                "aide": None,
                "origine": "Resource Conservation",
                "descripteurs": {
                    1: "Remplacement après la panne ; stock non maîtrisé.",
                    2: "Remplacements planifiés à intervalles fixes ; stock minimal pour les équipements critiques.",
                    3: "Stock de pièces critiques défini ; intervalles ajustés par l'expérience.",
                    4: "Remplacements selon l'état réel ; stock dimensionné selon la criticité.",
                    5: "Remplacements et achats programmés à partir des prévisions ; durée de vie prolongée.",
                },
                "actions": {
                    1: ("Constituer un stock minimal pour les équipements critiques ; planifier les remplacements récurrents.",
                        "Hoffmann & Lasch, 2025"),
                    2: ("Définir le stock des pièces critiques ; ajuster les intervalles de remplacement selon l'expérience.",
                        "Hoffmann & Lasch, 2025"),
                    3: ("Remplacer selon l'état réel ; dimensionner le stock selon la criticité et les délais.",
                        "Hoffmann & Lasch, 2025"),
                    4: ("Programmer les remplacements et les achats à partir des prévisions ; prolonger la durée de vie.",
                        "Hoffmann & Lasch, 2025"),
                },
            },
            {
                "id": "Q19",
                "titre": "Énergie",
                "texte": "Comment la consommation d'énergie des équipements est-elle suivie et prise en compte dans la maintenance ?",
                "aide": None,
                "origine": "Carbon Footprint",
                "descripteurs": {
                    1: "Non suivie.",
                    2: "Suivie pour l'ensemble du site (factures), sans lien avec la maintenance.",
                    3: "Mesurée sur les principaux équipements ; dérives repérées ponctuellement.",
                    4: "Suivie par équipement ; une surconsommation déclenche une intervention de maintenance.",
                    5: "Objectifs d'énergie et d'émissions fixés à la maintenance, avec suivi des gains.",
                },
                "actions": {
                    1: ("Suivre la consommation d'énergie du site et repérer les équipements les plus consommateurs.",
                        "Franciosi et al., 2018"),
                    2: ("Mesurer la consommation des principaux équipements et repérer les dérives.",
                        "Pech et al., 2021"),
                    3: ("Suivre la consommation par équipement ; déclencher une intervention en cas de surconsommation.",
                        "Pech et al., 2021 ; Hoffmann & Lasch, 2025"),
                    4: ("Fixer à la maintenance des objectifs d'énergie et d'émissions ; suivre les gains.",
                        "Franciosi et al., 2018"),
                },
            },
            {
                "id": "Q20",
                "titre": "Prévention des atteintes à l'environnement",
                "texte": "Comment la maintenance prévient-elle les atteintes à l'environnement (fuites, déchets, rejets) ?",
                "aide": None,
                "origine": "Preventive Environmental Damage",
                "descripteurs": {
                    1: "Non prise en compte.",
                    2: "Respect des seules obligations réglementaires.",
                    3: "Déchets de maintenance triés et suivis ; fuites réparées quand elles sont constatées.",
                    4: "Risques environnementaux intégrés aux plans de maintenance (inspections des fuites, indicateurs).",
                    5: "Risques de fuite ou de rejet anticipés grâce aux données ; objectifs environnementaux suivis.",
                },
                "actions": {
                    1: ("Recenser les obligations réglementaires liées à la maintenance (déchets, fluides, émissions).",
                        "Liyanage & Onyeme, 2023"),
                    2: ("Trier et suivre les déchets de maintenance ; réparer les fuites dès qu'elles sont constatées.",
                        "Franciosi et al., 2018"),
                    3: ("Intégrer les risques environnementaux aux plans de maintenance (inspections des fuites, indicateurs).",
                        "Franciosi et al., 2018"),
                    4: ("Anticiper les risques de fuite ou de rejet à partir des données ; fixer et suivre des objectifs environnementaux.",
                        "Franciosi et al., 2018 ; Hoffmann & Lasch, 2025"),
                },
            },
        ],
    },
]

# Vues dérivées, pratiques pour les calculs et l'interface.
QUESTIONS = [q for d in DIMENSIONS for q in d["questions"]]
QUESTION_PAR_ID = {q["id"]: q for q in QUESTIONS}
DIMENSION_PAR_ID = {d["id"]: d for d in DIMENSIONS}
DIMENSION_DE_QUESTION = {q["id"]: d for d in DIMENSIONS for q in d["questions"]}
ORDRE_QUESTION = {q["id"]: i for i, q in enumerate(QUESTIONS)}

# ---------------------------------------------------------------------------
# Méthodologie (page « Méthodologie et références »)
# ---------------------------------------------------------------------------

PRINCIPES_ADAPTATION = [
    "Recentrage sur la chaîne de la maintenance prédictive intelligente (acquisition, "
    "données, analyse, décision ; Jardine et al., 2006). Les sous-dimensions secondaires "
    "pour une PME manufacturière ne sont pas retenues : blockchain, robots autonomes, "
    "simulation, réalité augmentée, chaîne d'approvisionnement.",
    "Un niveau 1 réaliste pour une PME (Mittal et al., 2018) : les descripteurs partent "
    "de pratiques papier et réactives.",
    "Une question mesure une capacité. On répond en choisissant un descripteur concret, "
    "et non sur une échelle d'accord, pour réduire la subjectivité des réponses.",
]

ECARTS_AU_CADRE = [
    "Le modèle d'origine a été conçu pour le pétrole et le gaz amont (Nigeria) ; sa "
    "transposition à l'industrie manufacturière et aux PME est un choix propre au démonstrateur.",
    "Dimension 4 : « IT/IT Solutions » dans le résumé de l'article, « Industry 4.0 "
    "Solutions » dans ses figures ; libellé retenu : « Technologies de l'Industrie 4.0 ».",
    "Dimension 5 : « Environmental Sustainability » à l'origine ; SmartMaint l'étend au "
    "volet économique (fiabilité, ressources matérielles).",
    "Échelle : 0 à 4 à l'origine, niveaux non nommés dans le texte ; SmartMaint utilise "
    "une échelle de 1 à 5 avec ses propres libellés.",
    "Les définitions des dimensions ne figurent pas dans l'article : celles de SmartMaint "
    "sont une proposition.",
]

LIMITES = [
    "Adaptation simplifiée d'un modèle existant, non validée en entreprise.",
    "Transposition d'un modèle conçu pour le pétrole et le gaz amont.",
    "Pondération égale des dimensions : choix de conception, non prescrit par le modèle d'origine.",
    "Réponses déclaratives, sensibles à la perception du répondant.",
    "Les cas fictifs A et B produisent des résultats simulés.",
    "Les horizons de la feuille de route (6, 18 et 36 mois) sont indicatifs.",
]

REFERENCES = [
    {"cle": "AFNOR, 2018",
     "apa": "AFNOR. (2018). Maintenance — Terminologie de la maintenance (NF EN 13306, indice X60-319)."},
    {"cle": "Bokrantz et al., 2020",
     "apa": "Bokrantz, J., Skoogh, A., Berlin, C., Wuest, T., & Stahre, J. (2020). Smart Maintenance: "
            "An empirically grounded conceptualization. International Journal of Production Economics, 223, "
            "Article 107534. https://doi.org/10.1016/j.ijpe.2019.107534"},
    {"cle": "Carvalho et al., 2019",
     "apa": "Carvalho, T. P., Soares, F. A. A. M. N., Vita, R., Francisco, R. da P., Basto, J. P., & "
            "Alcalá, S. G. S. (2019). A systematic literature review of machine learning methods applied to "
            "predictive maintenance. Computers & Industrial Engineering, 137, Article 106024. "
            "https://doi.org/10.1016/j.cie.2019.106024"},
    {"cle": "Franciosi et al., 2018",
     "apa": "Franciosi, C., Iung, B., Miranda, S., & Riemma, S. (2018). Maintenance for sustainability in "
            "the Industry 4.0 context: A scoping literature review. IFAC-PapersOnLine, 51(11), 903–908. "
            "https://doi.org/10.1016/j.ifacol.2018.08.459"},
    {"cle": "Hoffmann & Lasch, 2025",
     "apa": "Hoffmann, M. A., & Lasch, R. (2025). Unlocking the potential of predictive maintenance for "
            "intelligent manufacturing: A case study on potentials, barriers, and critical success factors. "
            "Schmalenbach Journal of Business Research, 77(1), 27–55. https://doi.org/10.1007/s41471-024-00204-3"},
    {"cle": "IEC, 2009",
     "apa": "International Electrotechnical Commission. (2009). Dependability management — Part 3-11: "
            "Application guide — Reliability centred maintenance (IEC 60300-3-11:2009)."},
    {"cle": "IEC, 2018",
     "apa": "International Electrotechnical Commission. (2018). Failure modes and effects analysis (FMEA and "
            "FMECA) (IEC 60812:2018). https://webstore.iec.ch/publication/26359"},
    {"cle": "ISO, 2003",
     "apa": "International Organization for Standardization. (2003). Condition monitoring and diagnostics of "
            "machines — Data processing, communication and presentation — Part 1: General guidelines "
            "(ISO 13374-1:2003). https://www.iso.org/standard/21832.html"},
    {"cle": "Jardine et al., 2006",
     "apa": "Jardine, A. K. S., Lin, D., & Banjevic, D. (2006). A review on machinery diagnostics and "
            "prognostics implementing condition-based maintenance. Mechanical Systems and Signal Processing, "
            "20(7), 1483–1510. https://doi.org/10.1016/j.ymssp.2005.09.012"},
    {"cle": "Kans et al., 2026",
     "apa": "Kans, M., Eriksson, K., Lycke, L., et al. (2026). Technology readiness in maintenance: An "
            "Industry 4.0 case study in the Swedish sawmill sector with Industry 5.0 human-centric insights. "
            "The International Journal of Advanced Manufacturing Technology. "
            "https://doi.org/10.1007/s00170-026-19293-x"},
    {"cle": "Liyanage & Onyeme, 2023",
     "apa": "Liyanage, K., & Onyeme, C. (2023). An Industry 4.0 maturity and readiness for condition-based "
            "maintenance in O&G companies: A Delphi study-based approach for development and validation. In "
            "Proceedings of the 6th European Conference on Industrial Engineering and Operations Management. "
            "IEOM Society International. https://doi.org/10.46254/EU6.20230053"},
    {"cle": "Liyanage & Onyeme, 2024",
     "apa": "Liyanage, K., & Onyeme, C. (2024). Enhancing operational efficiency in oil and gas through "
            "I4.0-enabled condition-based maintenance. In Proceedings of the 14th Annual International "
            "Conference on Industrial Engineering and Operations Management. IEOM Society International. "
            "https://doi.org/10.46254/AN14.20240231"},
    {"cle": "Macchi & Fumagalli, 2013",
     "apa": "Macchi, M., & Fumagalli, L. (2013). A maintenance maturity assessment method for the "
            "manufacturing industry. Journal of Quality in Maintenance Engineering, 19(3), 295–315. "
            "https://doi.org/10.1108/JQME-05-2013-0027"},
    {"cle": "Mittal et al., 2018",
     "apa": "Mittal, S., Khan, M. A., Romero, D., & Wuest, T. (2018). A critical review of smart "
            "manufacturing & Industry 4.0 maturity models: Implications for small and medium-sized "
            "enterprises (SMEs). Journal of Manufacturing Systems, 49, 194–214. "
            "https://doi.org/10.1016/j.jmsy.2018.10.005"},
    {"cle": "Onyeme & Liyanage, 2024",
     "apa": "Onyeme, C., & Liyanage, K. (2024). Integration of Industry 4.0 to the CBM practices of the "
            "O&G upstream sector in Nigeria. International Journal of Quality & Reliability Management. "
            "https://doi.org/10.1108/IJQRM-11-2022-0323"},
    {"cle": "Pech et al., 2021",
     "apa": "Pech, M., Vrchota, J., & Bednář, J. (2021). Predictive maintenance and intelligent sensors in "
            "smart factory: Review. Sensors, 21(4), Article 1470. https://doi.org/10.3390/s21041470"},
    {"cle": "PwC & Mainnovation, 2018",
     "apa": "PwC & Mainnovation. (2018). Predictive Maintenance 4.0 – Beyond the hype: PdM 4.0 delivers "
            "results [Rapport professionnel]. "
            "https://www.pwc.be/en/documents/20180926-pdm40-beyond-the-hype-report.pdf"},
    {"cle": "Silvestri et al., 2020",
     "apa": "Silvestri, L., Forcina, A., Introna, V., Santolamazza, A., & Cesarotti, V. (2020). Maintenance "
            "transformation through Industry 4.0 technologies: A systematic literature review. Computers in "
            "Industry, 123, Article 103335. https://doi.org/10.1016/j.compind.2020.103335"},
    {"cle": "Tiddens et al., 2018",
     "apa": "Tiddens, W. W., Braaksma, A. J. J., & Tinga, T. (2018). Selecting suitable candidates for "
            "predictive maintenance. International Journal of Prognostics and Health Management, 9(1). "
            "https://doi.org/10.36001/ijphm.2018.v9i1.2699"},
    {"cle": "Tiddens et al., 2022",
     "apa": "Tiddens, W., Braaksma, J., & Tinga, T. (2022). Exploring predictive maintenance applications "
            "in industry. Journal of Quality in Maintenance Engineering, 28(1), 68–85. "
            "https://doi.org/10.1108/JQME-05-2020-0029"},
    {"cle": "Zonta et al., 2020",
     "apa": "Zonta, T., da Costa, C. A., da Rosa Righi, R., de Lima, M. J., da Trindade, E. S., & Li, G. P. "
            "(2020). Predictive maintenance in the Industry 4.0: A systematic literature review. Computers & "
            "Industrial Engineering, 150, Article 106889. https://doi.org/10.1016/j.cie.2020.106889"},
]
