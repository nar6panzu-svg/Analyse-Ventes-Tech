# 📊 Tableau de Bord Intuitif & Analyse Prédictive des Ventes Tech

L'objectif de ce projet est de transformer des données de ventes brutes d'une chaîne de magasins high-tech au Royaume-Uni (21 573 transactions) en un outil d'aide à la décision interactif et prédictif. 

Ce projet valide un cycle complet de Data Science : de l'exploration initiale à la mise en production d'une application web analytique, en passant par la modélisation statistique.

---

## 🗺️ Architecture du Projet (Les 4 Phases)

1. **Phase 1 — Exploration Descriptive :** Analyse globale de la santé financière (Calcul du Volume, du Chiffre d'Affaires total de 14.5M et de la valeur moyenne des paniers).
2. **Phase 2 — Analyse de la Performance :** Segmentation croisée par Enseigne et par Catégorie de produits pour identifier la distribution relative (%) des revenus.
3. **Phase 3 — Modélisation Prédictive :** Implémentation d'un modèle de Régression Linéaire pour isoler la tendance macroéconomique et anticiper les ventes du mois suivant.
4. **Phase 4 — Déploiement UI/UX :** Création d'une application web interactive avec filtres dynamiques pour permettre aux décideurs de piloter l'activité à la souris.

---

## 💡 Clés de Lecture & Insights Business

L'analyse des données a permis de lever le voile sur deux réalités économiques majeures :
* **Le Paradoxe des Enseignes :** Bien que l'enseigne *Computech* domine largement en valeur absolue (9,9M de CA contre 4,5M pour *MicroWorld*), les structures de ventes sont radicalement différentes. *Computech* possède un profil diversifié et stable (porté par les PC à 18.5%).
* **La Vulnérabilité de MicroWorld :** L'analyse en pourcentages relatifs a révélé une dépendance critique : **les cartes mémoires représentent à elles seules près de 27% du chiffre d'affaires de MicroWorld**. Une crise sur ce composant menacerait la survie de cette enseigne.
* **Dynamique de Croissance :** Le modèle de machine learning montre une croissance stable avec une pente positive de **+144 673** unités financières par mois, permettant de projeter de solides performances à court terme.

---

## 🛠️ Technologies Utilisées

* **Langage :** Python
* **Manipulation de Données :** Pandas
* **Modélisation Statistique :** Scikit-Learn (Linear Regression)
* **Visualisation :** Matplotlib / Plotly
* **Interface Applicative :** Streamlit

---

## 🚀 Comment lancer l'application en local ?

Pour exécuter ce tableau de bord sur votre machine :

1. **Cloner le projet :**
   ```bash
   git clone <lien-de-votre-depot-github>
   cd Projet_Ventes