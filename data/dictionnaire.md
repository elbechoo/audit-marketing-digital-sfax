# Dictionnaire des données

Fichier : `audit_sfax_anonymise.csv`, une ligne par commerce (50 lignes).

| Colonne | Description |
|---|---|
| `ref` | Référence anonyme : préfixe du secteur (CAF, BEA, SPO, DEN, VET) et numéro |
| `secteur` | Café / Restaurant, Beauté / Coiffure, Salle de sport, Clinique / Dentiste, Boutique de vêtements |
| `score` | Score sur 100 = nombre de critères remplis × 5 |
| `niveau` | Faible (moins de 40), Moyen (40 à 65), Fort (70 et plus) |

Les 20 colonnes suivantes valent 1 si le critère est rempli, 0 sinon.

| Canal | Colonne | Critère rempli si… |
|---|---|---|
| Fiche Google | `GBP existe` | la fiche Google est revendiquée par le commerce |
| | `GBP complet` | horaires, téléphone et catégorie sont renseignés |
| | `10+ photos` | la fiche a au moins 10 photos du propriétaire |
| | `Note ≥ 4,2` | la note moyenne est de 4,2 ou plus |
| | `50+ avis` | la fiche a au moins 50 avis |
| | `Répond aux avis` | le commerce répond à ses avis récents |
| Instagram | `Instagram existe` | un compte Instagram actif existe |
| | `Bio + CTA` | la bio donne un moyen de contact (WhatsApp, téléphone, lien) |
| | `Post < 14 j` | le dernier post a moins de 14 jours |
| | `4+ posts / 30 j` | au moins 4 posts sur les 30 derniers jours |
| | `Reels` | le compte publie des reels |
| | `Commentaires` | les posts récents reçoivent des commentaires |
| Facebook | `Page FB active` | la page a publié dans les 30 derniers jours |
| | `Bouton WhatsApp / Msg` | la page a un bouton WhatsApp ou Message |
| Site web | `Site web` | le commerce a son propre site |
| | `Site mobile OK` | le site s'affiche correctement sur mobile |
| | `PageSpeed ≥ 50` | score PageSpeed Insights mobile de 50 ou plus |
| | `CTA visible` | un bouton d'action (réserver, appeler, commander) est visible à l'accueil |
| Publicité et offre | `Pubs actives` | au moins une publicité active dans la Bibliothèque publicitaire Meta |
| | `Offre claire` | un prix, un pack ou une promotion datée est affiché |

Un compte introuvable compte comme absent (0).
