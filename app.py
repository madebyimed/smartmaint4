"""SmartMaint 4.0 — interface Streamlit (version 2).

Lancer en local : streamlit run app.py
Contenu : referentiel.py · calculs : scoring.py · styles : ui.py · radar : graphiques.py ·
rapport PDF : rapport_pdf.py. Spécification : claude/Discussion4_Specification_v2.md (projet).
"""

import datetime as dt
from html import escape

import streamlit as st

import graphiques
import rapport_pdf
import referentiel as R
import scoring as S
import ui
from cas_fictifs import CAS_FICTIFS

st.set_page_config(page_title="SmartMaint 4.0", page_icon="static/favicon.png", layout="wide")

TAILLES = [
    "Moins de 10 salariés",
    "10 à 249 salariés (PME)",
    "250 à 4 999 salariés (ETI)",
    "5 000 salariés et plus (grande entreprise)",
]

SECTEURS = [
    "Industrie manufacturière — mécanique",
    "Agroalimentaire",
    "Automobile / aéronautique",
    "Chimie / pharmacie",
    "Énergie / utilités",
    "Autre",
]

CHAMPS_OBLIGATOIRES = {
    "nom": "le nom de l'entreprise",
    "responsable": "le responsable de l'évaluation",
    "taille": "la taille de l'entreprise",
}

RESPONSABLE_CAS = "Démonstration (cas fictif)"
NB_DIMENSIONS = len(R.DIMENSIONS)
PAGE_RECAP = NB_DIMENSIONS  # pages 0 à 4 : une dimension chacune ; page 5 : récapitulatif

# Titres et descriptions des écrans (spécification v2, section 5).
TITRES = {
    1: ("Parlez-nous de votre entreprise.",
        "Chaque organisation est unique. Quelques informations nous permettront de contextualiser "
        "votre évaluation et de vous guider dans votre démarche."),
    2: ("Votre parcours vers une maintenance plus intelligente.",
        "Découvrez les dimensions évaluées, la méthodologie et les niveaux de maturité avant de "
        "commencer votre diagnostic."),
    3: ("Évaluons votre niveau de préparation.",
        "Répondez en vous appuyant sur les pratiques actuelles de votre organisation."),
    4: ("Découvrez où vous en êtes.",
        "Visualisez votre niveau de maturité, comparez vos cinq dimensions et identifiez les "
        "principaux écarts à combler."),
    5: ("Transformons les écarts en actions.",
        "Découvrez les axes prioritaires et construisez une trajectoire d'amélioration adaptée à "
        "votre niveau de maturité."),
    6: ("Votre diagnostic, prêt à être partagé.",
        "Retrouvez votre évaluation, vos résultats, vos priorités et votre feuille de route dans un "
        "rapport structuré."),
}

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre",
        "octobre", "novembre", "décembre"]


def date_fr(jour: dt.date) -> str:
    return f"{jour.day} {MOIS[jour.month - 1]} {jour.year}"


def fmt(valeur: float) -> str:
    return S.format_fr(valeur)


# ---------------------------------------------------------------------------
# État de la session (aucune donnée n'est conservée après la session)
# ---------------------------------------------------------------------------

def profil_vide():
    return {"nom": "", "responsable": "", "taille": None, "secteur": None}


def initialiser_etat():
    ss = st.session_state
    ss.setdefault("etape", "accueil")
    ss.setdefault("etape_precedente", None)
    ss.setdefault("profil", profil_vide())
    ss.setdefault("reponses", {})
    ss.setdefault("cible", S.CIBLE_PAR_DEFAUT)
    ss.setdefault("erreurs_profil", [])
    ss.setdefault("page_eval", 0)
    ss.setdefault("navigation", 0)
    ss.setdefault("pdf", None)
    ss.setdefault("pdf_empreinte", None)


def aller_a(etape):
    ss = st.session_state
    ss.etape_precedente = ss.etape if isinstance(ss.etape, int) else None
    ss.etape = etape
    ss.navigation += 1


def aller_page_eval(page):
    st.session_state.page_eval = page
    st.session_state.navigation += 1


def oublier_widgets():
    """Efface l'état des champs pour qu'ils se réaffichent à partir des données enregistrées."""
    for cle in [k for k in st.session_state if str(k).startswith("w_")]:
        del st.session_state[cle]


def lier(cle, valeur):
    """Initialise un champ à partir des données enregistrées (retour en arrière sans perte)."""
    if cle not in st.session_state:
        st.session_state[cle] = valeur
    return cle


def enregistrer_profil(champ):
    valeur = st.session_state.get(f"w_{champ}")
    st.session_state.profil[champ] = valeur.strip() if isinstance(valeur, str) else valeur
    if valeur:
        st.session_state.erreurs_profil = [c for c in st.session_state.erreurs_profil if c != champ]


def enregistrer_cible():
    valeur = st.session_state.get("w_cible")
    if valeur is None:  # le contrôle segmenté permet de désélectionner : on garde la cible actuelle
        st.session_state.w_cible = st.session_state.cible
    else:
        st.session_state.cible = valeur


def enregistrer_reponse(qid):
    valeur = st.session_state.get(f"w_{qid}")
    if valeur is None:
        st.session_state.reponses.pop(qid, None)
    else:
        st.session_state.reponses[qid] = valeur


def valider_entreprise():
    """Contrôle les champs obligatoires ; passe à l'écran 02 s'ils sont remplis."""
    for champ in ("nom", "responsable", "taille", "secteur"):
        if f"w_{champ}" in st.session_state:
            enregistrer_profil(champ)
    profil = st.session_state.profil
    st.session_state.erreurs_profil = [c for c in CHAMPS_OBLIGATOIRES if not profil.get(c)]
    if not st.session_state.erreurs_profil:
        aller_a(2)


def charger_cas(cle):
    cas = CAS_FICTIFS[cle]
    st.session_state.profil = {"nom": cas["nom"], "responsable": RESPONSABLE_CAS,
                               "taille": cas["taille"], "secteur": cas["secteur"]}
    st.session_state.reponses = dict(cas["reponses"])
    st.session_state.cible = S.CIBLE_PAR_DEFAUT
    st.session_state.erreurs_profil = []
    st.session_state.page_eval = PAGE_RECAP
    oublier_widgets()
    aller_a(4)


def recommencer():
    for cle in list(st.session_state):
        del st.session_state[cle]
    initialiser_etat()


def cas_actif():
    """Lettre du cas fictif si les réponses actuelles sont exactement celles d'un cas."""
    for cle, cas in CAS_FICTIFS.items():
        if st.session_state.reponses == cas["reponses"]:
            return cle
    return None


def manquantes():
    return S.questions_manquantes(st.session_state.reponses)


# ---------------------------------------------------------------------------
# Composants communs
# ---------------------------------------------------------------------------

def contenu_aide():
    ui.md('<p class="sm-h3">Comment utiliser SmartMaint 4.0</p>')
    ui.md(
        '<ol class="sm-texte-2" style="padding-left:18px;margin:6px 0 10px">'
        + "".join(f"<li>{escape(nom)}</li>" for nom in ui.ETAPES.values())
        + "</ol>"
    )
    ui.md('<p class="sm-texte-2">Vous pouvez revenir en arrière à tout moment sans perdre vos réponses. '
          "Vos informations ne sont conservées que pendant la session.</p>")


def boutons_navigation(retour=None, libelle_suivant=None, on_suivant=None, args=(), cle="",
                       on_retour=None, args_retour=(), suivant_actif=True):
    """Bouton « Retour » à gauche, bouton principal à droite."""
    gauche, _, droite = st.columns([1, 2, 1], vertical_alignment="center")
    with gauche:
        if retour is not None or on_retour is not None:
            st.button("Retour", icon=":material/arrow_back:", key=f"retour_{cle}", use_container_width=True,
                      on_click=on_retour or aller_a, args=args_retour if on_retour else (retour,))
    with droite:
        if libelle_suivant:
            st.button(libelle_suivant, type="primary", on_click=on_suivant, args=args, key=f"suivant_{cle}",
                      use_container_width=True, disabled=not suivant_actif)


def message_erreur(champ):
    if champ in st.session_state.erreurs_profil:
        ui.md('<p class="sm-erreur">Ce champ est obligatoire.</p>')


def exiger_evaluation(etape) -> bool:
    """État vide des écrans 04 à 06 tant que les 20 questions n'ont pas de réponse."""
    restantes = manquantes()
    if not restantes:
        return True
    total = len(R.QUESTIONS)
    with st.container(key=f"carte_vide_{etape}"):
        ui.md(ui.vide("Vos résultats apparaîtront ici après avoir complété l'évaluation.",
                      f"{total - len(restantes)} / {total} réponses enregistrées. Répondez aux "
                      f"{total} questions pour obtenir vos résultats."))
        _, centre, _ = st.columns([1, 1, 1])
        with centre:
            st.button("Aller à l'évaluation", type="primary", key=f"vers_eval_{etape}",
                      on_click=aller_a, args=(3,), use_container_width=True)
    boutons_navigation(retour=etape - 1, cle=f"e{etape}")
    return False


def calculer():
    reponses, cible = st.session_state.reponses, st.session_state.cible
    return S.evaluer(reponses, cible), S.feuille_de_route(reponses, cible)


@st.dialog("Utiliser un cas fictif", width="large")
def dialogue_cas():
    ui.md('<p class="sm-texte-2">Le profil et les 20 réponses sont remplis automatiquement. '
          "Les résultats obtenus sont simulés. Les informations déjà saisies seront remplacées.</p>")
    colonnes = st.columns(len(CAS_FICTIFS))
    for col, (cle, cas) in zip(colonnes, CAS_FICTIFS.items()):
        with col:
            with st.container(key=f"carte_cas_{cle}", height="stretch"):
                ui.md(f'<p class="sm-h3">{escape(cas["nom"])}</p>'
                      f'<p class="sm-label">{escape(cas["effectif"])} · {escape(cas["secteur"])}</p>'
                      f'<p class="sm-texte-2" style="margin-top:8px">{escape(cas["description"])}</p>')
                if st.button(f"Charger le cas {cle}", key=f"charger_{cle}", type="primary",
                             use_container_width=True):
                    charger_cas(cle)
                    st.rerun()


# ---------------------------------------------------------------------------
# Accueil
# ---------------------------------------------------------------------------

ATOUTS = [
    ("jauge", "Évaluer votre maturité",
     "Mesurez votre niveau de préparation à la maintenance prédictive intelligente."),
    ("ecart", "Identifier vos écarts",
     "Repérez les capacités à renforcer et les axes d'amélioration prioritaires."),
    ("priorite", "Prioriser vos actions",
     "Orientez vos efforts vers les leviers ayant le plus de valeur."),
    ("trajectoire", "Construire votre trajectoire",
     "Structurez votre transition avec une feuille de route progressive."),
]


def ecran_accueil():
    gauche, droite = st.columns([1.3, 1], gap="large", vertical_alignment="center")
    with gauche:
        ui.md('<p class="sm-eyebrow" style="margin-top:28px">Évaluation de la maturité industrielle</p>'
              '<h1 class="sm-h1 sm-h1-accueil">Êtes-vous prêt à passer à la maintenance '
              'prédictive intelligente ?</h1>'
              '<p class="sm-texte" style="color:#4A5566;margin:14px 0 22px">La transition vers une '
              "maintenance plus intelligente ne repose pas uniquement sur la technologie. Elle dépend "
              "aussi de votre organisation, de vos processus, de vos compétences et de votre capacité "
              "à exploiter les données.</p>")
        cta, _ = st.columns([1, 1.2])
        with cta:
            st.button("Évaluer ma préparation", type="primary", icon=":material/arrow_forward:",
                      icon_position="right", on_click=aller_a, args=(1,), key="cta_accueil",
                      use_container_width=True)
        ui.md('<p class="sm-texte-2" style="margin-top:10px">Évaluez votre maturité. '
              "Accélérez votre transition.</p>")
    with droite:
        with st.container(key="carte_apercu"):
            ui.md('<p class="sm-label">Votre diagnostic</p>'
                  '<div class="sm-chiffres">'
                  f'<div class="sm-chiffre"><b>{NB_DIMENSIONS}</b><span>dimensions</span></div>'
                  f'<div class="sm-chiffre"><b>{len(R.QUESTIONS)}</b><span>questions</span></div>'
                  f'<div class="sm-chiffre"><b>{len(R.NIVEAUX)}</b><span>niveaux de maturité</span></div>'
                  "</div>"
                  '<ul class="sm-liste-dim">'
                  + "".join(f'<li><span class="sm-num">{i:02d}</span>{escape(d["nom"])}</li>'
                            for i, d in enumerate(R.DIMENSIONS, start=1))
                  + "</ul>")

    ui.md('<p class="sm-h2" style="margin:44px 0 14px">SmartMaint 4.0 vous aide à :</p>')
    colonnes = st.columns(4)
    for col, (icone, titre, texte) in zip(colonnes, ATOUTS):
        with col:
            with st.container(key=f"carte_atout_{icone}", height="stretch"):
                ui.md(f'<div class="sm-icone">{ui.ICONES[icone]}</div>'
                      f'<p class="sm-h3" style="margin-top:14px">{escape(titre)}</p>'
                      f'<p class="sm-texte-2">{escape(texte)}</p>')


# ---------------------------------------------------------------------------
# Écran 01 — Informations sur l'entreprise
# ---------------------------------------------------------------------------

def ecran_entreprise():
    ui.titre_page(*TITRES[1])
    profil = st.session_state.profil
    gauche, droite = st.columns([1.45, 1], gap="large")
    with gauche:
        with st.container(key="carte_form_entreprise"):
            ui.md('<p class="sm-h3">Votre entreprise</p>'
                  '<p class="sm-texte-2" style="margin-bottom:14px">Les champs marqués * sont obligatoires.</p>')
            st.text_input("Nom de l'entreprise *", key=lier("w_nom", profil["nom"]), on_change=enregistrer_profil,
                          args=("nom",), max_chars=80, placeholder="Ex. : Mécanique de Précision SAS")
            message_erreur("nom")
            st.text_input("Responsable de l'évaluation *", key=lier("w_responsable", profil["responsable"]),
                          on_change=enregistrer_profil, args=("responsable",), max_chars=80,
                          placeholder="Prénom Nom, fonction")
            message_erreur("responsable")
            c1, c2 = st.columns(2)
            with c1:
                st.selectbox("Taille de l'entreprise *", TAILLES, key=lier("w_taille", profil["taille"]),
                             on_change=enregistrer_profil, args=("taille",), placeholder="Choisir")
                message_erreur("taille")
            with c2:
                st.selectbox("Secteur d'activité", SECTEURS, key=lier("w_secteur", profil["secteur"]),
                             on_change=enregistrer_profil, args=("secteur",), placeholder="Facultatif")
    with droite:
        with st.container(key="carte_cible"):
            ui.md('<p class="sm-h3">Niveau visé</p>'
                  '<p class="sm-texte-2" style="margin-bottom:12px">Le niveau que votre entreprise souhaite '
                  "atteindre. Le niveau 4 est proposé par défaut : la maintenance prédictive se justifie "
                  "d'abord sur les équipements critiques, et le niveau 5 n'est pas nécessaire partout.</p>")
            st.segmented_control("Niveau cible", list(S.CIBLES_POSSIBLES),
                                 key=lier("w_cible", st.session_state.cible),
                                 format_func=lambda n: f"Niveau {n}", on_change=enregistrer_cible,
                                 label_visibility="collapsed", width="stretch")
            cible = st.session_state.cible
            ui.md(f'<p class="sm-texte" style="margin:12px 0 2px;font-weight:600">Niveau {cible} · '
                  f'{escape(R.NIVEAUX[cible])}</p>'
                  f'<p class="sm-texte-2">{escape(R.INTERPRETATION_NIVEAUX[cible])}</p>')
        with st.container(key="carte_decouvrir"):
            ui.md('<p class="sm-h3">Découvrir l\'outil</p>'
                  '<p class="sm-texte-2">Explorez SmartMaint 4.0 avec une entreprise fictive dont le profil '
                  "et les réponses sont déjà remplis.</p>")
            if st.button("Utiliser un cas fictif", type="tertiary", icon=":material/science:",
                         key="ouvrir_cas"):
                dialogue_cas()

    if st.session_state.erreurs_profil:
        manquants = ", ".join(CHAMPS_OBLIGATOIRES[c] for c in st.session_state.erreurs_profil)
        ui.md(f'<p class="sm-erreur" style="margin-top:14px">Pour continuer, indiquez {escape(manquants)}.</p>')
    boutons_navigation(retour="accueil", libelle_suivant="Continuons", on_suivant=valider_entreprise,
                       cle="e1")


# ---------------------------------------------------------------------------
# Écran 02 — Présentation de l'évaluation
# ---------------------------------------------------------------------------

def ecran_presentation():
    ui.titre_page(*TITRES[2])
    ui.md('<p class="sm-section" style="margin-top:0">Les cinq dimensions évaluées</p>'
          '<div class="sm-grille g5">'
          + "".join(
              f'<div class="sm-carte"><span class="sm-num">{i:02d}</span>'
              f'<p class="sm-h3" style="margin-top:12px">{escape(d["nom"])}</p>'
              f'<p class="sm-texte-2">{escape(d["resume"])}</p>'
              f'<p class="sm-petit" style="margin-top:10px">{len(d["questions"])} questions</p></div>'
              for i, d in enumerate(R.DIMENSIONS, start=1))
          + "</div>")

    gauche, droite = st.columns([1, 1.2], gap="large")
    with gauche:
        with st.container(key="carte_methode", height="stretch"):
            ui.md('<p class="sm-h3">La méthode</p>'
                  '<ul class="sm-liste">'
                  f"<li><b>{NB_DIMENSIONS} dimensions</b> et <b>{len(R.QUESTIONS)} questions</b>, "
                  "quatre par dimension.</li>"
                  "<li>Pour chaque question, choisissez la description qui correspond le mieux à votre "
                  "situation actuelle : elle donne un niveau de 1 à 5.</li>"
                  "<li><b>Pondération égale</b> : chaque question compte autant dans sa dimension, et "
                  "chaque dimension autant dans le score global.</li>"
                  "<li>Les résultats, les écarts et les recommandations sont calculés à partir de vos "
                  "réponses.</li></ul>")
    with droite:
        with st.container(key="carte_niveaux", height="stretch"):
            ui.md('<p class="sm-h3">Les cinq niveaux de maturité</p>'
                  '<ul class="sm-liste-dim">'
                  + "".join(f'<li><span class="sm-num">{n}</span><span><b>{escape(R.NIVEAUX[n])}</b>'
                            f'<br><span class="sm-petit">{escape(R.INTERPRETATION_NIVEAUX[n])}</span></span></li>'
                            for n in R.NIVEAUX)
                  + "</ul>")

    with st.container(key="carte_consigne"):
        ui.md('<div class="sm-atout"><div class="sm-icone">' + ui.ICONES["ecart"] + "</div><div>"
              '<p class="sm-h3">Avant de commencer</p>'
              f'<p class="sm-texte-2">{escape(R.CONSIGNE)}</p>'
              f'<p class="sm-texte-2" style="margin-top:6px"><b>{escape(R.REGLE_DE_REPONSE)}</b></p>'
              "</div></div>")
    boutons_navigation(retour=1, libelle_suivant="Commencer l'évaluation", on_suivant=aller_a, args=(3,),
                       cle="e2")


# ---------------------------------------------------------------------------
# Écran 03 — Évaluation (une dimension par page, puis récapitulatif)
# ---------------------------------------------------------------------------

def suivi_evaluation(page_active):
    reponses = st.session_state.reponses
    total = len(R.QUESTIONS)
    faites = total - len(manquantes())
    segments = []
    for i, d in enumerate(R.DIMENSIONS):
        nb = sum(1 for q in d["questions"] if q["id"] in reponses)
        pct = nb / len(d["questions"]) * 100
        segments.append(
            f'<div class="sm-segment{" actif" if i == page_active else ""}">'
            f'<div class="nom">{i + 1:02d} {escape(d["nom_court"])}</div>'
            f'<div class="compte">{nb} / {len(d["questions"])}</div>'
            f'<div class="sm-mini-barre"><i style="width:{pct:.0f}%"></i></div></div>'
        )
    ui.md(f'<div class="sm-suivi"><span>Avancement de l\'évaluation</span>'
          f'<span><b>{faites} / {total}</b> réponses</span></div>'
          f'<div class="sm-segments">{"".join(segments)}</div>')


def page_dimension(i):
    d = R.DIMENSIONS[i]
    ui.md(f'<p class="sm-eyebrow" style="margin-bottom:4px">Dimension {i + 1} sur {NB_DIMENSIONS}</p>'
          f'<p class="sm-h2">{escape(d["nom"])}</p>'
          f'<p class="sm-texte-2" style="margin-bottom:14px">{escape(d["definition"])}</p>')
    for q in d["questions"]:
        with st.container(key=f"carte_q_{q['id']}"):
            ui.md(f'<p class="sm-label" style="margin-bottom:2px">{q["id"]} · {escape(q["titre"])}</p>')
            st.radio(
                q["texte"], [1, 2, 3, 4, 5], key=lier(f"w_{q['id']}", st.session_state.reponses.get(q["id"])),
                format_func=lambda n: f"{n} · {R.NIVEAUX[n]}",
                captions=[q["descripteurs"][n] for n in range(1, 6)],
                on_change=enregistrer_reponse, args=(q["id"],), help=q["aide"], width="stretch",
            )
    sans_reponse = [q["id"] for q in d["questions"] if q["id"] not in st.session_state.reponses]
    if sans_reponse:
        ui.md(f'<p class="sm-note alerte">Sans réponse sur cette page : {", ".join(sans_reponse)}. '
              "Vous pourrez y revenir avant de voir les résultats.</p>")
    ui.md('<p class="sm-note">Vos réponses sont enregistrées automatiquement pendant la session. '
          f"{escape(R.REGLE_DE_REPONSE)}</p>")
    if i == 0:
        retour = dict(retour=2)
    else:
        retour = dict(on_retour=aller_page_eval, args_retour=(i - 1,))
    libelle = "Dimension suivante" if i < NB_DIMENSIONS - 1 else "Terminer l'évaluation"
    boutons_navigation(libelle_suivant=libelle, on_suivant=aller_page_eval, args=(i + 1,), cle=f"e3_{i}",
                       **retour)


def page_recapitulatif():
    reponses = st.session_state.reponses
    restantes = manquantes()
    total = len(R.QUESTIONS)
    ui.md('<p class="sm-h2">Récapitulatif de votre évaluation</p>'
          '<p class="sm-texte-2" style="margin-bottom:14px">Vérifiez que chaque dimension est complète. '
          "Vous pouvez revenir sur n'importe quelle dimension pour modifier vos réponses.</p>")
    colonnes = st.columns(NB_DIMENSIONS)
    for i, (col, d) in enumerate(zip(colonnes, R.DIMENSIONS)):
        manque = [q["id"] for q in d["questions"] if q["id"] not in reponses]
        with col:
            with st.container(key=f"carte_recap_{d['id']}", height="stretch"):
                etat = ui.badge("Complète", "vert") if not manque else ui.badge(f"{len(manque)} sans réponse", "orange")
                ui.md(f'<span class="sm-num">{i + 1:02d}</span>'
                      f'<p class="sm-h3" style="margin-top:10px">{escape(d["nom_court"])}</p>'
                      f'<p class="sm-petit">{len(d["questions"]) - len(manque)} / {len(d["questions"])} réponses</p>'
                      f'<p style="margin:8px 0 0">{etat}</p>'
                      + (f'<p class="sm-petit" style="margin-top:6px">{", ".join(manque)}</p>' if manque else ""))
                st.button("Compléter" if manque else "Modifier", key=f"revoir_{i}", type="tertiary",
                          on_click=aller_page_eval, args=(i,))
    if restantes:
        ui.md(f'<p class="sm-note alerte" style="margin-top:14px">Il reste {len(restantes)} question(s) sans '
              f"réponse. Répondez aux {total} questions pour obtenir vos résultats.</p>")
    else:
        ui.md(f'<p class="sm-note" style="margin-top:14px">Évaluation complète : {total} / {total} réponses.</p>')
    boutons_navigation(on_retour=aller_page_eval, args_retour=(NB_DIMENSIONS - 1,),
                       libelle_suivant="Voir les résultats", on_suivant=aller_a, args=(4,), cle="e3_recap",
                       suivant_actif=not restantes)


def ecran_evaluation():
    ui.titre_page(*TITRES[3])
    page = st.session_state.page_eval
    suivi_evaluation(page)
    if page < NB_DIMENSIONS:
        page_dimension(page)
    else:
        page_recapitulatif()


# ---------------------------------------------------------------------------
# Écran 04 — Résultats et analyse
# ---------------------------------------------------------------------------

def constats(ev):
    """Synthèse calculée uniquement à partir des résultats."""
    dims = ev["dimensions"]
    scores = {d["nom"]: d["score_affiche"] for d in dims}
    haut, bas = max(scores.values()), min(scores.values())
    priorites = [q["priorite"] for q in ev["questions"]]
    nb_h, nb_m = priorites.count(S.PRIORITE_HAUTE), priorites.count(S.PRIORITE_MOYENNE)
    nb_a = priorites.count(S.PRIORITE_ATTEINT)
    glob, cible = ev["global"], ev["cible"]
    lignes = [f"Niveau global <b>{escape(glob['libelle'])}</b> ({fmt(glob['score'])} / 5), pour un niveau "
              f"visé {cible} ({escape(R.NIVEAUX[cible])})."]
    if haut == bas:
        lignes.append(f"Profil homogène : les cinq dimensions ont le même score ({fmt(haut)}).")
    else:
        plus = ", ".join(n for n, s in scores.items() if s == haut)
        moins = ", ".join(n for n, s in scores.items() if s == bas)
        lignes.append(f"Dimension la plus avancée : <b>{escape(plus)}</b> ({fmt(haut)}).")
        lignes.append(f"Dimension la moins avancée : <b>{escape(moins)}</b> ({fmt(bas)}), "
                      f"soit {fmt(haut - bas)} point(s) d'écart avec la plus avancée.")
    lignes.append(f"{nb_h} question(s) en priorité haute et {nb_m} en priorité moyenne ; "
                  f"{nb_a} atteignent déjà le niveau visé.")
    return lignes


def carte_globale(ev):
    glob, cible = ev["global"], ev["cible"]
    score = glob["score_affiche"]
    ecart = S.ecart_affiche(cible, glob["score"])
    position = lambda v: (min(max(v, 1), 5) - 1) / 4 * 100  # noqa: E731
    graduation = "".join(
        f'<span class="{"long" if n in (2, 4) else ""}">{n} · {escape(R.NIVEAUX[n].split(" /")[0])}</span>'
        for n in R.NIVEAUX)
    ui.md(
        '<div class="sm-carte">'
        '<div class="sm-global">'
        f'<div class="sm-kpi"><div class="lib">Score global de préparation</div>'
        f'<div class="val">{fmt(score)} <small>/ 5</small></div>'
        f'<div class="sous">{ui.badge(glob["libelle"])}</div></div>'
        f'<div class="sm-kpi"><div class="lib">Niveau cible</div>'
        f'<div class="val">{cible}</div><div class="sous">{escape(R.NIVEAUX[cible])}</div></div>'
        f'<div class="sm-kpi"><div class="lib">Écart à combler</div>'
        f'<div class="val">{fmt(ecart)} <small>point(s)</small></div>'
        f'<div class="sous">entre le score global et le niveau cible</div></div>'
        "</div>"
        '<div class="sm-echelle"><div class="piste"><span></span><span></span><span></span><span></span></div>'
        f'<div class="rempli" style="width:{position(score):.1f}%"></div>'
        f'<div class="repere cible" style="left:{position(cible):.1f}%"></div>'
        f'<div class="repere actuel" style="left:{position(score):.1f}%"></div>'
        f'<div class="graduation">{graduation}</div></div>'
        '<div class="sm-legende"><span><i style="background:#004225"></i>Score actuel</span>'
        '<span><i style="border:2px dashed #004225;width:7px;height:7px"></i>Niveau cible</span></div>'
        "</div>"
    )


def cartes_dimensions(ev):
    cartes = []
    for d in ev["dimensions"]:
        cartes.append(
            f'<div class="sm-carte sm-dim"><p class="sm-label">{escape(d["nom"])}</p>'
            f'<div class="score">{fmt(d["score"])} <small>/ 5</small></div>'
            f'<div class="sm-barre"><i style="width:{d["score_affiche"] / 5 * 100:.0f}%"></i></div>'
            f'{ui.badge(d["libelle"])}'
            f'<p class="sm-petit" style="margin-top:10px">{escape(R.INTERPRETATION_NIVEAUX[d["niveau"]])}</p></div>'
        )
    ui.md('<p class="sm-section">Scores par dimension</p>'
          f'<div class="sm-grille g5">{"".join(cartes)}</div>')


def tableau_ecarts_dimensions(ev):
    cible = ev["cible"]
    lignes = []
    for d in ev["dimensions"]:
        ecart = S.ecart_affiche(cible, d["score"])
        priorite = S.priorite(cible - d["niveau"])
        lignes.append(
            f'<tr><td><b>{escape(d["nom"])}</b></td><td>{fmt(d["score"])}</td>'
            f'<td class="sec">{d["niveau"]} · {escape(d["libelle"])}</td>'
            f'<td class="sec">{cible} · {escape(R.NIVEAUX[cible])}</td>'
            f'<td>{fmt(ecart)}</td><td>{ui.badge_priorite(priorite)}</td></tr>'
        )
    ui.md('<p class="sm-section">Analyse des écarts</p>'
          '<div class="sm-carte"><div class="sm-tableau-cadre"><table class="sm-tableau">'
          "<tr><th>Dimension</th><th>Score actuel</th><th class='sec'>Niveau actuel</th><th class='sec'>Niveau cible</th>"
          "<th>Écart</th><th>Priorité</th></tr>" + "".join(lignes) + "</table></div>"
          '<p class="sm-petit" style="margin-top:12px">Priorité d\'une dimension : haute si son niveau est à '
          "deux niveaux ou plus de la cible, moyenne s'il est à un niveau. Le détail par question figure à "
          "l'étape suivante.</p></div>")


def ecran_resultats():
    ui.titre_page(*TITRES[4])
    if not exiger_evaluation(4):
        return
    ev, _ = calculer()
    carte_globale(ev)
    gauche, droite = st.columns([1.25, 1], gap="large")
    with gauche:
        with st.container(key="carte_radar", height="stretch"):
            ui.md('<p class="sm-h3">Profil de maturité</p>'
                  '<p class="sm-petit">Score de chaque dimension comparé au niveau cible.</p>')
            st.plotly_chart(graphiques.figure_radar(ev), theme=None, key="radar",
                            config={"displayModeBar": False, "responsive": True})
    with droite:
        with st.container(key="carte_constats", height="stretch"):
            ui.md('<p class="sm-h3">Constats clés</p><ul class="sm-liste">'
                  + "".join(f"<li>{ligne}</li>" for ligne in constats(ev)) + "</ul>")
    cartes_dimensions(ev)
    tableau_ecarts_dimensions(ev)
    boutons_navigation(retour=3, libelle_suivant="Voir les recommandations", on_suivant=aller_a, args=(5,),
                       cle="e4")


# ---------------------------------------------------------------------------
# Écran 05 — Recommandations et feuille de route
# ---------------------------------------------------------------------------

def carte_recommandation(q_ev, etapes_q):
    q = R.QUESTION_PAR_ID[q_ev["id"]]
    premiere = etapes_q[0]
    suite = "".join(
        f'<p>→ Niveau {e["vers"]} · {escape(R.HORIZONS[e["horizon"]])} : {escape(e["action"])}</p>'
        for e in etapes_q[1:])
    return (
        '<div class="sm-carte sm-reco">'
        f'<div class="haut"><span class="sm-label">{escape(q_ev["dimension"])}</span>'
        f'{ui.badge_priorite(q_ev["priorite"])}</div>'
        f'<p class="titre">{q_ev["id"]} · {escape(q["titre"])}</p>'
        f'<p class="meta">Niveau actuel {q_ev["niveau"]} ({escape(q_ev["libelle"])}) → cible {q_ev["cible"]} '
        f'({escape(R.NIVEAUX[q_ev["cible"]])}) · écart {q_ev["ecart"]}</p>'
        f'<div class="bloc"><span class="lib">Action recommandée</span><p>{escape(premiere["action"])}</p></div>'
        f'<div class="bloc"><span class="lib">Amélioration attendue (niveau {premiere["vers"]})</span>'
        f'<p>{escape(q["descripteurs"][premiere["vers"]])}</p></div>'
        f'<div class="bloc"><span class="lib">Horizon</span><p>{escape(R.HORIZONS[premiere["horizon"]])}</p></div>'
        + (f'<div class="suite"><p><b>Étapes suivantes</b></p>{suite}</div>' if suite else "")
        + "</div>"
    )


def onglet_recommandations(ev, etapes):
    par_question = {}
    for e in etapes:
        par_question.setdefault(e["question_id"], []).append(e)
    en_ecart = sorted((q for q in ev["questions"] if q["id"] in par_question),
                      key=lambda q: (S.RANG_PRIORITE[q["priorite"]], R.ORDRE_QUESTION[q["id"]]))
    if not en_ecart:
        ui.md('<div class="sm-carte">' + ui.vide(
            "Niveau cible atteint pour les 20 questions.",
            "Aucune action n'est nécessaire. Vous pouvez viser un niveau plus élevé à l'étape 01.") + "</div>")
        return
    filtre = st.segmented_control("Filtrer les recommandations", ["Toutes", "Priorité haute", "Priorité moyenne"],
                                  key=lier("w_filtre", "Toutes"), label_visibility="collapsed")
    if filtre == "Priorité haute":
        en_ecart = [q for q in en_ecart if q["priorite"] == S.PRIORITE_HAUTE]
    elif filtre == "Priorité moyenne":
        en_ecart = [q for q in en_ecart if q["priorite"] == S.PRIORITE_MOYENNE]
    ui.md(f'<div class="sm-grille g2">{"".join(carte_recommandation(q, par_question[q["id"]]) for q in en_ecart)}</div>')


def onglet_feuille_de_route(route):
    colonnes = []
    for h, actions in route.items():
        elements = "".join(
            f'<div class="sm-action{" moyenne" if e["priorite"] == S.PRIORITE_MOYENNE else ""}">'
            f'<p>{escape(e["action"])}</p>'
            f'<div class="sous">{e["question_id"]} · {escape(e["titre"])} · niveau {e["de"]} → {e["vers"]}'
            + (" · " + ui.badge("À lancer en premier", "accent") if e["a_lancer_en_premier"] else "")
            + "</div></div>"
            for e in actions)
        if not actions:
            elements = '<p class="sm-petit" style="margin-top:10px">Aucune action à cet horizon.</p>'
        colonnes.append(
            f'<div class="sm-carte sm-horizon"><h4>{escape(R.HORIZONS[h])}</h4>'
            f'<p class="sm-petit">{len(actions)} action(s)</p>{elements}</div>')
    ui.md(f'<div class="sm-grille g3">{"".join(colonnes)}</div>'
          '<p class="sm-petit" style="margin-top:12px">La première étape de chaque question est placée à court '
          "terme, la deuxième à moyen terme, les suivantes à long terme ; à chaque horizon, les actions sont "
          "classées par priorité puis dans l'ordre du questionnaire. Les durées sont indicatives.</p>")


def ecran_recommandations():
    ui.titre_page(*TITRES[5])
    if not exiger_evaluation(5):
        return
    ev, route = calculer()
    etapes = S.recommandations(st.session_state.reponses, ev["cible"])
    priorites = [q["priorite"] for q in ev["questions"]]
    tuiles = [
        ("Actions recommandées", len(etapes), "pour atteindre le niveau cible"),
        ("Priorité haute", priorites.count(S.PRIORITE_HAUTE), "questions à deux niveaux ou plus"),
        ("Priorité moyenne", priorites.count(S.PRIORITE_MOYENNE), "questions à un niveau"),
        ("Objectifs atteints", priorites.count(S.PRIORITE_ATTEINT), "questions au niveau cible"),
    ]
    ui.md('<div class="sm-grille g4 kpi">' + "".join(
        f'<div class="sm-carte sm-kpi"><div class="lib">{escape(lib)}</div><div class="val">{val}</div>'
        f'<div class="sous">{escape(sous)}</div></div>' for lib, val, sous in tuiles) + "</div>")
    st.write("")
    onglet_reco, onglet_route = st.tabs(["Recommandations", "Feuille de route"])
    with onglet_reco:
        onglet_recommandations(ev, etapes)
    with onglet_route:
        onglet_feuille_de_route(route)
    with st.container(key="carte_reevaluation"):
        ui.md('<div class="sm-atout"><div class="sm-icone">' + ui.ICONES["trajectoire"] + "</div><div>"
              '<p class="sm-h3">Amélioration continue</p>'
              f'<p class="sm-texte-2">{escape(R.TEXTE_REEVALUATION)}</p></div></div>')
    boutons_navigation(retour=4, libelle_suivant="Préparer le rapport", on_suivant=aller_a, args=(6,), cle="e5")


# ---------------------------------------------------------------------------
# Écran 06 — Rapport
# ---------------------------------------------------------------------------

def empreinte():
    ss = st.session_state
    return (tuple(sorted(ss.reponses.items())), ss.cible, tuple(sorted((k, v or "") for k, v in ss.profil.items())))


def generer_pdf():
    ss = st.session_state
    ev, route = calculer()
    ss.pdf = rapport_pdf.generer_rapport(ev, route, S.recommandations(ss.reponses, ss.cible), ss.profil,
                                         cas_actif(), dt.date.today())
    ss.pdf_empreinte = empreinte()


def nom_fichier():
    import unicodedata
    nom = unicodedata.normalize("NFKD", st.session_state.profil.get("nom") or "entreprise")
    nom = nom.encode("ascii", "ignore").decode()
    base = "".join(c if c.isalnum() else "_" for c in nom)
    return f"SmartMaint4_{base.strip('_')[:40]}_{dt.date.today():%Y-%m-%d}.pdf"


def ecran_rapport():
    ui.titre_page(*TITRES[6])
    ss = st.session_state
    profil, restantes, total = ss.profil, manquantes(), len(R.QUESTIONS)
    if ss.pdf is not None and ss.pdf_empreinte != empreinte():
        ss.pdf = None  # les réponses ou le profil ont changé depuis la génération
    gauche, droite = st.columns([1, 1], gap="large")
    with gauche:
        with st.container(key="carte_apercu_rapport", height="stretch"):
            etat = (ui.badge(f"Complète · {total} / {total}", "vert") if not restantes
                    else ui.badge(f"Incomplète · {total - len(restantes)} / {total}", "orange"))
            infos = [("Entreprise", profil.get("nom") or "—"), ("Responsable", profil.get("responsable") or "—"),
                     ("Taille", profil.get("taille") or "—"), ("Secteur", profil.get("secteur") or "—"),
                     ("Date", date_fr(dt.date.today())),
                     ("Niveau cible", f"{ss.cible} · {R.NIVEAUX[ss.cible]}"), ("Format", "PDF (A4)")]
            ui.md('<p class="sm-h3">Aperçu du rapport</p><table class="sm-tableau">'
                  + "".join(f"<tr><td class='sm-petit'>{escape(k)}</td><td>{escape(v)}</td></tr>" for k, v in infos)
                  + f"<tr><td class='sm-petit'>État de l'évaluation</td><td>{etat}</td></tr></table>")
    with droite:
        with st.container(key="carte_contenu_rapport", height="stretch"):
            ui.md('<p class="sm-h3">Contenu du rapport</p><ol class="sm-liste">'
                  + "".join(f"<li>{escape(s)}</li>" for s in rapport_pdf.SECTIONS) + "</ol>")

    if restantes:
        with st.container(key="carte_vide_6"):
            ui.md(ui.vide("Le rapport sera disponible après avoir complété l'évaluation.",
                          f"{total - len(restantes)} / {total} réponses enregistrées."))
            _, centre, _ = st.columns([1, 1, 1])
            with centre:
                st.button("Aller à l'évaluation", type="primary", key="vers_eval_6", on_click=aller_a, args=(3,),
                          use_container_width=True)
    else:
        with st.container(key="carte_generation"):
            ui.md('<p class="sm-h3">Rapport PDF</p>')
            if ss.pdf is None:
                ui.md('<p class="sm-texte-2" style="margin-bottom:12px">Le rapport reprend vos résultats, vos '
                      "priorités et votre feuille de route. Il est généré à partir de la session en cours ; "
                      "rien n'est conservé sur le serveur.</p>")
                st.button("Générer le rapport PDF", type="primary", icon=":material/description:",
                          key="generer_pdf", on_click=generer_pdf)
            else:
                ui.md('<p class="sm-texte-2" style="margin-bottom:12px">Votre rapport est prêt.</p>')
                st.download_button("Télécharger le rapport PDF", data=ss.pdf, file_name=nom_fichier(),
                                   mime="application/pdf", type="primary", icon=":material/download:",
                                   key="telecharger_pdf")
    gauche, _, droite = st.columns([1, 2, 1], vertical_alignment="center")
    with gauche:
        st.button("Retour", icon=":material/arrow_back:", key="retour_e6", on_click=aller_a, args=(5,),
                  use_container_width=True)
    with droite:
        st.button("Nouvelle évaluation", icon=":material/restart_alt:", key="nouvelle_evaluation",
                  on_click=recommencer, use_container_width=True)


ECRANS = {
    1: ecran_entreprise,
    2: ecran_presentation,
    3: ecran_evaluation,
    4: ecran_resultats,
    5: ecran_recommandations,
    6: ecran_rapport,
}


# ---------------------------------------------------------------------------
# Page
# ---------------------------------------------------------------------------

initialiser_etat()
ui.injecter_styles()
ui.entete(st.session_state.profil, contenu_aide)

etape = st.session_state.etape
if etape == "accueil":
    ecran_accueil()
else:
    ui.barre_progression(etape, st.session_state.etape_precedente)
    cle_cas = cas_actif()
    if cle_cas:
        ui.bandeau_cas(f"Cas fictif {cle_cas} — {CAS_FICTIFS[cle_cas]['nom']}. Résultats simulés.")
    ECRANS[etape]()

ui.pied_de_page()
ui.remonter_en_haut(st.session_state.navigation)
