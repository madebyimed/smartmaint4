"""Graphique radar et exports (CSV, rapport HTML imprimable) de SmartMaint 4.0."""

import datetime as dt
import html

import pandas as pd
import plotly.graph_objects as go

import referentiel as R
import scoring as S

# Couleurs : palette de référence (série 1) et encres neutres pour le cadre.
BLEU = "#257de0"
GRIS_CIBLE = "#666666"
ENCRE = "#191919"
ENCRE_SECONDAIRE = "#666666"
GRILLE = "#e7e7e7"
AXE = "#c2c2c2"
POLICE = "system-ui, -apple-system, 'Segoe UI', sans-serif"

CONFIG_GRAPHIQUE = {
    "displaylogo": False,
    "modeBarButtons": [["toImage"]],
    "toImageButtonOptions": {"format": "png", "filename": "smartmaint_radar", "scale": 2},
}


# ---------------------------------------------------------------------------
# Graphique
# ---------------------------------------------------------------------------

def figure_radar(evaluation: dict) -> go.Figure:
    """Radar du score actuel par dimension, comparé au niveau cible."""
    dims = evaluation["dimensions"]
    cible = evaluation["cible"]
    axes = [d["nom_court"] for d in dims]
    axes_fermes = axes + axes[:1]
    scores = [d["score_affiche"] for d in dims]
    infos = [[S.format_fr(d["score"]), d["libelle"], d["nom"]] for d in dims]

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=[cible] * len(axes_fermes),
        theta=axes_fermes,
        mode="lines",
        name=f"Niveau cible ({cible} — {R.NIVEAUX[cible]})",
        line={"color": GRIS_CIBLE, "width": 2, "dash": "dash"},
        hovertemplate=f"Niveau cible : {cible}<extra></extra>",
    ))
    fig.add_trace(go.Scatterpolar(
        r=scores + scores[:1],
        theta=axes_fermes,
        mode="lines+markers",
        name="Score actuel",
        line={"color": BLEU, "width": 2},
        marker={"size": 9, "color": BLEU, "line": {"color": "#ffffff", "width": 2}},
        fill="toself",
        fillcolor="rgba(37, 125, 224, 0.12)",
        customdata=infos + infos[:1],
        hovertemplate="<b>%{customdata[2]}</b><br>Score : %{customdata[0]} / 5"
                      "<br>Niveau : %{customdata[1]}<extra></extra>",
    ))
    fig.update_layout(
        polar={
            "bgcolor": "#ffffff",
            "radialaxis": {
                # Graduations entre les axes Organisation et Processus, à l'écart des points.
                "range": [0, 5], "tickvals": [1, 2, 3, 4, 5], "angle": 54, "tickangle": 0,
                "gridcolor": GRILLE, "linecolor": AXE,
                "tickfont": {"color": ENCRE_SECONDAIRE, "size": 11},
            },
            "angularaxis": {
                "rotation": 90, "direction": "clockwise",
                "gridcolor": GRILLE, "linecolor": AXE,
                "tickfont": {"color": ENCRE, "size": 13},
            },
        },
        paper_bgcolor="#ffffff",
        font={"family": POLICE, "color": ENCRE},
        showlegend=True,
        legend={"orientation": "h", "x": 0.5, "xanchor": "center", "y": -0.08,
                "font": {"color": ENCRE_SECONDAIRE, "size": 12}},
        margin={"l": 70, "r": 70, "t": 30, "b": 50},
        height=440,
        hoverlabel={"bgcolor": "#ffffff", "font": {"family": POLICE, "color": ENCRE}},
    )
    return fig


def radar_svg(evaluation: dict) -> str:
    """Radar statique en SVG pour le rapport : autonome, imprimable, lisible hors ligne."""
    import math

    dims = evaluation["dimensions"]
    cible = evaluation["cible"]
    largeur, hauteur, cx, cy, rayon = 560, 420, 280, 205, 150
    n = len(dims)

    def point(i, valeur):
        angle = -math.pi / 2 + 2 * math.pi * i / n  # départ en haut, sens horaire
        r = rayon * valeur / 5
        return cx + r * math.cos(angle), cy + r * math.sin(angle)

    def polygone(valeurs):
        return " ".join(f"{x:.1f},{y:.1f}" for x, y in (point(i, v) for i, v in enumerate(valeurs)))

    e = html.escape
    svg = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {largeur} {hauteur}' width='{largeur}' "
           f"height='{hauteur}' role='img' aria-label='Radar des scores par dimension' "
           f"style='font-family:{POLICE};max-width:100%;height:auto'>"]
    for niveau in range(1, 6):  # grille
        svg.append(f"<polygon points='{polygone([niveau] * n)}' fill='none' stroke='{GRILLE}' stroke-width='1'/>")
    for i in range(n):  # rayons
        x, y = point(i, 5)
        svg.append(f"<line x1='{cx}' y1='{cy}' x2='{x:.1f}' y2='{y:.1f}' stroke='{GRILLE}' stroke-width='1'/>")
    for niveau in range(1, 6):  # graduations, entre les deux premiers axes
        x0, y0 = point(0, niveau)
        x1, y1 = point(1, niveau)
        svg.append(f"<text x='{(x0 + x1) / 2:.1f}' y='{(y0 + y1) / 2:.1f}' font-size='10' "
                   f"fill='{ENCRE_SECONDAIRE}' text-anchor='middle'>{niveau}</text>")
    svg.append(f"<polygon points='{polygone([cible] * n)}' fill='none' stroke='{GRIS_CIBLE}' "
               "stroke-width='2' stroke-dasharray='6 5'/>")
    scores = [d["score_affiche"] for d in dims]
    svg.append(f"<polygon points='{polygone(scores)}' fill='rgba(37,125,224,0.12)' stroke='{BLEU}' "
               "stroke-width='2'/>")
    for i, s in enumerate(scores):
        x, y = point(i, s)
        svg.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='4.5' fill='{BLEU}' stroke='#ffffff' stroke-width='2'/>")
    for i, d in enumerate(dims):  # libellés directs : dimension et score
        x, y = point(i, 5.75)
        ancre = "middle" if abs(x - cx) < 10 else ("start" if x > cx else "end")
        svg.append(f"<text x='{x:.1f}' y='{y:.1f}' font-size='13' fill='{ENCRE}' text-anchor='{ancre}'>"
                   f"{e(d['nom_court'])} <tspan fill='{ENCRE_SECONDAIRE}'>({S.format_fr(d['score'])})</tspan>"
                   "</text>")
    ly = hauteur - 22  # légende
    svg.append(f"<line x1='120' y1='{ly}' x2='150' y2='{ly}' stroke='{GRIS_CIBLE}' stroke-width='2' "
               "stroke-dasharray='6 5'/>")
    svg.append(f"<text x='158' y='{ly + 4}' font-size='12' fill='{ENCRE_SECONDAIRE}'>"
               f"Niveau cible ({cible} — {e(R.NIVEAUX[cible])})</text>")
    svg.append(f"<line x1='340' y1='{ly}' x2='370' y2='{ly}' stroke='{BLEU}' stroke-width='2'/>")
    svg.append(f"<circle cx='355' cy='{ly}' r='4.5' fill='{BLEU}' stroke='#ffffff' stroke-width='2'/>")
    svg.append(f"<text x='378' y='{ly + 4}' font-size='12' fill='{ENCRE_SECONDAIRE}'>Score actuel</text>")
    svg.append("</svg>")
    return "".join(svg)


# ---------------------------------------------------------------------------
# Tableaux (partagés par l'interface et les exports)
# ---------------------------------------------------------------------------

def tableau_dimensions(evaluation: dict) -> pd.DataFrame:
    return pd.DataFrame([{
        "Dimension": d["nom"],
        "Score (/5)": S.format_fr(d["score"]),
        "Niveau": f"{d['niveau']} — {d['libelle']}",
        "Écart à la cible": S.format_fr(max(0.0, d["ecart"])),
    } for d in evaluation["dimensions"]])


def tableau_questions(evaluation: dict) -> pd.DataFrame:
    return pd.DataFrame([{
        "Question": f"{q['id']} — {q['titre']}",
        "Dimension": q["dimension"],
        "Niveau actuel": f"{q['niveau']} — {q['libelle']}",
        "Cible": q["cible"],
        "Écart": max(0, q["ecart"]),
        "Priorité": q["priorite"],
    } for q in evaluation["questions"]])


def tableau_feuille_de_route(route: dict) -> pd.DataFrame:
    lignes = []
    for h, actions in route.items():
        for e in actions:
            lignes.append({
                "Horizon": R.HORIZONS[h],
                "À lancer en premier": "Oui" if e["a_lancer_en_premier"] else "",
                "Action": e["action"],
                "Question": f"{e['question_id']} — {e['titre']}",
                "Dimension": e["dimension"],
                "Passage": f"{e['de']} → {e['vers']}",
                "Priorité": e["priorite"],
                "Source": e["source"],
            })
    return pd.DataFrame(lignes, columns=["Horizon", "À lancer en premier", "Action", "Question",
                                         "Dimension", "Passage", "Priorité", "Source"])


# ---------------------------------------------------------------------------
# Exports CSV (séparateur « ; » et virgule décimale, lisibles dans Excel en français)
# ---------------------------------------------------------------------------

def csv_resultats(evaluation: dict) -> bytes:
    scores_dim = {d["id"]: S.format_fr(d["score"]) for d in evaluation["dimensions"]}
    df = pd.DataFrame([{
        "Dimension": q["dimension"],
        "Score de la dimension": scores_dim[q["dimension_id"]],
        "Question": q["id"],
        "Intitulé": q["titre"],
        "Niveau actuel": q["niveau"],
        "Libellé du niveau": q["libelle"],
        "Situation décrite": q["descripteur"],
        "Niveau cible": q["cible"],
        "Écart": max(0, q["ecart"]),
        "Priorité": q["priorite"],
    } for q in evaluation["questions"]])
    return df.to_csv(sep=";", index=False).encode("utf-8-sig")


def csv_feuille_de_route(route: dict) -> bytes:
    return tableau_feuille_de_route(route).to_csv(sep=";", index=False).encode("utf-8-sig")


# ---------------------------------------------------------------------------
# Rapport HTML imprimable
# ---------------------------------------------------------------------------

_CSS = """
body { font-family: system-ui, -apple-system, 'Segoe UI', sans-serif; color: #191919;
       max-width: 960px; margin: 32px auto; padding: 0 24px; line-height: 1.45; }
h1 { font-size: 26px; margin-bottom: 4px; }
h2 { font-size: 19px; margin-top: 32px; border-bottom: 1px solid #e7e7e7; padding-bottom: 4px; }
h3 { font-size: 16px; margin-top: 20px; }
.sous-titre { color: #666666; margin-top: 0; }
.encadre { background: #f4f8fd; border-left: 4px solid #257de0; padding: 10px 14px; margin: 16px 0; }
.simule { background: #fff6e5; border-left: 4px solid #f2a600; padding: 10px 14px; margin: 16px 0; }
.chiffres { display: flex; gap: 16px; flex-wrap: wrap; margin: 16px 0; }
.chiffre { border: 1px solid #e7e7e7; border-radius: 8px; padding: 10px 16px; min-width: 170px; }
.chiffre .libelle { color: #666666; font-size: 13px; }
.chiffre .valeur { font-size: 24px; font-weight: 600; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 16px; font-size: 13px; }
th, td { border: 1px solid #e7e7e7; padding: 6px 8px; text-align: left; vertical-align: top; }
th { background: #f6f6f6; }
tr { page-break-inside: avoid; }
.petit { color: #666666; font-size: 12px; }
@media print { body { margin: 0 auto; } h2 { page-break-after: avoid; } .graphique { page-break-inside: avoid; } }
"""


def _table_html(df: pd.DataFrame) -> str:
    return df.to_html(index=False, escape=True, border=0)


def rapport_html(evaluation: dict, route: dict, profil: dict, cas_fictif: str | None = None,
                 date: dt.date | None = None) -> str:
    """Rapport autonome, à ouvrir dans un navigateur puis à imprimer en PDF si besoin."""
    date = date or dt.date.today()
    e = html.escape
    nom = profil.get("nom") or "Entreprise non renseignée"
    secteur = profil.get("secteur") or "non renseigné"
    taille = profil.get("taille") or "non renseignée"
    glob = evaluation["global"]
    cible = evaluation["cible"]
    n = S.synthese_feuille_de_route(route)

    radar = radar_svg(evaluation)

    parties = [
        "<!DOCTYPE html><html lang='fr'><head><meta charset='utf-8'>",
        f"<title>SmartMaint 4.0 — Rapport d'évaluation — {e(nom)}</title>",
        f"<style>{_CSS}</style></head><body>",
        "<h1>SmartMaint 4.0 — Rapport d'évaluation</h1>",
        f"<p class='sous-titre'>{e(R.SOUS_TITRE)}</p>",
        f"<p><b>Entreprise :</b> {e(nom)} · <b>Secteur :</b> {e(secteur)} · <b>Taille :</b> {e(taille)}<br>",
        f"<b>Date :</b> {date.strftime('%d/%m/%Y')} · <b>Niveau cible :</b> {cible} — {e(R.NIVEAUX[cible])}</p>",
    ]
    if cas_fictif:
        parties.append(f"<div class='simule'><b>Cas fictif {e(cas_fictif)} — résultats simulés.</b> "
                       "Cette entreprise est inventée pour la démonstration.</div>")
    parties += [
        f"<div class='encadre'>{e(R.AVERTISSEMENT)}</div>",
        "<h2>1. Synthèse</h2>",
        "<div class='chiffres'>",
        f"<div class='chiffre'><div class='libelle'>Score global de préparation</div>"
        f"<div class='valeur'>{S.format_fr(glob['score'])} / 5</div></div>",
        f"<div class='chiffre'><div class='libelle'>Niveau global</div>"
        f"<div class='valeur'>{e(glob['libelle'])}</div></div>",
        f"<div class='chiffre'><div class='libelle'>Actions recommandées</div>"
        f"<div class='valeur'>{n['total']}</div></div>",
        "</div>",
        f"<div class='graphique'>{radar}</div>",
        _table_html(tableau_dimensions(evaluation)),
        "<h2>2. Résultats par question et écarts</h2>",
        _table_html(tableau_questions(evaluation)),
        "<h2>3. Feuille de route</h2>",
        f"<p>{n['total']} actions : {n['court']} à court terme, {n['moyen']} à moyen terme, "
        f"{n['long']} à long terme. Les actions marquées « Oui » sont à lancer en premier.</p>",
    ]
    for h, actions in route.items():
        parties.append(f"<h3>{e(R.HORIZONS[h])} — {len(actions)} action(s)</h3>")
        if actions:
            df = tableau_feuille_de_route({h: actions}).drop(columns=["Horizon"])
            parties.append(_table_html(df))
        else:
            parties.append("<p class='petit'>Aucune action à cet horizon.</p>")
    parties += [
        f"<div class='encadre'><b>Amélioration continue.</b> {e(R.AMELIORATION_CONTINUE)}</div>",
        "<h2>4. Méthode</h2>",
        f"<p>{e(R.FORMULATION_CADRE)}</p>",
        "<p>Score d'une dimension : moyenne de ses trois questions (1 à 5). Score global : moyenne des "
        "cinq dimensions, à pondération égale (choix de conception du démonstrateur, non prescrit par le "
        "modèle d'origine). Niveau : score arrondi à une décimale, puis à l'entier le plus proche. "
        "Priorité : haute si l'écart à la cible est d'au moins 2 niveaux, moyenne s'il est de 1.</p>",
        "<p><b>Limites :</b> " + " ".join(e(x) for x in R.LIMITES) + "</p>",
        "<h2>Références</h2><ul class='petit'>",
    ]
    parties += [f"<li>{e(ref['apa'])}</li>" for ref in R.REFERENCES]
    parties.append("</ul></body></html>")
    return "\n".join(parties)
