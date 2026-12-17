"""Core of ARA 1106 Mindful Eating Guide.

Plain-language observation of a set of foods: plate balance (category and
colour diversity, processing mix), simple explanation cards, gentle swap
*options* (never prescriptions) and observation next steps.

Honest limits: this is general information only. It does not replace a
health or nutrition professional, makes no diagnosis, prescribes no diet
and sets no calorie targets. Individual needs vary; persistent symptoms
mean seeking a professional.
"""
from collections import Counter
from html import escape

CATEGORIES = ("vegetable", "fruit", "protein", "grain", "dairy", "drink", "snack")
PROCESSING = ("minimal", "processed", "ultra")
LANGS = ("en", "pt", "es")

# Plain-language texts. Same key set in every language (tested).
TEXTS = {
    "en": {
        "cat_vegetable": "Vegetables bring colour, crunch and fibre to the plate.",
        "cat_fruit": "Fruit adds natural sweetness, water and fibre.",
        "cat_protein": "Protein foods help a meal feel satisfying for longer.",
        "cat_grain": "Grains give the plate its base and steady energy.",
        "cat_dairy": "Dairy foods are one of several ways to add creaminess and protein.",
        "cat_drink": "Drinks count too: what fills the glass is part of the meal.",
        "cat_snack": "Snacks are part of real life; noticing them is enough to start.",
        "proc_minimal": "Minimally processed: close to how it comes from nature or a simple kitchen.",
        "proc_processed": "Processed: made with added salt, sugar, oil or other ingredients.",
        "proc_ultra": "Ultra-processed: an industrial recipe, usually with many additives.",
        "note_fiber": "Marked as fibre-rich.",
        "note_satiating": "Marked as satiating (helps you feel full).",
        "note_color": "Colour noted",
        "swap_ultra_option": "Option to explore: a minimally processed food in the same group as {name}, when it is easy and enjoyable.",
        "swap_drink_option": "Option to explore: water or an unsweetened drink alongside or instead of {name}, if that feels good.",
        "swap_add_vegetable": "Option to explore: add a vegetable you like, in any amount, to bring another colour.",
        "swap_add_fruit": "Option to explore: a fruit you enjoy as part of a meal or snack.",
        "swap_add_protein": "Option to explore: a protein food you like, to see how satisfaction changes.",
        "swap_add_grain": "Option to explore: a grain you like as the base of the plate.",
        "swap_fiber_option": "Option to explore: one fibre-rich food (vegetables, fruit, beans, oats) and notice how you feel.",
        "swap_color_option": "Option to explore: one more colour on the plate, just to see and taste the difference.",
        "swap_keep_variety": "Option to keep: this set already shows several groups and colours; notice what you enjoy most.",
        "step_notice": "Notice hunger before eating and fullness afterwards, without judging either.",
        "step_slow": "Try a few slower bites and notice flavour, texture and temperature.",
        "step_colors": "Look at the colours on the plate and name them, like a market stall.",
        "step_satisfaction": "After eating, note satisfaction from 1 to 5 and what influenced it.",
        "summary": "{count} foods across {cats} of {total_cats} groups and {colors} colours; {minimal}% minimally processed, {ultra}% ultra-processed.",
        "balance_diverse": "A varied set: several groups and colours to observe.",
        "balance_growing": "A growing variety: some groups or colours could be explored as options.",
        "balance_narrow": "A narrow set for now: small, enjoyable additions are options to explore.",
        "limits": "Honest limits: general information only. This does not replace a health or nutrition professional, makes no diagnosis, prescribes no diet and sets no calorie targets. Individual needs vary; if symptoms persist, seek a professional.",
    },
    "pt": {
        "cat_vegetable": "Vegetais trazem cor, crocância e fibras ao prato.",
        "cat_fruit": "Frutas adicionam doçura natural, água e fibras.",
        "cat_protein": "Alimentos com proteína ajudam a refeição a saciar por mais tempo.",
        "cat_grain": "Grãos e cereais dão a base do prato e energia constante.",
        "cat_dairy": "Laticínios são uma das formas de trazer cremosidade e proteína.",
        "cat_drink": "Bebidas também contam: o que enche o copo faz parte da refeição.",
        "cat_snack": "Lanches fazem parte da vida real; percebê-los já é um começo.",
        "proc_minimal": "Minimamente processado: perto de como vem da natureza ou de uma cozinha simples.",
        "proc_processed": "Processado: feito com adição de sal, açúcar, óleo ou outros ingredientes.",
        "proc_ultra": "Ultraprocessado: receita industrial, geralmente com muitos aditivos.",
        "note_fiber": "Marcado como rico em fibras.",
        "note_satiating": "Marcado como saciante (ajuda a sentir saciedade).",
        "note_color": "Cor registrada",
        "swap_ultra_option": "Opção para explorar: um alimento minimamente processado do mesmo grupo de {name}, quando for fácil e gostoso.",
        "swap_drink_option": "Opção para explorar: água ou uma bebida sem açúcar junto ou no lugar de {name}, se isso fizer bem.",
        "swap_add_vegetable": "Opção para explorar: adicionar um vegetal de que você goste, em qualquer quantidade, para trazer outra cor.",
        "swap_add_fruit": "Opção para explorar: uma fruta de que você goste como parte de uma refeição ou lanche.",
        "swap_add_protein": "Opção para explorar: um alimento com proteína de que você goste, para ver como a saciedade muda.",
        "swap_add_grain": "Opção para explorar: um grão ou cereal de que você goste como base do prato.",
        "swap_fiber_option": "Opção para explorar: um alimento rico em fibras (vegetais, frutas, feijão, aveia) e observar como se sente.",
        "swap_color_option": "Opção para explorar: mais uma cor no prato, só para ver e provar a diferença.",
        "swap_keep_variety": "Opção para manter: este conjunto já mostra vários grupos e cores; perceba do que você mais gosta.",
        "step_notice": "Perceba a fome antes de comer e a saciedade depois, sem julgar nenhuma das duas.",
        "step_slow": "Experimente algumas garfadas mais lentas e perceba sabor, textura e temperatura.",
        "step_colors": "Olhe as cores do prato e nomeie cada uma, como numa banca de mercado.",
        "step_satisfaction": "Depois de comer, anote a satisfação de 1 a 5 e o que a influenciou.",
        "summary": "{count} alimentos em {cats} de {total_cats} grupos e {colors} cores; {minimal}% minimamente processados, {ultra}% ultraprocessados.",
        "balance_diverse": "Um conjunto variado: vários grupos e cores para observar.",
        "balance_growing": "Uma variedade em crescimento: alguns grupos ou cores podem ser explorados como opções.",
        "balance_narrow": "Um conjunto estreito por enquanto: pequenas adições prazerosas são opções para explorar.",
        "limits": "Limites honestos: apenas informação geral. Não substitui profissional de saúde ou nutrição, não faz diagnóstico, não prescreve dieta e não define metas calóricas. As necessidades individuais variam; se os sintomas persistirem, procure um profissional.",
    },
    "es": {
        "cat_vegetable": "Las verduras aportan color, textura crujiente y fibra al plato.",
        "cat_fruit": "La fruta añade dulzor natural, agua y fibra.",
        "cat_protein": "Los alimentos con proteína ayudan a que la comida sacie por más tiempo.",
        "cat_grain": "Los granos y cereales dan la base del plato y energía constante.",
        "cat_dairy": "Los lácteos son una de las formas de aportar cremosidad y proteína.",
        "cat_drink": "Las bebidas también cuentan: lo que llena el vaso es parte de la comida.",
        "cat_snack": "Los aperitivos son parte de la vida real; notarlos ya es un comienzo.",
        "proc_minimal": "Mínimamente procesado: cerca de como viene de la naturaleza o de una cocina sencilla.",
        "proc_processed": "Procesado: hecho con sal, azúcar, aceite u otros ingredientes añadidos.",
        "proc_ultra": "Ultraprocesado: receta industrial, generalmente con muchos aditivos.",
        "note_fiber": "Marcado como rico en fibra.",
        "note_satiating": "Marcado como saciante (ayuda a sentirse lleno).",
        "note_color": "Color registrado",
        "swap_ultra_option": "Opción para explorar: un alimento mínimamente procesado del mismo grupo que {name}, cuando sea fácil y agradable.",
        "swap_drink_option": "Opción para explorar: agua o una bebida sin azúcar junto a {name} o en su lugar, si te sienta bien.",
        "swap_add_vegetable": "Opción para explorar: añadir una verdura que te guste, en cualquier cantidad, para traer otro color.",
        "swap_add_fruit": "Opción para explorar: una fruta que disfrutes como parte de una comida o aperitivo.",
        "swap_add_protein": "Opción para explorar: un alimento con proteína que te guste, para ver cómo cambia la saciedad.",
        "swap_add_grain": "Opción para explorar: un grano o cereal que te guste como base del plato.",
        "swap_fiber_option": "Opción para explorar: un alimento rico en fibra (verduras, fruta, frijoles, avena) y observar cómo te sientes.",
        "swap_color_option": "Opción para explorar: un color más en el plato, solo para ver y probar la diferencia.",
        "swap_keep_variety": "Opción para mantener: este conjunto ya muestra varios grupos y colores; nota qué disfrutas más.",
        "step_notice": "Nota el hambre antes de comer y la saciedad después, sin juzgar ninguna de las dos.",
        "step_slow": "Prueba unos bocados más lentos y nota el sabor, la textura y la temperatura.",
        "step_colors": "Mira los colores del plato y nómbralos, como en un puesto de mercado.",
        "step_satisfaction": "Después de comer, anota la satisfacción del 1 al 5 y qué la influyó.",
        "summary": "{count} alimentos en {cats} de {total_cats} grupos y {colors} colores; {minimal}% mínimamente procesados, {ultra}% ultraprocesados.",
        "balance_diverse": "Un conjunto variado: varios grupos y colores para observar.",
        "balance_growing": "Una variedad en crecimiento: algunos grupos o colores pueden explorarse como opciones.",
        "balance_narrow": "Un conjunto estrecho por ahora: pequeñas adiciones agradables son opciones para explorar.",
        "limits": "Límites honestos: solo información general. No sustituye a un profesional de la salud o la nutrición, no hace diagnósticos, no prescribe dietas y no fija metas calóricas. Las necesidades individuales varían; si los síntomas persisten, busca a un profesional.",
    },
}


def _lang(lang):
    return lang if lang in LANGS else "en"


def validate(foods):
    if not isinstance(foods, list) or not foods:
        raise ValueError("foods must be a non-empty list")
    for i, f in enumerate(foods):
        if not isinstance(f, dict):
            raise ValueError(f"food #{i + 1} must be an object")
        if not isinstance(f.get("name"), str) or not f["name"].strip():
            raise ValueError(f"food #{i + 1} without name")
        if f.get("category") not in CATEGORIES:
            raise ValueError(
                f"unknown category for {f['name']}: {f.get('category')!r} "
                f"(expected one of {', '.join(CATEGORIES)})")
        if f.get("processing") not in PROCESSING:
            raise ValueError(
                f"unknown processing for {f['name']}: {f.get('processing')!r} "
                f"(expected one of {', '.join(PROCESSING)})")
        if "color" in f and f["color"] is not None and not isinstance(f["color"], str):
            raise ValueError(f"color for {f['name']} must be a string")
        for flag in ("fiberRich", "satiating"):
            if flag in f and not isinstance(f[flag], bool):
                raise ValueError(f"{flag} for {f['name']} must be true or false")
    return foods


def _pct(part, total):
    return round(100.0 * part / total, 1) if total else 0.0


def gentle_swaps(foods, lang="en"):
    """Gentle options as codes + plain text. Options only, never orders."""
    t = TEXTS[_lang(lang)]
    cats = {f["category"] for f in foods}
    colors = {(f.get("color") or "").strip().lower() for f in foods if f.get("color")}
    swaps = []

    def add(code, **kw):
        swaps.append({"code": code, "text": t[code].format(**kw) if kw else t[code]})

    for f in foods:
        if f["processing"] == "ultra" and f["category"] == "drink":
            add("swap_drink_option", name=f["name"])
        elif f["processing"] == "ultra":
            add("swap_ultra_option", name=f["name"])
    if "vegetable" not in cats:
        add("swap_add_vegetable")
    if "fruit" not in cats:
        add("swap_add_fruit")
    if "protein" not in cats:
        add("swap_add_protein")
    if "grain" not in cats:
        add("swap_add_grain")
    if not any(f.get("fiberRich") for f in foods):
        add("swap_fiber_option")
    if len(colors) < 3:
        add("swap_color_option")
    if not swaps:
        add("swap_keep_variety")
    return swaps[:6]


def analyze(foods, lang="en"):
    validate(foods)
    lang = _lang(lang)
    t = TEXTS[lang]
    n = len(foods)
    by_cat = Counter(f["category"] for f in foods)
    by_proc = Counter(f["processing"] for f in foods)
    colors = sorted({(f.get("color") or "").strip().lower()
                     for f in foods if f.get("color") and f["color"].strip()})
    cats_present = [c for c in CATEGORIES if by_cat.get(c)]
    diversity = _pct(len(cats_present), len(CATEGORIES))
    minimal_share = _pct(by_proc.get("minimal", 0), n)
    ultra_share = _pct(by_proc.get("ultra", 0), n)
    if len(cats_present) >= 5 and len(colors) >= 4:
        balance_code = "balance_diverse"
    elif len(cats_present) >= 3 or len(colors) >= 3:
        balance_code = "balance_growing"
    else:
        balance_code = "balance_narrow"

    cards = []
    for f in foods:
        notes = []
        if f.get("fiberRich"):
            notes.append(t["note_fiber"])
        if f.get("satiating"):
            notes.append(t["note_satiating"])
        if f.get("color"):
            notes.append(f"{t['note_color']}: {f['color']}")
        cards.append({
            "name": f["name"], "category": f["category"],
            "processing": f["processing"], "color": f.get("color"),
            "fiberRich": bool(f.get("fiberRich")), "satiating": bool(f.get("satiating")),
            "card_code": f"cat_{f['category']}",
            "card": t[f"cat_{f['category']}"],
            "processing_note": t[f"proc_{f['processing']}"],
            "notes": notes,
        })

    return {
        "agent": "ara1106", "date": "2026-12-17", "lang": lang, "count": n,
        "plate_balance": {
            "categories_present": cats_present,
            "categories_total": len(CATEGORIES),
            "category_diversity_pct": diversity,
            "colors": colors, "color_count": len(colors),
            "by_category": {c: by_cat.get(c, 0) for c in CATEGORIES},
            "by_processing": {p: by_proc.get(p, 0) for p in PROCESSING},
            "processing_share_pct": {p: _pct(by_proc.get(p, 0), n) for p in PROCESSING},
            "fiber_rich_count": sum(1 for f in foods if f.get("fiberRich")),
            "satiating_count": sum(1 for f in foods if f.get("satiating")),
            "balance_code": balance_code, "balance": t[balance_code],
        },
        "foods": cards,
        "gentle_swaps": gentle_swaps(foods, lang),
        "summary": t["summary"].format(
            count=n, cats=len(cats_present), total_cats=len(CATEGORIES),
            colors=len(colors), minimal=minimal_share, ultra=ultra_share),
        "next_steps": [{"code": c, "text": t[c]} for c in
                       ("step_notice", "step_slow", "step_colors", "step_satisfaction")],
        "limits": t["limits"],
    }


def demo_foods():
    """Fixed fictional foods for the deterministic offline demo."""
    return [
        {"name": "Carrot sticks", "category": "vegetable", "processing": "minimal",
         "color": "orange", "fiberRich": True, "satiating": False},
        {"name": "Leafy salad", "category": "vegetable", "processing": "minimal",
         "color": "green", "fiberRich": True, "satiating": False},
        {"name": "Apple", "category": "fruit", "processing": "minimal",
         "color": "red", "fiberRich": True, "satiating": True},
        {"name": "Grilled chicken", "category": "protein", "processing": "minimal",
         "color": "beige", "fiberRich": False, "satiating": True},
        {"name": "Brown rice", "category": "grain", "processing": "minimal",
         "color": "brown", "fiberRich": True, "satiating": True},
        {"name": "Plain yogurt", "category": "dairy", "processing": "processed",
         "color": "white", "fiberRich": False, "satiating": True},
        {"name": "Cheese slice", "category": "dairy", "processing": "processed",
         "color": "yellow", "fiberRich": False, "satiating": True},
        {"name": "Water", "category": "drink", "processing": "minimal",
         "color": "clear", "fiberRich": False, "satiating": False},
        {"name": "Soda", "category": "drink", "processing": "ultra",
         "color": "amber", "fiberRich": False, "satiating": False},
        {"name": "Potato chips", "category": "snack", "processing": "ultra",
         "color": "golden", "fiberRich": False, "satiating": False},
    ]


CAT_COLORS = {"vegetable": "#84cc16", "fruit": "#fb7185", "protein": "#f59e0b",
              "grain": "#e7c873", "dairy": "#f5ead6", "drink": "#38bdf8",
              "snack": "#c084fc"}
PROC_COLORS = {"minimal": "#84cc16", "processed": "#fbbf24", "ultra": "#e4572e"}


def chart_svg(foods):
    """Deterministic terracotta/cream plate-balance chart."""
    s = analyze(foods)
    b = s["plate_balance"]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 520" role="img" '
           'aria-label="Plate balance by category and processing">',
           '<rect width="880" height="520" fill="#1d100b"/>',
           '<rect width="880" height="14" fill="#c65d3a"/>',
           '<text x="40" y="58" font-family="monospace" font-size="25" font-weight="700" '
           'fill="#f7ead9">ARA 1106 — Plate balance (night market)</text>',
           f'<text x="40" y="88" font-family="monospace" font-size="15" fill="#e8c39e">'
           f'{escape(s["summary"])}</text>']
    max_cat = max(b["by_category"].values()) or 1
    y = 122
    for cat in CATEGORIES:
        v = b["by_category"][cat]
        w = 470 * v / max_cat
        out.append(f'<text x="40" y="{y + 17}" font-family="monospace" font-size="15" '
                   f'fill="#f7ead9">{cat}</text>')
        out.append(f'<rect x="170" y="{y}" width="{w:.1f}" height="24" rx="12" '
                   f'fill="{CAT_COLORS[cat]}"/>')
        out.append(f'<text x="{182 + w:.1f}" y="{y + 17}" font-family="monospace" '
                   f'font-size="15" fill="#f7ead9">{v}</text>')
        y += 38
    y += 14
    out.append(f'<text x="40" y="{y}" font-family="monospace" font-size="16" '
               f'font-weight="700" fill="#f7ead9">Processing share</text>')
    y += 16
    x = 40.0
    for proc in PROCESSING:
        share = b["processing_share_pct"][proc]
        w = 800 * share / 100.0
        if w > 0:
            out.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="34" '
                       f'fill="{PROC_COLORS[proc]}"/>')
            out.append(f'<text x="{x + 10:.1f}" y="{y + 22}" font-family="monospace" '
                       f'font-size="14" fill="#1d100b">{proc} {share}%</text>')
        x += w
    out.append(f'<text x="40" y="{y + 72}" font-family="monospace" font-size="13" '
               f'fill="#e8c39e">General information only — not medical or nutrition advice.</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
