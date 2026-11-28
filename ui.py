"""Styles et composants d'interface de SmartMaint 4.0 (aucune logique métier).

Identité visuelle : spécification v2, section 2 (Space Grotesk, palette, coins
arrondis, cartes blanches). Les conteneurs Streamlit créés avec une clé
commençant par « carte » reçoivent le style de carte.
"""

from html import escape

import streamlit as st

import referentiel as R

VERSION = "2.0"

COULEURS = {
    "fond": "#F5F5F7",
    "carte": "#FFFFFF",
    "texte": "#14243A",
    "texte_2": "#737B88",
    "accent": "#004225",
    "succes": "#30A46C",
    "alerte": "#E9A23B",
    "bordure": "#E8EAF0",
}

# Étapes du parcours (spécification v2, section 3) et libellés courts de la barre.
ETAPES_COURTES = {1: "Entreprise", 2: "Présentation", 3: "Évaluation", 4: "Résultats",
                  5: "Recommandations", 6: "Rapport"}
ETAPES = {
    1: "Informations sur l'entreprise",
    2: "Présentation de l'évaluation",
    3: "Évaluation",
    4: "Résultats et analyse",
    5: "Recommandations et feuille de route",
    6: "Rapport",
}

CSS = """
<style>
/* ---------- Cadre général ---------- */
[data-testid="stHeader"], [data-testid="stDecoration"], [data-testid="stToolbar"],
#MainMenu, footer { display: none !important; }
.stApp { background: #F5F5F7; }
.block-container { max-width: 1120px; padding: 1.25rem 1.5rem 2rem; }
p, li, label, input, textarea, button, select { font-family: "Space Grotesk", sans-serif; }

/* ---------- Typographie ---------- */
[data-testid="stHeaderActionElements"] { display: none !important; }
.sm-eyebrow { font-size: 13px !important; font-weight: 600; letter-spacing: .08em; color: #004225;
  text-transform: uppercase; margin: 0 0 10px; }
.sm-h1 { font-size: 32px !important; line-height: 1.15; font-weight: 600; color: #14243A; margin: 0 0 10px;
  letter-spacing: -0.01em; }
.sm-h2 { font-size: 22px !important; line-height: 1.25; font-weight: 600; color: #14243A; margin: 0 0 6px; }
.sm-h3 { font-size: 17px !important; line-height: 1.3; font-weight: 600; color: #14243A; margin: 0 0 4px; }
.sm-texte { font-size: 16px !important; line-height: 1.55; color: #14243A; margin: 0 0 8px; }
.sm-texte-2 { font-size: 15px !important; line-height: 1.55; color: #737B88; margin: 0; }
.sm-label { font-size: 13px !important; font-weight: 500; color: #737B88; margin: 0; }
.sm-page-titre { margin: 8px 0 18px; }
.sm-h1.sm-h1-accueil { font-size: 38px !important; }
.sm-page-titre .sm-texte-2 { max-width: 720px; }

/* ---------- Cartes ---------- */
div[class*="st-key-carte"] {
  background: #FFFFFF; border: 1px solid #E8EAF0; border-radius: 22px;
  box-shadow: 0 1px 2px rgba(20,36,58,.04), 0 10px 28px rgba(20,36,58,.05);
  padding: 24px 26px;
}
div[class*="st-key-carte_form"] { border-radius: 20px; }

/* ---------- Champs et boutons ---------- */
[data-baseweb="input"], [data-baseweb="select"] > div, [data-baseweb="textarea"] { border-radius: 12px !important; }
.stButton button, .stDownloadButton button, [data-testid="stPopover"] button {
  border-radius: 14px; font-weight: 500; min-height: 44px; padding: 0 20px;
  transition: background-color .15s ease, box-shadow .15s ease, transform .05s ease;
}
.stButton button[kind="primary"] { box-shadow: 0 6px 16px rgba(0,66,37,.22); }
.stButton button[kind="primary"]:hover { box-shadow: 0 8px 20px rgba(0,66,37,.30); }
.stButton button:active { transform: translateY(1px); }
.stButton button[kind="tertiary"] { min-height: 32px; padding: 0 4px; color: #004225; }
[data-testid="stWidgetLabel"] p { font-size: 14px; font-weight: 500; color: #14243A; }

/* ---------- En-tête ---------- */
.st-key-entete { padding: 4px 0 10px; }
.st-key-entete [data-testid="stHorizontalBlock"] { flex-wrap: nowrap !important; }
.st-key-entete [data-testid="stColumn"] { min-width: 0 !important; }
.sm-marque { display: flex; align-items: center; gap: 12px; }
.sm-marque-nom { font-size: 18px; font-weight: 600; color: #14243A; line-height: 1.1; }
.sm-marque-sous { font-size: 13px; font-weight: 500; color: #737B88; line-height: 1.2; }
.st-key-entete [data-testid="stColumn"]:last-child [data-testid="stPopover"] { display: flex; justify-content: flex-end; }
.sm-entete-info { text-align: right; line-height: 1.25; padding-top: 4px; }
.sm-entete-info .sm-entreprise { font-size: 14px; font-weight: 600; color: #14243A; }
.sm-entete-info .sm-responsable { font-size: 13px; color: #737B88; }

/* ---------- Barre de progression ---------- */
.sm-progression { margin: 2px 0 26px; }
.sm-progression-ligne { display: flex; justify-content: space-between; align-items: baseline;
  font-size: 13px; font-weight: 500; color: #737B88; margin-bottom: 8px; gap: 12px; }
.sm-progression-ligne b { color: #14243A; font-weight: 600; }
.sm-piste { height: 5px; background: #E8EAF0; border-radius: 99px; overflow: hidden; }
.sm-rempli { height: 100%; background: #004225; border-radius: 99px; width: var(--fin);
  animation: sm-avance .45s ease-out; }
@keyframes sm-avance { from { width: var(--debut); } to { width: var(--fin); } }
.sm-etapes { display: grid; grid-template-columns: repeat(6, 1fr); gap: 6px; margin-top: 8px; }
.sm-etapes span { font-size: 12px; color: #9AA1AC; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.sm-etapes span.fait { color: #004225; }
.sm-etapes span.actif { color: #14243A; font-weight: 600; }

/* ---------- Badges ---------- */
.sm-badge { display: inline-block; padding: 3px 10px; border-radius: 999px; font-size: 12px;
  font-weight: 500; line-height: 1.4; }
.sm-badge.accent { background: #E4EEE8; color: #004225; }
.sm-badge.vert { background: #E7F5EE; color: #23794F; }
.sm-badge.orange { background: #FDF3E3; color: #9A6514; }
.sm-badge.gris { background: #F0F1F4; color: #5A6270; }

/* ---------- Accueil ---------- */
.sm-atout { display: flex; gap: 14px; align-items: flex-start; }
.sm-icone { flex: 0 0 40px; width: 40px; height: 40px; border-radius: 12px; background: #E4EEE8;
  display: flex; align-items: center; justify-content: center; }
.sm-liste-dim { list-style: none; padding: 0; margin: 12px 0 0; }
.sm-liste-dim li { display: flex; gap: 12px; align-items: center; padding: 10px 0;
  border-top: 1px solid #F0F1F4; font-size: 15px; color: #14243A; }
.sm-liste-dim li:first-child { border-top: none; }
.sm-num { font-size: 12px; font-weight: 600; color: #004225; background: #E4EEE8;
  border-radius: 8px; padding: 3px 7px; }
.sm-chiffres { display: flex; gap: 22px; margin-top: 16px; flex-wrap: wrap; }
.sm-chiffre b { display: block; font-size: 28px; font-weight: 600; color: #14243A; line-height: 1.1; }
.sm-chiffre span { font-size: 13px; color: #737B88; }

/* ---------- Messages de validation ---------- */
.sm-erreur { color: #B54708; font-size: 13px !important; font-weight: 500; margin: -6px 0 10px; }

/* ---------- Bandeau cas fictif ---------- */
.sm-bandeau { background: #FDF3E3; color: #7A5210; border: 1px solid #F6E2BF; border-radius: 14px;
  padding: 10px 14px; font-size: 14px; margin: 0 0 18px; }

/* ---------- Pied de page ---------- */
.sm-pied { margin-top: 48px; padding-top: 16px; border-top: 1px solid #E8EAF0; text-align: center; }
.sm-pied .ligne1 { font-size: 13px; color: #737B88; }
.sm-pied .ligne2 { font-size: 11px; color: #9AA1AC; margin-top: 4px; }

/* ---------- Cartes HTML et grilles ---------- */
.sm-carte { background: #FFFFFF; border: 1px solid #E8EAF0; border-radius: 22px;
  box-shadow: 0 1px 2px rgba(20,36,58,.04), 0 10px 28px rgba(20,36,58,.05); padding: 22px 24px; }
.sm-grille { display: grid; gap: 14px; margin: 0 0 6px; }
.sm-grille.g5 { grid-template-columns: repeat(5, minmax(0, 1fr)); }
.sm-grille.g4 { grid-template-columns: repeat(4, minmax(0, 1fr)); }
.sm-grille.g3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }
.sm-grille.g2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.sm-petit { font-size: 13px !important; color: #737B88; margin: 0; line-height: 1.5; }
.sm-section { font-size: 20px !important; font-weight: 600; color: #14243A; margin: 30px 0 12px; }

/* ---------- Questionnaire ---------- */
.sm-suivi { display: flex; justify-content: space-between; align-items: baseline; font-size: 13px;
  color: #737B88; margin: 0 0 8px; }
.sm-suivi b { color: #14243A; font-weight: 600; }
.sm-segments { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 8px; margin: 0 0 24px; }
.sm-segment { background: #FFFFFF; border: 1px solid #E8EAF0; border-radius: 12px; padding: 8px 10px; }
.sm-segment.actif { border-color: #004225; box-shadow: inset 0 0 0 1px #004225; }
.sm-segment .nom { font-size: 12px; font-weight: 500; color: #14243A; white-space: nowrap; overflow: hidden;
  text-overflow: ellipsis; }
.sm-segment .compte { font-size: 12px; color: #737B88; }
.sm-mini-barre { height: 4px; background: #E8EAF0; border-radius: 99px; margin-top: 6px; overflow: hidden; }
.sm-mini-barre i { display: block; height: 100%; background: #004225; border-radius: 99px; }
div[class*="st-key-carte_q_"] { padding: 20px 22px; }
div[class*="st-key-carte_q_"] [data-testid="stWidgetLabel"] p { font-size: 16px; font-weight: 600; line-height: 1.4; }
div[class*="st-key-carte_q_"] [data-testid="stRadioGroup"] { gap: 8px; width: 100%; flex-direction: column; }
div[class*="st-key-carte_q_"] [data-testid="stRadio"], div[class*="st-key-carte_q_"] [data-testid="stRadio"] > div,
div[class*="st-key-carte_q_"] [data-testid="stRadioGroup"] > div > label { width: 100% !important; max-width: 100%; }
div[class*="st-key-carte_q_"] [data-testid="stRadioGroup"] > div { position: relative; width: 100%;
  box-sizing: border-box; border: 1px solid #E8EAF0; border-radius: 12px; padding: 9px 14px; background: #FFFFFF;
  transition: border-color .15s ease, background-color .15s ease; }
div[class*="st-key-carte_q_"] [data-testid="stRadioGroup"] > div:hover { border-color: #A9C2B3; }
div[class*="st-key-carte_q_"] [data-testid="stRadioGroup"] > div[data-selected="true"] {
  border-color: #004225; background: #F0F5F2; box-shadow: inset 0 0 0 1px #004225; }
div[class*="st-key-carte_q_"] [data-testid="stRadioOption"] { position: static; width: 100%; cursor: pointer; }
div[class*="st-key-carte_q_"] [data-testid="stRadioOption"]::after { content: ""; position: absolute; inset: 0;
  border-radius: 12px; }
div[class*="st-key-carte_q_"] [data-testid="stRadioOption"] p { font-size: 14px; font-weight: 500; }
div[class*="st-key-carte_q_"] [data-testid="stRadioCaption"] { padding-left: 28px; pointer-events: none; }
div[class*="st-key-carte_q_"] [data-testid="stRadioCaption"] p { font-size: 13.5px; color: #4A5566; }
.sm-note { font-size: 13px !important; color: #737B88; margin: 4px 0 0; }
.sm-note.alerte { color: #9A6514; }

/* ---------- Résultats ---------- */
.sm-kpi .lib { font-size: 13px; font-weight: 500; color: #737B88; }
.sm-kpi .val { font-size: 34px; font-weight: 600; color: #14243A; line-height: 1.15; margin-top: 4px; }
.sm-kpi .val small { font-size: 16px; color: #737B88; font-weight: 500; }
.sm-kpi .sous { font-size: 13px; color: #737B88; margin-top: 2px; }
.sm-global { display: grid; grid-template-columns: 1.2fr 1fr 1fr; gap: 18px; align-items: start; }
.sm-echelle { position: relative; margin: 26px 6px 6px; }
.sm-echelle .piste { display: grid; grid-template-columns: repeat(4, 1fr); height: 8px; border-radius: 99px;
  overflow: hidden; background: #E8EAF0; }
.sm-echelle .piste span { border-right: 2px solid #FFFFFF; }
.sm-echelle .piste span:last-child { border-right: none; }
.sm-echelle .rempli { position: absolute; left: 0; top: 0; height: 8px; border-radius: 99px; background: #004225; }
.sm-echelle .repere { position: absolute; top: -5px; width: 18px; height: 18px; margin-left: -9px; border-radius: 50%; }
.sm-echelle .repere.actuel { background: #004225; border: 3px solid #FFFFFF; box-shadow: 0 0 0 1px #004225; }
.sm-echelle .repere.cible { background: #FFFFFF; border: 2px dashed #004225; }
.sm-echelle .graduation { display: flex; justify-content: space-between; margin-top: 10px; font-size: 12px; color: #737B88; }
.sm-legende { display: flex; gap: 18px; font-size: 13px; color: #737B88; margin-top: 10px; flex-wrap: wrap; }
.sm-legende i { display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin-right: 6px; vertical-align: -1px; }
.sm-dim .score { font-size: 28px; font-weight: 600; color: #14243A; margin: 8px 0 8px; }
.sm-dim .score small { font-size: 14px; color: #737B88; font-weight: 500; }
.sm-barre { height: 6px; background: #E8EAF0; border-radius: 99px; overflow: hidden; margin-bottom: 12px; }
.sm-barre i { display: block; height: 100%; background: #004225; border-radius: 99px; }
.sm-liste { margin: 6px 0 0; padding-left: 18px; }
.sm-liste li { font-size: 15px; line-height: 1.55; color: #14243A; margin-bottom: 8px; }
.sm-tableau-cadre { overflow-x: auto; }
.sm-tableau { width: 100% !important; border-collapse: collapse; font-size: 14px; border: none !important; display: table !important; margin: 0 !important; }
.sm-tableau tr, .sm-tableau th, .sm-tableau td { border-left: none !important; border-right: none !important; border-top: none !important; background: transparent !important; }
.sm-tableau th { text-align: left; font-size: 12px; font-weight: 500; color: #737B88; padding: 8px 10px;
  border-bottom: 1px solid #E8EAF0; white-space: nowrap; }
.sm-tableau td { padding: 12px 10px; border-bottom: 1px solid #F0F1F4; color: #14243A; vertical-align: middle; }
.sm-tableau tr:last-child td { border-bottom: none; }

/* ---------- Recommandations et feuille de route ---------- */
.sm-reco { display: flex; flex-direction: column; gap: 10px; height: 100%; box-sizing: border-box; }
.sm-reco .haut { display: flex; justify-content: space-between; align-items: center; gap: 10px; }
.sm-reco .titre { font-size: 17px; font-weight: 600; color: #14243A; margin: 0; }
.sm-reco .meta { font-size: 13px; color: #737B88; margin: 0; }
.sm-reco .bloc .lib { font-size: 12px; font-weight: 500; color: #737B88; text-transform: uppercase; letter-spacing: .04em; }
.sm-reco .bloc p { font-size: 15px; line-height: 1.5; color: #14243A; margin: 2px 0 0; }
.sm-reco .suite { border-top: 1px solid #F0F1F4; padding-top: 10px; font-size: 13px; color: #4A5566; }
.sm-reco .suite p { margin: 0 0 4px; font-size: 13px; }
.sm-horizon h4 { font-size: 16px; font-weight: 600; color: #14243A; margin: 0 0 2px; }
.sm-action { border-left: 3px solid #004225; background: #F7F9F8; border-radius: 0 12px 12px 0; padding: 10px 12px;
  margin-top: 10px; }
.sm-action.moyenne { border-left-color: #7FA592; }
.sm-action p { margin: 0; font-size: 14px; line-height: 1.45; color: #14243A; }
.sm-action .sous { font-size: 12px; color: #737B88; margin-top: 4px; }
.sm-vide { text-align: center; padding: 30px 10px 14px; }
.sm-vide .rond { width: 56px; height: 56px; border-radius: 50%; background: #E4EEE8; margin: 0 auto 14px;
  display: flex; align-items: center; justify-content: center; }
.stTabs [data-baseweb="tab-list"] { gap: 6px; }
.stTabs [data-baseweb="tab"] { font-size: 15px; font-weight: 500; }
iframe[title="st.iframe"], .element-container:has(iframe[height="0"]) { display: none; }

/* ---------- Tablette ---------- */
@media (max-width: 900px) {
  .sm-grille.g5, .sm-grille.g4 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .sm-grille.g3 { grid-template-columns: 1fr; }
  .sm-global { grid-template-columns: 1fr 1fr; }
}

/* ---------- Mobile ---------- */
@media (max-width: 640px) {
  .sm-grille.g5, .sm-grille.g4, .sm-grille.g3, .sm-grille.g2 { grid-template-columns: 1fr; }
  .sm-global { grid-template-columns: 1fr; }
  .sm-segment .nom { display: none; }
  .sm-tableau .sec { display: none; }
  .sm-grille.g4.kpi { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .sm-grille.kpi .sm-carte { padding: 16px; }
  .sm-kpi .val { font-size: 28px; }
  .sm-tableau td, .sm-tableau th { padding: 10px 6px; }
  .sm-echelle .graduation span.long { display: none; }
  .block-container { padding: 1rem 1rem 2rem; }
  .sm-h1, .sm-h1.sm-h1-accueil { font-size: 27px !important; }
  .sm-etapes { display: none; }
  .sm-entete-info { display: none; }
  .st-key-entete [data-testid="stColumn"]:nth-child(2) { display: none; }
  .st-key-entete [data-testid="stColumn"]:first-child { flex: 1 1 auto !important; width: auto !important; }
  .st-key-entete [data-testid="stColumn"]:last-child { flex: 0 0 auto !important; width: auto !important; }
  div[class*="st-key-carte"] { padding: 18px 18px; border-radius: 20px; }
}
</style>
"""

LOGO = """
<svg width="38" height="38" viewBox="0 0 38 38" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <rect width="38" height="38" rx="11" fill="#004225"/>
  <path d="M8 21h5l2.6-6.5 4.2 11 3-7.5H30" stroke="#fff" stroke-width="2.2" stroke-linecap="round"
        stroke-linejoin="round"/>
</svg>
"""

# Icônes au trait (24 px), couleur d'accent.
_TRAIT = 'stroke="#004225" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" fill="none"'
ICONES = {
    "jauge": f'<svg width="22" height="22" viewBox="0 0 24 24" {_TRAIT}><path d="M4 16a8 8 0 1 1 16 0"/>'
             f'<path d="M12 16l4-5"/><circle cx="12" cy="16" r="1.2"/></svg>',
    "ecart": f'<svg width="22" height="22" viewBox="0 0 24 24" {_TRAIT}><circle cx="11" cy="11" r="6.5"/>'
             f'<path d="M20 20l-4.3-4.3"/><path d="M8.5 11h5"/></svg>',
    "priorite": f'<svg width="22" height="22" viewBox="0 0 24 24" {_TRAIT}><path d="M5 6h14"/><path d="M5 12h9"/>'
                f'<path d="M5 18h5"/></svg>',
    "trajectoire": f'<svg width="22" height="22" viewBox="0 0 24 24" {_TRAIT}><circle cx="5.5" cy="18.5" r="2"/>'
                   f'<circle cx="18.5" cy="5.5" r="2"/><path d="M7.5 18.5h6a3 3 0 0 0 0-6h-3a3 3 0 0 1 0-6h6"/></svg>',
}


def md(html: str) -> None:
    """Affiche un fragment HTML (contenu fixe ou échappé)."""
    st.markdown(html, unsafe_allow_html=True)


def injecter_styles() -> None:
    md(CSS)


def titre_page(titre: str, description: str = "") -> None:
    desc = f'<p class="sm-texte-2">{escape(description)}</p>' if description else ""
    md(f'<div class="sm-page-titre"><h1 class="sm-h1">{escape(titre)}</h1>{desc}</div>')


def badge(texte: str, couleur: str = "accent") -> str:
    return f'<span class="sm-badge {couleur}">{escape(texte)}</span>'


def entete(profil: dict, contenu_aide) -> None:
    """En-tête : marque à gauche ; entreprise et responsable à droite ; bouton d'aide."""
    with st.container(key="entete"):
        gauche, droite, aide = st.columns([6, 4, 1.3], vertical_alignment="center")
        with gauche:
            md(f'<div class="sm-marque">{LOGO}<div><div class="sm-marque-nom">{R.NOM_OUTIL}</div>'
               f'<div class="sm-marque-sous">Maintenance intelligente</div></div></div>')
        with droite:
            nom, responsable = profil.get("nom") or "", profil.get("responsable") or ""
            if nom or responsable:
                md(f'<div class="sm-entete-info"><div class="sm-entreprise">{escape(nom)}</div>'
                   f'<div class="sm-responsable">{escape(responsable)}</div></div>')
        with aide:
            with st.popover("Aide", icon=":material/help:"):
                contenu_aide()


def barre_progression(etape: int, etape_precedente: int | None = None) -> None:
    """Barre de progression des six étapes (numéro, nom, pourcentage)."""
    total = len(ETAPES)
    fin = etape / total * 100
    debut = (etape_precedente or etape) / total * 100
    pourcentage = f"{fin:.1f}".rstrip("0").rstrip(".").replace(".", ",")
    etiquettes = "".join(
        f'<span class="{"actif" if n == etape else "fait" if n < etape else ""}">{n:02d} {escape(nom)}</span>'
        for n, nom in ETAPES_COURTES.items()
    )
    md(
        f'<div class="sm-progression" role="progressbar" aria-valuenow="{fin:.0f}" aria-valuemin="0" '
        f'aria-valuemax="100" aria-label="Progression du parcours">'
        f'<div class="sm-progression-ligne"><span><b>Étape {etape:02d}</b> · {escape(ETAPES[etape])}</span>'
        f'<span>{pourcentage} %</span></div>'
        f'<div class="sm-piste"><div class="sm-rempli" style="--debut:{debut:.1f}%;--fin:{fin:.1f}%"></div></div>'
        f'<div class="sm-etapes">{etiquettes}</div></div>'
    )


def bandeau_cas(texte: str) -> None:
    md(f'<div class="sm-bandeau">{escape(texte)}</div>')


def pied_de_page() -> None:
    md(f'<div class="sm-pied"><div class="ligne1">{R.NOM_OUTIL} · Industrie 4.0 · Version {VERSION}</div>'
       f'<div class="ligne2">{escape(R.MENTION_PIED_DE_PAGE)}</div></div>')


# ---------------------------------------------------------------------------
# Aides d'affichage pour les écrans 02 à 06
# ---------------------------------------------------------------------------

COULEUR_PRIORITE = {"Haute": "orange", "Moyenne": "accent", "Objectif atteint": "vert"}


def badge_priorite(priorite: str) -> str:
    libelle = "Priorité haute" if priorite == "Haute" else "Priorité moyenne" if priorite == "Moyenne" else priorite
    return badge(libelle, COULEUR_PRIORITE.get(priorite, "gris"))


def remonter_en_haut(jeton: int) -> None:
    """Remonte en haut de la page quand l'écran change (le jeton change à chaque navigation)."""
    import streamlit.components.v1 as components

    components.html(
        f"<script>/* navigation {jeton} */"
        "const d = window.parent.document;"
        "const m = d.querySelector('[data-testid=\"stMain\"]') || d.querySelector('section.main');"
        "if (m) { m.scrollTo({top: 0, behavior: 'instant'}); }"
        "window.parent.scrollTo({top: 0, behavior: 'instant'});</script>",
        height=0,
    )


def vide(titre: str, texte: str) -> str:
    """Contenu HTML d'un état vide (sans donnée inventée)."""
    icone = ('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#004225" stroke-width="1.8" '
             'stroke-linecap="round" stroke-linejoin="round"><path d="M4 19h16"/><path d="M7 15v-4"/>'
             '<path d="M12 15V7"/><path d="M17 15v-6"/></svg>')
    return (f'<div class="sm-vide"><div class="rond">{icone}</div><p class="sm-h3">{escape(titre)}</p>'
            f'<p class="sm-texte-2">{escape(texte)}</p></div>')
