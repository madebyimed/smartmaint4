"""Référentiel de contenu de SmartMaint 4.0.

Contenu validé : Milestone 0 (cadre d'évaluation) et M1 (recommandations,
cas fictifs), Discussion 4, 27/11/2026. Ce fichier ne contient que des données :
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
# Les actions sont indexées par le niveau de départ n (passage n → n+1).
# ---------------------------------------------------------------------------

DIMENSIONS = [
    {
        "id": "D1",
        "nom": "Organisation",
        "nom_court": "Organisation",
        "origine": "Organisation",
        "definition": (
            "Capacité de l'entreprise à orienter, soutenir et piloter la transition : "
            "stratégie et objectifs de maintenance, engagement de la direction et "
            "ressources, organisation du projet de transformation."
        ),
        "justification": (
            "Hoffmann & Lasch (2025) relèvent des freins organisationnels (maintenance "
            "perçue comme non stratégique, longs processus d'approbation, retour sur "
            "investissement incertain) et des facteurs de succès (équipes "
            "pluridisciplinaires, projets « phares », évaluation économique). Onyeme & "
            "Liyanage (2024) classent les contraintes budgétaires au 1er rang des freins "
            "et le manque de soutien de la direction au 3e. Kans et al. (2026) signalent "
            "l'intégration stratégique comme un défi ; Bokrantz et al. (2020) font de "
            "l'intégration interne et externe des dimensions de la Smart Maintenance."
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
                    "La maintenance dispose-t-elle d'une stratégie formalisée, avec des "
                    "objectifs mesurables qui intègrent la transition numérique ?"
                ),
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
                "texte": (
                    "La direction soutient-elle concrètement la transition "
                    "(sponsor, budget, temps alloué) ?"
                ),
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
                "texte": (
                    "La transition est-elle planifiée et pilotée comme un projet "
                    "(feuille de route, équipe, partenaires) ?"
                ),
                "origine": "communication, liaison, partnership",
                "descripteurs": {
                    1: "Aucune démarche engagée.",
                    2: "Initiatives individuelles, sans plan.",
                    3: "Projet pilote avec un responsable et un calendrier.",
                    4: "Feuille de route ; équipe pluridisciplinaire ; partenaires externes.",
                    5: "Extension progressive après les pilotes ; retours d'expérience capitalisés.",
                },
                "actions": {
                    1: ("Désigner un référent qui recense les besoins et les priorités de maintenance.",
                        "Liyanage & Onyeme, 2023"),
                    2: ("Lancer un projet pilote avec un responsable, un calendrier et des critères de réussite.",
                        "Hoffmann & Lasch, 2025"),
                    3: ("Formaliser la feuille de route ; former une équipe maintenance–production–informatique ; associer des partenaires externes.",
                        "Hoffmann & Lasch, 2025 ; Bokrantz et al., 2020"),
                    4: ("Étendre les solutions validées ; capitaliser les retours d'expérience ; réévaluer régulièrement.",
                        "Liyanage & Onyeme, 2023"),
                },
            },
        ],
    },
    {
        "id": "D2",
        "nom": "Processus, opérations et maintenance",
        "nom_court": "Processus",
        "origine": "Process, Operations and Maintenance",
        "definition": (
            "Maturité des pratiques de maintenance : hiérarchisation des équipements, "
            "politique préventive et conditionnelle, organisation du processus "
            "d'intervention."
        ),
        "justification": (
            "Selon Tiddens et al. (2018), la première étape de toute mise en œuvre est "
            "de choisir les bons candidats, en tenant compte de la faisabilité technique, "
            "économique et organisationnelle ; Hoffmann & Lasch (2025) recommandent un "
            "usage ciblé sur les systèmes critiques et l'IEC 60300-3-11 encadre la "
            "démarche RCM. Les niveaux de Q5 suivent la hiérarchie de la NF EN 13306 "
            "(corrective, systématique, conditionnelle, prévisionnelle). Tiddens et al. "
            "(2022) font de la prise de décision un élément de la mise en œuvre ; "
            "Onyeme & Liyanage (2024) classent parmi les freins la mauvaise exécution "
            "des plans de maintenance et l'absence de procédures."
        ),
        "references": [
            "Liyanage & Onyeme, 2023", "Tiddens et al., 2018", "Tiddens et al., 2022",
            "Hoffmann & Lasch, 2025", "IEC, 2009", "AFNOR, 2018", "Onyeme & Liyanage, 2024",
        ],
        "questions": [
            {
                "id": "Q4",
                "titre": "Criticité des équipements",
                "texte": (
                    "Les équipements sont-ils classés selon leur criticité (sécurité, "
                    "production, qualité, coûts), et ce classement oriente-t-il la "
                    "stratégie de maintenance ?"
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
                "id": "Q5",
                "titre": "Politique préventive et conditionnelle",
                "texte": "Qu'est-ce qui déclenche principalement les interventions de maintenance ?",
                "origine": "Measurement and CM Techniques",
                "descripteurs": {
                    1: "La panne (correctif dominant).",
                    2: "Préventif systématique sur quelques équipements.",
                    3: "Plans préventifs formalisés et inspections d'état périodiques.",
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
                "id": "Q6",
                "titre": "Organisation du processus de maintenance",
                "texte": (
                    "Comment sont organisés la planification, l'exécution et le retour "
                    "d'expérience des interventions ?"
                ),
                "origine": "Continuous Improvement, Services Integration",
                "descripteurs": {
                    1: "Interventions non planifiées, peu documentées.",
                    2: "Planification à court terme ; documentation partielle.",
                    3: "Processus formalisé : demandes, ordres de travail, historique.",
                    4: "Coordination avec la production ; analyses de causes ; retour d'expérience régulier.",
                    5: "Chaîne intégrée alerte → ordre de travail → planification ; amélioration fondée sur les données.",
                },
                "actions": {
                    1: ("Planifier les interventions à la semaine et consigner chacune (équipement, cause, action).",
                        "Onyeme & Liyanage, 2024"),
                    2: ("Formaliser les demandes, les ordres de travail, les procédures et l'historique par équipement.",
                        "Onyeme & Liyanage, 2024"),
                    3: ("Coordonner l'ordonnancement avec la production ; analyser les causes des pannes répétitives.",
                        "Bokrantz et al., 2020"),
                    4: ("Relier alertes, ordres de travail et planification ; piloter l'amélioration par les données.",
                        "Tiddens et al., 2022"),
                },
            },
        ],
    },
    {
        "id": "D3",
        "nom": "Personnes",
        "nom_court": "Personnes",
        "origine": "People",
        "definition": (
            "Capacité humaine de l'entreprise : compétences disponibles, dispositifs "
            "pour les développer, adhésion des équipes au changement."
        ),
        "justification": (
            "Bokrantz et al. (2020) font du capital humain l'une des quatre dimensions de "
            "la Smart Maintenance. Hoffmann & Lasch (2025) relèvent la pénurie de "
            "main-d'œuvre qualifiée, la réticence des employés et la dépendance à "
            "quelques experts, et recommandent formation et communication. Onyeme & "
            "Liyanage (2024) classent le manque de compétences au 4e rang des freins et "
            "proposent des programmes de formation et de sensibilisation. Kans et al. "
            "(2026) notent que les facteurs humains restent les moins bien compris."
        ),
        "references": [
            "Liyanage & Onyeme, 2023", "Bokrantz et al., 2020", "Hoffmann & Lasch, 2025",
            "Onyeme & Liyanage, 2024", "Kans et al., 2026",
        ],
        "questions": [
            {
                "id": "Q7",
                "titre": "Compétences disponibles",
                "texte": (
                    "Les équipes disposent-elles des compétences nécessaires (surveillance "
                    "d'état, outils numériques, analyse de données) ?"
                ),
                "origine": "Knowledge, Skills and Competence Availability",
                "descripteurs": {
                    1: "Compétences traditionnelles uniquement.",
                    2: "Quelques personnes maîtrisent un outil ou une technique de mesure.",
                    3: "Surveillance d'état maîtrisée en interne ; analyse de données limitée.",
                    4: "Surveillance d'état et analyse de données en interne ; référents identifiés.",
                    5: "Équipe pluridisciplinaire maîtrisant l'analyse avancée et son usage pour décider.",
                },
                "actions": {
                    1: ("Faire l'inventaire des compétences ; former 1 ou 2 personnes à une technique de mesure.",
                        "Bokrantz et al., 2020"),
                    2: ("Maîtriser en interne au moins une technique de surveillance d'état.",
                        "Hoffmann & Lasch, 2025"),
                    3: ("Développer les compétences en analyse de données ; désigner des référents fiabilité et données.",
                        "Kans et al., 2026"),
                    4: ("Constituer une équipe pluridisciplinaire maîtrisant l'analyse avancée.",
                        "Carvalho et al., 2019 ; Bokrantz et al., 2020"),
                },
            },
            {
                "id": "Q8",
                "titre": "Développement des compétences",
                "texte": (
                    "Existe-t-il une démarche structurée pour développer les compétences "
                    "liées à la maintenance 4.0 ?"
                ),
                "origine": "Implementation Support",
                "descripteurs": {
                    1: "Aucune formation sur ces sujets.",
                    2: "Formations ponctuelles, à l'initiative individuelle.",
                    3: "Plan de formation annuel incluant ces thèmes.",
                    4: "Plan de compétences par poste, aligné sur la feuille de route.",
                    5: "Apprentissage continu : formation, partage, partenariats académiques.",
                },
                "actions": {
                    1: ("Proposer une sensibilisation à la maintenance 4.0 aux techniciens volontaires.",
                        "Onyeme & Liyanage, 2024"),
                    2: ("Inscrire la surveillance d'état et les outils numériques au plan de formation annuel.",
                        "Onyeme & Liyanage, 2024"),
                    3: ("Établir un plan de compétences par poste, aligné sur la feuille de route.",
                        "Onyeme & Liyanage, 2024"),
                    4: ("Organiser l'apprentissage continu : partage de connaissances, partenariats académiques, évaluation des compétences.",
                        "Hoffmann & Lasch, 2025"),
                },
            },
            {
                "id": "Q9",
                "titre": "Culture et adhésion au changement",
                "texte": (
                    "Les équipes sont-elles informées des enjeux et associées à la "
                    "transformation ?"
                ),
                "origine": "Culture of Change",
                "descripteurs": {
                    1: "Réticence ; savoir-faire détenu par quelques experts.",
                    2: "Information ponctuelle ; faible implication.",
                    3: "Communication régulière ; volontaires associés aux essais.",
                    4: "Équipes associées à la conception et aux tests ; savoir-faire documenté.",
                    5: "Culture de la décision fondée sur les données ; équipes force de proposition.",
                },
                "actions": {
                    1: ("Expliquer aux équipes les objectifs de la démarche et ce qu'elle change pour leur travail.",
                        "Hoffmann & Lasch, 2025"),
                    2: ("Communiquer régulièrement sur l'avancement ; associer des volontaires aux essais.",
                        "Hoffmann & Lasch, 2025"),
                    3: ("Associer les équipes aux tests ; documenter le savoir-faire des experts (base de connaissances des défauts).",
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
        "nom_court": "Technologies 4.0",
        "origine": "IT/IT Solutions (Industry 4.0 Solutions)",
        "definition": (
            "Moyens techniques de la chaîne de la maintenance prédictive intelligente : "
            "acquisition des données d'état, systèmes et infrastructure de données, "
            "capacité d'analyse."
        ),
        "justification": (
            "Les trois questions suivent la chaîne acquisition, traitement, décision de "
            "Jardine et al. (2006). Q10 s'appuie sur Pech et al. (2021) pour les capteurs "
            "intelligents et s'inspire des niveaux de PwC & Mainnovation (2018, source "
            "professionnelle). Pour Q11, Hoffmann & Lasch (2025) citent comme freins la "
            "sécurité informatique, la compatibilité des systèmes et la couverture "
            "réseau. Pour Q12, Carvalho et al. (2019) montrent que la performance dépend "
            "du choix de la méthode, ce qui suppose des données et des compétences ; "
            "Bokrantz et al. (2020) font de la décision fondée sur les données une "
            "dimension à part entière. Le choix des technologies retenues s'appuie aussi "
            "sur Silvestri et al. (2020) et Zonta et al. (2020)."
        ),
        "references": [
            "Liyanage & Onyeme, 2023", "Jardine et al., 2006", "Pech et al., 2021",
            "PwC & Mainnovation, 2018", "Silvestri et al., 2020", "Zonta et al., 2020",
            "Carvalho et al., 2019", "Bokrantz et al., 2020", "Hoffmann & Lasch, 2025",
        ],
        "questions": [
            {
                "id": "Q10",
                "titre": "Acquisition des données d'état",
                "texte": "Comment l'état des équipements critiques est-il mesuré ?",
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
                "id": "Q11",
                "titre": "Systèmes et infrastructure de données",
                "texte": (
                    "Les données de maintenance (historique, interventions, mesures) "
                    "sont-elles enregistrées dans des systèmes numériques fiables, "
                    "sécurisés et intégrés ?"
                ),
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
                "id": "Q12",
                "titre": "Analyse des données",
                "texte": "Comment les données sont-elles analysées pour appuyer les décisions de maintenance ?",
                "origine": "Big Data and Data Analytics, Artificial Intelligence",
                "descripteurs": {
                    1: "Aucune analyse.",
                    2: "Analyses manuelles ponctuelles, après incident.",
                    3: "Tableaux de bord et seuils d'alarme fixes.",
                    4: "Analyses de tendance et diagnostic statistique réguliers.",
                    5: "Modèles prédictifs (apprentissage automatique, durée de vie résiduelle) intégrés à la planification.",
                },
                "actions": {
                    1: ("Analyser chaque panne importante : causes, coûts, durée d'arrêt.",
                        "Bokrantz et al., 2020"),
                    2: ("Mettre en place des tableaux de bord et des seuils d'alarme sur les mesures d'état.",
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
        "nom_court": "Durabilité",
        "origine": "Environmental Sustainability",
        "definition": (
            "Contribution de la maintenance à une performance durable : fiabilité et "
            "efficacité des équipements et usage des ressources matérielles (volet "
            "économique, extension de la dimension d'origine), impacts "
            "environnementaux (volet environnemental, cœur de la dimension d'origine)."
        ),
        "justification": (
            "Franciosi et al. (2018) étudient le rôle de la maintenance dans une "
            "production durable dans le contexte de l'Industrie 4.0, un sujet encore peu "
            "traité. Hoffmann & Lasch (2025) relèvent des gains qui correspondent aux "
            "trois questions (disponibilité accrue, moins de remplacements, stocks "
            "réduits, durée de vie prolongée, consommation d'énergie réduite, sécurité "
            "de l'environnement) et citent l'absence d'indicateurs adaptés comme un frein."
        ),
        "references": [
            "Liyanage & Onyeme, 2023", "Franciosi et al., 2018", "Hoffmann & Lasch, 2025",
        ],
        "questions": [
            {
                "id": "Q13",
                "titre": "Fiabilité et efficacité",
                "texte": (
                    "La fiabilité et la disponibilité des équipements sont-elles mesurées "
                    "par des indicateurs et utilisées pour s'améliorer ?"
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
                "id": "Q14",
                "titre": "Optimisation des ressources",
                "texte": (
                    "Les remplacements de composants et le stock de pièces sont-ils gérés "
                    "pour tirer le meilleur parti de leur durée de vie ?"
                ),
                "origine": "Resource Conservation",
                "descripteurs": {
                    1: "Remplacement après la panne ; stock non maîtrisé.",
                    2: "Remplacements à intervalles fixes, souvent prématurés.",
                    3: "Stock de pièces critiques défini ; intervalles ajustés par l'expérience.",
                    4: "Remplacements selon l'état réel ; stock dimensionné selon la criticité.",
                    5: "Remplacement au moment optimal à partir des prévisions ; durée de vie prolongée.",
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
                "id": "Q15",
                "titre": "Impact environnemental",
                "texte": (
                    "Les effets environnementaux de la maintenance et des défaillances "
                    "(énergie, déchets, fuites, émissions) sont-ils suivis et pris en compte ?"
                ),
                "origine": "Carbon Footprint, Preventive Environmental Damage",
                "descripteurs": {
                    1: "Non pris en compte.",
                    2: "Pris en compte pour la seule conformité réglementaire.",
                    3: "Quelques impacts suivis (déchets, énergie de certains équipements).",
                    4: "Impacts suivis par indicateurs et intégrés aux décisions.",
                    5: "Maintenance utilisée comme levier environnemental, avec objectifs et suivi.",
                },
                "actions": {
                    1: ("Recenser les obligations réglementaires liées à la maintenance (déchets, fluides, émissions).",
                        "Liyanage & Onyeme, 2023"),
                    2: ("Suivre les déchets de maintenance et la consommation d'énergie des principaux équipements.",
                        "Franciosi et al., 2018"),
                    3: ("Suivre les impacts par des indicateurs et les intégrer aux décisions (dérives énergétiques, fuites).",
                        "Franciosi et al., 2018"),
                    4: ("Fixer des objectifs environnementaux à la maintenance (énergie, émissions) et en suivre l'atteinte.",
                        "Franciosi et al., 2018"),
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
