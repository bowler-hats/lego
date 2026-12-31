# Recevoir des alertes de prix

[Tout le mode d'emploi](README.md)

Le service regarde chaque heure les sets de la sélection et envoie un message quand quelque chose change. Un seul message par compte, même pour plusieurs sets.

| Il prévient de | Quand |
|---|---|
| Baisse de prix | au moins 2 € et 2 %, port compris |
| Offre moins chère ailleurs | même écart |
| Rupture, retour en vente, retrait annoncé | dès qu'il le voit |

Un set « Acheté », ou au prix saisi à la main, n'envoie rien. Tous les comptes de `ALERTES` reçoivent les mêmes alertes : ne pas y mettre [la personne à surprendre](selection.md#garder-la-surprise). Le premier passage sert de point de départ : il n'envoie rien.

## Par courriel

Dans `.env` :

```sh
ALERTES=alice=courriel:alice@example.com
SMTP_HOTE=smtp.example.com
SMTP_UTILISATEUR=carnet@example.com
SMTP_MOT_DE_PASSE=…
ADRESSE_PUBLIQUE=https://carnet.example.com
```

`SMTP_*` décrit la boîte qui envoie. Sans autre réglage, la connexion est chiffrée sur le port 465 ; pour le port 587, `SMTP_PORT=587` et `SMTP_SECURITE=starttls`. `ADRESSE_PUBLIQUE` sert au lien mis dans le message.

## Par Signal

Une mise en place, une fois : [recevoir les alertes sur Signal](signal.md).

## À plusieurs

Les comptes se séparent par « ; », les canaux d'un compte par « , » :

```sh
ALERTES=alice=signal:group.abc;chloe=signal:group.abc,courriel:chloe@example.com
```

Deux comptes dans le même groupe Signal : chaque message n'y arrive qu'une fois.

## Essayer

Redémarrer (`docker compose up -d`), se connecter, page Synchronisation, « Envoyer un essai ». Si un canal n'a pas ses réglages, le service refuse de démarrer et nomme ce qui manque dans son journal.

Être prévenu quand le service lui-même va mal : [Voir s'il va bien](surveiller.md#être-prévenu).
