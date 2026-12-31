# Recevoir les alertes sur Signal

[Tout le mode d'emploi](README.md)

Le Carnet se relie à un compte Signal existant comme le ferait Signal sur un ordinateur, et écrit dans un groupe créé pour les alertes. C'est à faire une seule fois.

Les messages partent au nom du titulaire du compte relié : son propre téléphone ne les lui signale pas. Lui ajouter un courriel dans `ALERTES`.

## Relier le compte

1. Dans `.env`, puis redémarrer (`docker compose up -d`) :

   ```sh
   COMPOSE_PROFILES=signal
   SIGNAL_NUMERO=+33…
   ```

2. Depuis un ordinateur du réseau, ouvrir un passage vers le conteneur, qui n'écoute que sur sa propre machine :

   ```sh
   ssh -L 8081:127.0.0.1:8081 <machine>
   ```

   `<machine>` est celle du Carnet. Laisser ce terminal ouvert jusqu'à la fin, puis ouvrir `http://127.0.0.1:8081/v1/qrcodelink?device_name=Carnet%20de%20briques`. Un QR code s'affiche. (8081 est le port de départ ; il se change par `PORT_SIGNAL`.)
3. Dans Signal, sur le téléphone : Réglages, Appareils reliés, « + », et scanner le QR code.
4. Créer dans Signal le groupe qui recevra les alertes, puis lire son identifiant :

   ```sh
   curl -sS http://127.0.0.1:8081/v1/groups/+33… | python3 -c 'import json,sys; [print(g["name"], g["id"], sep="  ") for g in json.load(sys.stdin)]'
   ```

   Une ligne par groupe : son nom, puis son identifiant `group.…`. S'il manque, lancer `curl -sS http://127.0.0.1:8081/v1/receive/+33…` et recommencer.
5. Mettre ce groupe dans `ALERTES`, redémarrer, puis « Envoyer un essai » dans la page Synchronisation :

   ```sh
   ALERTES=alice=signal:group.…;chloe=signal:group.…,courriel:chloe@example.com
   ```

## Si le téléphone refuse

« Appareil obsolète » : l'image de Signal est trop ancienne. Avec le `compose.yaml` du dépôt, mettre dans `SIGNAL_IMAGE_TAG` une construction récente (signal-cli 0.14.10 ou plus). Avec un `docker-compose.yml` livré, y changer l'image à la main, ou attendre la version suivante.

## L'entretenir

- Signal retire un appareil resté 30 jours sans connexion. Le conteneur se connecte toutes les 6 heures : rien à faire tant qu'il tourne.
- L'image doit suivre les changements de Signal. Elle avance avec les versions du Carnet ; un `SIGNAL_IMAGE_TAG` écrit à la main se met à jour à la main, au moins tous les trois mois.
- Les clés de l'appareil relié **donnent accès au compte Signal**. Elles sont dans un volume, un espace que Docker gère lui-même. Pour un dossier à la place, jamais dans celui des données, que le service voit :

  ```sh
  sudo mkdir -p /docker/lego/signal && sudo chown 1000:1000 /docker/lego/signal
  ```

  puis `DOSSIER_SIGNAL=/docker/lego/signal` et `DOSSIER_DONNEES=/docker/lego/donnees`.
