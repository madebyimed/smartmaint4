"""Rapport PDF de SmartMaint 4.0 (écran 06).

Généré en mémoire avec fpdf2, en français, police Space Grotesk (licence OFL, dossier
assets/fonts). Aucune source ni citation : la méthode est décrite de façon factuelle.
Sections : spécification v2, section 5 (écran 06).
"""

import datetime as dt
import io
from pathlib import Path

from fpdf import FPDF, FontFace, XPos, YPos

import graphiques
import referentiel as R
import scoring as S

POLICES = Path(__file__).parent / "assets" / "fonts"
POLICE = "SpaceGrotesk"

SECTIONS = [
    "Synthèse",
    "Profil de l'entreprise",
    "Méthodologie",
    "Évaluation des cinq dimensions",
    "Résultats globaux",
    "Analyse par dimension",
    "Analyse des écarts",
    "Recommandations",
    "Feuille de route",
    "Conclusion et réévaluation",
]

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre",
        "octobre", "novembre", "décembre"]


def _rgb(hexa):
    hexa = hexa.lstrip("#")
    return tuple(int(hexa[i:i + 2], 16) for i in (0, 2, 4))


ACCENT = _rgb("#004225")
ACCENT_CLAIR = _rgb("#E4EEE8")
TEXTE = _rgb("#14243A")
TEXTE_2 = _rgb("#737B88")
BORDURE = _rgb("#E8EAF0")
FOND_LIGNE = _rgb("#F7F8FA")
ALERTE = _rgb("#9A6514")
ALERTE_FOND = _rgb("#FDF3E3")
SUCCES = _rgb("#23794F")
BLANC = (255, 255, 255)

COULEUR_PRIORITE = {S.PRIORITE_HAUTE: ALERTE, S.PRIORITE_MOYENNE: ACCENT, S.PRIORITE_ATTEINT: SUCCES}


def fmt(valeur):
    return S.format_fr(valeur)


def date_fr(jour):
    return f"{jour.day} {MOIS[jour.month - 1]} {jour.year}"


def libelle_priorite(priorite):
    return {S.PRIORITE_HAUTE: "Priorité haute", S.PRIORITE_MOYENNE: "Priorité moyenne"}.get(priorite, priorite)


class Rapport(FPDF):
    def __init__(self, entreprise):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.entreprise = entreprise
        self.set_margins(20, 22, 20)
        self.set_auto_page_break(True, margin=22)
        self.add_font(POLICE, "", str(POLICES / "SpaceGrotesk-Regular.ttf"))
        self.add_font(POLICE, "B", str(POLICES / "SpaceGrotesk-Bold.ttf"))
        self.add_font(POLICE + "M", "", str(POLICES / "SpaceGrotesk-Medium.ttf"))
        self.set_title("SmartMaint 4.0 — Rapport de diagnostic")
        self.set_author("SmartMaint 4.0")
        self.set_creator("SmartMaint 4.0")
        self.set_lang("fr")

    # --- En-tête et pied de page ------------------------------------------------
    def header(self):
        if self.page_no() == 1:
            return
        self.set_font(POLICE, "", 8)
        self.set_text_color(*TEXTE_2)
        self.set_xy(20, 10)
        self.cell(85, 5, "SmartMaint 4.0 · Rapport de diagnostic")
        self.cell(85, 5, self.entreprise[:60], align="R")
        self.set_draw_color(*BORDURE)
        self.set_line_width(0.2)
        self.line(20, 16.5, 190, 16.5)
        self.set_y(22)

    def footer(self):
        self.set_y(-14)
        self.set_draw_color(*BORDURE)
        self.set_line_width(0.2)
        self.line(20, self.get_y() - 2, 190, self.get_y() - 2)
        self.set_font(POLICE, "", 7)
        self.set_text_color(*TEXTE_2)
        self.cell(150, 4, R.MENTION_PIED_DE_PAGE)
        self.cell(20, 4, f"{self.page_no()} / {{nb}}", align="R")

    # --- Briques de mise en page ------------------------------------------------
    def logo(self, x, y, taille):
        f = taille / 38
        self.set_fill_color(*ACCENT)
        self.rect(x, y, taille, taille, style="F", round_corners=True, corner_radius=11 * f)
        self.set_draw_color(*BLANC)
        self.set_line_width(2.2 * f)
        points = [(8, 21), (13, 21), (15.6, 14.5), (19.8, 25.5), (22.8, 18), (30, 18)]
        self.polyline([(x + px * f, y + py * f) for px, py in points], style="D")

    def place(self, hauteur):
        """Passe à la page suivante si la hauteur demandée ne tient pas."""
        if self.get_y() + hauteur > self.h - self.b_margin:
            self.add_page()

    def titre_section(self, numero, besoin=30):
        """Titre de section ; « besoin » : hauteur à garder avec lui sur la même page."""
        self.place(besoin)
        self.ln(4)
        self.set_font(POLICE, "B", 15)
        self.set_text_color(*TEXTE)
        self.cell(0, 8, f"{numero}. {SECTIONS[numero - 1]}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_fill_color(*ACCENT)
        self.rect(20, self.get_y() + 0.5, 14, 0.9, style="F")
        self.ln(5)

    def sous_titre(self, texte, hauteur_min=20):
        self.place(hauteur_min)
        self.ln(1)
        self.set_font(POLICE, "B", 11)
        self.set_text_color(*TEXTE)
        self.multi_cell(0, 6, texte, align="L", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(0.5)

    def paragraphe(self, texte, taille=10, couleur=TEXTE, interligne=5.2):
        self.set_font(POLICE, "", taille)
        self.set_text_color(*couleur)
        self.multi_cell(0, interligne, texte, markdown=True, align="L", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(1.5)

    def puces(self, lignes, numerotees=False):
        self.set_font(POLICE, "", 10)
        self.set_text_color(*TEXTE)
        for i, ligne in enumerate(lignes, start=1):
            self.place(10)
            self.set_x(22)
            self.cell(6, 5.2, f"{i}." if numerotees else "•")
            self.multi_cell(0, 5.2, ligne, markdown=True, align="L", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            self.ln(0.8)
        self.ln(1)

    def encadre(self, texte, fond=ALERTE_FOND, couleur=ALERTE):
        self.place(14)
        y = self.get_y()
        self.set_font(POLICE, "", 9.5)
        lignes = self.multi_cell(162, 5, texte, markdown=True, align="L", dry_run=True, output="LINES")
        hauteur = len(lignes) * 5 + 6
        self.set_fill_color(*fond)
        self.rect(20, y, 170, hauteur, style="F", round_corners=True, corner_radius=2.5)
        self.set_xy(24, y + 3)
        self.set_text_color(*couleur)
        self.multi_cell(162, 5, texte, markdown=True, align="L", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_y(y + hauteur + 4)

    def tuiles(self, elements):
        """Rangée d'indicateurs (libellé, valeur, précision)."""
        self.place(30)
        n = len(elements)
        largeur, ecart = (170 - 4 * (n - 1)) / n, 4
        y = self.get_y()
        for i, (libelle, valeur, precision) in enumerate(elements):
            x = 20 + i * (largeur + ecart)
            self.set_fill_color(*BLANC)
            self.set_draw_color(*BORDURE)
            self.set_line_width(0.3)
            self.rect(x, y, largeur, 24, style="DF", round_corners=True, corner_radius=3)
            self.set_xy(x + 4, y + 3)
            self.set_font(POLICE, "", 8)
            self.set_text_color(*TEXTE_2)
            self.cell(largeur - 8, 4, libelle)
            self.set_xy(x + 4, y + 8.5)
            self.set_font(POLICE, "B", 15)
            self.set_text_color(*TEXTE)
            self.cell(largeur - 8, 7, valeur)
            self.set_xy(x + 4, y + 16.5)
            self.set_font(POLICE, "", 8)
            self.set_text_color(*TEXTE_2)
            self.cell(largeur - 8, 4, precision)
        self.set_y(y + 28)

    def tableau(self, entetes, lignes, largeurs, alignements=None, taille=8.5, couleurs=None, hauteur_ligne=7):
        """Tableau à lignes horizontales ; couleurs : {(ligne, colonne): rgb} pour le texte."""
        self.set_font(POLICE, "", taille)
        self.set_text_color(*TEXTE)
        self.set_draw_color(*BORDURE)
        self.set_fill_color(*BLANC)
        self.set_line_width(0.2)
        self.place(min(16 + hauteur_ligne * len(lignes), 120))
        style_entete = FontFace(family=POLICE, emphasis="BOLD", color=TEXTE_2, fill_color=FOND_LIGNE,
                                size_pt=taille - 0.5)
        with self.table(col_widths=largeurs, width=sum(largeurs), align="LEFT",
                        text_align=alignements or "LEFT", line_height=4.6, padding=(1.6, 1.8),
                        borders_layout="HORIZONTAL_LINES", headings_style=style_entete,
                        cell_fill_color=BLANC, cell_fill_mode="ALL", repeat_headings=1) as table:
            entete = table.row()
            for texte in entetes:
                entete.cell(texte)
            for i, valeurs in enumerate(lignes):
                ligne = table.row()
                for j, texte in enumerate(valeurs):
                    couleur = (couleurs or {}).get((i, j))
                    style = FontFace(color=couleur, emphasis="BOLD") if couleur else None
                    ligne.cell(str(texte), style=style)
        self.ln(3)

    def echelle(self, score, cible):
        """Échelle de 1 à 5 avec le score actuel et le niveau cible."""
        self.place(26)
        y = self.get_y() + 4
        x0, largeur = 24, 162
        pos = lambda v: x0 + (min(max(v, 1), 5) - 1) / 4 * largeur  # noqa: E731
        self.set_fill_color(*BORDURE)
        self.rect(x0, y, largeur, 2.6, style="F", round_corners=True, corner_radius=1.3)
        self.set_fill_color(*ACCENT)
        self.rect(x0, y, max(pos(score) - x0, 2.6), 2.6, style="F", round_corners=True, corner_radius=1.3)
        self.set_fill_color(*BLANC)
        self.set_draw_color(*ACCENT)
        self.set_line_width(0.5)
        self.set_dash_pattern(dash=0.8, gap=0.6)
        self.rect(pos(cible) - 2.6, y - 1.3, 5.2, 5.2, style="DF", round_corners=True, corner_radius=2.6)
        self.set_dash_pattern()
        self.set_fill_color(*ACCENT)
        self.set_draw_color(*BLANC)
        self.set_line_width(0.8)
        self.rect(pos(score) - 2.6, y - 1.3, 5.2, 5.2, style="DF", round_corners=True, corner_radius=2.6)
        self.set_font(POLICE, "", 7.5)
        self.set_text_color(*TEXTE_2)
        for n in R.NIVEAUX:
            texte = f"{n} · {R.NIVEAUX[n]}"
            w = self.get_string_width(texte)
            x = min(max(pos(n) - w / 2, x0 - 4), x0 + largeur + 4 - w)
            self.set_xy(x, y + 6)
            self.cell(w, 4, texte)
        self.set_xy(20, y + 13)
        self.set_font(POLICE, "", 8)
        self.cell(0, 4, f"Score actuel : {fmt(score)} (repère plein)  ·  Niveau cible : {cible} (repère pointillé)",
                  new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(4)


# ---------------------------------------------------------------------------
# Contenu
# ---------------------------------------------------------------------------

def _priorite_dimension(d, cible):
    return S.priorite(cible - d["niveau"])


def _points_cles(ev):
    dims = ev["dimensions"]
    scores = {d["nom"]: d["score_affiche"] for d in dims}
    haut, bas = max(scores.values()), min(scores.values())
    priorites = [q["priorite"] for q in ev["questions"]]
    lignes = []
    if haut == bas:
        lignes.append(f"Profil homogène : les cinq dimensions ont le même score ({fmt(haut)}).")
    else:
        plus = ", ".join(n for n, s in scores.items() if s == haut)
        moins = ", ".join(n for n, s in scores.items() if s == bas)
        lignes.append(f"Dimension la plus avancée : **{plus}** ({fmt(haut)} / 5).")
        lignes.append(f"Dimension la moins avancée : **{moins}** ({fmt(bas)} / 5), soit {fmt(haut - bas)} "
                      "point(s) d'écart avec la plus avancée.")
    lignes.append(f"{priorites.count(S.PRIORITE_HAUTE)} question(s) en priorité haute et "
                  f"{priorites.count(S.PRIORITE_MOYENNE)} en priorité moyenne ; "
                  f"{priorites.count(S.PRIORITE_ATTEINT)} atteignent déjà le niveau visé.")
    return lignes


def _couverture(pdf, ev, route, profil, cas, jour):
    pdf.add_page()
    pdf.logo(20, 22, 12)
    pdf.set_xy(36, 22.5)
    pdf.set_font(POLICE, "B", 13)
    pdf.set_text_color(*TEXTE)
    pdf.cell(0, 6, "SmartMaint 4.0", new_x=XPos.LEFT, new_y=YPos.NEXT)
    pdf.set_font(POLICE, "", 9)
    pdf.set_text_color(*TEXTE_2)
    pdf.cell(0, 5, "Maintenance intelligente")

    pdf.set_xy(20, 78)
    pdf.set_font(POLICE, "B", 9.5)
    pdf.set_text_color(*ACCENT)
    pdf.set_char_spacing(1.2)
    pdf.cell(0, 6, "RAPPORT DE DIAGNOSTIC", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_char_spacing(0)
    pdf.ln(2)
    pdf.set_font(POLICE, "B", 25)
    pdf.set_text_color(*TEXTE)
    pdf.multi_cell(165, 11, "Préparation à la maintenance prédictive intelligente", align="L",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(6)
    pdf.set_font(POLICE + "M", "", 16)
    pdf.multi_cell(165, 8, profil.get("nom") or "Entreprise", align="L", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(4)
    if cas:
        pdf.encadre(f"Cas fictif {cas} : entreprise inventée pour la démonstration. Les résultats de ce rapport "
                    "sont simulés et doivent être présentés comme tels.")
    infos = [("Responsable de l'évaluation", profil.get("responsable") or "—"),
             ("Taille", profil.get("taille") or "—"), ("Secteur d'activité", profil.get("secteur") or "—"),
             ("Date", date_fr(jour)), ("Niveau cible", f"{ev['cible']} · {R.NIVEAUX[ev['cible']]}")]
    for libelle, valeur in infos:
        pdf.set_font(POLICE, "", 9.5)
        pdf.set_text_color(*TEXTE_2)
        pdf.cell(55, 6.5, libelle)
        pdf.set_text_color(*TEXTE)
        pdf.cell(0, 6.5, valeur, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_y(215)
    glob = ev["global"]
    nb = S.synthese_feuille_de_route(route)["total"]
    pdf.tuiles([("Score global", f"{fmt(glob['score'])} / 5", "moyenne des cinq dimensions"),
                ("Niveau global", glob["libelle"], f"niveau cible : {ev['cible']}"),
                ("Actions recommandées", str(nb), "feuille de route sur 36 mois")])


def _synthese(pdf, ev, route, profil, cas):
    pdf.add_page()
    pdf.titre_section(1)
    glob, cible = ev["global"], ev["cible"]
    ecart = S.ecart_affiche(cible, glob["score"])
    nom = profil.get("nom") or "L'entreprise"
    if cas:
        pdf.encadre(f"Cas fictif {cas} : résultats simulés.")
    pdf.paragraphe(f"{nom} présente un niveau global de préparation **{glob['libelle']}** "
                   f"({fmt(glob['score'])} / 5) pour un niveau visé {cible} ({R.NIVEAUX[cible]}). "
                   f"L'écart à combler est de {fmt(ecart)} point(s).")
    nb = S.synthese_feuille_de_route(route)
    pdf.tuiles([("Score global", f"{fmt(glob['score'])} / 5", glob["libelle"]),
                ("Niveau cible", str(cible), R.NIVEAUX[cible]),
                ("Écart", fmt(ecart), "point(s) à combler"),
                ("Actions", str(nb["total"]), f"{nb['court']} à court terme")])
    pdf.sous_titre("Points clés")
    pdf.puces(_points_cles(ev))
    premieres = [e for e in route["court"] if e["a_lancer_en_premier"]]
    if premieres:
        pdf.sous_titre("Actions à lancer en premier")
        pdf.puces([f"{e['action']} ({e['question_id']} · {e['titre']})" for e in premieres], numerotees=True)


def _profil(pdf, profil, ev, jour):
    pdf.titre_section(2, besoin=70)
    lignes = [("Entreprise", profil.get("nom") or "—"), ("Responsable de l'évaluation", profil.get("responsable") or "—"),
              ("Taille", profil.get("taille") or "—"), ("Secteur d'activité", profil.get("secteur") or "—"),
              ("Date de l'évaluation", date_fr(jour)), ("Niveau cible", f"{ev['cible']} · {R.NIVEAUX[ev['cible']]}")]
    pdf.tableau(["Information", "Valeur"], lignes, (60, 110), taille=9.5)


def _methodologie(pdf):
    pdf.titre_section(3)
    noms = " ; ".join(d["nom"] for d in R.DIMENSIONS)
    pdf.paragraphe(f"SmartMaint 4.0 évalue la préparation d'une entreprise à la maintenance prédictive "
                   f"intelligente selon cinq dimensions : {noms}. Chaque dimension compte quatre questions, "
                   f"soit {len(R.QUESTIONS)} questions au total.")
    pdf.paragraphe("Pour chaque question, le répondant choisit parmi cinq descriptions celle qui correspond le mieux "
                   "à la situation actuelle de son organisation. Le niveau choisi, de 1 à 5, est la note de la question.")
    pdf.tableau(["Niveau", "Interprétation"],
                [(f"{n} · {R.NIVEAUX[n]}", R.INTERPRETATION_NIVEAUX[n]) for n in R.NIVEAUX], (45, 125), taille=9)
    pdf.paragraphe("**Calcul.** Le score d'une dimension est la moyenne de ses quatre questions ; le score global est "
                   "la moyenne des cinq dimensions (pondération égale). Les scores sont arrondis à une décimale ; le "
                   "niveau correspond au score arrondi à l'entier le plus proche.")
    pdf.paragraphe("**Écarts et priorités.** Pour chaque question, l'écart est la différence entre le niveau visé et le "
                   "niveau actuel. La priorité est haute si l'écart est d'au moins deux niveaux, moyenne s'il est d'un "
                   "niveau ; sinon, l'objectif est atteint.")
    pdf.paragraphe("**Feuille de route.** Chaque recommandation fait progresser une question d'un niveau. La première "
                   "étape est placée à court terme (0–6 mois), la deuxième à moyen terme (6–18 mois), les suivantes à "
                   "long terme (18–36 mois). Les durées sont indicatives.")
    pdf.paragraphe("Les résultats reposent sur des réponses déclaratives : ils constituent une aide à la décision et "
                   "non un audit.", couleur=TEXTE_2, taille=9)


def _dimensions(pdf, ev):
    pdf.titre_section(4, besoin=95)
    lignes = [(d["nom"], f"{fmt(d['score'])} / 5", f"{d['niveau']} · {d['libelle']}",
               R.INTERPRETATION_NIVEAUX[d["niveau"]]) for d in ev["dimensions"]]
    pdf.tableau(["Dimension", "Score", "Niveau", "Interprétation"], lignes, (48, 20, 34, 68), taille=9, hauteur_ligne=13)


def _resultats_globaux(pdf, ev, route):
    pdf.titre_section(5)
    glob, cible = ev["global"], ev["cible"]
    ecart = S.ecart_affiche(cible, glob["score"])
    pdf.paragraphe(f"Le score global de préparation est de **{fmt(glob['score'])} / 5**, soit le niveau "
                   f"**{glob['libelle']}** : {R.INTERPRETATION_NIVEAUX[glob['niveau']].lower()} Le niveau visé est "
                   f"{cible} ({R.NIVEAUX[cible]}) ; l'écart à combler est de {fmt(ecart)} point(s).")
    pdf.echelle(glob["score_affiche"], cible)
    priorites = [q["priorite"] for q in ev["questions"]]
    nb = S.synthese_feuille_de_route(route)
    pdf.tuiles([("Questions en priorité haute", str(priorites.count(S.PRIORITE_HAUTE)), "écart de 2 niveaux ou plus"),
                ("Questions en priorité moyenne", str(priorites.count(S.PRIORITE_MOYENNE)), "écart d'un niveau"),
                ("Objectifs atteints", str(priorites.count(S.PRIORITE_ATTEINT)), "questions au niveau cible"),
                ("Actions recommandées", str(nb["total"]), "sur trois horizons")])


def _analyse_dimensions(pdf, ev, reponses):
    pdf.titre_section(6)
    pdf.place(95)
    pdf.image(io.BytesIO(graphiques.image_radar_png(ev)), x=47.5, w=115)
    pdf.set_font(POLICE, "", 8)
    pdf.set_text_color(*TEXTE_2)
    pdf.cell(0, 4, "Figure — Score de chaque dimension comparé au niveau cible.", align="C",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(4)
    for d_ev, d in zip(ev["dimensions"], R.DIMENSIONS):
        pdf.sous_titre(f"{d['nom']} — {fmt(d_ev['score'])} / 5 ({d_ev['libelle']})", hauteur_min=60)
        lignes = [(q["id"], q["titre"], f"{reponses[q['id']]} · {R.NIVEAUX[reponses[q['id']]]}",
                   q["descripteurs"][reponses[q["id"]]]) for q in d["questions"]]
        pdf.tableau(["Q", "Question", "Niveau", "Situation déclarée"], lignes, (11, 50, 31, 78), taille=8.5)


def _ecarts(pdf, ev):
    pdf.place(150)
    pdf.titre_section(7)
    pdf.paragraphe(f"Écart = niveau cible ({ev['cible']}) − niveau actuel, question par question.", taille=9,
                   couleur=TEXTE_2)
    lignes, couleurs = [], {}
    for i, q in enumerate(ev["questions"]):
        lignes.append((q["id"], q["titre"], q["niveau"], q["cible"], max(q["ecart"], 0),
                       libelle_priorite(q["priorite"])))
        couleurs[(i, 5)] = COULEUR_PRIORITE[q["priorite"]]
    pdf.tableau(["Q", "Question", "Actuel", "Cible", "Écart", "Priorité"], lignes, (11, 77, 16, 15, 15, 36),
                alignements=("LEFT", "LEFT", "CENTER", "CENTER", "CENTER", "LEFT"), taille=8.5, couleurs=couleurs)


def _recommandations(pdf, ev, etapes):
    pdf.titre_section(8)
    par_question = {}
    for e in etapes:
        par_question.setdefault(e["question_id"], []).append(e)
    en_ecart = sorted((q for q in ev["questions"] if q["id"] in par_question),
                      key=lambda q: (S.RANG_PRIORITE[q["priorite"]], R.ORDRE_QUESTION[q["id"]]))
    if not en_ecart:
        pdf.paragraphe("Le niveau cible est atteint pour les 20 questions : aucune action n'est nécessaire.")
        return
    pdf.paragraphe("Pour chaque question en écart : l'action qui permet de passer au niveau suivant, l'amélioration "
                   "attendue et l'horizon proposé, puis les étapes suivantes jusqu'au niveau cible.", taille=9,
                   couleur=TEXTE_2)
    for q_ev in en_ecart:
        q = R.QUESTION_PAR_ID[q_ev["id"]]
        etapes_q = par_question[q_ev["id"]]
        premiere = etapes_q[0]
        pdf.place(42)
        pdf.set_font(POLICE, "B", 10.5)
        pdf.set_text_color(*TEXTE)
        pdf.cell(125, 6, f"{q_ev['id']} · {q['titre']}")
        pdf.set_font(POLICE, "B", 8.5)
        pdf.set_text_color(*COULEUR_PRIORITE[q_ev["priorite"]])
        pdf.cell(45, 6, libelle_priorite(q_ev["priorite"]), align="R", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.paragraphe(f"{q_ev['dimension']} · niveau actuel {q_ev['niveau']} ({q_ev['libelle']}) → cible "
                       f"{q_ev['cible']} ({R.NIVEAUX[q_ev['cible']]}) · écart {q_ev['ecart']}", taille=8.5,
                       couleur=TEXTE_2, interligne=4.6)
        pdf.paragraphe(f"**Action recommandée :** {premiere['action']}", taille=9.5, interligne=4.9)
        pdf.paragraphe(f"**Amélioration attendue (niveau {premiere['vers']}) :** {q['descripteurs'][premiere['vers']]}",
                       taille=9.5, interligne=4.9)
        pdf.paragraphe(f"**Horizon :** {R.HORIZONS[premiere['horizon']]}", taille=9.5, interligne=4.9)
        for e in etapes_q[1:]:
            pdf.paragraphe(f"→ Niveau {e['vers']} · {R.HORIZONS[e['horizon']]} : {e['action']}", taille=8.5,
                           couleur=TEXTE_2, interligne=4.6)
        pdf.set_draw_color(*BORDURE)
        pdf.set_line_width(0.2)
        pdf.line(20, pdf.get_y(), 190, pdf.get_y())
        pdf.ln(3)


def _feuille_de_route(pdf, route):
    pdf.titre_section(9)
    pdf.paragraphe("À chaque horizon, les actions sont classées par priorité, puis dans l'ordre du questionnaire. "
                   "Les cinq premières actions de court terme sont à lancer en premier.", taille=9, couleur=TEXTE_2)
    for h, actions in route.items():
        pdf.sous_titre(f"{R.HORIZONS[h]} — {len(actions)} action(s)", hauteur_min=50 if actions else 20)
        if not actions:
            pdf.paragraphe("Aucune action à cet horizon.", taille=9, couleur=TEXTE_2)
            continue
        lignes, couleurs = [], {}
        for i, e in enumerate(actions):
            lignes.append((e["action"], f"{e['question_id']} · {e['titre']}", libelle_priorite(e["priorite"]),
                           "En premier" if e["a_lancer_en_premier"] else ""))
            couleurs[(i, 2)] = COULEUR_PRIORITE[e["priorite"]]
            if e["a_lancer_en_premier"]:
                couleurs[(i, 3)] = ACCENT
        pdf.tableau(["Action", "Question", "Priorité", "Lancement"], lignes, (78, 42, 28, 22), taille=8.3,
                    couleurs=couleurs)


def _conclusion(pdf, ev, route, profil, cas):
    pdf.titre_section(10)
    glob, cible = ev["global"], ev["cible"]
    ecart = S.ecart_affiche(cible, glob["score"])
    nom = profil.get("nom") or "L'entreprise"
    pdf.paragraphe(f"Le diagnostic situe {nom} au niveau **{glob['libelle']}** ({fmt(glob['score'])} / 5), à "
                   f"{fmt(ecart)} point(s) du niveau visé {cible} ({R.NIVEAUX[cible]}).")
    for priorite, texte in ((S.PRIORITE_HAUTE, "en priorité"), (S.PRIORITE_MOYENNE, "ensuite")):
        dims = [d["nom"] for d in ev["dimensions"] if _priorite_dimension(d, cible) == priorite]
        if dims:
            pdf.paragraphe(f"Dimensions à renforcer {texte} : {', '.join(dims)}.")
    nb = S.synthese_feuille_de_route(route)
    if nb["total"]:
        pdf.paragraphe(f"La feuille de route comprend {nb['total']} action(s) : {nb['court']} à court terme, "
                       f"{nb['moyen']} à moyen terme et {nb['long']} à long terme. Les actions à lancer en premier "
                       "figurent dans la synthèse.")
    pdf.paragraphe("Ce rapport est une aide à la décision établie à partir de réponses déclaratives ; il ne remplace "
                   "pas un audit." + (f" Les résultats sont simulés (cas fictif {cas})." if cas else ""),
                   taille=9, couleur=TEXTE_2)
    pdf.encadre(f"**Réévaluation.** {R.TEXTE_REEVALUATION}", fond=ACCENT_CLAIR, couleur=ACCENT)


def generer_rapport(ev, route, etapes, profil, cas=None, jour=None) -> bytes:
    """Construit le rapport PDF complet et renvoie son contenu."""
    jour = jour or dt.date.today()
    reponses = {q["id"]: q["niveau"] for q in ev["questions"]}
    pdf = Rapport(profil.get("nom") or "")
    _couverture(pdf, ev, route, profil, cas, jour)
    _synthese(pdf, ev, route, profil, cas)
    _profil(pdf, profil, ev, jour)
    _methodologie(pdf)
    _dimensions(pdf, ev)
    _resultats_globaux(pdf, ev, route)
    pdf.add_page()
    _analyse_dimensions(pdf, ev, reponses)
    _ecarts(pdf, ev)
    pdf.add_page()
    _recommandations(pdf, ev, etapes)
    _feuille_de_route(pdf, route)
    _conclusion(pdf, ev, route, profil, cas)
    return bytes(pdf.output())
