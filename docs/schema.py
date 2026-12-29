"""Vykreslí schéma úrovní do docs/schema-svetle.svg a docs/schema-tmave.svg.

Spuštění: python -X utf8 docs/schema.py
"""
from pathlib import Path

BLOKY = [
    ("BLOK 1 · P0–P3", ["Právní korpus, sémantika", "a stavový automat"], [
        ("P0", "Archiv", ["právní korpus"], "hotovo"),
        ("P1", "Odkazy", ["vazby mezi ustanoveními"], "hotovo"),
        ("P2", "Význam", ["sémantika,", "počítání vektorů"], "hotovo"),
        ("P3", "Proces", ["stavový automat,", "procesní trasy"], "hotovo"),
    ]),
    ("BLOK 2 · P4–P5", ["Matematické jádro", "a výstup"], [
        ("P4", "Důkazy", ["tvrzení v Leanu 4,", "ověřená jádrem"], "hotovo"),
        ("P5", "Zpráva", ["finální prezentace", "nálezů"], "hotovo"),
    ]),
    ("BLOK 3 · P6–P10", ["Empirické a reformní", "dopady"], [
        ("P6", "Dopady", ["návrh simulátoru"], "navrh"),
        ("P7–10", "Další etapy", ["modelace, simulace,", "zapojení agentů"], "zamer"),
    ]),
]
LEGENDA = [("hotovo", "hotové u prvního zákona"), ("navrh", "návrh"), ("zamer", "záměr, nezačato")]

BARVY = {
    "svetle": dict(sloupec="#f6f8fa", okraj="#d0d7de", karta="#ffffff", text="#1f2328", popis="#59636e",
                   hotovo=("#1a7f5a", "#ffffff"), navrh=("#b7791f", "#ffffff"), zamer=("#8c959f", "#ffffff")),
    "tmave": dict(sloupec="#151b23", okraj="#3d444d", karta="#0d1117", text="#f0f6fc", popis="#9198a1",
                  hotovo=("#2f9e75", "#06130d"), navrh=("#d9a441", "#1c1303"), zamer=("#6e7681", "#ffffff")),
}

SIRKA, OKRAJ, MEZERA, PAD = 900, 6, 36, 14
SLOUPEC = (SIRKA - 2 * OKRAJ - 2 * MEZERA) / 3
HLAVICKA, TELO, ROZESTUP = 88, 324, 12
VYSKA_SLOUPCE = HLAVICKA + TELO + PAD
VYSKA = OKRAJ + VYSKA_SLOUPCE + 44


def text(x, y, obsah, velikost, barva, tucne=False, kotva="start", dalsi=""):
    vaha = ' font-weight="600"' if tucne else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{velikost}" fill="{barva}"{vaha} text-anchor="{kotva}"{dalsi}>{obsah}</text>'


def kresli(b):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIRKA} {VYSKA}" role="img" '
         'font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',\'Noto Sans\',Helvetica,Arial,sans-serif">',
         "<title>Úrovně prověřování zákona ve třech blocích</title>"]
    for i, (stitek, nadpis, karty) in enumerate(BLOKY):
        x = OKRAJ + i * (SLOUPEC + MEZERA)
        o.append(f'<rect x="{x:.1f}" y="{OKRAJ}" width="{SLOUPEC:.1f}" height="{VYSKA_SLOUPCE}" rx="12" fill="{b["sloupec"]}" stroke="{b["okraj"]}"/>')
        o.append(text(x + PAD, OKRAJ + 25, stitek, 11.5, b["popis"], True, dalsi=' letter-spacing="0.8"'))
        for j, radek in enumerate(nadpis):
            o.append(text(x + PAD, OKRAJ + 48 + 20 * j, radek, 16.5, b["text"], True))
        vyska = (TELO - ROZESTUP * (len(karty) - 1)) / len(karty)
        for j, (kod, nazev, popis, stav) in enumerate(karty):
            y = OKRAJ + HLAVICKA + j * (vyska + ROZESTUP)
            plna, na_plne = b[stav]
            carky = ' stroke-dasharray="5 4"' if stav == "zamer" else ""
            o.append(f'<rect x="{x + PAD:.1f}" y="{y:.1f}" width="{SLOUPEC - 2 * PAD:.1f}" height="{vyska:.1f}" rx="8" fill="{b["karta"]}" stroke="{plna}" stroke-width="1.4"{carky}/>')
            sirka_kodu = 56 if len(kod) > 2 else 38
            stred = y + vyska / 2
            o.append(f'<rect x="{x + PAD + 12:.1f}" y="{stred - 14:.1f}" width="{sirka_kodu}" height="28" rx="7" fill="{plna}"/>')
            o.append(text(x + PAD + 12 + sirka_kodu / 2, stred + 5, kod, 14, na_plne, True, "middle"))
            tx = x + PAD + 12 + sirka_kodu + 12
            ty = stred - (18 + 17 * len(popis)) / 2 + 14
            o.append(text(tx, ty, nazev, 15.5, b["text"], True))
            for k, radek in enumerate(popis):
                o.append(text(tx, ty + 18 + 17 * k, radek, 13, b["popis"]))
        if i < 2:
            ax, ay = x + SLOUPEC + 7, OKRAJ + VYSKA_SLOUPCE / 2
            carky = ' stroke-dasharray="4 4"' if i == 1 else ""
            o.append(f'<path d="M{ax:.1f} {ay}h21" fill="none" stroke="{b["popis"]}" stroke-width="2"{carky}/>')
            o.append(f'<path d="M{ax + 15:.1f} {ay - 6}l7 6l-7 6" fill="none" stroke="{b["popis"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    x, y = OKRAJ + 2, OKRAJ + VYSKA_SLOUPCE + 26
    for stav, popis in LEGENDA:
        carky = ' stroke-dasharray="3 2"' if stav == "zamer" else ""
        vypln = "none" if stav == "zamer" else b[stav][0]
        o.append(f'<rect x="{x}" y="{y - 11}" width="13" height="13" rx="3" fill="{vypln}" stroke="{b[stav][0]}" stroke-width="1.4"{carky}/>')
        o.append(text(x + 20, y, popis, 13, b["popis"]))
        x += 48 + 7 * len(popis)
    return "\n".join(o + ["</svg>", ""])


for jmeno, barvy in BARVY.items():
    (Path(__file__).parent / f"schema-{jmeno}.svg").write_text(kresli(barvy), encoding="utf-8", newline="\n")
