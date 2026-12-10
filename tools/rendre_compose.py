#!/usr/bin/env python3
"""Renders the compose of a release from compose.yaml: every image pinned by digest, as the organization's delivery
(deliver.yml, compose_images.py) requires.

- the service's own image line (`ghcr.io/bowler-hats/lego:${IMAGE_TAG:-latest}`) becomes the reference image.yml
  published (`ghcr.io/bowler-hats/lego:X.Y.Z@sha256:…`, given on the command line);
- an image whose default tag is pinned inside its override variable (`name:${NAME_IMAGE_TAG:-tag@sha256:…}`) becomes
  that pinned default (`name:tag@sha256:…`).

Read as text, comments kept (standard library only, like the service). Fails, naming the line, when an image line is
neither, when the service's image is not found exactly once, or when the reference is not pinned by digest.

    python3 tools/rendre_compose.py <image reference> [compose.yaml] > docker-compose.yml
"""
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
IMAGE = "ghcr.io/bowler-hats/lego"
REFERENCE = re.compile(r"^" + re.escape(IMAGE) + r":v?\d+\.\d+\.\d+@sha256:[0-9a-f]{64}$")
LIGNE = re.compile(r"^(\s*image:\s*)(\S+)\s*$")
SERVICE = re.compile(r"^" + re.escape(IMAGE) + r":\$\{IMAGE_TAG:-[A-Za-z0-9._-]+\}$")
EPINGLEE = re.compile(r"^([a-z0-9][a-z0-9./_-]*):\$\{[A-Z][A-Z0-9_]*_IMAGE_TAG:-([A-Za-z0-9._-]+@sha256:[0-9a-f]{64})\}$")
DEJA = re.compile(r"^[^\s@$]+@sha256:[0-9a-f]{64}$")


def rendre(texte: str, reference: str) -> str:
    if not REFERENCE.fullmatch(reference):
        raise ValueError(f"reference {reference!r} is not {IMAGE}:X.Y.Z@sha256:<digest>")
    sortie, vues = [], 0
    for n, ligne in enumerate(texte.split("\n"), 1):
        m = LIGNE.match(ligne)
        if m:
            image = m.group(2)
            if SERVICE.fullmatch(image):
                image, vues = reference, vues + 1
            elif e := EPINGLEE.fullmatch(image):
                image = f"{e.group(1)}:{e.group(2)}"
            elif not DEJA.fullmatch(image):
                raise ValueError(f"line {n}: image {image!r} is not pinned by digest")
            ligne = m.group(1) + image
        elif re.match(r"^\s*image:", ligne):
            raise ValueError(f"line {n}: image line not understood: {ligne.strip()!r}")
        sortie.append(ligne)
    if vues != 1:
        raise ValueError(f"the image {IMAGE}:${{IMAGE_TAG:-…}} appears {vues} times, expected once")
    return "\n".join(sortie)


def main(argv: list[str]) -> int:
    if not 1 <= len(argv) <= 2:
        print(__doc__, file=sys.stderr)
        return 2
    source = Path(argv[1]) if len(argv) == 2 else RACINE / "compose.yaml"
    try:
        sys.stdout.write(rendre(source.read_text("utf-8"), argv[0]))
    except ValueError as e:
        print(f"rendre_compose: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
