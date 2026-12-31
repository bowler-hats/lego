# Choisir ce qui est lu, et quand

[Tout le mode d'emploi](README.md)

## Quand

| Quoi | Quand |
|---|---|
| Catalogue des boutiques | chaque jour à 6 h |
| Prix des sets de la sélection | chaque heure, sauf [LEGO officiel](#lego-officiel) |
| Un set précis | tout de suite, par « Relire les prix » dans sa fiche |
| Tout le catalogue | tout de suite, par « Synchroniser » dans la page Synchronisation |

| Réglage | Effet |
|---|---|
| `RELEVE_HEURE=8` | lire à 8 h plutôt qu'à 6 h |
| `RELEVE_HEURES=12` | lire deux fois par jour, à 6 h et 18 h (doit diviser 24, ou en être un multiple) |
| `RELEVE_HEURE=aucune` | compter `RELEVE_HEURES` heures depuis la lecture précédente, sans heure fixe |
| `RELEVE_HEURES=0` | ne lire qu'à la demande ; coupe aussi la relecture horaire de la sélection, la lecture des fiches LEGO officiel et la vérification des photos et des tests |

Une lecture manquée, machine éteinte par exemple, est rattrapée une minute après le démarrage.

## Quelles boutiques

| Nom dans `SOURCES` | Boutique | Au départ |
|---|---|---|
| `kbs` | KBS | lue |
| `bausteinreich` | Bausteinreich | lue |
| `mouldkingcorp` | boutique officielle Mould King | lue |
| `bricksvalue` | BricksValue : LEGO officiel, offres des revendeurs français | **éteinte** |

`SOURCES` remplace la liste : y écrire toutes celles qu'on veut, séparées par des virgules. Une boutique en échec n'arrête pas les autres.

## LEGO officiel

Tant que BricksValue est éteint, 12 sets LEGO.com sont affichés avec leur prix du 19/11/2026, jamais relu. Allumé, il est relu après chaque publication de BricksValue, une fois par jour.

Les conditions de BricksValue interdisent la lecture automatique sans leur accord écrit. L'obtenir d'abord, puis : `SOURCES=kbs,bausteinreich,mouldkingcorp,bricksvalue`. L'accord donné à ce projet le 20/11/2026, pour un usage non commercial et raisonnable, est à redemander pour une autre installation.

## Occasion

Le service relève aussi des prix d'occasion de LEGO officiel. **La page ne les affiche pas encore** : ils sont seulement dans les données (`/api/fiche`, « occasion »). Deux boutiques sont lues sans rien régler ; BrickLink et eBay demandent des clés, expliquées dans `.env`. Détail : [Occasion](../docs/boutiques-et-marques.md#occasion).

## Corriger une erreur du catalogue

Un nom, un thème ou une dimension faux, deux sets à réunir : [ouvrir un ticket](https://github.com/bowler-hats/lego/issues). La correction s'écrit dans `data/corrections.json` et vaut pour tous à la version suivante.
