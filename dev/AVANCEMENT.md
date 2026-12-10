> Maintainer backlog, kept in French on purpose.

# Registre d'avancement — lego

À jour du 10/12/2026.

Seule liste de ce qui reste à faire, à vérifier, à décider ou à surveiller (skill `passation`). Une ligne ne disparaît jamais : `fait JJ/MM : PR #N`, `abandonné : raison` ou `fusionné → ID`, et la PR qui la ferme la déplace en tête de `dev/AVANCEMENT-clos.md`. Pas de table des lots : chaque PR tient lieu de lot.

Légende. P0 sécurité ou perte, P1 fausse un résultat ou une décision, P2 fiabilité, P3 confort, P4 à l'occasion, V veille.

## Carte des fichiers

| Fichier | Rôle |
|---|---|
| `dev/AVANCEMENT.md` | source : seule liste de ce qui reste à faire |
| `dev/AVANCEMENT-clos.md` | archive : lignes closes du registre, plus récentes en tête |
| `dev/CONTEXTE.md` | source : objet, savoir, décisions |
| `CLAUDE.md`, `README.md` | source : consignes de session, présentation |
| `CHANGELOG.md`, `.changes/`, `.changie.yaml` | source : versions (changie) |
| `tools/pret.sh`, `tools/pret.conf`, `tools/changie.sh` | source : mise en file et fusion d'une PR, changie épinglé (kit de l'org) |
| `passation.conf`, `.gitignore`, `.npmrc`, `.claude/settings.json`, `renovate.json` | source : outillage |
| `.github/workflows/check.yml` | source : check exigé |
| `.github/workflows/publier.yml` | source : publication (jusqu'à LG-1) |
| `app/`, `web/`, `data/` | source : service (Python), page web et données livrées dans l'image |
| `Dockerfile`, `.dockerignore`, `compose.yaml`, `.env.example`, `LICENSE`, `VERSION` | source : image et installation (`VERSION` jusqu'à LG-1) |
| `tools/construire.py` | source : page autonome jointe à chaque version |
| `tools/amorcer_tests.py` | source : outil du mainteneur, hors service |
| `tests/` | source : tests unitaires |
| `docs/`, `SECURITY.md` | source : documentation, politique de sécurité |

## Lignes

| ID | Ligne | P | Qui | Coût | Lot | Statut |
|---|---|---|---|---|---|---|
| LG-1 | Publier par les workflows partagés de bowler-hats/.github (`release/README.md`) : `version-plan`, `image` (amd64 et arm64, SBOM, provenance, attestation ; droits `id-token`, `attestations`), rendu du compose épinglé par empreinte et de la page autonome, `version` (version immuable avec ses fichiers), `deliver` (branche `deploy`) ; `image-build` sur PR, `image-scan` chaque semaine ; retirer `publier.yml` et `VERSION` (tests et `VERSION_APP` lus du CHANGELOG) ; étiquettes X.Y et `latest` à trancher (le réutilisable ne pousse que X.Y.Z) ; première version v3.21.4 avec les bases de #6 et #7 ; placer le titre de chapitre `# v3.x` de l'historique pour qu'une version changie ne s'écrive pas au-dessus de lui ; README « Publier une version » à réécrire. PR sensible : mot du mainteneur | P2 | Claude | M | P2 | ouvert |
| LG-2 | Dépôt public écrit en français (README, CHANGELOG, interface, notes de version) : passer en anglais ou garder le français, décision du mainteneur | P3 | mainteneur | L | — | ouvert |
| LG-3 | La garde ne tourne pas sur les PR de ce dépôt : ajouter `garde juge verrou` à `PRET_REQUIRED` quand le ruleset de l'org la demandera ici | P3 | Claude | S | — | ouvert |
| LG-4 | Branche `dependabot/docker/python-3.15-slim` d'une PR fermée (#2, 19/11/2026) restée sur le dépôt : à effacer (geste du mainteneur, page Branches) | P4 | mainteneur | S | — | ouvert |
