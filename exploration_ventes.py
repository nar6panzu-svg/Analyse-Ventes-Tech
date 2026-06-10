"""
Phase 1 - Exploration descriptive des ventes (tech_sales_data).
"""

import sys
from pathlib import Path

import pandas as pd

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

FICHIER_DONNEES = Path(__file__).parent / "tech_sales_data.xlsx"


def main() -> None:
    df = pd.read_excel(FICHIER_DONNEES)
    ventes = pd.to_numeric(df["Sales"], errors="coerce")

    print("=" * 60)
    print("PHASE 1 — EXPLORATION DESCRIPTIVE")
    print("=" * 60)

    print(f"\n1. Nombre total de transactions : {len(df):,}".replace(",", " "))

    categories = sorted(df["Category"].dropna().unique())
    enseignes = sorted(df["Store"].dropna().unique())

    print("\n2. Catégories de produits uniques :")
    for categorie in categories:
        print(f"   - {categorie}")

    print("\n   Enseignes (Store) uniques :")
    for enseigne in enseignes:
        print(f"   - {enseigne}")

    chiffre_affaires = ventes.sum()
    vente_moyenne = ventes.mean()

    print(f"\n3. Chiffre d'affaires total (Sales) : {chiffre_affaires:,.2f}".replace(",", " "))
    print(f"   Vente moyenne : {vente_moyenne:,.2f}".replace(",", " "))


if __name__ == "__main__":
    main()
