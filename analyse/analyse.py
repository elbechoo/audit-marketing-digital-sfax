"""Analyse de l'audit marketing digital de 50 commerces de Sfax.

Lit data/audit_sfax_anonymise.csv, calcule les indicateurs du rapport
et produit les graphiques du dossier figures/.

Utilisation :  python analyse/analyse.py
Dépendances :  pandas, matplotlib
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "audit_sfax_anonymise.csv"
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

# Palette du projet
BLEU, OCRE, ENCRE, CHAUX, GRIS = "#1E40C8", "#F2A43A", "#1A1714", "#F6F3EC", "#8A8478"

# Polices facultatives : Sofia Sans si elle est installée, sinon la police par défaut
for f in (ROOT / "analyse" / "fonts").glob("*.ttf"):
    font_manager.fontManager.addfont(str(f))
FAMILLE = "Sofia Sans" if any("Sofia Sans" == f.name for f in font_manager.fontManager.ttflist) else None
TITRE = "Sofia Sans Extra Condensed" if any(f.name == "Sofia Sans Extra Condensed" for f in font_manager.fontManager.ttflist) else FAMILLE

plt.rcParams.update({
    "font.family": FAMILLE or plt.rcParams["font.family"],
    "font.size": 12,
    "axes.edgecolor": ENCRE,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.facecolor": CHAUX,
    "axes.facecolor": CHAUX,
    "savefig.facecolor": CHAUX,
})

CANAUX = {
    "Fiche Google": ["GBP existe", "GBP complet", "10+ photos", "Note ≥ 4,2", "50+ avis", "Répond aux avis"],
    "Instagram": ["Instagram existe", "Bio + CTA", "Post < 14 j", "4+ posts / 30 j", "Reels", "Commentaires"],
    "Facebook": ["Page FB active", "Bouton WhatsApp / Msg"],
    "Site web": ["Site web", "Site mobile OK", "PageSpeed ≥ 50", "CTA visible"],
    "Publicité et offre": ["Pubs actives", "Offre claire"],
}
SECTEURS = {
    "Beauté / Coiffure": "Beauté et coiffure",
    "Café / Restaurant": "Cafés et restaurants",
    "Salle de sport": "Salles de sport",
    "Clinique / Dentiste": "Dentistes",
    "Boutique de vêtements": "Boutiques de vêtements",
}


def titre(ax, texte, sous_titre=None):
    ax.set_title(texte, loc="left", fontsize=24, color=ENCRE, pad=28,
                 fontfamily=TITRE or None, fontweight="bold")
    if sous_titre:
        ax.text(0, 1.02, sous_titre, transform=ax.transAxes, fontsize=11, color=GRIS)


def source(fig):
    fig.text(0.01, 0.01, "Audit de 50 commerces de Sfax, 11 et 12 décembre 2026 · 20 critères publics · Hachem Zenati",
             fontsize=9, color=GRIS)


def main():
    df = pd.read_csv(DATA)
    criteres = [c for cols in CANAUX.values() for c in cols]
    assert (df[criteres].sum(axis=1) * 5 == df["score"]).all(), "score incohérent"

    resume = {
        "Commerces audités": len(df),
        "Score moyen /100": round(df["score"].mean(), 1),
        "Niveau fort (≥ 70)": int((df["score"] >= 70).sum()),
        "Niveau moyen (40 à 65)": int(df["score"].between(40, 65).sum()),
        "Niveau faible (< 40)": int((df["score"] < 40).sum()),
    }

    # 1. Remplissage par canal
    canal = pd.Series({k: df[v].values.mean() * 100 for k, v in CANAUX.items()}).sort_values()
    fig, ax = plt.subplots(figsize=(10, 5.6))
    couleurs = [OCRE if v < 30 else BLEU for v in canal.values]
    ax.barh(canal.index, canal.values, color=couleurs, height=0.6)
    for i, v in enumerate(canal.values):
        ax.text(v + 1, i, f"{v:.0f} %", va="center", fontsize=13, fontweight="bold", color=ENCRE)
    ax.set_xlim(0, 100)
    ax.set_xlabel("Part des critères remplis (%)")
    titre(ax, "Présents sur les réseaux, absents sur le web", "Part moyenne des critères remplis, par canal")
    source(fig)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIG / "01_canaux.png", dpi=160)
    plt.close(fig)

    # 2. Score moyen par secteur
    sect = df.groupby("secteur")["score"].mean().rename(index=SECTEURS).sort_values()
    fig, ax = plt.subplots(figsize=(10, 5.6))
    ax.barh(sect.index, sect.values, color=[OCRE if v < 45 else BLEU for v in sect.values], height=0.6)
    for i, v in enumerate(sect.values):
        ax.text(v + 1, i, f"{v:.1f}".replace(".", ",").replace(",0", ""), va="center", fontsize=13, fontweight="bold")
    ax.axvline(df["score"].mean(), color=ENCRE, lw=1, ls="--")
    ax.text(df["score"].mean() + 0.8, 0, "moyenne 48,1", fontsize=10, color=ENCRE)
    ax.set_xlim(0, 100)
    ax.set_xlabel("Score moyen sur 100")
    titre(ax, "La beauté mène, les boutiques ferment la marche", "Score moyen par secteur (10 commerces par secteur)")
    source(fig)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIG / "02_secteurs.png", dpi=160)
    plt.close(fig)

    # 3. Distribution des scores
    fig, ax = plt.subplots(figsize=(10, 5.6))
    bins = range(0, 105, 5)
    n, _, patches = ax.hist(df["score"], bins=bins, color=BLEU, edgecolor=CHAUX, rwidth=0.9)
    for p, left in zip(patches, bins):
        p.set_facecolor(OCRE if left < 40 else (BLEU if left < 70 else ENCRE))
    ax.set_xlabel("Score sur 100")
    ax.set_ylabel("Nombre de commerces")
    titre(ax, "16 faibles, 28 moyens, 6 forts", "Répartition des 50 scores (ocre : faible, bleu : moyen, noir : fort)")
    source(fig)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIG / "03_distribution.png", dpi=160)
    plt.close(fig)

    # 4. Critères les moins remplis
    manque = (100 - df[criteres].mean() * 100).sort_values().tail(8)
    manque.index = [i.replace("≥", "au moins").replace("CTA", "bouton d'action") for i in manque.index]
    fig, ax = plt.subplots(figsize=(10, 5.6))
    ax.barh(manque.index, manque.values, color=OCRE, height=0.6)
    for i, v in enumerate(manque.values):
        ax.text(v + 1, i, f"{v:.0f} %", va="center", fontsize=13, fontweight="bold")
    ax.set_xlim(0, 100)
    ax.set_xlabel("Part des commerces qui ne remplissent pas le critère (%)")
    titre(ax, "Les grandes lacunes", "Les 8 critères les moins remplis sur 20")
    source(fig)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIG / "04_lacunes.png", dpi=160)
    plt.close(fig)

    # 5. Carte de chaleur secteur x canal
    heat = pd.DataFrame({k: df.groupby("secteur")[v].apply(lambda x: x.values.mean() * 100) for k, v in CANAUX.items()})
    heat = heat.rename(index=SECTEURS).loc[list(SECTEURS.values())]
    fig, ax = plt.subplots(figsize=(10, 5.6))
    from matplotlib.colors import LinearSegmentedColormap
    cmap = LinearSegmentedColormap.from_list("p", ["#EDE8DC", BLEU])
    ax.imshow(heat.values, cmap=cmap, vmin=0, vmax=100, aspect="auto")
    ax.set_xticks(range(len(heat.columns)), heat.columns)
    ax.set_yticks(range(len(heat.index)), heat.index)
    for i in range(heat.shape[0]):
        for j in range(heat.shape[1]):
            v = heat.values[i, j]
            ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=13, fontweight="bold",
                    color="white" if v > 45 else ENCRE)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)
    titre(ax, "Chaque secteur a son trou", "Part des critères remplis (%), par secteur et par canal")
    source(fig)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIG / "05_secteur_canal.png", dpi=160)
    plt.close(fig)

    # Indicateurs clés
    lignes = ["# Indicateurs clés", ""]
    lignes += [f"- {k} : {v}".replace(".", ",") for k, v in resume.items()]
    lignes += ["", "## Par canal (% de critères remplis)", ""]
    lignes += [f"- {k} : {v:.0f} %" for k, v in canal.sort_values(ascending=False).items()]
    lignes += ["", "## Par secteur (score moyen /100)", ""]
    lignes += [f"- {k} : {v:.1f}".replace(".", ",") for k, v in sect.sort_values(ascending=False).items()]
    lignes += ["", "## Critères les moins remplis (% de commerces sans)", ""]
    lignes += [f"- {k} : {v:.0f} %" for k, v in manque.sort_values(ascending=False).items()]
    (ROOT / "analyse" / "indicateurs.md").write_text("\n".join(lignes) + "\n", encoding="utf-8")
    print("\n".join(lignes))


if __name__ == "__main__":
    main()
