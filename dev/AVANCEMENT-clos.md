> Closed lines of the maintainer backlog, kept in French on purpose.

# Registre d'avancement — lignes closes

Lignes fermées de `dev/AVANCEMENT.md`, déplacées ici par la PR qui les ferme, plus récentes en tête ; un identifiant n'existe qu'une fois sur les deux fichiers.

## Lignes

| ID | Ligne | P | Qui | Coût | Lot | Statut |
|---|---|---|---|---|---|---|
| LG-9 | Recopie de `tools/pret.sh` du kit de l'org (bowler-hats/.github#25, v0.6.2, GH-39) : corps de la demande en `commit_message` (sinon message par défaut de GitHub, replié, blocs de passation illisibles) et seul le dernier run de chaque check compte (un `check` en échec sur un run plus ancien de la même tête donnait le code 4 sur tout vert) | P2 | Claude | S | — | fait 15/12/2026 : copie à l'identique du kit ; chemin non livré, sans version |
| LG-8 | `scan.yml` sans déclenchement manuel : l'ordonnanceur `schedule` de GitHub perd la plupart des passages depuis 08/2026 ; `workflow_dispatch` ajouté pour que l'horloge de l'org (runner-ci, RC-52) puisse lancer le scan hebdomadaire | P2 | Claude | S | — | fait 11/12 : PR #16 |
| LG-7 | Évolutions demandées à bowler-hats/.github : bascule `0`/`1` et noms de secret en français dans `dotenv.py`, arm64 construit et scanné sur PR, QEMU (v0.5.0, adoptée par la PR #14) ; contrôle G12 de la garde (v0.6.0) : un appel de réutilisable qui n'accorde pas les droits de ses jobs, oublie une entrée exigée ou en passe une inconnue est bloqué ; rejoué sur l'état de la PR #12, il bloque l'oubli de `contents: write` du job `deliver`. La garde n'est pas encore exigée sur ce dépôt (ruleset du propriétaire) : d'ici là, `garde.py analyse` en local | P3 | mainteneur | S | — | fait 10/12 : .github v0.5.0 et v0.6.0, PR #15 |
| LG-5 | Étiquettes mobiles `X.Y`, `X` et `latest` de l'image : épinglage des workflows partagés à bowler-hats/.github v0.4.0, qui les pose sans jamais reculer ; README (« Service ») et `.env.example` (`IMAGE_TAG`) à jour | P2 | Claude | S | — | fait 10/12 : PR #12 |
| LG-1 | Publier par les workflows partagés de bowler-hats/.github (`release/README.md`) : `version-plan`, `image` (amd64 et arm64, SBOM, provenance, attestation ; droits `id-token`, `attestations`), rendu du compose épinglé par empreinte et de la page autonome, `version` (version immuable avec ses fichiers), `deliver` (branche `deploy`) ; `image-build` sur PR, `image-scan` chaque semaine ; retirer `publier.yml` et `VERSION` (tests et `VERSION_APP` lus du CHANGELOG) ; étiquettes X.Y et `latest` à trancher (le réutilisable ne pousse que X.Y.Z) ; première version v3.21.4 avec les bases de #6 et #7 ; placer le titre de chapitre `# v3.x` de l'historique pour qu'une version changie ne s'écrive pas au-dessus de lui ; README « Publier une version » à réécrire. PR sensible : mot du mainteneur | P2 | Claude | M | P2 | fait 10/12 : PR #12 |
