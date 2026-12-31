# Mécanique ou LLM : qui fait quoi

**Le service n'appelle aucun LLM** (modèle de langage, comme Claude ou ChatGPT). Il calcule tout par script : mêmes données lues, même résultat. Des LLM ont seulement préparé, à l'avance, une partie des données qu'il applique.

![Une fois, en novembre 2026, un LLM a préparé des fichiers du dossier data : photos, avis, listes de mots. Chaque jour, sans aucun LLM, les scripts du service lisent les boutiques, appliquent ces fichiers et préparent la page. Une personne y ajoute sa sélection et ses corrections.](images/origine.svg)

| Origine | Quand | Ce que ça vaut |
|---|---|---|
| **Script** | en continu | ce que valent la source lue et la règle ; les règles sont essayées à chaque changement |
| **LLM** (Claude, une fois Perplexity) | une fois, à une date donnée | des erreurs sont possibles ; contrôlé par échantillon |
| **Une personne** | quand c'est décidé | fait foi tant que ce n'est pas revu |

Un essai du dépôt échoue si un fichier de `data/` n'est pas classé ici.

## Fait par script

| Quoi | Où c'est expliqué |
|---|---|
| Catalogues, prix, stock, historique des prix | [moteur de recherche](moteur-de-recherche.md) |
| Regroupement des offres, thèmes, briques, dimensions, traduction des noms allemands | [moteur de recherche](moteur-de-recherche.md#2-assembler) |
| Liens de tests : le titre cite la marque et le numéro (93 liens contrôlés à la main, 1 erreur) | [moteur de recherche](moteur-de-recherche.md#ajouter-les-tests) |
| Informations des boutiques, offres d'occasion, vote sur la qualité d'une marque | [boutiques et marques](boutiques-et-marques.md) |
| Photos et logos | [photos et logos](photos-et-logos.md) |
| Alertes, surveillance, champs qui manquent | [service](service.md) |

Le bouton « Rechercher des tests sur le web » ouvre DuckDuckGo dans le navigateur ; le service n'y est pour rien.

## Préparé par un LLM

### Ce qui juge un set ou une marque

| Donnée | Fichier | Date | Contrôle |
|---|---|---|---|
| Briques Technic ou classiques, lues sur les photos de 833 sets | `data/types_photos.json` | 21/11/2026 | 84 sets relus par un second modèle ; 110 cas litigieux revus de près, 17 changés |
| Briques des sets ambigus | `data/corrections.json`, en partie | 20 et 21/11/2026 | cas nets seulement ; le reste attend un administrateur |
| 360 constats sur les briques de 20 marques | `data/qualite.json` | 21/11/2026 | lien et date de chaque source ; 64 constats Reddit relus : 51 confirmés, 12 corrigés, 1 retiré |
| Avis sur 32 sets, et leurs tests | `data/catalogue.json` | 19/11/2026 | « Déconseillé » seulement si un testeur le dit |
| Nom, thème, pièces, taille et prix LEGO des 34 sets choisis | `data/catalogue.json` | 19/11/2026 | un prix lu par le service remplace celui-ci |

**Les règles qui devinent les briques** ont été mesurées contre les photos : 581 justes, 22 fausses, 163 sans réponse.

### Ce qui décrit une boutique ou une marque

| Donnée | Fichier | Date | Contrôle |
|---|---|---|---|
| Fiabilité, délai, douane et remarques de chaque boutique | `BOUTIQUES`, dans `web/index.html` | 19 et 20/11/2026 | jamais remis à jour ; le relevé du service les remplacera |
| Spécialité et remarques de chaque marque | `MARQUES`, dans `web/index.html` | 19 au 21/11/2026 | les taux de défauts cités ne sont pas remis à jour |
| Adresses où lire chaque boutique | `data/boutiques.json` | 23/11/2026 | aucune valeur : tout est lu par le service |
| Port et délai des boutiques lues | `data/sources.json` | 20/11/2026 | port vérifié chaque semaine, sauf s'il est estimé ; délai jamais remis à jour |
| Port des revendeurs LEGO | `data/livraison.json` | 20/11/2026 | port vérifié chaque semaine, sauf s'il est estimé |
| Site et logo des marques | `data/marques.json` | 19 au 21/11/2026 | logo vérifié par le service |

### Les listes de mots et de sources

| Donnée | Fichier | Date | Contrôle |
|---|---|---|---|
| Mots des thèmes et des univers | `data/themes.json` | 20 et 23/11/2026 | aucun set sans thème au 23/11/2026, une part étant devinée |
| Mots allemands traduits | `data/glossaire.json` | 20 et 23/11/2026 | ajouts relus set par set |
| Chaînes et blogs suivis | `data/tests_sources.json` | 20/11/2026 | le lien avec un set se fait par script |

Deux fichiers ne doivent rien à un LLM : `meta.json`, la date du premier relevé, et `tests_amorce.json`, l'historique des vidéos tiré par `tools/amorcer_tests.py`.

## Décidé par une personne

| Donnée | Par qui | Où |
|---|---|---|
| Briques d'un set, depuis sa fiche | un administrateur (`ADMINS`) | `corrections_locales.json`, dans le dossier de données |
| Sélection et achats | chaque compte | page Sélection |
| Réglages des alertes | l'administrateur | `.env` |

## Règles écrites dans le code, par Claude

| Règle | Mesurée sur | Où |
|---|---|---|
| Marques suivies, mots qui écartent un lot ou une pièce | les étiquettes des boutiques | `app/normalise.py` |
| Mots qui servent à lire une dimension | les descriptions du 23/11/2026 | `app/cotes.py`, `app/cotes_v320.py` |
| Paliers de prix et de taille, pays européens | choix fixes | `web/index.html` |

## Le code

Claude écrit le code, et un autre Claude le relit en contexte neuf avant chaque version. Les essais du service, l'analyse de code de GitHub et les contrôles de publication font le reste.
