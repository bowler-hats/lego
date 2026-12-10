"""tools/rendre_compose.py: the compose of a release pins every image by digest (deliver.yml refuses anything else)."""
import importlib.util
import re
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("rendre_compose", RACINE / "tools" / "rendre_compose.py")
rendre_compose = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rendre_compose)

DIGEST = "sha256:" + "0123456789abcdef" * 4
REF = f"ghcr.io/bowler-hats/lego:3.21.4@{DIGEST}"
# What compose_images.py of the organization accepts for each service.
PINNED = re.compile(r"^[^\s@]+@sha256:[0-9a-f]{64}$")


class RendreCompose(unittest.TestCase):
    def setUp(self):
        self.source = (RACINE / "compose.yaml").read_text("utf-8")

    def images(self, texte):
        return [m.group(1) for m in re.finditer(r"^\s*image:\s*(\S+)\s*$", texte, re.M)]

    def test_repository_compose(self):
        rendu = rendre_compose.rendre(self.source, REF)
        images = self.images(rendu)
        self.assertEqual(len(images), 2)
        self.assertEqual(images[0], REF)
        self.assertTrue(images[1].startswith("bbernhard/signal-cli-rest-api:"), images[1])
        for image in images:
            self.assertRegex(image, PINNED)
            self.assertNotIn("$", image)
        # Only the image lines change; comments and settings stay as they are.
        self.assertEqual(len(rendu.split("\n")), len(self.source.split("\n")))
        autres = [(a, b) for a, b in zip(self.source.split("\n"), rendu.split("\n")) if a != b]
        self.assertEqual(len(autres), 2)
        self.assertTrue(all("image:" in a for a, _ in autres))

    def test_override_kept_in_repository(self):
        """compose.yaml keeps SIGNAL_IMAGE_TAG and IMAGE_TAG as overrides (README); the default is pinned by digest."""
        self.assertRegex(self.source, r"image: bbernhard/signal-cli-rest-api:\$\{SIGNAL_IMAGE_TAG:-[0-9.]+@sha256:[0-9a-f]{64}\}\n")
        self.assertIn("image: ghcr.io/bowler-hats/lego:${IMAGE_TAG:-latest}\n", self.source)

    def test_version_tag_with_v(self):
        ref = f"ghcr.io/bowler-hats/lego:v3.21.4@{DIGEST}"
        self.assertEqual(self.images(rendre_compose.rendre(self.source, ref))[0], ref)

    def test_refused_reference(self):
        for ref in ("ghcr.io/bowler-hats/lego:3.21.4", "ghcr.io/bowler-hats/lego:latest@" + DIGEST,
                    "ghcr.io/other/lego:3.21.4@" + DIGEST, REF + "\n"):
            with self.assertRaises(ValueError, msg=ref):
                rendre_compose.rendre(self.source, ref)

    def test_refused_image_lines(self):
        for ligne in ("    image: redis:7", "    image: redis:${REDIS_TAG:-7}", "    image: 'redis:7'",
                      "    image: redis:${REDIS_IMAGE_TAG:-7}"):
            with self.assertRaises(ValueError, msg=ligne):
                rendre_compose.rendre(self.source + "\n  autre:\n" + ligne + "\n", REF)

    def test_service_image_once(self):
        with self.assertRaises(ValueError):
            rendre_compose.rendre(self.source.replace("ghcr.io/bowler-hats/lego:${IMAGE_TAG:-latest}", "x@" + DIGEST), REF)
        double = self.source + "\n  copie:\n    image: ghcr.io/bowler-hats/lego:${IMAGE_TAG:-latest}\n"
        with self.assertRaises(ValueError):
            rendre_compose.rendre(double, REF)


if __name__ == "__main__":
    unittest.main()
