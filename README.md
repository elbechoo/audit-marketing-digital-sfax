# Audit marketing digital : 50 commerces de Sfax

**[Tableau de bord interactif](https://elbechoo.github.io/audit-marketing-digital-sfax/)** · [Rapport complet](rapport/RAPPORT.md) · [English below](#english)

![Tableau de bord](docs/tableau-de-bord.png)

## Le projet

Les commerces de Sfax sont-ils visibles en ligne, et cette visibilité leur rapporte-t-elle des clients ? Pour répondre, j'ai audité 50 commerces (10 cafés et restaurants, 10 salons de beauté, 10 salles de sport, 10 cabinets dentaires, 10 boutiques de vêtements) sur 20 critères publics, les 11 et 12 décembre 2026.

**Résultat : 48,1/100 en moyenne.** Les commerces sont présents sur Google, Instagram et Facebook, mais 88 % n'ont pas de site, 80 % ne répondent pas à leurs avis et 92 % n'affichent aucune offre claire.

## Ce que contient le dépôt

| Dossier | Contenu |
|---|---|
| `data/` | Les 50 commerces anonymisés (référence, secteur, score, niveau, 20 critères en 0/1) et le dictionnaire des critères |
| `analyse/` | Script Python (pandas, matplotlib) qui recalcule les indicateurs et produit les graphiques |
| `figures/` | Les 5 graphiques de l'analyse |
| `index.html` | Le tableau de bord interactif, sans dépendance (filtres par secteur, tri, détail des 20 critères) |
| `powerbi/` | Le rapport Power BI au format projet (.pbip) : modèle de données, mesures DAX, deux pages |
| `rapport/` | Le rapport : méthode, résultats, lacunes, plan d'action en 30 jours |
| `carrousel/` | Le carrousel Instagram de 10 visuels qui diffuse les résultats |

## Méthode

- **Échantillon** : les commerces les plus visibles de chaque secteur sur Google Maps à Sfax.
- **Grille** : 20 critères oui/non à 5 points, répartis en 5 canaux (fiche Google 30, Instagram 30, Facebook 10, site web 20, publicité et offre 10). Voir [data/dictionnaire.md](data/dictionnaire.md).
- **Sources** : uniquement des données publiques (Google Maps, Instagram, Facebook, PageSpeed Insights mobile, Bibliothèque publicitaire Meta).
- **Contrôle** : le script vérifie que chaque score est bien la somme des critères × 5.
- **Confidentialité** : les noms des commerces ne sont pas publiés ; chaque commerce audité peut recevoir son diagnostic personnel sur demande.

## Résultats clés

![Remplissage par canal](figures/01_canaux.png)

| Indicateur | Valeur |
|---|---|
| Score moyen | 48,1/100 |
| Niveau fort / moyen / faible | 6 / 28 / 16 |
| Meilleur secteur | Beauté et coiffure, 54/100 |
| Secteur le plus en retard | Boutiques de vêtements, 39/100 |
| Sans site web | 88 % |
| Sans réponse aux avis Google | 80 % |
| Sans offre claire | 92 % |

## Rapport Power BI

![Power BI, vue d'ensemble](docs/powerbi-vue-ensemble.jpg)

Le dossier `powerbi/` contient l'audit en **Power BI**, au format projet (.pbip), lisible fichier par fichier sur GitHub.

- **Trois pages et une navigation** : une barre latérale avec des boutons de page (couleur au survol), un filtre par secteur sur chaque page.
  - **Vue d'ensemble** : quatre indicateurs clés, le remplissage par canal, le score par secteur avec la moyenne de l'audit, la répartition par niveau et les six critères les plus manqués.
  - **Canaux et critères** : une carte de chaleur des 20 critères par secteur, du bleu (la plupart le font) à l'ocre (presque personne).
  - **Classement** : le score des 50 commerces avec les seuils des niveaux, le tableau détaillé et la répartition des niveaux par secteur.
- **Infobulle** : au survol d'un secteur, une fiche affiche son score, son écart à la moyenne, son meilleur score et sa part de sites web.
- **Couleurs pilotées par des mesures** : une seule règle partout, le bleu pour ce qui va bien et l'ocre pour ce qui pose problème (canal sous 30 %, secteur sous la moyenne, critère rarement rempli).
- **Modèle** : deux tables reliées, `Commerces` et `Critères` (une ligne par commerce et par critère, obtenue en dépivotant les 20 colonnes dans Power Query). Une vingtaine de mesures DAX, dont les classements départagés (RANKX) et les couleurs conditionnelles.
- **Source** : le fichier CSV de ce dépôt, lu directement depuis GitHub.

Pour l'ouvrir : télécharger le dépôt, ouvrir `powerbi/AuditSfax.pbip` dans Power BI Desktop, puis **Actualiser** (accès anonyme au fichier public).

![Power BI, canaux et critères](docs/powerbi-detail-criteres.jpg)

![Power BI, classement](docs/powerbi-classement.jpg)

![Infobulle d'un secteur](docs/powerbi-infobulle.jpg)

## Reproduire l'analyse

```bash
pip install pandas matplotlib
python analyse/analyse.py
```

Le script régénère `figures/` et `analyse/indicateurs.md`.

## Compétences mobilisées

Collecte et structuration de données, définition d'une grille de notation, analyse exploratoire (Python, pandas), modélisation et DAX (Power BI, Power Query), visualisation de données, tableau de bord interactif (HTML, JavaScript), rédaction d'un rapport de recommandations, contenu social media.

---

<a id="english"></a>
## English

**Digital marketing audit of 50 local businesses in Sfax, Tunisia.** Each business was scored on 20 public criteria (Google Business Profile, Instagram, Facebook, website, ads and offer), 5 points each, in December 2026.

- **Average score: 48.1/100.** Only 6 businesses reach the "strong" level.
- 88 % have no website, 80 % do not reply to Google reviews, 92 % show no clear offer or price.
- Beauty salons lead (54/100); clothing stores lag (39/100).

The repository contains the anonymised dataset, a Python analysis script (pandas, matplotlib) that recomputes every figure, five charts, a Power BI project (.pbip) with a two-table model and DAX measures, a dependency-free interactive dashboard ([live](https://elbechoo.github.io/audit-marketing-digital-sfax/)), the full report (in French) with a 30-day action plan, and the 10-slide Instagram carousel used to share the results.

## Auteur

**Hachem Zenati**, licence en informatique de gestion (business intelligence), master de marketing digital, Sfax.
hechem.znetti2004@gmail.com · WhatsApp +216 92 607 261
