# Boutiques et marques

Pour qui lit ou modifie le code : ce que le service sait d'une boutique, des offres d'occasion et de la qualité d'une marque. Pour lire ces pages dans l'application : [Marques et boutiques](../guide/marques-et-boutiques.md).

## Boutiques

`data/boutiques.json` dit qui est chaque boutique et où lire ses informations. Il ne contient aucune valeur : tout est relu chaque semaine.

**La page Boutiques ne montre pas encore ce relevé** : elle affiche un tableau écrit les 19 et 20/11/2026 ([détail](mecanique-et-llm.md#ce-qui-décrit-une-boutique-ou-une-marque)). Le relevé se lit dans `/api/boutiques`.

| Lu où | Ce qu'on y prend |
|---|---|
| `meta.json` des boutiques Shopify | pays, devise, livraison en France |
| Trusted Shops | note et nombre d'avis vérifiés sur 12 mois |
| Page d'accueil | avis affichés par la boutique, TVA comprise ou non |
| Page de livraison | port, seuil de gratuité et délai vers la France |
| Mentions légales, hors Shopify | pays, d'après le numéro de TVA, sinon le code postal |

- **Calculé par des règles**, écrites en tête de `app/boutiques.py` : douane, boîte d'origine, fiabilité de 0 à 3, et délai quand il n'est pas lu.
- **`/api/boutiques`** donne pour chaque champ son origine (lu, écrit, estimé, règle), sa source et sa date, et liste ce qui manque.
- **Une boutique protégée contre les robots** est essayée quand même ; la cause exacte de l'échec est gardée.

Relevé du 23/11/2026, depuis un centre de données : 2 boutiques complètes sur 16, 7 à qui ne manquent que les avis ou le port, 6 bloquées. À refaire depuis le serveur.

## Occasion

Offres d'occasion des sets LEGO officiels du catalogue. La page ne les montre pas encore : `/api/fiche` les donne (champ `occasion`).

| Source | Ce qu'elle donne | Quand | Clés |
|---|---|---|---|
| De BrickPlaats (Pays-Bas) | sets d'occasion et leur état | chaque jour | aucune |
| Brickland (France) | sets reconditionnés, boîte et notice | chaque jour | aucune |
| BrickLink | annonces en cours et ventes des six derniers mois, en Europe | chaque semaine | `BRICKLINK_*` |
| eBay France | annonces à prix fixe livrables en France | à l'ouverture d'une fiche | `EBAY_APP_ID`, `EBAY_CERT_ID` |

- **Durée de vie** : une offre de De BrickPlaats ou de Brickland relevée il y a plus de deux jours n'est plus servie ; une annonce eBay, six heures au plus, comme le demande sa licence.
- **Écartés** : notices, planches d'autocollants et minifigurines vendues sous le numéro d'un set.
- **Port vers la France** : ni De BrickPlaats ni Brickland ne le publient.
- **BrickLink et eBay n'ont jamais été appelés en vrai**, faute de clés au 23/11/2026. Pour essayer, dans le conteneur : `python -m app.sources.occasion essai 10294`.

Mesure du 23/11/2026 : 32 des 321 sets LEGO pour adultes ont au moins une annonce.

## Où acheter une marque

Les collections de chaque boutique (`/collections.json`) sont relues tous les 7 jours, ou le lendemain d'un échec. La page Marques en tire ses liens : la collection de la marque qui a le plus de produits, sinon le site de la boutique.

## Qualité des briques

`data/qualite.json` contient les constats de sources indépendantes : tests, forums, avis d'acheteurs. Chacun porte son critère, son lien, sa date et le rang de sa source. Ils datent du 21/11/2026 ; le service ne les relit pas.

`app/qualite.py` en tire un verdict par vote :

| Règle | Détail |
|---|---|
| Pour ou contre | pour : jugée proche du LEGO officiel ; contre : nettement en retrait |
| Un site, une voix | la majorité de ses jugements sur le serrage, les teintes et la finition, depuis 2023 |
| Un même auteur sous deux adresses | compte une fois |
| Ne votent pas | sites à égalité, pages commerciales, sources liées à la marque ou à un revendeur |
| Comptés à part | défauts précis, comme une pièce rayée |

| Verdict | Quand |
|---|---|
| Favorable | aucun site contre |
| Défavorable | aucun site pour |
| Partagé | des sites des deux côtés |
| Un seul site | une seule voix |
| Peu de sources | aucune voix |
| Référence | LEGO officiel, fixé d'avance |
