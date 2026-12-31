# Développer et publier

Bibliothèque standard de Python 3.15 uniquement, aucune dépendance.

```sh
python -m unittest discover -s tests -t .
UTILISATEURS="essai=$(printf 'essai\nmotdepasse-essai\n' | python -m app.motdepasse | cut -d= -f2)" \
  CHEMIN_DONNEES=./donnees python -m app.serveur
python tools/construire.py 0.0.0 dist/carnet-briques.html   # page autonome
```

Tout changement passe par une PR vers `main`, fusionnée par squash une fois le check `check` et la garde de l'organisation (`garde`, `juge`) verts ; une PR sensible (elle ajoute un droit, un secret ou un environnement à un workflow) attend l'accord du mainteneur.

Versions : une PR qui change un chemin livré ajoute un fragment (`tools/changie.sh new --kind Fix --body "…"`), et le numéro calculé par [changie](https://changie.dev) y est écrit avant la fusion : voir [CLAUDE.md](../CLAUDE.md). `guide/` et `docs/` n'en demandent pas.

Après la fusion, le workflow `release` publie la version par les workflows partagés de l'organisation :

- l'image (`X.Y.Z`, liste des composants, provenance attestée) ;
- la version GitHub, avec la page autonome, le compose épinglé par empreinte et l'exemple d'environnement ;
- le compose et un `.env.example` de valeurs recommandées, sur la branche `deploy`.

Le workflow `scan` passe Trivy sur l'image de la dernière version chaque semaine. Mises à jour des dépendances : Renovate (`renovate.json`).

Polices embarquées (`web/polices/`) : Inter, Space Grotesk et JetBrains Mono. Elles sont servies par le service : aucune requête vers Google.

## Conventions de la page

Validées le 23/11/2026, elles valent pour toutes les vues :

- un clic sur une ligne ouvre la fiche ; seule la fiche mène à une boutique (« Voir chez … ») ;
- le même bloc de prix partout : prix port compris, puis prix et port, puis boutique et délai, puis pastilles ;
- une couleur, un sens : vert bon pour acheter, orange à vérifier, gris neutre, rouge fait renoncer ;
- une valeur absente ne s'affiche pas ; un prix sans port connu est dit « hors port ».

## Vérifier l'image

L'image `ghcr.io/bowler-hats/lego` (amd64 et arm64) porte la liste de ses composants et la preuve de son origine :

```sh
gh attestation verify oci://ghcr.io/bowler-hats/lego:X.Y.Z --repo bowler-hats/lego --signer-repo bowler-hats/.github
```

C'est le workflow partagé de l'organisation qui signe, d'où `--signer-repo`.
