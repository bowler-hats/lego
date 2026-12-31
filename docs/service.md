# Le service, partie par partie

Pour qui lit ou modifie le code. Pour s'en servir ou l'installer : [mode d'emploi](../guide/README.md).

| Partie | Où |
|---|---|
| Lire les catalogues, regrouper, chercher | [Comment marche le moteur de recherche](moteur-de-recherche.md) |
| Rythme, surveillance, alertes, débit, fichiers | cette page |
| Boutiques, occasion, qualité des briques | [Boutiques et marques](boutiques-et-marques.md) |
| Photos des sets, logos des marques | [Photos et logos](photos-et-logos.md) |
| Ce qui vient d'un script, d'un LLM ou de la main | [Mécanique ou LLM](mecanique-et-llm.md) |

## Rythme

| Quand | Ce que fait le service |
|---|---|
| Chaque jour, à 6 h par défaut | relit les catalogues des boutiques |
| Chaque jour, sans heure fixe | relève les tests et les boutiques d'occasion ; copie la sélection ; relit les prix LEGO après chaque mise à jour de BricksValue, s'il est allumé |
| Chaque heure | relit les prix de la sélection, puis envoie les alertes ; vérifie un lot de photos |
| Chaque semaine | relit les pages de livraison, les informations et les collections des boutiques, et BrickLink si ses clés sont posées |
| Chaque mois | récupère les logos des marques |
| À la demande | relance une source, relit les prix d'une fiche |

`RELEVE_HEURE` change l'heure du passage quotidien. `RELEVE_HEURES=12` en fait deux par jour, à 6 h et 18 h ([autres réglages](../guide/catalogue.md)).

## Surveillance

Docker ne prévient personne quand un conteneur va mal. Le service le fait donc lui-même, par les canaux de `ALERTES_SERVICE`, quand il se dégrade et quand il se rétablit.

**Le service va mal** (`/api/sante` répond 503) dans trois cas :

- la synchronisation programmée est arrêtée ;
- toutes les sources ont échoué ;
- aucune source n'a réussi depuis deux fois l'intervalle entre deux passages, soit deux jours par défaut.

**Il signale aussi, une fois chacun :**

| Signe | Seuil | Cause probable |
|---|---|---|
| Une source lit moins de sets ou de dimensions | moins de 70 % de la médiane de ses cinq passages précédents | la boutique a changé ses pages |
| Un champ est moins souvent lu à la source | 5 points de moins que la médiane des deux à cinq passages précédents | une règle de lecture ne marche plus |
| Beaucoup de fiches LEGO sont en erreur | plus d'une sur cinq, dès 20 fiches lues | site indisponible ou modifié |
| Un montant de livraison a disparu de la page de la boutique | dès le constat | port à relever de nouveau |

- **Champs suivis** : thème, type de briques, dimensions, avis, port et délai, si au moins 20 sets sont en vente et 10 concernés. L'univers est compté sans être surveillé.
- **Où le voir** : la vue Synchronisation, et `/api/synchro` : `baisses` pour les signaux, `completude` pour le compte par champ.
- **Port de KBS** : lu sur sa ligne « France », il se met à jour seul et le changement est signalé. Un montant invraisemblable est signalé sans être appliqué.
- **Copie de la sélection** : une par jour, gardée 14 jours dans `sauvegardes/`.

## Alertes sur la sélection

Chaque heure, le service compare chaque produit suivi à son dernier état connu, et envoie un seul message par compte.

| Ce qui alerte | Ce qui n'alerte pas |
|---|---|
| baisse de 2 € et de 2 % au moins, port compris | une baisse plus petite |
| rupture, retour en vente, passage en précommande, retrait annoncé | un produit marqué « Acheté » |
| offre moins chère ailleurs | un produit absent du catalogue, au prix saisi à la main |

- **Canaux** (`ALERTES`) : courriel, par le serveur SMTP du `.env`, ou Signal. Un envoi Signal en échec n'empêche pas les autres.
- **Essai** : la vue Synchronisation montre les canaux du compte et envoie un message d'essai.
- **Signal** passe par le conteneur [signal-cli-rest-api](https://github.com/bbernhard/signal-cli-rest-api), isolé : il ne peut ni modifier son système, ni obtenir de droits.

## Débit vers les sites

Les requêtes passent par `app/lien.py`, qui ménage chaque site. Seules exceptions : BrickLink et eBay, interrogés par leur accès officiel (`app/sources/occasion.py`).

| Règle | Valeur |
|---|---|
| Entre deux requêtes vers un même site | 1 seconde au moins |
| Serveurs de photos | 0,3 à 0,5 seconde |
| Le site répond « trop de requêtes » (429) | pause de la durée qu'il demande, entre 1 minute et 1 heure ; sinon 10 minutes |
| Il recommence | pause doublée, jusqu'à 1 heure |

**Les boutiques Shopify** (la plateforme de KBS, Bausteinreich et Mould King officiel) **comptent pour un seul site**, car Shopify juge l'adresse du service pour toutes à la fois : une pause de l'une vaut pour toutes. Son serveur de photos est à part.

Les sites en pause se lisent dans `/api/synchro` (`sites_en_pause`).

**Quand on ajoute un produit par son adresse**, le service refuse toute adresse du réseau local, et tout port autre que 80 ou 443.

## Fichiers de données

Dans le dossier monté sur `/donnees` :

| Fichier | Contenu |
|---|---|
| `selection.json`, `sauvegardes/` | la sélection et ses copies : **à sauvegarder** |
| `corrections_locales.json` | types de briques choisis par un administrateur : **à sauvegarder** |
| `historique_prix.json` | un prix par offre et par jour, 120 jours : **à sauvegarder**, il ne se refait pas |
| `sources/<source>.json`, `synchro.json` | l'index de chaque source, le journal des passages |
| `boutiques_lues.json`, `collections.json`, `occasion.json` | boutiques, collections, prix d'occasion |
| `photos.json`, `photos/`, `logos/` | photos vérifiées, copies des photos, logos |
| `dimensions_<source>.json`, `reference_lego.json`, `pages/` | copies de travail |
| `livraison_lue.json`, `surveillance.json`, `alertes.json`, `tests_vus.json` | derniers ports lus, messages déjà envoyés, tests déjà vus |
