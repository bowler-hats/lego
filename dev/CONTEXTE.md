> Handover notes for maintainers, kept in French on purpose.

# Contexte — lego

À jour du 10/12/2026.

## Objet
Catalogue de sets de construction (LEGO et marques compatibles) avec relevé des prix des boutiques : service Python livré en image `ghcr.io/bowler-hats/lego` (amd64, arm64) avec son `compose.yaml` et son `.env.example`, et page autonome `carnet-briques-X.Y.Z.html` jointe à chaque version GitHub. Dernière version publiée : étiquette **v3.21.3**.

## Savoir
- Versions : changie (`tools/changie.sh`, `tools/pret.sh`, kit de bowler-hats/.github) depuis le 10/12/2026 ; `CHANGELOG.md` = sortie de `changie merge`, et `changie next auto` part de v3.21.3 ; vérifié 10/12/2026
- Historique des versions : jusqu'à v3.21.3, un seul fichier, `.changes/v3.21.3.md`, titres d'origine non datés (un titre daté ferait lire à version-check une version qui change sans chemin livré) ; vérifié 10/12/2026
- Publication (LG-1) : `.github/workflows/release.yml` (poussée vers main), workflows partagés à v0.4.0 : `plan` → `image` (`lego`, amd64 et arm64, `VERSION_APP=vX.Y.Z`) → `render` (job propre) → `release` → `deliver` (branche `deploy`) ; simulé en local, pas encore en CI ; vérifié 10/12/2026
- Artefact `deploy-files` de `render` : compose épinglé (`tools/rendre_compose.py`), `env.example`, page autonome ; version-release.sh joint tous ses fichiers, deliver.sh n'en lit que `docker-compose.yml` et `env.example` ; vérifié 10/12/2026
- Version montrée par le service : `app/serveur.py` `version_affichee` retire le `v` de `vX.Y.Z` (`/api/sante` donne X.Y.Z) ; la page autonome reçoit X.Y.Z du job `render` ; vérifié 10/12/2026
- Étiquettes de l'image : `X.Y.Z` et les étiquettes mobiles `X.Y`, `X`, `latest` posées par image.yml de bowler-hats/.github v0.4.0 sur l'empreinte attestée, qui n'avancent que vers la plus haute version de leur portée (pas de `0` en 0.x) ; décision du mainteneur 10/12/2026 pour toute l'org ; lu dans image.yml v0.4.0 le 10/12/2026, pas encore vu en CI
- Image signal-cli : défaut `${SIGNAL_IMAGE_TAG:-0.101@sha256:…}` dans `compose.yaml`, même valeur commentée dans `.env.example` (test `test_compose_et_exemple`) ; vérifié 10/12/2026
- Renovate saute une image à variable dans un compose (`contains-variable`) : deux gestionnaires regex de `renovate.json` suivent signal-cli (extraction renovate 42.99.0 `--platform=local`) ; vérifié 10/12/2026
- `.env` de deploy : `dotenv.py` prend `AUTH_DESACTIVEE=0` pour un secret ; laissé commenté (`keep-commented`) avec `IMAGE_TAG`, `SIGNAL_IMAGE_TAG` et `COMPOSE_PROFILES` (sinon profil signal actif) ; vérifié 10/12/2026
- Check exigé : job `check` de `.github/workflows/check.yml` (contrôle commun et contrôle de version de bowler-hats/.github épinglés, tests, image-test) ; la garde ne tourne pas encore sur les PR de ce dépôt (`PRET_REQUIRED='check'`) ; vérifié 10/12/2026
- gitleaks : vecteur de test OAuth 1.0a publié par X dans `tests/test_occasion.py` (commit 66b1adc), exceptions G1 structurelles dans le fichier des exceptions de la garde de bowler-hats/.github ; vérifié 10/12/2026
- Docker dans une VM sans accès Docker Hub (429) : images par `mirror.gcr.io/<image>@sha256:…` ; arm64 se construit sous QEMU mais ne s'exécute pas sans binfmt (« exec format error ») ; vérifié 10/12/2026

## Décisions
- Toute modification passe par une PR fusionnée par squash ; rien ne fusionne seul (Renovate `automerge: false` sur tout), décision du mainteneur (plan de pose, 10/12/2026).
- Publication par les workflows partagés de bowler-hats/.github (image avec SBOM, provenance et attestation, branche `deploy`, Trivy hebdomadaire) : droits `id-token` et `attestations`, donc PR sensible, au mot du mainteneur (LG-1, 10/12/2026). Un seul artefact pour la version et la livraison : deliver.sh ignore les fichiers en plus, version-release.sh joint tous les fichiers du dossier.

## Pièges
- Le premier passage de `release.yml` (PR #12, 10/12/2026) n'a pas démarré : le job `deliver` n'accordait pas `contents: write` au réutilisable (« The nested job 'deliver' is requesting 'contents: write', but is only allowed 'contents: none' »). Ni actionlint, ni zizmor, ni la garde, ni deux relectures ne l'ont vu : comparer les droits de chaque appel à ceux des jobs appelés (script décrit dans la PR #13) avant de pousser un workflow qui appelle un réutilisable.
- L'attestation de l'image est signée par `image.yml` de bowler-hats/.github, pas par un workflow de lego : `gh attestation verify … --repo bowler-hats/lego` seul échoue (« verifying with issuer "sigstore.dev" ») ; ajouter `--signer-repo bowler-hats/.github` (vérifié sur 3.21.4, 10/12/2026).
- Docker Hub répond 429 à la VM : l'empreinte d'une étiquette se lit par `https://hub.docker.com/v2/repositories/<image>/tags/<étiquette>` (champ `digest`) ou par mirror.gcr.io (même index pour signal-cli 0.101, 10/12/2026).
- Une version GitHub en brouillon est invisible à un jeton `contents: read` (« release not found ») : seul le job qui a `contents: write` lit l'état d'un brouillon (PR #10, 10/12/2026).
- Les PR Renovate #6 et #7 (empreintes de `docker/dockerfile` et `python:3.15-slim`) sont fusionnées sans version : l'image publiée v3.21.3 garde les anciennes bases, la v3.21.4 (LG-1) les prend (10/12/2026).
