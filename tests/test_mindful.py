import io, json, os, re, sys, unittest
from contextlib import redirect_stdout, redirect_stderr
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from mindful_eating.core import (TEXTS, analyze, chart_svg, demo_foods,
                                 gentle_swaps, validate)
from mindful_eating.cli import main
from mindful_eating.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestMindful(unittest.TestCase):
    def test_demo_balance(self):
        s = analyze(demo_foods())
        b = s["plate_balance"]
        self.assertEqual(s["agent"], "ara1106")
        self.assertEqual(s["date"], "2026-12-17")
        self.assertEqual(s["count"], 10)
        self.assertEqual(len(b["categories_present"]), 7)
        self.assertEqual(b["category_diversity_pct"], 100.0)
        self.assertEqual(b["color_count"], 10)
        self.assertEqual(b["by_processing"], {"minimal": 6, "processed": 2, "ultra": 2})
        self.assertEqual(b["processing_share_pct"]["ultra"], 20.0)
        self.assertEqual(b["balance_code"], "balance_diverse")
        self.assertEqual(b["fiber_rich_count"], 4)
        self.assertEqual(len(s["foods"]), 10)
        self.assertTrue(all(f["card"] for f in s["foods"]))

    def test_narrow_set_and_swaps_are_options(self):
        foods = [{"name": "Soda", "category": "drink", "processing": "ultra"},
                 {"name": "Candy", "category": "snack", "processing": "ultra"}]
        s = analyze(foods)
        self.assertEqual(s["plate_balance"]["balance_code"], "balance_narrow")
        codes = [x["code"] for x in s["gentle_swaps"]]
        self.assertIn("swap_drink_option", codes)
        self.assertIn("swap_add_vegetable", codes)
        for x in s["gentle_swaps"]:
            self.assertIn("Option", x["text"])
            for banned in ("must", "you should", "never eat", "forbidden", "calorie"):
                self.assertNotIn(banned, x["text"].lower())

    def test_demo_swaps(self):
        codes = [x["code"] for x in gentle_swaps(demo_foods())]
        self.assertEqual(codes, ["swap_drink_option", "swap_ultra_option"])

    def test_validation_errors(self):
        for bad in ([], "nope", [{"category": "fruit", "processing": "minimal"}],
                    [{"name": "X", "category": "meat", "processing": "minimal"}],
                    [{"name": "X", "category": "fruit", "processing": "raw"}],
                    [{"name": "X", "category": "fruit", "processing": "minimal",
                      "fiberRich": "yes"}],
                    [{"name": "X", "category": "fruit", "processing": "minimal",
                      "color": 3}]):
            with self.assertRaises(ValueError):
                validate(bad)

    def test_core_texts_same_keys_and_limits(self):
        self.assertEqual(set(TEXTS["en"]), set(TEXTS["pt"]))
        self.assertEqual(set(TEXTS["en"]), set(TEXTS["es"]))
        for lang in ("en", "pt", "es"):
            s = analyze(demo_foods(), lang)
            self.assertEqual(s["lang"], lang)
            self.assertTrue(s["summary"])
            self.assertEqual(len(s["next_steps"]), 4)
        self.assertIn("does not replace", TEXTS["en"]["limits"])
        self.assertIn("Não substitui", TEXTS["pt"]["limits"])
        self.assertIn("No sustituye", TEXTS["es"]["limits"])
        for lang in ("en", "pt", "es"):
            self.assertTrue(any(w in TEXTS[lang]["limits"].lower()
                                for w in ("calorie", "calóric")))

    def test_chart_deterministic_and_file(self):
        self.assertEqual(chart_svg(demo_foods()), chart_svg(demo_foods()))
        self.assertIn("ARA 1106", chart_svg(demo_foods()))
        with open(os.path.join(ROOT, "assets/grafico.svg"), encoding="utf-8") as fh:
            self.assertEqual(fh.read(), chart_svg(demo_foods()))

    def test_trilingual_page_same_keys(self):
        for needle in ("localStorage", "ara1106-lang", 'data-lang="en"',
                       'data-lang="pt"', 'data-lang="es"', "document.documentElement.lang"):
            self.assertIn(needle, PAGE)
        blocks = {}
        for lang in ("en", "pt", "es"):
            m = re.search(r"\n" + lang + r":\{(.*?)\}(?:,|\};)", PAGE, re.S)
            self.assertIsNotNone(m, lang)
            blocks[lang] = set(re.findall(r"(?<![A-Za-z_])([A-Za-z_]+):\"", m.group(1)))
        self.assertEqual(blocks["en"], blocks["pt"])
        self.assertEqual(blocks["en"], blocks["es"])
        self.assertIn("limits", blocks["en"])
        self.assertGreater(len(blocks["en"]), 25)

    def test_readmes_trilingual_with_health_limits(self):
        checks = {"README.md": "does not replace a health or nutrition professional",
                  "README.pt-BR.md": "não substitui profissional de saúde",
                  "README.es.md": "no sustituye a un profesional de la salud"}
        for f, phrase in checks.items():
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg",
                         "11060"):
                self.assertIn(link, txt, f)
            self.assertIn(phrase, txt.lower(), f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/alimentos.json"), encoding="utf-8") as fh:
            s = analyze(json.load(fh)["foods"])
        self.assertEqual(s["count"], 7)
        self.assertEqual(len(s["plate_balance"]["categories_present"]), 7)

    def test_cli_demo_guide_json_version(self):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main(["demo", "--lang", "pt"]), 0)
        self.assertIn("Guia de Alimentação Consciente", out.getvalue())
        self.assertIn("Não substitui", out.getvalue())
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main(["guide", os.path.join(ROOT, "exemplo/alimentos.json"),
                                   "--json", "--lang", "es"]), 0)
        data = json.loads(out.getvalue())
        self.assertEqual(data["lang"], "es")
        self.assertEqual(data["count"], 7)
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main(["--version"]), 0)
        self.assertIn("ara1106 1.0.0", out.getvalue())

    def test_cli_bad_file_is_clear_error(self):
        err = io.StringIO()
        with redirect_stderr(err):
            self.assertEqual(main(["guide", os.path.join(ROOT, "nope.json")]), 1)
        self.assertIn("error:", err.getvalue())


if __name__ == "__main__":
    unittest.main()
