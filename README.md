# Carnet de briques

**Chercher un set de briques pour adultes, LEGO officiel ou marques alternatives, et suivre son prix jusqu'à l'achat.**

![La recherche : filtres à gauche, un set par ligne avec sa taille, ses avis et son prix port compris](guide/images/recherche.png)

## Pourquoi

Les sets pour adultes se vendent dans beaucoup de boutiques, sous des marques souvent mal connues (Mould King, Reobrix, CaDA, JIE STAR, Cobi…). Le Carnet les réunit dans une seule liste, avec le prix port compris, et dit ce que valent la marque et la boutique. Ce qu'il apporte face aux sites existants : [comparaison](docs/comparison-existing.md) (en anglais, mesurée le 23/11/2026).

## Ce qu'il fait

- [Chercher un set](guide/chercher.md) par thème, marque, type de briques, prix et taille, et voir l'historique de ses prix.
- [Tenir une sélection de cadeaux](guide/selection.md) à plusieurs, achats masqués aux comptes choisis.
- [Juger une marque ou une boutique](guide/marques-et-boutiques.md) avant de commander.
- [Être prévenu](guide/alertes.md) d'une baisse de prix, d'une rupture ou d'un retour en vente, par courriel ou Signal.

## Installer ou ouvrir

Le plus simple, sans rien installer : la **page autonome**, un fichier HTML joint à chaque [version](../../releases), à ouvrir dans un navigateur.

| | Page autonome | Service |
|---|---|---|
| Forme | un fichier HTML | un programme qui tourne en permanence, dans Docker |
| Catalogue | 34 sets choisis, prix du 19/11/2026 | tous les sets des boutiques lues (environ 700, ou 900 avec le LEGO officiel), prix relus chaque jour |
| Sélection | gardée dans le navigateur | partagée entre les comptes |
| Alertes | non | courriel ou Signal |

### Service

Avec Docker, prendre `docker-compose.yml` et `env.example` joints à la dernière [version](../../releases), copier l'exemple en `.env`, y mettre [au moins un compte](guide/installer.md#installer), puis :

```sh
docker compose up -d
```

Le Carnet répond sur `http://127.0.0.1:8080`, depuis la machine elle-même. L'ouvrir ailleurs, et tous les réglages : [installer le service](guide/installer.md). Relier Signal : [recevoir les alertes sur Signal](guide/signal.md).

**Mises à jour** : reprendre le fichier `docker-compose.yml` de la nouvelle version ; [autres façons](guide/installer.md#mettre-à-jour).

## À savoir

- Le service lit les sites des boutiques, une requête par seconde au plus vers chacun.
- Les photos s'affichent depuis le site qui les publie : votre navigateur les y demande. Ce dépôt n'en contient aucune ; le service en garde une copie pour ses seuls comptes.
- Le LEGO officiel n'est lu chez BricksValue [qu'avec leur accord écrit](guide/catalogue.md#lego-officiel) ; cette source est éteinte au départ, et 12 sets LEGO gardent alors leur prix du 19/11/2026.
- Prix et disponibilités sont à vérifier sur le site avant d'acheter.

## Comment c'est fait

Python 3.15, bibliothèque standard seule : `app/` (le service), `web/` (la page), `data/` (boutiques, marques, thèmes, corrections). Essais : `python -m unittest discover -s tests -t .`

- [Le service, partie par partie](docs/service.md) · [Comment marche le moteur de recherche](docs/moteur-de-recherche.md) · [Ce qui vient d'un script, ce qui vient d'un modèle de langue](docs/mecanique-et-llm.md)
- [Développer et publier](docs/developper.md)

## Aller plus loin

[Mode d'emploi](guide/README.md), rangé par ce qu'on veut faire.

Ce qui a changé à chaque version : [versions](../../releases). Annuaire du monde de la brique : [awesome-lego](https://github.com/bowler-hats/awesome-lego).

[Contributions](https://github.com/bowler-hats/.github/blob/main/CONTRIBUTING.md) · [Problèmes de sécurité](SECURITY.md) · Licence [AGPL-3.0](LICENSE) : une version modifiée offerte en service doit publier son code ; les photos appartiennent à leurs sources · Polices : [SIL Open Font License 1.1](web/polices/LICENCES.txt)
