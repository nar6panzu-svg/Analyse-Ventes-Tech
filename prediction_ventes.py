"""
Phase 3 - IA & Prédiction des ventes (tech_sales_data).
"""

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

FICHIER_DONNEES = Path(__file__).parent / "tech_sales_data.xlsx"
GRAPHIQUE_CA_MENSUEL = Path(__file__).parent / "evolution_ca_mensuel.png"

MOIS_FR = {
    1: "janvier",
    2: "février",
    3: "mars",
    4: "avril",
    5: "mai",
    6: "juin",
    7: "juillet",
    8: "août",
    9: "septembre",
    10: "octobre",
    11: "novembre",
    12: "décembre",
}


def libelle_mois(date: pd.Timestamp) -> str:
    return f"{MOIS_FR[date.month]} {date.year}"


def afficher_graphique_ca_mensuel(
    ca_mensuel: pd.Series,
    mois_prediction: pd.Timestamp,
    ca_prediction: float,
) -> None:
    libelles = [libelle_mois(mois) for mois in ca_mensuel.index]
    libelle_prediction = libelle_mois(mois_prediction)
    libelles.append(libelle_prediction)

    valeurs_hist = ca_mensuel.values
    valeurs = list(valeurs_hist) + [ca_prediction]
    index_pic = int(np.argmax(valeurs_hist))
    index_prediction = len(valeurs) - 1

    couleur_standard = "#4472C4"
    couleur_pic = "#ED7D31"
    couleur_prediction = "#AD6447"
    couleurs = [couleur_standard] * len(valeurs)
    couleurs[index_pic] = couleur_pic
    couleurs[index_prediction] = couleur_prediction

    fig, ax = plt.subplots(figsize=(11, 6))
    barres = ax.bar(
        libelles,
        valeurs,
        width=0.45,
        color=couleurs,
        edgecolor="white",
        linewidth=0.8,
    )
    barres[index_prediction].set_hatch("///")
    barres[index_prediction].set_edgecolor("#2E7D32")
    barres[index_prediction].set_linewidth(1.5)

    for i, (barre, valeur) in enumerate(zip(barres, valeurs)):
        etiquette = f"{valeur / 1_000_000:.2f} M"
        if i == index_pic:
            etiquette += " ★"
        elif i == index_prediction:
            etiquette += " (préd.)"
        couleur_texte = "black"
        if i == index_pic:
            couleur_texte = couleur_pic
        elif i == index_prediction:
            couleur_texte = "#2E7D32"
        ax.text(
            barre.get_x() + barre.get_width() / 2,
            barre.get_height(),
            etiquette,
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
            color=couleur_texte,
        )

    ax.set_ylim(0, max(valeurs) * 1.12)

    ax.set_title(
        "Évolution mensuelle du chiffre d'affaires et prédiction",
        fontsize=14,
        fontweight="bold",
    )
    ax.set_xlabel("Mois")
    ax.set_ylabel("Chiffre d'affaires")
    ax.tick_params(axis="x", rotation=45)
    ax.yaxis.set_major_formatter(
        plt.FuncFormatter(lambda val, _: f"{val / 1_000_000:.2f} M")
    )
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.legend(
        [barres[index_pic], barres[index_prediction]],
        [
            f"Mois le plus performant : {libelles[index_pic]}",
            f"Prédiction : {libelle_prediction}",
        ],
        loc="upper right",
        framealpha=0.9,
    )
    fig.tight_layout()
    fig.savefig(GRAPHIQUE_CA_MENSUEL, dpi=150)
    plt.close(fig)


def main() -> None:
    df = pd.read_excel(FICHIER_DONNEES)
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
    df["Month"] = pd.to_datetime(df["Month"])

    ca_mensuel = (
        df.groupby("Month", dropna=False)["Sales"]
        .sum()
        .sort_index()
    )

    print("=" * 60)
    print("PHASE 3 — IA & PRÉDICTION")
    print("=" * 60)

    print("\n1. Évolution du chiffre d'affaires mois par mois :")
    for mois, ca in ca_mensuel.items():
        print(f"   - {libelle_mois(mois)} : {ca:,.2f}".replace(",", " "))

    x = np.arange(len(ca_mensuel))
    y = ca_mensuel.values
    pente, ordonnee = np.polyfit(x, y, 1)

    if pente > 0:
        tendance = "à la hausse"
    elif pente < 0:
        tendance = "à la baisse"
    else:
        tendance = "stable"

    print("\n2. Tendance générale (régression linéaire simple) :")
    print(f"   - Pente : {pente:,.2f} par mois".replace(",", " "))
    print(f"   - Interprétation : tendance {tendance}")

    mois_suivant = ca_mensuel.index[-1] + pd.DateOffset(months=1)
    x_suivant = len(ca_mensuel)
    prediction = pente * x_suivant + ordonnee

    print("\n3. Prédiction pour le mois suivant :")
    print(f"   - Mois cible : {libelle_mois(mois_suivant)}")
    print(f"   - CA prédit : {prediction:,.2f}".replace(",", " "))

    afficher_graphique_ca_mensuel(ca_mensuel, mois_suivant, prediction)
    print(f"\n   Graphique enregistré : {GRAPHIQUE_CA_MENSUEL}")


if __name__ == "__main__":
    main()
