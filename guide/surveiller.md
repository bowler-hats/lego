# Voir si le service va bien, et sauvegarder

[Tout le mode d'emploi](README.md)

La page Synchronisation (bouton en haut à droite) montre la dernière lecture : l'avancement, puis une ligne par boutique.

| Résultat | Quoi faire |
|---|---|
| Lue | rien |
| Échec | « Relancer les échecs » ; si cela dure, la boutique a peut-être changé son site : [ouvrir un ticket](https://github.com/bowler-hats/lego/issues) |
| Jamais lue | « Synchroniser » |

« Historique » garde les lectures passées.

## Être prévenu

Docker ne dit rien quand un conteneur va mal. Le service prévient lui-même, par les mêmes canaux que [les alertes de prix](alertes.md), sans nom de compte :

```sh
ALERTES_SERVICE=courriel:admin@example.com
```

| Message | Sens |
|---|---|
| Dégradé | la lecture programmée est arrêtée, toutes les boutiques ont échoué, ou aucune n'a réussi depuis deux périodes |
| Rétabli | c'est revenu |
| Points à vérifier | une boutique donne nettement moins de sets ou de dimensions que d'habitude, des fiches LEGO officiel sont en erreur, ou un prix de livraison a changé sur le site d'une boutique |

Chaque point n'est envoyé qu'une fois et s'affiche aussi dans la page. Les seuils : [Surveillance](../docs/service.md#surveillance). Pour un outil de surveillance, l'adresse `/api/sante` répond par l'erreur 503 quand le service est dégradé.

## Sauvegarder

Tout est dans le dossier `DOSSIER_DONNEES` (`./donnees` au départ). Trois fichiers ne se retrouvent pas ailleurs : la sélection (`selection.json`), l'historique des prix (`historique_prix.json`) et les corrections faites depuis les fiches (`corrections_locales.json`). Le reste se relit sur les sites.

Le service garde 14 copies de la sélection, une par jour, dans `sauvegardes/`. Elles sont sur le même disque : copier le dossier ailleurs pour se protéger d'une panne.

## Remettre une ancienne sélection

```sh
docker compose stop carnet-briques
sudo cp donnees/sauvegardes/selection-2026-12-24.json donnees/selection.json
docker compose start carnet-briques
```

Remplacer `donnees` par votre `DOSSIER_DONNEES` s'il a été changé, et la date par une de celles du dossier.
