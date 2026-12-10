> Handover notes for maintainers, kept in French on purpose.

# Contexte — lego

À jour du 10/12/2026.

## Objet
Catalogue de sets de construction (LEGO et marques compatibles) avec relevé des prix des boutiques : service Python livré en image `ghcr.io/bowler-hats/lego` (amd64, arm64) avec son `compose.yaml` et son `.env.example`, et page autonome `carnet-briques-X.Y.Z.html` jointe à chaque version GitHub. Dernière version publiée : étiquette **v3.21.3**.

## Savoir
- Versions : changie (`tools/changie.sh`, `tools/pret.sh`, kit de bowler-hats/.github) depuis le 10/12/2026 ; `CHANGELOG.md` = sortie de `changie merge`, et `changie next auto` part de v3.21.3 ; vérifié 10/12/2026
- Historique des versions : jusqu'à v3.21.3, un seul fichier, `.changes/v3.21.3.md`, titres d'origine non datés (un titre daté ferait lire à version-check une version qui change sans chemin livré) ; vérifié 10/12/2026
- Publication, jusqu'à LG-1 : `.github/workflows/publier.yml` lit `VERSION` (build sans droit d'écriture, puis publication de l'archive OCI par skopeo et de la version GitHub en brouillon puis publiée) ; son awk cherche `## v$VERSION` et ne lit pas un titre changie : aucune PR qui change un chemin livré ne fusionne avant LG-1 (sinon la v3.21.4 du CHANGELOG ne serait jamais publiée) ; vérifié 10/12/2026
- Check exigé : job `check` de `.github/workflows/check.yml` (contrôle commun et contrôle de version de bowler-hats/.github épinglés, tests, image-test) ; la garde ne tourne pas encore sur les PR de ce dépôt (`PRET_REQUIRED='check'`) ; vérifié 10/12/2026
- gitleaks : vecteur de test OAuth 1.0a publié par X dans `tests/test_occasion.py` (commit 66b1adc), exceptions G1 structurelles dans le fichier des exceptions de la garde de bowler-hats/.github ; vérifié 10/12/2026
- Docker dans une VM sans accès Docker Hub (429) : images par `mirror.gcr.io/<image>@sha256:…` ; arm64 se construit sous QEMU mais ne s'exécute pas sans binfmt (« exec format error ») ; vérifié 10/12/2026

## Décisions
- Toute modification passe par une PR fusionnée par squash ; rien ne fusionne seul (Renovate `automerge: false` sur tout), décision du mainteneur (plan de pose, 10/12/2026).
- Publication par les workflows partagés de bowler-hats/.github (image avec SBOM, provenance et attestation, branche `deploy`, Trivy hebdomadaire) : demande des droits `id-token` et `attestations`, donc PR sensible, au mot du mainteneur (LG-1).

## Pièges
- Une version GitHub en brouillon est invisible à un jeton `contents: read` (« release not found ») : seul le job qui a `contents: write` lit l'état d'un brouillon (PR #10, 10/12/2026).
- Les PR Renovate #6 et #7 (empreintes de `docker/dockerfile` et `python:3.15-slim`) sont fusionnées sans version : l'image publiée v3.21.3 garde les anciennes bases jusqu'à la prochaine version (10/12/2026).
