import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from pathlib import Path


DATA_FILE = Path(__file__).parent / "tech_sales_data.xlsx"


@st.cache_data
def load_data() -> pd.DataFrame:
    df = pd.read_excel(DATA_FILE)
    df = df.copy()
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
    df["Month"] = pd.to_datetime(df["Month"], errors="coerce")
    if "Store" in df.columns:
        df["Store"] = df["Store"].astype(str).str.strip()
    return df.dropna(subset=["Sales", "Month"]).reset_index(drop=True)


@st.cache_data
def compute_metrics(df: pd.DataFrame):
    ca_par_categorie = (
        df.groupby("Category", dropna=False)["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    ca_mensuel = (
        df.groupby("Month", dropna=False)["Sales"]
        .sum()
        .sort_index()
    )

    total_ca = float(df["Sales"].sum())
    dernier_mois = ca_mensuel.iloc[-1] if len(ca_mensuel) > 0 else 0.0
    mois_precedent = ca_mensuel.iloc[-2] if len(ca_mensuel) > 1 else 0.0
    evolution_vs_precedent = dernier_mois - mois_precedent
    evolution_pct = (
        (evolution_vs_precedent / mois_precedent) * 100
        if mois_precedent != 0
        else 0.0
    )

    x = np.arange(len(ca_mensuel))
    y = ca_mensuel.values
    pente, ordonnee = np.polyfit(x, y, 1) if len(ca_mensuel) >= 2 else (0.0, 0.0)

    mois_suivant = ca_mensuel.index[-1] + pd.DateOffset(months=1) if len(ca_mensuel) > 0 else pd.Timestamp.today().to_period("M").to_timestamp()
    prediction = pente * len(ca_mensuel) + ordonnee

    return (
        ca_par_categorie,
        ca_mensuel,
        pente,
        ordonnee,
        mois_suivant,
        prediction,
        total_ca,
        evolution_vs_precedent,
        evolution_pct,
    )


def plot_ca_par_categorie(ca_par_categorie: pd.Series) -> None:
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.bar(ca_par_categorie.index, ca_par_categorie.values, color="#4C6EF5", edgecolor="white", linewidth=1)
    ax.set_title("Chiffre d'affaires par catégorie ($)", fontsize=13, fontweight="bold")
    ax.set_ylabel("CA ($)", fontsize=11)
    ax.tick_params(axis="x", rotation=30)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    fig.tight_layout()
    st.pyplot(fig)


def plot_evolution_mensuelle(ca_mensuel: pd.Series, prediction: float, mois_suivant, pente: float, ordonnee: float) -> None:
    x = np.arange(len(ca_mensuel))
    x_full = np.arange(len(ca_mensuel) + 1)
    y_hist = ca_mensuel.values
    y_tendance = pente * x_full + ordonnee

    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.plot(x, y_hist, marker="o", linewidth=2, color="#2F80ED", label="Ventes réelles")
    ax.plot(x_full, y_tendance, linestyle="--", color="#F2994A", linewidth=2, label="Tendance linéaire")
    ax.plot(len(ca_mensuel), prediction, marker="D", linestyle="--", color="#EB5757", linewidth=2, label="Prédiction")
    ax.set_title("Évolution mensuelle des ventes ($)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Mois", fontsize=11)
    ax.set_ylabel("CA ($)", fontsize=11)
    ax.set_xticks(x_full)
    ax.set_xticklabels([m.strftime("%b %Y") for m in list(ca_mensuel.index) + [mois_suivant]], rotation=30)
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.legend(frameon=True)
    fig.tight_layout()
    st.pyplot(fig)


def main() -> None:
    st.set_page_config(page_title="Tableau de Bord des Ventes Tech", layout="wide")
    st.title("Tableau de Bord des Ventes Tech")
    st.caption("Analyse de la performance et prévision des ventes technologiques. Unité monétaire : $")

    df = load_data()

    st.sidebar.header("Filtres")
    stores = sorted(df["Store"].dropna().astype(str).unique().tolist()) if "Store" in df.columns else []
    selected_store = st.sidebar.selectbox("Magasin", ["Tous"] + stores, index=0)

    filtered_df = df if selected_store == "Tous" else df[df["Store"] == selected_store]

    (
        ca_par_categorie,
        ca_mensuel,
        pente,
        ordonnee,
        mois_suivant,
        prediction,
        total_ca,
        evolution_vs_precedent,
        evolution_pct,
    ) = compute_metrics(filtered_df)

    st.subheader("Résumé du magasin sélectionné")
    tendance = "à la hausse" if pente > 0 else "à la baisse" if pente < 0 else "stable"
    metric_cols = st.columns(3)

    with metric_cols[0]:
        st.container(border=True).metric(
            "CA total",
            f"${total_ca:,.0f}",
            help="Chiffre d'affaires cumulé sur la période affichée",
        )

    with metric_cols[1]:
        st.container(border=True).metric(
            "Évolution vs mois précédent",
            f"{evolution_vs_precedent:+,.0f} $",
            f"{evolution_pct:+.1f}%",
        )

    with metric_cols[2]:
        st.container(border=True).metric(
            "Tendance",
            tendance.capitalize(),
            help="Tendance estimée par régression linéaire sur les ventes mensuelles",
        )

    chart_cols = st.columns(2)
    with chart_cols[0]:
        st.subheader("Chiffre d'affaires par catégorie")
        plot_ca_par_categorie(ca_par_categorie)
    with chart_cols[1]:
        st.subheader("Évolution mensuelle des ventes")
        plot_evolution_mensuelle(ca_mensuel, prediction, mois_suivant, pente, ordonnee)

    st.subheader("Prévision du mois prochain")
    st.info(
        f"Le modèle de tendance indique une évolution {tendance}. "
        f"Pour le mois de {mois_suivant.strftime('%B %Y')}, le chiffre d'affaires prédit est "
        f"{prediction:,.2f} $ ."
    )


if __name__ == "__main__":
    main()
