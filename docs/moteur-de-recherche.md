# Comment marche le moteur de recherche

Pour qui veut comprendre ou modifier le moteur. Pour s'en servir : [Trouver un set et juger son prix](../guide/chercher.md).

![Exemple inventé. Trois boutiques vendent le même set Mould King sous les numéros MK13191, 13191 et 13191S. Même marque et même numéro : le service en fait un seul set, dit que ses briques sont Technic, son thème Voitures et sa taille 62 cm, puis retient KBS à 144,90 € port compris, alors que Bausteinreich affichait le prix le plus bas sans le port. La recherche se fait ensuite dans le navigateur.](images/moteur.svg)

*Exemple inventé, calculé avec les règles et les frais de port du service.*

## 1. Lire

| Source | Ce qu'elle apporte | Quand |
|---|---|---|
| KBS, Bausteinreich, Mould King officiel | sets des marques alternatives : nom, prix, stock, photos | chaque jour ; les sets de la sélection, chaque heure |
| BricksValue et Rebrickable, éteints au départ | sets LEGO de 500 pièces et plus, et leur prix chez les revendeurs français | BricksValue après chaque mise à jour du site, Rebrickable chaque jour |
| Liste tenue à la main | 34 sets choisis, dont 12 LEGO au prix du 19/11/2026 | jamais relue ; une offre lue la remplace |
| De BrickPlaats, Brickland | LEGO d'occasion | chaque jour ; [pas encore montré dans la page](boutiques-et-marques.md#occasion) |

- **Une boutique en panne n'arrête pas les autres** : ses offres précédentes restent affichées.
- **Une page qui n'a pas changé n'est pas retéléchargée.**
- **BricksValue** demande [son accord écrit](../guide/catalogue.md#lego-officiel). Ses fiches sont lues une par une, étalées sur six heures environ, la sélection d'abord. Seuls les sets d'adultes (16 ans et plus, ou 2000 pièces et plus) sont relus.
- **D'autres sites ont été étudiés** : [lesquels, et ce qui bloque](sources-etudiees.md).

## 2. Assembler

### Garder les vrais sets

Un produit entre dans le catalogue s'il est d'une [marque connue](../app/normalise.py) et compte au moins 500 pièces (ou coûte au moins 50 € quand le nombre de pièces manque). Lots, pièces détachées, éclairages et vitrines sont écartés.

### Regrouper les offres

Même marque et même numéro : c'est le même set. Les lettres ajoutées par une boutique (MK devant, S derrière) ne comptent pas. Si le nombre de pièces diffère de plus de 10 %, ce sont deux versions du set, gardées à part.

### Classer

Ce qu'une personne a choisi l'emporte sur ce qui est lu, et ce qui est lu sur ce qui est deviné.

| | Choisi | Sinon, relevé | Sinon, deviné |
|---|---|---|---|
| **Briques** | par un administrateur, ou dans les corrections | sur les photos du set | d'après les sets de la même série, puis les mots de la boutique |
| **Thème** | dans les corrections, ou dans la liste tenue à la main | dans le nom, les étiquettes de la boutique ou Rebrickable | d'après la licence, la série, puis la marque |
| **Taille** | dans les corrections, ou dans la liste tenue à la main | chez la boutique | d'après les sets déjà mesurés |

- **Une série**, c'est la marque et les deux premiers chiffres : « Mould King 13… ». Quand 9 de ses sets sur 10 ont les mêmes briques, les autres sont supposés pareils (il faut au moins 10 sets sûrs).
- **Ce qui est deviné n'est pas toujours signalé.** La page montre un thème deviné comme les autres ; elle ne montre pas une taille devinée.
- **L'univers** (Star Wars, Harry Potter…) est relevé à part du thème. La page ne l'affiche pas encore.
- **Les mots des thèmes** servent aussi à la recherche : « voiture » trouve « Car », « bateau » trouve « Schiff ».
- **Un nom seulement en allemand** est traduit mot à mot ; l'original reste cherchable.

### Comparer les prix

Une offre en vente passe avant une précommande, puis la moins chère port compris l'emporte. Quand le port est inconnu, il compte pour 7 € dans ce classement, et la page écrit « hors port ».

Chaque offre garde un prix par jour, pendant 120 jours. C'est ce qui permet de dire « plus bas relevé » ou de signaler [une remise douteuse](../guide/chercher.md#lire-le-prix).

### Ajouter les tests

Dix chaînes et blogs sont suivis chaque jour. Un article ou une vidéo est rattaché à un set quand son titre cite la marque et le numéro ; le service donne le lien, sans juger. Les avis « Favorable » ou « Mitigé » viennent de la liste tenue à la main.

## 3. Chercher

Les boutiques ne sont pas interrogées pendant qu'on tape : ce serait lent, et pénible pour elles. Le navigateur a déjà tout le catalogue.

Ouvrir une fiche demande au service les autres photos, les tests et la courbe des prix. Seul son bouton « Relire les prix » interroge les boutiques en direct.

## Où changer quoi

| Pour changer | Fichier |
|---|---|
| une boutique lue, son port par défaut | `data/sources.json` |
| le port des revendeurs LEGO | `data/livraison.json` |
| un set mal nommé, mal classé, mal regroupé | `data/corrections.json` |
| la liste tenue à la main | `data/catalogue.json` |
| les briques relevées sur les photos | `data/types_photos.json` |
| les thèmes, les univers et leurs mots | `data/themes.json` |
| la traduction des noms allemands | `data/glossaire.json` |
| les chaînes et blogs suivis | `data/tests_sources.json` |
| la lecture des boutiques, celle de LEGO | `app/sources/shopify.py`, `app/sources/lego.py` |
| les règles de tri et de regroupement | `app/normalise.py`, `app/index.py` |
| le rythme des lectures | `app/synchro.py` |

Chaque seuil est expliqué dans le code, à côté de la règle. Les autres parties du service (photos, alertes, surveillance) : [Le service, partie par partie](service.md).
