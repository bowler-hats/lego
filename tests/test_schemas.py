"""The drawings of docs/images/ show worked examples: the service's own code replays them, so that a rule that
changes, or a figure mistyped in the drawing, fails here."""
import json
import re
import tempfile
import time
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest import mock

from app import historique, index, normalise, photos
from app.sources import shopify

ROOT = Path(__file__).resolve().parent.parent
REPLAYED = {"moteur.svg", "origine.svg", "photos.svg"}   # a new drawing gets its own replay below, then its name here


def euros(x: float) -> str:
    return f"{x:.2f} €".replace(".", ",")


class Drawings(unittest.TestCase):
    def test_every_drawing_is_replayed(self):
        self.assertEqual({p.name for p in (ROOT / "docs/images").glob("*.svg")}, REPLAYED)


class SearchEngineDrawing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        svg = ET.parse(ROOT / "docs/images/moteur.svg").getroot()
        cls.cards = [g for g in svg.iter() if g.get("data-offre")]
        cls.rows = sorted((g for g in svg.iter() if g.get("data-rang")), key=lambda g: int(g.get("data-rang")))
        cls.shown = {t.get("data-lu"): "".join(t.itertext()) for t in svg.iter() if t.get("data-lu")}
        cls.sources = {s["id"]: s for s in index.sources_config()}
        cls.page = (ROOT / "docs/moteur-de-recherche.md").read_text("utf-8")
        cls.alt = re.search(r"!\[([^\]]*)\]\(images/moteur\.svg\)", cls.page).group(1)
        with tempfile.TemporaryDirectory() as folder:
            idx = index.Index(Path(folder))
            for g in cls.cards:
                product = {"handle": "example", "title": g.get("data-titre"), "variants": [{"price": g.get("data-prix"), "available": True}],
                           "body_html": "1200 pieces" + (f", {cls.shown['taille'].split()[0]} x 28 x 20 cm" if g.get("data-offre") == "kbs" else "")}
                idx.enregistrer(g.get("data-offre"), [shopify.offre(product, cls.sources[g.get("data-offre")])])
            cls.sets = [s for s in idx.sets([g.get("data-offre") for g in cls.cards]) if len(s["offres"]) > 1]

    def test_three_offers_make_one_set(self):
        self.assertEqual([len(s["offres"]) for s in self.sets], [len(self.cards)])

    def test_the_cards_show_the_shops_as_they_are_read(self):
        read = {i for i, s in self.sources.items() if s["type"] == "shopify" and s["actif"]}
        self.assertEqual({g.get("data-offre") for g in self.cards}, read)
        for g in self.cards:
            offer = next(o for o in self.sets[0]["offres"] if o["source"] == g.get("data-offre"))
            name, number, price, port = ["".join(t.itertext()) for t in g if t.tag.endswith("}text")]
            self.assertTrue(offer["boutique"].startswith(name), (offer["boutique"], name))
            self.assertIn(number.removeprefix("n° "), g.get("data-titre").split())
            self.assertEqual(price, euros(offer["prix"]))
            self.assertEqual(port, f"+ {euros(offer['port'])} de port" if offer["port"] else "port offert")

    def test_the_set_is_described_as_drawn(self):
        s = self.sets[0]
        names = {t["id"]: t["nom"] for t in normalise.themes_disponibles()}
        self.assertEqual(self.shown["type"], s["type"].capitalize())
        self.assertEqual(self.shown["theme"], ", ".join(names[t] for t in s["themes"]))
        self.assertEqual(self.shown["taille"], f"{s['dims'][0]:.0f} cm")
        self.assertIn(s["id"], index.types_photos())            # « vu sur photo »
        self.assertEqual(s["dims_source"], self.sources["kbs"]["nom"])   # « dite par KBS »

    def test_the_bars_are_in_order_and_to_scale(self):
        offers = self.sets[0]["offres"]
        self.assertEqual(len(self.rows), len(offers))
        for g, o in zip(self.rows, offers):
            name, total = ["".join(t.itertext()) for t in g if t.tag.endswith("}text")]
            self.assertTrue(o["boutique"].startswith(name), (o["boutique"], name))
            self.assertEqual(total, euros(o["prix"] + o["port"]))
            bars = [float(r.get("width")) for r in g if r.tag.endswith("}rect")]
            for width, value in zip(bars, (o["prix"], o["port"])):
                self.assertAlmostEqual(width, value * 1.9, delta=1)

    def test_the_result_and_the_alternative_text_tell_the_same(self):
        s, best = self.sets[0], self.sets[0]["offres"][0]
        total = euros(best["prix"] + best["port"])
        self.assertEqual(self.shown["nom"], s["nom"])
        self.assertEqual(self.shown["marque numero"], f"{s['marque']} {normalise.numero_base(s['marque'], s['numero'])}")
        self.assertEqual(self.shown["total"], total)
        self.assertEqual(self.shown["gagnant"], f"chez {best['boutique']}, port compris")
        for said in (f"retient {best['boutique']} à {total}", self.shown["type"], self.shown["theme"], self.shown["taille"]):
            self.assertIn(said, self.alt)

    def test_the_figures_of_the_page_are_those_of_the_code(self):
        channels = json.loads((ROOT / "data/tests_sources.json").read_text("utf-8"))["sources"]
        self.assertEqual(len(channels), 10)
        for said in (f"il compte pour {index.PORT_INCONNU:.0f} €", f"pendant {historique.JOURS_GARDES} jours",
                     f"au moins {index.SERIE_MIN} sets sûrs", f"{index.SERIE_PART * 10:.0f} de ses sets sur 10", "Dix chaînes et blogs"):
            self.assertIn(said, self.page)


class PhotoDrawing(unittest.TestCase):
    SAID = {("ok",): "gardée", ("refus",): "gardée", ("doute",): "en doute", ("morte",): "écartée", (None,): "à revoir"}
    DELAY = {"ok": photos.VALIDE_J, "refus": photos.REESSAI_J, "interdite": photos.REESSAI_J, "morte": photos.REESSAI_J}

    def test_each_answer_ends_as_drawn(self):
        svg = ET.parse(ROOT / "docs/images/photos.svg").getroot()
        rows = [g for g in svg.iter() if g.get("data-reponse")]
        self.assertEqual({g.get("data-reponse") for g in rows}, {"ok", "refus", "interdite", "absente", "passager"})
        noon = time.mktime((2026, 11, 23, 12, 0, 0, 0, 0, -1))
        for g in rows:
            state = {}
            drawn = [t.text for t in sorted((t for t in g.iter() if t.get("data-jour")), key=lambda t: int(t.get("data-jour")))]
            for day, said in enumerate(drawn):
                now = noon + day * 24 * 3600
                self.assertTrue(photos.Photos.a_essayer(state, now), (g.get("data-reponse"), day))
                with mock.patch.object(photos, "_horodatage", lambda: time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime(now))):
                    state = photos.Photos.suivant(state, g.get("data-reponse"), "", now)
                self.assertEqual(said, self.SAID[(state.get("etat"),)], (g.get("data-reponse"), day))

    def test_the_delays_are_those_of_the_code(self):
        svg = ET.parse(ROOT / "docs/images/photos.svg").getroot()
        shown = {t.get("data-revue"): t.text for t in svg.iter() if t.get("data-revue")}
        self.assertEqual(shown, {k: f"{v} jours" for k, v in self.DELAY.items()})


class OriginDrawing(unittest.TestCase):
    def test_the_service_calls_no_language_model(self):
        """« sans aucun LLM »: no address nor library of a model in the service's code or its dependencies."""
        files = [*(ROOT / "app").rglob("*.py"), *ROOT.glob("*requirements*.txt")]
        self.assertGreater(len(files), 10)
        for f in files:
            self.assertNotRegex(f.read_text("utf-8").lower(), r"anthropic|openai|mistral|api\.perplexity|generativelanguage|ollama", f.name)


if __name__ == "__main__":
    unittest.main()
