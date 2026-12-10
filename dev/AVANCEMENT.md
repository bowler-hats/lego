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
| `.github/workflows/check.yml` | source : check exigé (dont `image-build`, workflow partagé) |
| `.github/workflows/release.yml`, `.github/workflows/scan.yml` | source : publication par les workflows partagés (plan, image, rendu, version, livraison) ; Trivy hebdomadaire |
| `app/`, `web/`, `data/` | source : service (Python), page web et données livrées dans l'image |
| `Dockerfile`, `.dockerignore`, `compose.yaml`, `.env.example`, `LICENSE` | source : image et installation |
| `tools/construire.py`, `tools/rendre_compose.py` | source : page autonome et compose épinglé par empreinte, joints à chaque version |
| `tools/amorcer_tests.py` | source : outil du mainteneur, hors service |
| `tests/` | source : tests unitaires |
| `docs/`, `SECURITY.md` | source : documentation, politique de sécurité |

## Lignes

| ID | Ligne | P | Qui | Coût | Lot | Statut |
|---|---|---|---|---|---|---|
| LG-2 | Dépôt public écrit en français (README, CHANGELOG, interface, notes de version) : passer en anglais ou garder le français, décision du mainteneur | P3 | mainteneur | L | — | ouvert |
| LG-3 | La garde ne tourne pas sur les PR de ce dépôt : ajouter `garde juge verrou` à `PRET_REQUIRED` quand le ruleset de l'org la demandera ici | P3 | Claude | S | — | ouvert |
| LG-4 | Branche `dependabot/docker/python-3.15-slim` d'une PR fermée (#2, 19/11/2026) restée sur le dépôt : à effacer (geste du mainteneur, page Branches) | P4 | mainteneur | S | — | ouvert |
| LG-5 | Étiquettes `X.Y` et `latest` de l'image : image.yml de bowler-hats/.github v0.2.1 ne pousse que `X.Y.Z`, `latest` et `3.21` restent sur 3.21.3 ; quand une version de bowler-hats/.github les publie (sans jamais reculer), passer l'épinglage à cette version et revoir la phrase « restent sur 3.21.3 » du README (« Service ») et de `.env.example` (`IMAGE_TAG`) | P2 | Claude | S | — | ouvert |
| LG-6 | Titre de chapitre `# v3.x` de l'historique (`.changes/v3.21.3.md`) : une version changie s'écrit au-dessus de lui dans `CHANGELOG.md` ; le placer (en-tête de changie ou fichier de chapitre) sans changer la configuration de changie dans une PR qui livre (version-check) | P4 | Claude | S | — | ouvert |
| LG-7 | Évolutions à demander à bowler-hats/.github (issue `evolution`) : `dotenv.py` prend une bascule `0`/`1` au nom en `_AUTH_` pour un secret (`AUTH_DESACTIVEE`, laissé commenté ici) et ne reconnaît pas un nom de secret en français (`SMTP_MOT_DE_PASSE`, vide ici) ; image-build.yml ne construit que la première plateforme (arm64 jamais construit sur une PR) | P3 | mainteneur | S | — | ouvert |
