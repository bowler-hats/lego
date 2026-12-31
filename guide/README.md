# Mode d'emploi

Le Carnet a quatre pages : Recherche, Sélection, Boutiques, Marques. Le service en ajoute une, Synchronisation (bouton en haut à droite). Une question sans réponse ici : [ouvrir un ticket](https://github.com/bowler-hats/lego/issues).

## S'en servir

| But | Où |
|---|---|
| [Trouver un set et juger son prix](chercher.md) | page Recherche |
| [Tenir une liste de cadeaux, seul ou à plusieurs](selection.md) | page Sélection |
| [Savoir si une marque ou une boutique est fiable](marques-et-boutiques.md) | pages Marques et Boutiques |

## Faire tourner le service

| But | Où |
|---|---|
| [L'installer, ajouter un compte, le mettre à jour](installer.md) | fichier `.env` |
| [Choisir ce qui est lu, et quand](catalogue.md) | fichier `.env` |
| [Recevoir des alertes de prix](alertes.md) | fichier `.env` |
| [Recevoir les alertes sur Signal](signal.md) | fichier `.env`, une fois |
| [Voir s'il va bien, sauvegarder](surveiller.md) | page Synchronisation |

## Du début à la fin

```mermaid
flowchart LR
  A[Chercher<br/>un set] --> B[Ajouter :<br/>Idée] --> C[En parler :<br/>Retenu] --> D[Attendre<br/>l'alerte] --> E[Commander :<br/>Acheté]
```

Alice cherche une voiture pour l'anniversaire de Bob : thème « Voitures », prix maximum 150 €. Elle ajoute deux sets, qui arrivent dans la Sélection comme « Idée ». Sa sœur, qui a son propre compte, en passe un à « Retenu ». Dix jours plus tard, un message dit que le prix a baissé de 12 €. Alice le commande, choisit « Acheté », et le set disparaît de la liste. Bob, dont le compte est de ceux à qui les achats sont cachés, ne le voit plus une fois acheté ; [avant, il le voit comme tout le monde](selection.md#garder-la-surprise).
