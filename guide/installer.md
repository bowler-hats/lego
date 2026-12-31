# Installer le service et le tenir à jour

[Tout le mode d'emploi](README.md)

Il faut une machine avec Docker, allumée en permanence si l'on veut les prix du jour et les alertes.

## Installer

1. Télécharger `docker-compose.yml` et `env.example`, joints à la dernière [version](https://github.com/bowler-hats/lego/releases), dans un même dossier. Copier `env.example` en `.env`.
2. Créer un compte. La commande demande un nom et un mot de passe (10 caractères au moins), et rend une ligne `nom=empreinte` :

   ```sh
   docker run --rm -it ghcr.io/bowler-hats/lego python -m app.motdepasse
   ```

   La coller dans `.env`, après `UTILISATEURS=`. Plusieurs comptes se séparent par « ; ».
3. Démarrer, puis ouvrir `http://127.0.0.1:8080` :

   ```sh
   docker compose up -d
   ```

S'il ne démarre pas, `docker compose logs` nomme le réglage qui manque. Après huit mots de passe faux en 15 minutes, l'accès est bloqué 15 minutes.

Tous les réglages sont dans `.env`, chacun avec son explication. Seules les lignes actives sont obligatoires ; les autres montrent la valeur de départ.

## L'ouvrir depuis un autre appareil

Au départ, le Carnet ne répond qu'à la machine qui le porte. Sur le réseau de la maison : `ADRESSE_ECOUTE=<adresse de la machine>` ; le port se change par `PORT_HOTE`.

Sur Internet : seulement derrière un reverse proxy en HTTPS (le serveur placé devant, qui chiffre la connexion), car le Carnet répond en HTTP simple. `AUTH_DESACTIVEE=1` ne se met que si ce serveur demande déjà un mot de passe.

## Donner des droits

| Réglage | Effet |
|---|---|
| `ACHATS_MASQUES_POUR=bob` | bob ne voit pas les sets achetés |
| `ADMINS=alice` | alice peut [corriger le type de briques](chercher.md#corriger-le-type-de-briques) |

## Mettre à jour

| Le compose employé | Prendre une nouvelle version | Revenir en arrière |
|---|---|---|
| joint à une version | le remplacer par celui de la nouvelle, puis `docker compose up -d` | remettre celui de l'ancienne |
| celui de la branche `deploy`, suivie par un outil comme Dockhand | rien : la branche avance à chaque version | attendre une version qui annule le changement |
| `compose.yaml` du dépôt | `docker compose pull`, puis `docker compose up -d` | `IMAGE_TAG=<ancienne version>` dans `.env` |

Les deux premiers portent des images figées par leur empreinte (qui désigne une image exacte) : `IMAGE_TAG` et `SIGNAL_IMAGE_TAG` n'y ont aucun effet.

Avec le `compose.yaml` du dépôt, `IMAGE_TAG` choisit ce qu'on suit : `latest` (toutes les versions), `3` ou `3.21` (cette série), `3.21.4` (figé). Les étiquettes `latest`, `3` et `3.21` ne reculent jamais.

## Vérifier l'image

L'image `ghcr.io/bowler-hats/lego` (amd64 et arm64) porte la liste de ses composants et la preuve de son origine :

```sh
gh attestation verify oci://ghcr.io/bowler-hats/lego:X.Y.Z --repo bowler-hats/lego --signer-repo bowler-hats/.github
```

C'est le workflow partagé de l'organisation qui signe, d'où `--signer-repo`.
