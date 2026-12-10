> Closed lines of the maintainer backlog, kept in French on purpose.

# Registre d'avancement — lignes closes

Lignes fermées de `dev/AVANCEMENT.md`, déplacées ici par la PR qui les ferme, plus récentes en tête ; un identifiant n'existe qu'une fois sur les deux fichiers.

## Lignes

| ID | Ligne | P | Qui | Coût | Lot | Statut |
|---|---|---|---|---|---|---|
| LG-5 | Étiquettes mobiles `X.Y`, `X` et `latest` de l'image : épinglage des workflows partagés à bowler-hats/.github v0.4.0, qui les pose sans jamais reculer ; README (« Service ») et `.env.example` (`IMAGE_TAG`) à jour | P2 | Claude | S | — | fait 10/12 : PR #<N> |
| LG-1 | Publier par les workflows partagés de bowler-hats/.github (`release/README.md`) : `version-plan`, `image` (amd64 et arm64, SBOM, provenance, attestation ; droits `id-token`, `attestations`), rendu du compose épinglé par empreinte et de la page autonome, `version` (version immuable avec ses fichiers), `deliver` (branche `deploy`) ; `image-build` sur PR, `image-scan` chaque semaine ; retirer `publier.yml` et `VERSION` (tests et `VERSION_APP` lus du CHANGELOG) ; étiquettes X.Y et `latest` à trancher (le réutilisable ne pousse que X.Y.Z) ; première version v3.21.4 avec les bases de #6 et #7 ; placer le titre de chapitre `# v3.x` de l'historique pour qu'une version changie ne s'écrive pas au-dessus de lui ; README « Publier une version » à réécrire. PR sensible : mot du mainteneur | P2 | Claude | M | P2 | fait 10/12 : PR #<N> |
