# Tenir une liste de cadeaux

[Tout le mode d'emploi](README.md)

![La page Sélection](images/selection.png)

Chaque set choisi a un statut : **Idée**, **Retenu** ou **Acheté**. Le total en haut additionne les sets retenus, au prix du jour.

## Ajouter un set

- **Il est dans la Recherche** : « Ajouter ». Avec le service, son prix est alors suivi.
- **Il n'y est pas** : « Ajouter un produit », en bas de la page, et coller son lien. Le service lit le nom, le prix, la photo et le nombre de pièces sur la page ; la page autonome devine seulement le nom. Ce qui manque se tape. Son prix ne bouge plus : « prix saisi, non suivi ».

Cliquer sur une ligne ouvre la fiche, où l'on peut modifier ou retirer le set.

## Ce que dit la ligne

- **en baisse** ou **en hausse : … à l'ajout** : le prix a bougé depuis que le set est dans la liste.
- **moins cher ailleurs** : une autre boutique le vend moins cher.

Avec le service, les prix de la sélection sont relus toutes les heures ([sauf LEGO officiel](catalogue.md#lego-officiel)) ; ces changements peuvent [envoyer une alerte](alertes.md).

## Garder la surprise

Un set « Acheté » quitte la liste ; « Afficher les achetés » le ramène. Avec le service, les comptes écrits dans `ACHATS_MASQUES_POUR` ne voient **jamais** un set acheté, même avec ce bouton. Exemple : `ACHATS_MASQUES_POUR=bob`.

**Avant l'achat, rien n'est caché** : tous les comptes voient les sets « Idée » et « Retenu », et les alertes les nomment. Pour une vraie surprise, ne pas donner de compte à la personne, ou tenir la liste dans la page autonome.

## La partager

- **Service** : rien à faire, tous les comptes voient la même sélection.
- **Page autonome** : la sélection reste dans le navigateur. « Copier la sélection » donne un texte à envoyer ; l'autre personne clique sur « Importer » et le colle. Les sets achetés n'y sont pas, et un set déjà présent garde son statut.
