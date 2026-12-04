"""
Logo v2 di Ledino: Clawd con bocca e antenna a pixel, tutto centrato su una
testa larga 13. Da un'unica griglia rigenera:

    docs/img/favicon.svg        logo (pixel pieni su tessera scura)
    docs/img/cover_soggetto.svg soggetto della cover (LED tondi con bagliore)
    docs/img/cover_*.svg        cover orizzontale e verticale (fondo + soggetto)
    docs/index.html             favicon inline della pagina
    icona.ico                   icona dell'app (collegamento, menu Start)
    brand/logo/*.svg, brand/png/*.png   tutte le versioni del logo (vedi brand/README.md)

    python tool/make_logo.py       # serve fonttools: pip install fonttools

Il logo v1 è archiviato in brand/v1/.
"""
import re
from pathlib import Path
from urllib.parse import quote

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "docs" / "img"
BRAND = ROOT / "brand"
FONT = BRAND / "font" / "SpaceGrotesk-Bold.ttf"
LIGHT_TEXT, DARK_TEXT, PAPER = "#f1ece4", "#17121a", "#f5f1ea"

BG = "#17121a"        # fondo della cover
EYE = "#18161a"       # occhi
COL = {"#": "#d97757", "*": "#ff8a4c", "+": "#ffd2b8", "o": "#f5ece1"}  # corpo, LED antenna, riflesso, bocca
GRID = [                  # 17 colonne, asse sulla colonna 8
    ".......***.......",  # palla dell'antenna, 5 px
    "......*+***......",
    "......*****......",
    "......*****......",
    ".......***.......",
    "........#........",  # stelo
    "........#........",
    "........#........",
    "..#############..",  # testa larga 13
    "..#############..",
    "..###.#####.###..",  # occhi 1x2
    "#####.#####.#####",  # chele
    "#################",
    "..####ooooo####..",  # bocca 5
    "..#####ooo#####..",
    "..#############..",
    "...#.#.....#.#...",  # zampe
    "...#.#.....#.#...",
]
W, H = len(GRID[0]), len(GRID)
EYES = {(x, y) for y, row in enumerate(GRID) for x, ch in enumerate(row)
        if ch == "." and 8 <= y <= 15 and 2 <= x <= 14}   # buchi dentro la testa


def lit():
    """Pixel accesi più gli occhi pieni: sulle versioni trasparenti un buco prenderebbe il colore del fondo."""
    return [(x, y, COL[ch]) for y, row in enumerate(GRID) for x, ch in enumerate(row) if ch in COL] +            [(x, y, EYE) for x, y in sorted(EYES)]


def favicon() -> str:
    s, ox, oy = 3, (64 - 3 * W) / 2, (64 - 3 * H) / 2
    px = "".join(f'<rect x="{ox + x * s:g}" y="{oy + y * s:g}" width="3" height="3" fill="{c}"/>' for x, y, c in lit())
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" shape-rendering="crispEdges">\n'
            f'<rect width="64" height="64" rx="14" fill="{BG}" shape-rendering="auto"/>\n{px}\n</svg>\n')


def soggetto_body(fid: str) -> str:
    """LED tondi: stesso passo (28) e base (cy 644) del soggetto v1, centrati su x 252."""
    p, x0, y0 = 28, 252 - 28 * (W - 1) // 2, 644 - 28 * (H - 1)
    dots = "".join(f'<circle cx="{x0 + x * p}" cy="{y0 + y * p}" r="11.5" fill="{c}"/>' for x, y, c in lit())
    return (f'<defs><filter id="{fid}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="14"/></filter></defs>\n'
            f'<g opacity=".55" filter="url(#{fid})">{dots}</g>\n<g>{dots}</g>\n')


def cover(path: Path):
    """Tiene il fondo della cover e sostituisce solo il blocco del soggetto (con le sue misure)."""
    t = path.read_text(encoding="utf-8")
    head, sog = t.split("</svg><svg x=", 1)
    attrs = re.match(r'("[^>]*?)>', sog).group(1)
    path.write_text(f"{head}</svg><svg x={attrs}>\n{soggetto_body('s-bagliore')}</svg></svg>", encoding="utf-8")


def ico():
    big = 256
    s = big * 3 // 64                       # 12 px per cella
    ox, oy = (big - s * W) // 2, (big - s * H) // 2
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, big - 1, big - 1), radius=big * 14 // 64, fill=BG)
    for x, y, c in lit():
        d.rectangle((ox + x * s, oy + y * s, ox + (x + 1) * s - 1, oy + (y + 1) * s - 1), fill=c)
    # ponytail: sotto i 32 px è un ridimensionamento, l'antenna si impasta; una griglia dedicata se serve nitida a 16
    sizes = (256, 128, 64, 48, 32, 24, 16)
    img.save(ROOT / "icona.ico", sizes=[(n, n) for n in sizes])


def page_favicon(svg: str):
    p = ROOT / "docs" / "index.html"
    t = p.read_text(encoding="utf-8")
    t, n = re.subn(r'(<link rel="icon" type="image/svg\+xml" href=")data:image/svg\+xml,[^"]*"',
                   lambda m: m.group(1) + "data:image/svg+xml," + quote(svg, safe="") + '"', t)
    assert n == 1, "favicon inline non trovato in index.html"
    p.write_text(t, encoding="utf-8")


# --- brand/ -------------------------------------------------------------------

def mascot_svg() -> str:
    px = "".join(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{c}"/>' for x, y, c in lit())
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W * 24}" height="{H * 24}" '
            f'shape-rendering="crispEdges">\n{px}\n</svg>\n')


# Logotipo: "ledino" in Space Grotesk Bold, tracking -0.03em, tracciato in path (niente font da installare).
# ponytail: niente kerning GPOS, a questa spaziatura non si nota; usare hb-shape se un giorno serve
WORD, TRACK = "ledino", -30          # unità del font (1000/em)
S, F = 7, 100                        # lato del pixel mascotte, corpo del testo: la "l" (700) va da testa a piedi


def word_glyphs():
    from fontTools.ttLib import TTFont
    f = TTFont(FONT)
    cmap, hmtx = f.getBestCmap(), f["hmtx"]
    x, out = 0, []
    for ch in WORD:
        g = cmap[ord(ch)]
        out.append((ch, g, x))
        x += hmtx[g][0] + TRACK
    return f, out, x - TRACK


def word_path(scale, ox, baseline) -> str:
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    f, glyphs, _ = word_glyphs()
    gs, d = f.getGlyphSet(), ""
    for _, g, x in glyphs:
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (scale, 0, 0, -scale, ox + x * scale, baseline)))
        d += pen.getCommands()
    return d


def lockup_geom(word_only=False):
    pad, gap = 32, 36
    width = word_glyphs()[2] * F / 1000
    if word_only:
        return pad, pad + F * 0.7, width + 2 * pad, F * 0.7 + F * 0.014 + 2 * pad
    tx = pad + W * S + gap
    return tx, pad + H * S, tx + width + pad, H * S + 2 * pad


def lockup_svg(text_col, word_only=False) -> str:
    tx, base, w, h = lockup_geom(word_only)
    m = "" if word_only else "".join(
        f'<rect x="{32 + x * S}" y="{32 + y * S}" width="{S}" height="{S}" fill="{c}"/>' for x, y, c in lit())
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}">\n'
            f'<g shape-rendering="crispEdges">{m}</g>\n<path fill="{text_col}" d="{word_path(F / 1000, tx, base)}"/>\n</svg>\n')


def lockup_png(text_col, bg, scale, word_only=False) -> Image.Image:
    from PIL import ImageFont
    tx, base, w, h = lockup_geom(word_only)
    img = Image.new("RGBA", (round(w * scale), round(h * scale)), bg or (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if not word_only:
        for x, y, c in lit():
            x0, y0 = (32 + x * S) * scale, (32 + y * S) * scale
            d.rectangle((round(x0), round(y0), round(x0 + S * scale) - 1, round(y0 + S * scale) - 1), fill=c)
    font = ImageFont.truetype(str(FONT), round(F * scale))
    for ch, _, x in word_glyphs()[1]:
        d.text(((tx + x * F / 1000) * scale, base * scale), ch, font=font, fill=text_col, anchor="ls")
    return img


def icon_png(n: int) -> Image.Image:
    big = 1024
    s = big * 3 // 64
    ox, oy = (big - s * W) // 2, (big - s * H) // 2
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, big - 1, big - 1), radius=big * 14 // 64, fill=BG)
    for x, y, c in lit():
        d.rectangle((ox + x * s, oy + y * s, ox + (x + 1) * s - 1, oy + (y + 1) * s - 1), fill=c)
    return img.resize((n, n), Image.LANCZOS)


def brand(svg_icon: str):
    logo, png = BRAND / "logo", BRAND / "png"
    logo.mkdir(parents=True, exist_ok=True)
    png.mkdir(parents=True, exist_ok=True)
    files = {
        "ledino-icona.svg": svg_icon,
        "ledino-mascotte.svg": mascot_svg(),
        "ledino-led.svg": (IMG / "cover_soggetto.svg").read_text(encoding="utf-8"),
        "ledino-orizzontale-su-scuro.svg": lockup_svg(LIGHT_TEXT),
        "ledino-orizzontale-su-chiaro.svg": lockup_svg(DARK_TEXT),
        "ledino-scritta-su-scuro.svg": lockup_svg(LIGHT_TEXT, True),
        "ledino-scritta-su-chiaro.svg": lockup_svg(DARK_TEXT, True),
    }
    for name, body in files.items():
        (logo / name).write_text(body, encoding="utf-8")
    for n in (1024, 512, 256, 64, 32, 16):
        icon_png(n).save(png / f"ledino-icona-{n}.png")
    m = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for x, y, c in lit():
        m.putpixel((x, y), Image.new("RGB", (1, 1), c).getpixel((0, 0)))
    m.resize((W * 30, H * 30), Image.NEAREST).save(png / "ledino-mascotte-510.png")
    lockup_png(LIGHT_TEXT, BG, 2).save(png / "ledino-orizzontale-scuro.png")
    lockup_png(DARK_TEXT, PAPER, 2).save(png / "ledino-orizzontale-chiaro.png")
    lockup_png(LIGHT_TEXT, None, 2).save(png / "ledino-orizzontale-su-scuro-trasparente.png")
    lockup_png(DARK_TEXT, None, 2).save(png / "ledino-orizzontale-su-chiaro-trasparente.png")


if __name__ == "__main__":
    assert all(len(r) == W for r in GRID)
    assert all(r.replace("+", "*") == r[::-1].replace("+", "*") for r in GRID), "logo non simmetrico"
    assert len(EYES) == 4, EYES
    svg = favicon()
    (IMG / "favicon.svg").write_text(svg, encoding="utf-8")
    (IMG / "cover_soggetto.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-40 -40 584 740" width="584" height="740">\n'
        f'{soggetto_body("bagliore")}</svg>\n', encoding="utf-8")
    for name in ("cover_orizzontale.svg", "cover_verticale.svg"):
        cover(IMG / name)
    page_favicon(svg)
    ico()
    brand(svg)
    print("favicon, cover, index.html, icona.ico, brand/ rigenerati")
