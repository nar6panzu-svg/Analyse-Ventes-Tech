"""
Phase 2 - Analyse de la performance des ventes (tech_sales_data).
"""

import sys
from pathlib import Path

import pandas as pd

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

FICHIER_DONNEES = Path(__file__).parent / "tech_sales_data.xlsx"


def main() -> None:
    df = pd.read_excel(FICHIER_DONNEES)
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")

    print("=" * 60)
    print("PHASE 2 — ANALYSE DE LA PERFORMANCE")
    print("=" * 60)

    ca_par_enseigne = (
        df.groupby("Store", dropna=False)["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n1. Chiffre d'affaires total par enseigne (Store) :")
    for enseigne, ca in ca_par_enseigne.items():
        print(f"   - {enseigne} : {ca:,.2f}".replace(",", " "))

    ca_par_categorie = (
        df.groupby("Category", dropna=False)["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n2. Chiffre d'affaires total par catégorie (du plus au moins rentable) :")
    for categorie, ca in ca_par_categorie.items():
        print(f"   - {categorie} : {ca:,.2f}".replace(",", " "))

    ca_croise = (
        df.groupby(["Store", "Category"], dropna=False)["Sales"]
        .sum()
        .reset_index()
    )
    ca_croise["Part (%)"] = (
        ca_croise["Sales"] / ca_croise.groupby("Store")["Sales"].transform("sum") * 100
    )

    print("\n3. Part de chaque catégorie dans le CA de l'enseigne (%) :")
    for enseigne in ca_par_enseigne.index:
        lignes = ca_croise[ca_croise["Store"] == enseigne].sort_values(
            "Part (%)", ascending=False
        )
        print(f"\n   {enseigne} (CA total : {ca_par_enseigne[enseigne]:,.2f}) :".replace(",", " "))
        for _, ligne in lignes.iterrows():
            categorie = ligne["Category"]
            part = ligne["Part (%)"]
            print(f"      - {categorie} : {part:.2f} %")


if __name__ == "__main__":
    main()
