"""SmartMaint 4.0 — interface Streamlit.

Lancer en local : streamlit run app.py
Le contenu est dans referentiel.py, les calculs dans scoring.py,
le graphique et les exports dans rapport.py.
"""

import streamlit as st

import rapport
import referentiel as R
import scoring as S
from cas_fictifs import CAS_FICTIFS

st.set_page_config(page_title="SmartMaint 4.0", page_icon="🛠️", layout="wide")

PAGES = [
    "Accueil",
    "Profil et objectif",
    "Questionnaire",
    "Résultats",
    "Écarts et recommandations",
    "Feuille de route",
    "Export",
    "Méthodologie",
]

SECTEURS = [
    "Industrie manufacturière — mécanique",
    "Agroalimentaire",
    "Automobile / aéronautique",
    "Chimie / pharmacie",
    "Énergie / utilités",
    "Autre",
]

TAILLES = [
    "Moins de 10 salariés (microentreprise)",
    "10 à 249 salariés (PME)",
    "250 à 4 999 salariés (ETI)",
    "5 000 salariés et plus (grande entreprise)",
]

# Espaces insécables : le symbole ne se sépare jamais de son libellé.
MARQUEUR_PRIORITE = {
    S.PRIORITE_HAUTE: "▲ Haute",
    S.PRIORITE_MOYENNE: "● Moyenne",
    S.PRIORITE_ATTEINT: "✓ Objectif atteint",
}

CLES_WIDGETS_PROFIL = ["w_nom", "w_secteur", "w_taille", "w_cible"]


# ---------------------------------------------------------------------------
# État de la session (aucune donnée n'est conservée après la session)
# ---------------------------------------------------------------------------

def initialiser_etat():
    ss = st.session_state
    ss.setdefault("page", PAGES[0])
    ss.setdefault("reponses", {})
    ss.setdefault("cible", S.CIBLE_PAR_DEFAUT)
    ss.setdefault("profil", {"nom": "", "secteur": None, "taille": None})


def oublier_widgets():
    """Supprime l'état des champs pour qu'ils se réinitialisent à partir des données enregistrées."""
    for cle in CLES_WIDGETS_PROFIL + [f"w_{q['id']}" for q in R.QUESTIONS]:
        st.session_state.pop(cle, None)


def aller_a(page):
    st.session_state.page = page


def enregistrer_reponse(qid):
    valeur = st.session_state.get(f"w_{qid}")
    if valeur is None:
        st.session_state.reponses.pop(qid, None)
    else:
        st.session_state.reponses[qid] = valeur


def enregistrer_profil(champ):
    st.session_state.profil[champ] = st.session_state.get(f"w_{champ}")


def enregistrer_cible():
    st.session_state.cible = st.session_state.w_cible


def charger_cas(cle):
    cas = CAS_FICTIFS[cle]
    st.session_state.reponses = dict(cas["reponses"])
    st.session_state.profil = {"nom": cas["nom"], "secteur": cas["secteur"], "taille": cas["taille"]}
    st.session_state.cible = S.CIBLE_PAR_DEFAUT
    oublier_widgets()
    st.session_state.page = "Résultats"


def reinitialiser():
    st.session_state.reponses = {}
    st.session_state.profil = {"nom": "", "secteur": None, "taille": None}
    st.session_state.cible = S.CIBLE_PAR_DEFAUT
    oublier_widgets()
    st.session_state.page = "Profil et objectif"


def cas_actif():
    """Lettre du cas fictif si les réponses actuelles sont exactement celles d'un cas."""
    for cle, cas in CAS_FICTIFS.items():
        if st.session_state.reponses == cas["reponses"]:
            return cle
    return None


def questionnaire_complet():
    return not S.questions_manquantes(st.session_state.reponses)


def bouton_page(libelle, page, primaire=False, cle=None):
    st.button(libelle, on_click=aller_a, args=(page,), type="primary" if primaire else "secondary",
              key=cle or f"aller_{page}_{libelle}")


def bandeau_cas():
    cle = cas_actif()
    if cle:
        st.warning(f"**Cas fictif {cle}** — {CAS_FICTIFS[cle]['nom']}. Résultats simulés, "
                   "à présenter comme tels.", icon="🧪")


def exiger_questionnaire():
    """Affiche un message et renvoie False si le questionnaire n'est pas complet."""
    manquantes = S.questions_manquantes(st.session_state.reponses)
    if not manquantes:
        return True
    st.info(f"Répondez aux 15 questions pour obtenir les résultats. Il reste {len(manquantes)} "
            f"question(s) : {', '.join(manquantes)}. Vous pouvez aussi charger un cas fictif "
            "depuis la page « Profil et objectif ».")
    c1, c2 = st.columns([1, 4])
    with c1:
        bouton_page("Aller au questionnaire", "Questionnaire", primaire=True, cle="exiger_q")
    with c2:
        bouton_page("Charger un cas fictif", "Profil et objectif", cle="exiger_p")
    return False


def tableau_markdown(df):
    """Tableau Markdown : le texte revient à la ligne au lieu d'être tronqué (utile sur mobile)."""
    lignes = ["| " + " | ".join(df.columns) + " |", "|" + "---|" * len(df.columns)]
    lignes += ["| " + " | ".join(str(v) for v in ligne) + " |" for ligne in df.itertuples(index=False)]
    return "\n".join(lignes)


def calculer():
    reponses, cible = st.session_state.reponses, st.session_state.cible
    return S.evaluer(reponses, cible), S.feuille_de_route(reponses, cible)


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------

def page_accueil():
    st.title(R.NOM_OUTIL)
    st.subheader(R.SOUS_TITRE)
    st.markdown(
        "SmartMaint 4.0 aide une entreprise industrielle à savoir **où elle en est** et **par où "
        "commencer** avant d'investir dans la maintenance prédictive intelligente."
    )
    c1, c2, c3, c4 = st.columns(4)
    blocs = [
        ("1. Évaluer", "15 questions réparties en 5 dimensions, environ 10 à 15 minutes."),
        ("2. Situer", "Un score de préparation et un niveau de maturité, global et par dimension."),
        ("3. Comparer", "Les écarts entre la situation actuelle et le niveau visé, question par question."),
        ("4. Agir", "Des recommandations sourcées et une feuille de route à court, moyen et long terme."),
    ]
    for col, (titre, texte) in zip((c1, c2, c3, c4), blocs):
        with col.container(border=True):
            st.markdown(f"**{titre}**")
            st.caption(texte)
    st.info(R.AVERTISSEMENT, icon="ℹ️")
    c1, c2 = st.columns([1, 4])
    with c1:
        bouton_page("Commencer l'évaluation", "Profil et objectif", primaire=True, cle="commencer")
    with c2:
        bouton_page("Comprendre la méthode", "Méthodologie", cle="methode")
    st.caption(f"Cadre de référence : {R.FORMULATION_CADRE}")


def page_profil():
    st.header("Profil et objectif")
    profil = st.session_state.profil

    st.subheader("Votre entreprise")
    st.caption("Ces informations sont facultatives : elles apparaissent dans le rapport, "
               "mais n'influencent pas le calcul.")
    st.text_input("Nom de l'entreprise", value=profil["nom"], key="w_nom",
                  on_change=enregistrer_profil, args=("nom",), max_chars=80)
    c1, c2 = st.columns(2)
    with c1:
        st.selectbox("Secteur", SECTEURS, key="w_secteur", on_change=enregistrer_profil, args=("secteur",),
                     index=SECTEURS.index(profil["secteur"]) if profil["secteur"] in SECTEURS else None,
                     placeholder="Choisir un secteur")
    with c2:
        st.selectbox("Taille", TAILLES, key="w_taille", on_change=enregistrer_profil, args=("taille",),
                     index=TAILLES.index(profil["taille"]) if profil["taille"] in TAILLES else None,
                     placeholder="Choisir une taille")

    st.subheader("Niveau visé")
    st.radio(
        "Niveau cible", list(S.CIBLES_POSSIBLES), key="w_cible", on_change=enregistrer_cible,
        index=list(S.CIBLES_POSSIBLES).index(st.session_state.cible), horizontal=True,
        format_func=lambda n: f"{n} — {R.NIVEAUX[n]}" + (" (par défaut)" if n == S.CIBLE_PAR_DEFAUT else ""),
    )
    st.caption("Le niveau 4 est proposé par défaut : la maintenance prédictive se justifie d'abord sur "
               "les équipements critiques, et le niveau 5 n'est pas nécessaire partout "
               "(Hoffmann & Lasch, 2025).")

    st.subheader("Cas fictifs de démonstration")
    st.caption("Chargez un cas pour explorer l'outil sans répondre au questionnaire. "
               "Les réponses actuelles seront remplacées.")
    colonnes = st.columns(len(CAS_FICTIFS))
    for col, (cle, cas) in zip(colonnes, CAS_FICTIFS.items()):
        with col.container(border=True):
            st.markdown(f"**{cas['nom']}** ({cas['effectif']})")
            st.caption(cas["description"])
            st.button(f"Charger le cas {cle}", key=f"charger_{cle}", on_click=charger_cas, args=(cle,))

    st.divider()
    c1, c2 = st.columns([1, 4])
    with c1:
        bouton_page("Passer au questionnaire", "Questionnaire", primaire=True, cle="vers_questionnaire")
    with c2:
        st.button("Tout réinitialiser", key="reinitialiser", on_click=reinitialiser)


def page_questionnaire():
    st.header("Questionnaire")
    reponses = st.session_state.reponses
    n = len(R.QUESTIONS) - len(S.questions_manquantes(reponses))
    st.progress(n / len(R.QUESTIONS), text=f"{n} / {len(R.QUESTIONS)} questions renseignées")
    st.info(R.REGLE_DE_REPONSE, icon="ℹ️")
    bandeau_cas()

    for d in R.DIMENSIONS:
        with st.container(border=True):
            st.subheader(f"{d['id']} — {d['nom']}")
            st.caption(d["definition"])
            for q in d["questions"]:
                st.markdown(f"**{q['id']} — {q['titre']}**  \n{q['texte']}")
                valeur = reponses.get(q["id"])
                st.radio(
                    q["id"], [1, 2, 3, 4, 5], key=f"w_{q['id']}",
                    index=valeur - 1 if valeur else None,
                    format_func=lambda niv, q=q: f"{niv} · {R.NIVEAUX[niv]} — {q['descripteurs'][niv]}",
                    on_change=enregistrer_reponse, args=(q["id"],),
                    label_visibility="collapsed",
                )

    if questionnaire_complet():
        st.success("Questionnaire complet.")
        bouton_page("Voir les résultats", "Résultats", primaire=True, cle="vers_resultats")
    else:
        st.caption(f"Questions restantes : {', '.join(S.questions_manquantes(reponses))}")


def page_resultats():
    st.header("Résultats")
    if not exiger_questionnaire():
        return
    bandeau_cas()
    ev, route = calculer()
    glob, cible = ev["global"], ev["cible"]
    nb = S.synthese_feuille_de_route(route)

    # Colonne centrale plus large : « Intelligent / Optimisé » doit tenir sans être tronqué.
    c1, c2, c3 = st.columns([1, 1.8, 1])
    c1.metric("Score global de préparation", f"{S.format_fr(glob['score'])} / 5", border=True)
    c2.metric("Niveau global", glob["libelle"], border=True)
    c3.metric("Actions recommandées", nb["total"], border=True)
    st.caption(f"Niveau cible : {cible} — {R.NIVEAUX[cible]} (modifiable dans « Profil et objectif »).")

    g, t = st.columns([1, 1])
    with g:
        st.plotly_chart(rapport.figure_radar(ev), theme=None, config=rapport.CONFIG_GRAPHIQUE,
                        key="radar")
        st.caption("Icône appareil photo (survol du graphique) : enregistrer le graphique en image.")
    with t:
        st.markdown("**Scores par dimension**")
        st.markdown(tableau_markdown(rapport.tableau_dimensions(ev)))
        scores = {d["nom"]: d["score_affiche"] for d in ev["dimensions"]}
        haut, bas = max(scores.values()), min(scores.values())
        if haut == bas:
            st.markdown(f"Profil homogène : les cinq dimensions ont le même score ({S.format_fr(haut)}).")
        else:
            plus = [nom for nom, s in scores.items() if s == haut]
            moins = [nom for nom, s in scores.items() if s == bas]
            st.markdown(f"- Plus avancée : **{', '.join(plus)}** ({S.format_fr(haut)})\n"
                        f"- Moins avancée : **{', '.join(moins)}** ({S.format_fr(bas)})")

    with st.expander("Comment lire ces résultats"):
        st.markdown(
            "Chaque question est notée de 1 à 5. Le score d'une dimension est la moyenne de ses trois "
            "questions ; le score global est la moyenne des cinq dimensions (pondération égale). "
            "Le niveau correspond au score arrondi à l'entier le plus proche."
        )
        st.markdown("\n".join(f"- **{n} — {R.NIVEAUX[n]}** : {R.INTERPRETATION_NIVEAUX[n]}"
                              for n in R.NIVEAUX))
    bouton_page("Voir les écarts et recommandations", "Écarts et recommandations", primaire=True,
                cle="vers_ecarts")


def page_ecarts():
    st.header("Écarts et recommandations")
    if not exiger_questionnaire():
        return
    bandeau_cas()
    ev, _ = calculer()
    etapes = S.recommandations(st.session_state.reponses, ev["cible"])

    st.markdown(f"Écart = niveau cible ({ev['cible']}) − niveau actuel. Priorité **haute** si l'écart "
                "est d'au moins 2 niveaux, **moyenne** s'il est de 1.")
    tableau = rapport.tableau_questions(ev)
    tableau["Priorité"] = tableau["Priorité"].map(MARQUEUR_PRIORITE)
    # Hauteur ajustée pour afficher les 15 lignes sans défilement interne.
    st.dataframe(tableau, hide_index=True, width="stretch", height=35 * (len(tableau) + 1) + 3)

    st.subheader("Recommandations par dimension")
    st.caption("Pour chaque question en écart : les étapes successives jusqu'au niveau cible. "
               "Chaque action renvoie à sa source (voir « Méthodologie »).")
    par_question = {}
    for e in etapes:
        par_question.setdefault(e["question_id"], []).append(e)
    questions_ev = {q["id"]: q for q in ev["questions"]}

    for d, dim_ev in zip(R.DIMENSIONS, ev["dimensions"]):
        with st.expander(f"{d['id']} — {d['nom']} · score {S.format_fr(dim_ev['score'])} "
                         f"({dim_ev['libelle']})", expanded=True):
            en_ecart = [q for q in d["questions"] if q["id"] in par_question]
            if not en_ecart:
                st.markdown("✓ Objectif atteint pour les trois questions de cette dimension.")
            for q in d["questions"]:
                qe = questions_ev[q["id"]]
                if q["id"] not in par_question:
                    st.markdown(f"**{q['id']} — {q['titre']}** · niveau {qe['niveau']} — objectif atteint.")
                    continue
                st.markdown(f"**{q['id']} — {q['titre']}** · niveau actuel {qe['niveau']} "
                            f"({qe['libelle']}) → cible {qe['cible']} · priorité "
                            f"**{qe['priorite'].lower()}**")
                st.markdown("\n".join(
                    f"- **{e['de']} → {e['vers']}** · {R.HORIZONS[e['horizon']].lower()} : "
                    f"{e['action']} *({e['source']})*"
                    for e in par_question[q["id"]]
                ))
    bouton_page("Voir la feuille de route", "Feuille de route", primaire=True, cle="vers_route")


def page_feuille_de_route():
    st.header("Feuille de route")
    if not exiger_questionnaire():
        return
    bandeau_cas()
    _, route = calculer()
    nb = S.synthese_feuille_de_route(route)

    st.markdown("La première étape de chaque question est placée à court terme, la deuxième à moyen "
                "terme, les suivantes à long terme. À chaque horizon, les actions sont classées par "
                "priorité, puis dans l'ordre du questionnaire. Les durées sont indicatives.")
    c1, c2, c3 = st.columns(3)
    for col, h in zip((c1, c2, c3), R.HORIZONS):
        col.metric(R.HORIZONS[h], f"{nb[h]} action(s)", border=True)
    if nb["total"] == 0:
        st.success(f"Le niveau cible ({st.session_state.cible}) est atteint pour les 15 questions : "
                   "aucune action n'est nécessaire. Vous pouvez viser un niveau plus élevé dans "
                   "« Profil et objectif ».")

    for h, actions in route.items():
        st.subheader(R.HORIZONS[h])
        if not actions:
            st.caption("Aucune action à cet horizon.")
            continue
        if h == "court":
            st.caption(f"★ = à lancer en premier ({S.NB_A_LANCER_EN_PREMIER} premières actions).")
        lignes = ["| | Action | Question | Passage | Priorité | Source |", "|---|---|---|---|---|---|"]
        for e in actions:
            lignes.append(
                f"| {'★' if e['a_lancer_en_premier'] else ''} | {e['action']} | "
                f"{e['question_id']} — {e['titre']} | {e['de']} → {e['vers']} | "
                f"{MARQUEUR_PRIORITE[e['priorite']]} | {e['source']} |"
            )
        st.markdown("\n".join(lignes))

    st.subheader("Amélioration continue")
    st.info(R.AMELIORATION_CONTINUE, icon="🔁")
    bouton_page("Exporter les résultats", "Export", primaire=True, cle="vers_export")


def page_export():
    st.header("Export")
    if not exiger_questionnaire():
        return
    bandeau_cas()
    ev, route = calculer()
    nom_fichier = "smartmaint4"

    st.markdown("**Rapport complet** : synthèse, graphique, écarts, feuille de route, méthode et "
                "références. Pour obtenir un PDF, ouvrez le fichier dans votre navigateur, puis "
                "*Imprimer* → *Enregistrer au format PDF*.")
    st.download_button(
        "Télécharger le rapport (HTML)",
        data=rapport.rapport_html(ev, route, st.session_state.profil, cas_actif()).encode("utf-8"),
        file_name=f"{nom_fichier}_rapport.html", mime="text/html", type="primary", key="dl_html",
    )
    st.markdown("**Données** : fichiers CSV (séparateur « ; »), lisibles dans Excel.")
    c1, c2 = st.columns(2)
    with c1:
        st.download_button("Résultats par question (CSV)", data=rapport.csv_resultats(ev),
                           file_name=f"{nom_fichier}_resultats.csv", mime="text/csv", key="dl_res")
    with c2:
        st.download_button("Feuille de route (CSV)", data=rapport.csv_feuille_de_route(route),
                           file_name=f"{nom_fichier}_feuille_de_route.csv", mime="text/csv", key="dl_route")
    st.caption("Les fichiers sont générés dans votre navigateur à partir de la session en cours ; "
               "rien n'est enregistré sur le serveur.")


def page_methodologie():
    st.header("Méthodologie et références")

    st.subheader("Cadre de référence")
    st.markdown(R.FORMULATION_CADRE)
    st.markdown(
        "Le modèle d'origine (Liyanage & Onyeme, 2023) évalue la maturité et la préparation à "
        "l'Industrie 4.0 pour la maintenance conditionnelle. Il compte cinq dimensions et 27 "
        "sous-dimensions, et a fait l'objet d'une validation Delphi préliminaire auprès de 29 experts. "
        "Il s'inscrit dans une démarche cyclique : identifier les priorités, évaluer, analyser les "
        "écarts, mettre en œuvre avec un plan d'action et une feuille de route, mesurer l'impact, "
        "puis ajuster. SmartMaint 4.0 couvre les quatre premières étapes et recommande la réévaluation."
    )

    st.subheader("Dimensions")
    lignes = ["| Dimension SmartMaint | Dimension d'origine | Définition |", "|---|---|---|"]
    lignes += [f"| {d['id']} — {d['nom']} | {d['origine']} | {d['definition']} |" for d in R.DIMENSIONS]
    st.markdown("\n".join(lignes))
    for d in R.DIMENSIONS:
        with st.expander(f"{d['id']} — {d['nom']} : questions et justification"):
            for q in d["questions"]:
                st.markdown(f"**{q['id']} — {q['titre']}** · {q['texte']}  \n"
                            f"*Sous-dimension(s) d'origine : {q['origine']}*")
            st.markdown(f"**Justification.** {d['justification']}")
            st.caption("Sources : " + " ; ".join(d["references"]))

    st.subheader("Principes d'adaptation et écarts au cadre d'origine")
    st.markdown("\n".join(f"- {p}" for p in R.PRINCIPES_ADAPTATION + R.ECARTS_AU_CADRE))

    st.subheader("Échelle de maturité")
    lignes = ["| Niveau | Interprétation | Correspondance indicative (échelle d'origine 0–4) |",
              "|---|---|---|"]
    lignes += [f"| {n} — {R.NIVEAUX[n]} | {R.INTERPRETATION_NIVEAUX[n]} | {R.CORRESPONDANCE_ECHELLE_ORIGINE[n]} |"
               for n in R.NIVEAUX]
    st.markdown("\n".join(lignes))
    st.caption(R.REGLE_DE_REPONSE)

    st.subheader("Calcul")
    st.markdown(
        "- Score d'une question : de 1 à 5.\n"
        "- Score d'une dimension : moyenne de ses trois questions ; score global : moyenne des cinq "
        "dimensions.\n"
        "- Niveau : score arrondi à une décimale, puis à l'entier le plus proche (0,5 vers le haut) : "
        "[1 ; 1,5[ Initial · [1,5 ; 2,5[ Basique · [2,5 ; 3,5[ Intermédiaire · [3,5 ; 4,5[ Avancé · "
        "[4,5 ; 5] Intelligent / Optimisé.\n"
        "- Pondération égale : choix de conception du démonstrateur, non prescrit par le modèle "
        "d'origine, qui ne publie ni formule ni pondération. Les notes d'importance attribuées aux "
        "dimensions lors du Delphi sont proches (7,67 à 8,27 sur 10) mais ne constituent pas des poids.\n"
        "- Écarts, priorités et feuille de route sont calculés question par question, pour qu'une "
        "dimension forte ne masque pas une dimension faible."
    )

    st.subheader("Limites")
    st.markdown("\n".join(f"- {x}" for x in R.LIMITES))

    st.subheader("Références")
    st.markdown("\n".join(f"- {ref['apa']}" for ref in R.REFERENCES))
    st.caption("PwC & Mainnovation (2018) est une source professionnelle.")


# ---------------------------------------------------------------------------
# Navigation
# ---------------------------------------------------------------------------

AFFICHAGE = {
    "Accueil": page_accueil,
    "Profil et objectif": page_profil,
    "Questionnaire": page_questionnaire,
    "Résultats": page_resultats,
    "Écarts et recommandations": page_ecarts,
    "Feuille de route": page_feuille_de_route,
    "Export": page_export,
    "Méthodologie": page_methodologie,
}


def barre_laterale():
    with st.sidebar:
        st.markdown(f"### {R.NOM_OUTIL}")
        st.caption("Préparation à la maintenance prédictive intelligente")
        st.radio("Navigation", PAGES, key="page", label_visibility="collapsed")
        st.divider()
        n = len(R.QUESTIONS) - len(S.questions_manquantes(st.session_state.reponses))
        st.progress(n / len(R.QUESTIONS), text=f"Questionnaire : {n} / {len(R.QUESTIONS)}")
        cible = st.session_state.cible
        st.caption(f"Niveau cible : {cible} — {R.NIVEAUX[cible]}")
        cle = cas_actif()
        if cle:
            st.caption(f"Cas fictif {cle} chargé (résultats simulés).")
        st.divider()
        st.caption("Démonstrateur académique (niveau Master). Aucune donnée n'est conservée "
                   "après la session.")


initialiser_etat()
barre_laterale()
AFFICHAGE[st.session_state.page]()
