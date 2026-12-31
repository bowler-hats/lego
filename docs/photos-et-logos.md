# Photos et logos

Pour qui lit ou modifie le code : d'où viennent les images, et quand le service en change.

## Photos des sets

Le service garde une copie des photos et la sert derrière sa connexion (`/photo`). La page ne s'en sert pas encore : elle charge les photos depuis leurs sites.

| Taille | Téléchargée |
|---|---|
| Vignette, 400 pixels de large | pour toutes les photos du catalogue et de la sélection |
| Grande, 1200 pixels | à la première demande |

- **Aucune image n'est retouchée** : la taille est demandée au site de la photo.
- **Place** : 2048 Mo au plus (`PHOTOS_QUOTA_MO`). Au-delà, les grandes les moins demandées sont effacées ; si les vignettes suffisent à dépasser, plus aucune n'est téléchargée. Une vignette pèse 23 Ko en moyenne (mesure du 23/11/2026).
- **Une photo sortie du catalogue** depuis 30 jours est effacée.

### Écarter une photo qui ne s'affiche pas

Chaque heure, un lot de photos est vérifié.

![Le sort d'une photo selon la réponse de son site. Photo reçue : gardée, revue après 30 jours. Accès refusé : gardée, revue après 7 jours. Affichage interdit : écartée tout de suite. Photo introuvable : en doute, puis écartée si elle manque encore le lendemain. Pas de réponse : écartée au troisième jour d'échec.](images/photos.svg)

- **Un accès refusé ne condamne pas la photo** : le site bloque peut-être les robots, et pas les visiteurs. Elle est comptée « non vérifiable ».
- **Une page à la place de l'image** compte comme une photo introuvable.
- **Site en difficulté** : après trois échecs de suite ou une réponse 429, il est laissé jusqu'au passage suivant.
- **Dans la page** : une photo qui échoue cède la place à la suivante, puis à une image de brique. La liste des résultats ne reçoit qu'une photo par set, donc passe directement à la brique.

## Logos des marques

Le service cherche dans cet ordre, et garde le premier logo d'au moins 96 pixels, sinon le plus grand trouvé :

1. l'adresse indiquée dans `data/marques.json` (`icone`) ;
2. l'image de la marque chez les boutiques Shopify lues, trois essais au plus, bannières, SVG et ICO écartés ;
3. l'icône du site officiel de la marque.

- **Rythme** : une fois par mois ; après un échec, au bout de 1, 3, 7 puis 30 jours.
- **Sécurité** : le format de chaque image est vérifié, et elle est servie sans script ni ressource externe.
- **Sans logo**, la marque garde une pastille à ses initiales. Le dépôt n'en contient aucun.
