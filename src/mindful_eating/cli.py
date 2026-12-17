import argparse, json, sys
from .core import analyze, chart_svg, demo_foods
from .server import serve

TITLES = {"en": "ARA 1106 — Mindful Eating Guide (demo, 2026-12-17)",
          "pt": "ARA 1106 — Guia de Alimentação Consciente (demo, 2026-12-17)",
          "es": "ARA 1106 — Guía de Alimentación Consciente (demo, 2026-12-17)"}
HEADINGS = {
    "en": ("Plate balance", "Food cards", "Gentle swap options (not prescriptions)",
           "Next steps to observe"),
    "pt": ("Equilíbrio do prato", "Cartões de alimentos",
           "Opções gentis de troca (não são prescrições)", "Próximos passos de observação"),
    "es": ("Equilibrio del plato", "Fichas de alimentos",
           "Opciones amables de cambio (no son prescripciones)",
           "Próximos pasos de observación"),
}


def show(summary, lang="en"):
    lang = lang if lang in TITLES else "en"
    h = HEADINGS[lang]
    b = summary["plate_balance"]
    print(TITLES[lang])
    print(f"\n{h[0]}: {summary['summary']}")
    print(b["balance"])
    print(f"groups {b['categories_present']} · colours {b['colors']} · "
          f"processing {b['processing_share_pct']}")
    print(f"\n{h[1]}:")
    for f in summary["foods"]:
        print(f"- {f['name']:<18} {f['category']:<10} {f['processing']:<9} {f['card']}")
    print(f"\n{h[2]}:")
    for s in summary["gentle_swaps"]:
        print(f"- [{s['code']}] {s['text']}")
    print(f"\n{h[3]}:")
    for s in summary["next_steps"]:
        print(f"- {s['text']}")
    print(f"\n{summary['limits']}")


def _foods_from(data):
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        for key in ("foods", "alimentos"):
            if key in data:
                return data[key]
    raise ValueError("expected a JSON object with a 'foods' (or 'alimentos') list")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1106 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1106")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "guide", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            summary = analyze(demo_foods(), a.lang)
            if a.json:
                print(json.dumps(summary, ensure_ascii=False, indent=2))
            else:
                show(summary, a.lang)
            return 0
        if a.cmd == "guide":
            if not a.arg:
                print("usage: ara1106 guide exemplo/alimentos.json [--json] [--lang en|pt|es]",
                      file=sys.stderr); return 2
            with open(a.arg, encoding="utf-8") as f:
                foods = _foods_from(json.load(f))
            summary = analyze(foods, a.lang)
            if a.json:
                print(json.dumps(summary, ensure_ascii=False, indent=2))
            else:
                show(summary, a.lang)
            return 0
        if a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg(demo_foods()))
            print("wrote", out); return 0
        if a.cmd == "serve":
            serve(); return 0
    except (ValueError, OSError, json.JSONDecodeError) as e:
        print(f"error: {e}", file=sys.stderr); return 1
    return 2
