"""Graphique radar des cinq dimensions : version interactive (écran 04) et image (rapport PDF)."""

import io
from pathlib import Path

import plotly.graph_objects as go

ACCENT = "#004225"
GRIS = "#9AA1AC"
TEXTE = "#14243A"
BORDURE = "#E8EAF0"
POLICES = Path(__file__).parent / "assets" / "fonts"


def _donnees(ev):
    noms = [d["nom_court"] for d in ev["dimensions"]]
    actuel = [d["score_affiche"] for d in ev["dimensions"]]
    cible = [ev["cible"]] * len(noms)
    return noms, actuel, cible


def figure_radar(ev) -> go.Figure:
    """Radar interactif : situation actuelle et niveau cible."""
    noms, actuel, cible = _donnees(ev)
    boucle = lambda valeurs: valeurs + valeurs[:1]  # noqa: E731
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=boucle(cible), theta=boucle(noms), name=f"Niveau cible ({ev['cible']})", mode="lines",
        line=dict(color=GRIS, width=1.6, dash="dash"),
        hovertemplate="%{theta} : cible %{r}<extra></extra>",
    ))
    fig.add_trace(go.Scatterpolar(
        r=boucle(actuel), theta=boucle(noms), name="Situation actuelle", mode="lines+markers",
        fill="toself", fillcolor="rgba(0,66,37,0.14)", line=dict(color=ACCENT, width=2.4),
        marker=dict(size=7, color=ACCENT),
        hovertemplate="%{theta} : %{r:.1f} / 5<extra></extra>",
    ))
    fig.update_layout(
        separators=", ",
        font=dict(family="Space Grotesk, sans-serif", color=TEXTE, size=13),
        polar=dict(
            bgcolor="#FFFFFF",
            radialaxis=dict(range=[0, 5], tickvals=[1, 2, 3, 4, 5], gridcolor=BORDURE, linecolor=BORDURE,
                            tickfont=dict(size=11, color=GRIS), angle=90, tickangle=90),
            angularaxis=dict(gridcolor=BORDURE, linecolor=BORDURE, tickfont=dict(size=13, color=TEXTE),
                             rotation=90, direction="clockwise"),
        ),
        paper_bgcolor="#FFFFFF",
        legend=dict(orientation="h", x=0.5, xanchor="center", y=-0.08, font=dict(size=12)),
        margin=dict(l=70, r=70, t=24, b=24),
        height=400,
    )
    return fig


def image_radar_png(ev, dpi: int = 220) -> bytes:
    """Radar en image PNG pour le rapport PDF (matplotlib, police Space Grotesk)."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    import numpy as np

    for fichier in ("SpaceGrotesk-Regular.ttf", "SpaceGrotesk-Medium.ttf"):
        font_manager.fontManager.addfont(str(POLICES / fichier))
    noms, actuel, cible = _donnees(ev)
    angles = np.linspace(0, 2 * np.pi, len(noms), endpoint=False).tolist()
    boucle = lambda valeurs: list(valeurs) + list(valeurs[:1])  # noqa: E731

    with plt.rc_context({"font.family": "Space Grotesk", "font.size": 10}):
        fig, ax = plt.subplots(figsize=(5.2, 4.6), subplot_kw={"polar": True})
        ax.set_theta_offset(np.pi / 2)
        ax.set_theta_direction(-1)
        ax.plot(boucle(angles), boucle(cible), color=GRIS, linewidth=1.3, linestyle=(0, (4, 3)),
                label=f"Niveau cible ({ev['cible']})")
        ax.plot(boucle(angles), boucle(actuel), color=ACCENT, linewidth=2.2, marker="o", markersize=4,
                label="Situation actuelle")
        ax.fill(boucle(angles), boucle(actuel), color=ACCENT, alpha=0.14)
        ax.set_ylim(0, 5)
        ax.set_yticks([1, 2, 3, 4, 5])
        ax.set_yticklabels(["1", "2", "3", "4", "5"], color=GRIS, fontsize=8)
        ax.set_xticks(angles)
        ax.set_xticklabels(noms, color=TEXTE, fontsize=10)
        ax.tick_params(axis="x", pad=14)
        ax.set_rlabel_position(36)
        ax.grid(color=BORDURE, linewidth=0.8)
        ax.spines["polar"].set_color(BORDURE)
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=2, frameon=False, fontsize=9)
        fig.tight_layout()
        tampon = io.BytesIO()
        fig.savefig(tampon, format="png", dpi=dpi, facecolor="white")
        plt.close(fig)
    return tampon.getvalue()

