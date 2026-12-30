#!/usr/bin/env python3
"""
Generează 9 dintre figurile lucrării (PNG, 300 DPI, 2× supersampling Lanczos).
Numerele sunt cele din lucrare, în ordinea apariției; numele fișierelor nu se
schimbă odată cu ele. Legenda fiecărei figuri este tipărită sub imagine, de
aceea imaginile nu conțin număr, titlu sau trimitere la capitol.

  Fig. 3   -> fig5_metodologie_pipeline.png                   (Metodologie)
  Fig. 18  -> fig1_harta_romania_hip016.png                   (Ipoteza I · HIP-016)
  Fig. 19  -> fig4_anatomia_pacii_perechi_oglinda_hip019.png  (Ipoteza II · HIP-019)
  Fig. 20  -> fig2_graf_motor_bistratificat_hip017.png        (Ipoteza III · HIP-017 + HIP-007)
  Fig. 21  -> fig9_anatomia_bucurestiului_480_hip020.png      (București · HIP-020)
  Fig. 24  -> fig8_audit_nlp_terorist_20dec_v2.png            (Ipoteza VI · HIP-003)
  Fig. 25  -> fig7_audit_matematic_si_cedo_v2.png             (Ipoteza VII · HIP-011 + HIP-013)
  Fig. 26  -> fig6_audit_pista_sovietica_v2.png               (Ipoteza VIII · HIP-012 + HIP-010 + HIP-005)
  Fig. 40  -> fig3_doua_revolutii_decuplate_hip018.png        (Ipoteza I · HIP-018)
  (Fig. 22, 23, 27, 28 și 41 -> scripturi/generate_pillar3_figures.py)

Lizibilitate: în PDF imaginea are cel mult 78 mm înălțime și 173 mm lățime.
La 1860 px lățime, textul are cel puțin 20 px (23 px în Fig. 18 și 40, mai înalte).

Surse geometrice: geoBoundaries ROU ADM1 (CC BY 4.0) — date/rou_adm1.geojson
Rulare:
    python3 scripturi/generate_macro_figures.py
"""

import json
import math
import pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
GEO_PATH = ROOT / "date" / "rou_adm1.geojson"
OUT_DIR = ROOT / "figuri"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Editorial typography (verified 0 missing Romanian diacritics & math glyphs)
FONT_DISPLAY = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf"
FONT_SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
FONT_SERIF_R = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
FONT_SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
FONT_SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"
FONT_MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
FONT_MONO_R = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

# Harmonized Archival Editorial Palette (matches index.html CSS custom properties)
PAPER = "#FAF9F6"
STONE = "#F2EFE9"
STONE_DEEP = "#E6E0D6"
WHITE = "#FFFFFF"
RULE = "#D8D2C7"
RULE_STRONG = "#B5ADA0"
GRID = "#E8E3DA"
INK = "#16181D"
INK2 = "#3A3F4B"
MUTED = "#646A78"

BURG = "#8B1E24"
BURG_MID = "#B5484B"
BURG_SOFT = "#F5E9EA"
OXFORD = "#1D3557"
OXFORD_MID = "#4A6B8A"
OXFORD_SOFT = "#ECF0F5"
FOREST = "#245B43"
FOREST_MID = "#4E826A"
FOREST_SOFT = "#E9F1ED"
OCHRE = "#9C6718"
OCHRE_SOFT = "#F6F0E2"
PETROL = "#1B5E6E"
PETROL_SOFT = "#E7F1F3"
VIOLET = "#5C4D7D"
WARM_BAR = "#C4BDB0"

S = 2  # 2x Lanczos supersampling for razor-sharp vectors and typography
M = 24  # Outer horizontal margin


def FD(size):
    return ImageFont.truetype(FONT_DISPLAY, int(round(size * S)))


def FSB(size):
    return ImageFont.truetype(FONT_SERIF_B, int(round(size * S)))


def FSR(size):
    return ImageFont.truetype(FONT_SERIF_R, int(round(size * S)))


def FSI(size):
    return ImageFont.truetype(FONT_SERIF_I, int(round(size * S)))


def FB(size):
    return ImageFont.truetype(FONT_SANS_B, int(round(size * S)))


def FR(size):
    return ImageFont.truetype(FONT_SANS_R, int(round(size * S)))


def FI(size):
    return ImageFont.truetype(FONT_SANS_I, int(round(size * S)))


def FMB(size):
    return ImageFont.truetype(FONT_MONO_B, int(round(size * S)))


def FMR(size):
    return ImageFont.truetype(FONT_MONO_R, int(round(size * S)))


def sc(v):
    return int(round(v * S))


def line(d, x0, y0, x1, y1, color=RULE, width=1.0):
    d.line([x0 * S, y0 * S, x1 * S, y1 * S], fill=color, width=max(1, sc(width)))


def rect(d, x0, y0, x1, y1, fill=None, outline=None, width=1.0, radius=0):
    box = [x0 * S, y0 * S, x1 * S, y1 * S]
    w = max(1, sc(width)) if outline else 0
    if radius > 0:
        d.rounded_rectangle(box, radius=radius * S, fill=fill, outline=outline, width=w)
    else:
        d.rectangle(box, fill=fill, outline=outline, width=w)


def circle(d, cx, cy, r, fill=None, outline=None, width=1.0):
    w = max(1, sc(width)) if outline else 0
    d.ellipse(
        [(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S],
        fill=fill,
        outline=outline,
        width=w,
    )


def text_wh(d, txt, font):
    bb = d.textbbox((0, 0), txt, font=font)
    return (bb[2] - bb[0]) / S, (bb[3] - bb[1]) / S


def txt(d, x, y, s, font, fill=INK, anchor="lt"):
    d.text((x * S, y * S), s, font=font, fill=fill, anchor=anchor)


def wrap(d, s, font, max_w):
    words = s.split()
    lines, cur = [], []
    for w in words:
        cand = " ".join(cur + [w])
        cw, _ = text_wh(d, cand, font)
        if cw <= max_w or not cur:
            cur.append(w)
        else:
            lines.append(" ".join(cur))
            cur = [w]
    if cur:
        lines.append(" ".join(cur))
    return lines


def draw_wrapped(d, x, y, s, font, max_w, fill=INK2, line_h=21):
    """Scrie un paragraf; liniile sunt ancorate pe linia de bază, ca distanța să fie egală."""
    base = y + 0.75 * font.size / S
    for ln in wrap(d, s, font, max_w):
        txt(d, x, base, ln, font, fill=fill, anchor="ls")
        base += line_h
        y += line_h
    return y


def draw_arrow(d, x0, y0, x1, y1, color=INK, width=2.2, head_len=11, head_w=6.5):
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    if L < 1e-6:
        return
    ux, uy = dx / L, dy / L
    sx1 = x1 - ux * (head_len * 0.72)
    sy1 = y1 - uy * (head_len * 0.72)
    d.line([x0 * S, y0 * S, sx1 * S, sy1 * S], fill=color, width=max(1, sc(width)))
    px, py = -uy, ux
    bx, by = x1 - ux * head_len, y1 - uy * head_len
    tri = [
        (x1 * S, y1 * S),
        ((bx + px * head_w) * S, (by + py * head_w) * S),
        ((bx - px * head_w) * S, (by - py * head_w) * S),
    ]
    d.polygon(tri, fill=color)


def draw_dashed_poly(d, pts_xy, color, width=2.8, dash=11, gap=7):
    w = max(1, sc(width))
    for i in range(len(pts_xy) - 1):
        x0, y0 = pts_xy[i]
        x1, y1 = pts_xy[i + 1]
        seg = math.hypot(x1 - x0, y1 - y0)
        if seg < 1e-3:
            continue
        ux, uy = (x1 - x0) / seg, (y1 - y0) / seg
        dist = 0.0
        while dist < seg:
            d2 = min(dist + dash, seg)
            d.line(
                [
                    (x0 + ux * dist) * S,
                    (y0 + uy * dist) * S,
                    (x0 + ux * d2) * S,
                    (y0 + uy * d2) * S,
                ],
                fill=color,
                width=w,
            )
            dist += dash + gap


def canvas(W, H):
    """Pânză pe fond de hârtie, fără antet: legenda este tipărită sub imagine."""
    img = Image.new("RGB", (W * S, H * S), PAPER)
    return img, ImageDraw.Draw(img)


def source_line(d, W, H, sources):
    txt(d, M, H - 20, "Surse: " + sources, FR(20), MUTED, anchor="lm")


def finish_canvas(img, out_path):
    w, h = img.size
    final = img.resize((w // S, h // S), Image.Resampling.LANCZOS)
    final.save(out_path, dpi=(300, 300), optimize=True)
    print(
        f"[OK] {out_path.name} ({final.size[0]}x{final.size[1]}, {out_path.stat().st_size // 1024} KB)"
    )


def draw_switch_glyph(d, cx, cy, state):
    """Tufte-style editorial switch glyph: filled forest circle (Da), burgundy cross (Nu),
    half-ochre circle (Parțial), grey circle with a bar (Neconsemnat)."""
    r = 10.5
    if state == "Da":
        circle(d, cx, cy, r, fill=FOREST)
        # subtle crisp white check mark inside
        d.line(
            [(cx - 4.5) * S, (cy + 0.5) * S, (cx - 1.2) * S, (cy + 4.0) * S],
            fill=WHITE,
            width=sc(2.3),
        )
        d.line(
            [(cx - 1.5) * S, (cy + 3.8) * S, (cx + 4.8) * S, (cy - 3.6) * S],
            fill=WHITE,
            width=sc(2.3),
        )
    elif state == "Nu":
        circle(d, cx, cy, r, fill=BURG_SOFT, outline=BURG, width=2.0)
        d.line(
            [(cx - 4.2) * S, (cy - 4.2) * S, (cx + 4.2) * S, (cy + 4.2) * S],
            fill=BURG,
            width=sc(2.3),
        )
        d.line(
            [(cx + 4.2) * S, (cy - 4.2) * S, (cx - 4.2) * S, (cy + 4.2) * S],
            fill=BURG,
            width=sc(2.3),
        )
    elif state == "Neconsemnat":
        circle(d, cx, cy, r, fill=WHITE, outline=INK2, width=2.0)
        d.line([(cx - 4.5) * S, cy * S, (cx + 4.5) * S, cy * S], fill=INK2, width=sc(2.3))
    else:
        circle(d, cx, cy, r, fill=OCHRE_SOFT, outline=OCHRE, width=2.0)
        d.pieslice(
            [(cx - r + 1.5) * S, (cy - r + 1.5) * S, (cx + r - 1.5) * S, (cy + r - 1.5) * S],
            start=90,
            end=270,
            fill=OCHRE,
        )


# ==============================================================================
# DATASET (identic cu scripturi/analyze_macro_hypotheses.py)
# ==============================================================================
# shapeName -> (iso_short, dss, pre22, post22, region, border, burn, hub, buletin)
COUNTY_DATA = {
    "ALBA": ("AB", 97, 2, 11, "Transilvania", "INT", 0, 0, 0),
    "ARAD": ("AR", 133, 0, 19, "Banat-Cris", "HU", 1, 1, 1),
    "ARGES": ("AG", 147, 0, 1, "Muntenia-OD", "INT", 1, 0, 0),
    "BACAU": ("BC", 159, 0, 0, "Moldova", "INT", 0, 1, 0),
    "BIHOR": ("BH", 173, 0, 1, "Banat-Cris", "HU", 0, 1, 0),
    "BISTRITA-NASAUD": ("BN", 73, 0, 0, "Transilvania", "INT", 0, 0, 0),
    "BOTOSANI": ("BT", 79, 0, 0, "Moldova", "URSS", 0, 0, 0),
    "BRAILA": ("BR", 95, 0, 35, "Muntenia-OD", "INT", 0, 1, 1),
    "BRASOV": ("BV", 194, 0, 68, "Transilvania", "INT", 0, 1, 1),
    "BUCURESTI": ("B", 570, 48, 409, "Capitala", "INT", 0, 1, 1),
    "BUZAU": ("BZ", 86, 0, 26, "Muntenia-OD", "INT", 0, 1, 0),
    "CALARASI": ("CL", 72, 0, 0, "Muntenia-OD", "BG", 0, 0, 0),
    "CARAS-SEVERIN": ("CS", 130, 1, 16, "Banat-Cris", "YU", 0, 1, 0),
    "CLUJ": ("CJ", 236, 26, 12, "Transilvania", "INT", 0, 1, 1),
    "CONSTANTA": ("CT", 272, 0, 18, "Muntenia-OD", "BG", 0, 1, 0),
    "COVASNA": ("CV", 72, 0, 1, "Transilvania", "INT", 0, 0, 0),
    "DAMBOVITA": ("DB", 88, 0, 10, "Muntenia-OD", "INT", 0, 1, 0),
    "DOLJ": ("DJ", 168, 0, 22, "Muntenia-OD", "BG", 0, 1, 0),
    "GALATI": ("GL", 147, 0, 2, "Moldova", "URSS", 0, 0, 0),
    "GIURGIU": ("GR", 59, 0, 3, "Muntenia-OD", "BG", 1, 0, 0),
    "GORJ": ("GJ", 83, 0, 0, "Muntenia-OD", "INT", 0, 0, 0),
    "HARGHITA": ("HR", 85, 0, 1, "Transilvania", "INT", 1, 0, 0),
    "HUNEDOARA": ("HD", 165, 0, 7, "Transilvania", "INT", 1, 1, 0),
    "IALOMITA": ("IL", 64, 0, 6, "Muntenia-OD", "INT", 1, 0, 0),
    "IASI": ("IS", 162, 0, 1, "Moldova", "URSS", 0, 1, 0),
    "ILFOV": ("IF", 0, 0, 71, "Capitala", "INT", 0, 1, 1),
    "MARAMURES": ("MM", 120, 0, 0, "Transilvania", "URSS", 0, 0, 0),
    "MEHEDINTI": ("MH", 97, 0, 1, "Muntenia-OD", "YU", 1, 0, 0),
    "MURES": ("MS", 146, 6, 4, "Transilvania", "INT", 0, 1, 0),
    "NEAMT": ("NT", 93, 0, 0, "Moldova", "INT", 0, 0, 0),
    "OLT": ("OT", 79, 0, 0, "Muntenia-OD", "BG", 0, 0, 0),
    "PRAHOVA": ("PH", 190, 0, 0, "Muntenia-OD", "INT", 0, 1, 0),
    "SALAJ": ("SJ", 63, 0, 0, "Transilvania", "INT", 1, 0, 0),
    "SATU MARE": ("SM", 107, 0, 0, "Banat-Cris", "HU", 0, 0, 0),
    "SIBIU": ("SB", 143, 6, 86, "Transilvania", "INT", 0, 1, 0),
    "SUCEAVA": ("SV", 145, 0, 0, "Moldova", "URSS", 0, 0, 0),
    "TELEORMAN": ("TR", 85, 0, 0, "Muntenia-OD", "BG", 0, 0, 0),
    "TIMIS": ("TM", 250, 75, 19, "Banat-Cris", "YU", 0, 1, 0),
    "TULCEA": ("TL", 78, 0, 0, "Muntenia-OD", "URSS", 0, 0, 0),
    "VALCEA": ("VL", 84, 0, 0, "Muntenia-OD", "INT", 0, 0, 0),
    "VASLUI": ("VS", 80, 0, 0, "Moldova", "URSS", 0, 0, 0),
    "VRANCEA": ("VN", 69, 0, 3, "Moldova", "INT", 0, 1, 0),
}


def poly_area_centroid(ring):
    a, cx, cy = 0.0, 0.0, 0.0
    n = len(ring)
    for i in range(n - 1):
        x0, y0 = ring[i]
        x1, y1 = ring[i + 1]
        cross = x0 * y1 - x1 * y0
        a += cross
        cx += (x0 + x1) * cross
        cy += (y0 + y1) * cross
    a *= 0.5
    if abs(a) < 1e-9:
        xs = [p[0] for p in ring]
        ys = [p[1] for p in ring]
        return 0.0, sum(xs) / len(xs), sum(ys) / len(ys)
    return abs(a), cx / (6.0 * a), cy / (6.0 * a)


def death_color_archival(n, is_cap=False):
    """Warm archival sequential burgundy scale matching paper #FAF9F6."""
    if is_cap:
        return "#4A0D13", "#FFFFFF"
    if n == 0:
        return "#EFECE4", "#4A505E"
    if n <= 4:
        return "#E6C9BA", "#2A2E38"
    if n <= 15:
        return "#CE8D7F", "#16181D"
    if n <= 35:
        return "#A84748", "#FFFFFF"
    return "#6E151B", "#FFFFFF"


# ==============================================================================
# Fig. 18 -> fig1_harta_romania_hip016.png (harta județelor + testul efectivelor)
# ==============================================================================
def make_fig1():
    W, H = 1860, 1020
    img, d = canvas(W, H)

    geo = json.loads(GEO_PATH.read_text(encoding="utf-8"))

    # Proiecție echirectangulară, calibrată la 45,9° N
    cos_lat = math.cos(math.radians(45.9))
    min_lon, max_lon = 20.20, 29.75
    min_lat, max_lat = 43.60, 48.28
    map_x0, map_y0, map_w, map_h = M, 20, 1130, 800
    span_x = (max_lon - min_lon) * cos_lat
    span_y = max_lat - min_lat
    scale = min(map_w / span_x, map_h / span_y)
    ox = map_x0 + (map_w - span_x * scale) / 2
    oy = map_y0 + (map_h - span_y * scale) / 2

    def proj(lon, lat):
        return (ox + (lon - min_lon) * cos_lat * scale, oy + (max_lat - lat) * scale)

    sea_x, sea_y = proj(29.25, 44.22)
    txt(d, sea_x, sea_y - 14, "Marea", FSI(24), OXFORD_MID, anchor="mm")
    txt(d, sea_x, sea_y + 16, "Neagră", FSI(24), OXFORD_MID, anchor="mm")
    txt(d, *proj(28.55, 47.05), "URSS", FB(24), PETROL, anchor="mm")

    features = sorted(
        geo["features"], key=lambda f: 1 if f["properties"]["shapeName"] == "BUCURESTI" else 0
    )
    centroids, ussr_rings = {}, []
    for feat in features:
        name = feat["properties"]["shapeName"]
        iso, dss, pre, post, reg, border, burn, hub, bul = COUNTY_DATA[name]
        fill_c, txt_c = death_color_archival(post, is_cap=(name in ("BUCURESTI", "ILFOV")))
        geom = feat["geometry"]
        polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
        best_area, best_c = -1.0, (0, 0)
        for poly in polys:
            outer = [proj(lon, lat) for lon, lat in poly[0]]
            pts = [(x * S, y * S) for x, y in outer]
            d.polygon(
                pts,
                fill=fill_c,
                outline=PAPER if name == "BUCURESTI" else WHITE,
                width=sc(2.0 if name == "BUCURESTI" else 1.3),
            )
            if border == "URSS":
                ussr_rings.append(pts)
            ar, cx, cy = poly_area_centroid(outer)
            if ar > best_area:
                best_area, best_c = ar, (cx, cy)
        centroids[name] = (best_c[0], best_c[1], iso, post, txt_c, bul)

    # Conturul celor 7 județe de la frontiera cu URSS, desenat peste vecini
    for pts in ussr_rings:
        d.line(pts + [pts[0]], fill=PETROL, width=sc(2.6), joint="curve")

    offsets = {
        "GIURGIU": (2, 14),
        "DAMBOVITA": (-2, 8),
        "PRAHOVA": (4, -4),
        "IALOMITA": (14, 0),
        "GALATI": (0, 4),
        "TULCEA": (-22, 10),
        "MEHEDINTI": (14, 0),
        "BOTOSANI": (-6, 8),
        "CALARASI": (0, 4),
        "CLUJ": (-4, 2),
        "VRANCEA": (4, 2),
        "IASI": (4, 2),
    }
    one_line = ("IALOMITA", "CALARASI", "GIURGIU")
    for name, (cx, cy, iso, post, txt_c, bul) in centroids.items():
        if name in ("BUCURESTI", "ILFOV"):
            continue
        dx, dy = offsets.get(name, (0, 0))
        x, y = cx + dx, cy + dy
        star = "*" if bul else ""
        if name in one_line:
            txt(d, x, y, f"{iso} {post}", FB(23), txt_c, anchor="mm")
        else:
            txt(d, x, y - 12, f"{iso}{star}", FB(23), txt_c, anchor="mm")
            txt(d, x, y + 13, str(post), FB(23), txt_c, anchor="mm")

    # București + Ilfov
    bx, by = proj(26.10, 44.43)
    circle(d, bx, by, 6, fill=WHITE, outline="#4A0D13", width=2.6)
    line(d, bx + 2, by + 7, bx + 40, 828, color="#4A0D13", width=2.0)
    rect(d, 545, 828, 1110, 908, fill=WHITE, outline=RULE_STRONG, width=1.0)
    rect(d, 545, 828, 551, 908, fill="#4A0D13")
    txt(d, 568, 850, "București (409) și Ilfov (71): 480 de morți", FB(24), "#4A0D13", anchor="lm")
    txt(d, 568, 884, "neincluse în testele pe provincie (N = 40)", FR(24), INK2, anchor="lm")

    # Legenda hărții
    ly = 945
    txt(d, M, ly, "Morți, 22–27 dec.", FB(24), INK, anchor="lm")
    lx = M + 222
    for bg, lbl in [
        ("#EFECE4", "0"),
        ("#E6C9BA", "1–4"),
        ("#CE8D7F", "5–15"),
        ("#A84748", "16–35"),
        ("#6E151B", "36–86"),
        ("#4A0D13", "480"),
    ]:
        rect(d, lx, ly - 13, lx + 34, ly + 13, fill=bg, outline=RULE_STRONG, width=0.8)
        txt(d, lx + 43, ly, lbl, FR(24), INK, anchor="lm")
        lx += 43 + text_wh(d, lbl, FR(24))[0] + 28
    rect(d, M + 1, ly + 25, M + 34, ly + 49, outline=PETROL, width=2.6)
    txt(d, M + 46, ly + 38, "județ la frontiera cu URSS", FR(24), INK2, anchor="lm")
    txt(
        d,
        M + 420,
        ly + 38,
        "* arme distribuite civililor, potrivit surselor (4 județe din provincie)",
        FR(24),
        INK2,
        anchor="lm",
    )

    # Panoul din dreapta: cadre de Securitate și morți, pe județe
    vx = 1186
    line(d, vx, 24, vx, H - 24, color=RULE_STRONG, width=1.2)
    rx0, rx1 = vx + 30, W - M
    txt(d, rx0, 26, "Cadre de Securitate și morți", FSB(29), INK)
    rect(d, rx0, 80, rx0 + 26, 98, fill=WARM_BAR)
    txt(d, rx0 + 36, 89, "cadre teritoriale", FR(24), INK2, anchor="lm")
    rect(d, rx0 + 262, 80, rx0 + 275, 98, fill=FOREST)
    rect(d, rx0 + 275, 80, rx0 + 288, 98, fill=BURG)
    txt(d, rx0 + 298, 89, "morți după 22 dec.", FR(24), INK2, anchor="lm")

    bar_x, max_bw = rx0 + 150, 370

    def bars(y, name, dss_n, dead_n, col):
        hub = COUNTY_DATA[name][7]
        label = {
            "IASI": "Iași",
            "BACAU": "Bacău",
            "ARGES": "Argeș",
            "BRASOV": "Brașov",
            "BRAILA": "Brăila",
            "BUZAU": "Buzău",
        }.get(name, name.capitalize())
        txt(d, rx0, y + 21, label + ("°" if hub else ""), FB(24), INK, anchor="lm")
        w1 = dss_n / 200.0 * max_bw
        rect(d, bar_x, y, bar_x + w1, y + 19, fill=WARM_BAR)
        txt(d, bar_x + w1 + 9, y + 9, str(dss_n), FR(24), MUTED, anchor="lm")
        w2 = max(4, dead_n / 200.0 * max_bw)
        rect(d, bar_x, y + 23, bar_x + w2, y + 42, fill=col)
        txt(d, bar_x + w2 + 9, y + 33, str(dead_n), FB(24), col, anchor="lm")

    y = 122
    line(d, rx0, y, rx1, y, color=FOREST, width=2.4)
    txt(d, rx0, y + 24, "Efective mari, cel mult un mort", FB(24), FOREST, anchor="lm")
    y += 48
    for name in ("PRAHOVA", "BIHOR", "IASI", "BACAU", "ARGES", "SUCEAVA"):
        bars(y, name, COUNTY_DATA[name][1], COUNTY_DATA[name][3], FOREST)
        y += 55
    y += 4
    line(d, rx0, y, rx1, y, color=BURG, width=2.4)
    txt(d, rx0, y + 24, "Peste 25 de morți", FB(24), BURG, anchor="lm")
    y += 48
    for name in ("SIBIU", "BRASOV", "BRAILA", "BUZAU"):
        bars(y, name, COUNTY_DATA[name][1], COUNTY_DATA[name][3], BURG)
        y += 55
    txt(d, rx0, y + 12, "° garnizoană majoră", FR(24), INK2, anchor="lm")
    y += 36
    line(d, rx0, y, rx1, y, color=INK, width=1.6)
    txt(d, rx0, y + 22, "Corelația cadre–morți", FB(24), INK, anchor="lm")
    txt(d, rx1 - 160, y + 22, "r", FSI(25), INK, anchor="rm")
    txt(d, rx1, y + 22, "ρ", FSI(25), INK, anchor="rm")
    for lbl, r_, rho, col in [
        ("provincie (40 de județe)", "0,313", "0,411", INK),
        ("garnizoane majore (18)", "−0,005", "−0,068", BURG),
    ]:
        y += 37
        line(d, rx0, y + 3, rx1, y + 3, color=RULE, width=1.0)
        txt(d, rx0, y + 22, lbl, FR(24), INK, anchor="lm")
        txt(d, rx1 - 130, y + 22, r_, FB(24), col, anchor="rm")
        txt(d, rx1, y + 22, rho, FB(24), col, anchor="rm")

    finish_canvas(img, OUT_DIR / "fig1_harta_romania_hip016.png")


# ==============================================================================
# Fig. 20 -> fig2_graf_motor_bistratificat_hip017.png (modelul pe două niveluri)
# ==============================================================================
def make_fig2():
    W, H = 1860, 840
    img, d = canvas(W, H)
    y0, y1 = 24, 736

    # Nivelul 1: incidentele inițiale
    ax0, ax1 = M, 510
    rect(d, ax0, y0, ax1, y1, fill=OCHRE_SOFT, outline=RULE)
    rect(d, ax0, y0, ax1, y0 + 6, fill=OCHRE)
    txt(d, ax0 + 20, y0 + 32, "NIVELUL 1", FB(22), OCHRE, anchor="lm")
    txt(d, ax0 + 20, y0 + 66, "Incidentul inițial", FSB(29), INK, anchor="lm")
    txt(d, ax0 + 20, y0 + 94, "Focuri cu autori neidentificați", FI(24), INK2)
    y = y0 + 142
    for head, body in [
        (
            "Turda, 22/23 dec.",
            "Militari împușcați în cap, din exteriorul unității (VII, L846–853); versiune contestată de parchetele militare.",
        ),
        (
            "Reșița",
            "Foc dintr-un autoturism ARO aflat în fruntea unei coloane de ambulanțe; un militar ucis (VII, L815).",
        ),
        (
            "Arad",
            "Foc dintr-o Dacia fără număr de circulație; un subofițer de miliție ucis (VII, L129).",
        ),
    ]:
        line(d, ax0 + 20, y - 14, ax1 - 20, y - 14, color=RULE_STRONG)
        txt(d, ax0 + 20, y, head, FSB(25), OCHRE)
        y = draw_wrapped(d, ax0 + 20, y + 40, body, FR(25), ax1 - ax0 - 40, INK2, line_h=33) + 40

    # Nivelul 2: amplificarea
    bx0, bx1 = 566, 1234
    rect(d, bx0, y0, bx1, y1, fill=WHITE, outline=RULE)
    rect(d, bx0, y0, bx1, y0 + 6, fill=OXFORD)
    txt(d, bx0 + 20, y0 + 32, "NIVELUL 2", FB(22), OXFORD, anchor="lm")
    txt(d, bx0 + 20, y0 + 66, "Amplificarea", FSB(29), INK, anchor="lm")
    txt(d, bx0 + 20, y0 + 94, "Unitățile nu își pot verifica reciproc identitatea", FI(24), INK2)
    y = y0 + 142
    for head, body in [
        (
            "Legături neorganizate sau întrerupte",
            "Brașov: frecvența și parolele radio nu fuseseră stabilite. Rețele ale Securității, întrerupte din 22 dec. potrivit unor surse care nu concordă; legăturile guvernamentale cu județele, din 23 dec. (VII, L134).",
        ),
        (
            "Alarme neverificate",
            "Ținte radar în majoritate simulate, după rechizitorii și Raportul Senatului; origine nestabilită. Alarme transmise prin stația de amplificare (Brăila) sau prin telefon (Coșereni).",
        ),
        (
            "Deplasări neanunțate",
            "Eforie Sud: subunitate trimisă la un obiectiv deja păzit; un ofițer ucis (VII, L678–679). Sediul MApN: trei formațiuni chemate în ajutor, supuse focului apărătorilor.",
        ),
        (
            "Controlul rețelelor",
            "Rechizitoriile îl atribuie exclusiv MApN din 22 dec.; probele citate confirmă afirmația numai în parte.",
        ),
    ]:
        line(d, bx0 + 20, y - 14, bx1 - 20, y - 14, color=RULE_STRONG)
        txt(d, bx0 + 20, y, head, FSB(24), OXFORD)
        y = draw_wrapped(d, bx0 + 20, y + 35, body, FR(22), bx1 - bx0 - 40, INK2, line_h=28) + 24

    draw_arrow(d, ax1 + 8, 380, bx0 - 6, 380, color=INK, width=4.0, head_len=18, head_w=11)

    # Rezultatele
    cx0, cx1 = 1290, W - M
    split = 388
    for top, bot, soft, col, kick, head, rows in [
        (
            y0,
            split - 10,
            BURG_SOFT,
            BURG,
            "VERIFICARE ABSENTĂ SAU EȘUATĂ (C4)",
            "Violență amplificată",
            [
                ("județul Sibiu", "86 de morți"),
                ("județul Brașov", "68 de morți"),
                ("județul Brăila", "35 de morți"),
                ("Otopeni, apărători neinformați", "48 de morți"),
            ],
        ),
        (
            split + 10,
            y1,
            FOREST_SOFT,
            FOREST,
            "VERIFICARE CONSEMNATĂ (C4)",
            "Escaladare evitată",
            [
                ("județul Prahova, parțial", "niciun mort"),
                ("Cluj-Napoca, parțial", "niciun mort"),
                ("județul Galați, parțial", "2 morți"),
                ("Boteni, recunoaștere directă", "niciun mort"),
            ],
        ),
    ]:
        rect(d, cx0, top, cx1, bot, fill=soft, outline=RULE)
        rect(d, cx0, top, cx1, top + 6, fill=col)
        txt(d, cx0 + 20, top + 32, kick, FB(22), col, anchor="lm")
        txt(d, cx0 + 20, top + 66, head, FSB(29), INK, anchor="lm")
        y = top + 104
        for a, b in rows:
            line(d, cx0 + 20, y, cx1 - 20, y, color=RULE_STRONG)
            txt(d, cx0 + 20, y + 29, a, FB(24), INK, anchor="lm")
            txt(d, cx1 - 20, y + 29, b, FB(24), col, anchor="rm")
            y += 58
        draw_arrow(
            d,
            bx1 + 8,
            (top + bot) / 2,
            cx0 - 6,
            (top + bot) / 2,
            color=col,
            width=4.0,
            head_len=18,
            head_w=11,
        )

    txt(
        d,
        M,
        768,
        "Trecerea de la semnalul radar la lupta terestră este etapa cel mai puțin documentată; ponderea mecanismului în ansamblul deceselor nu este cunoscută.",
        FR(22),
        INK2,
        anchor="lm",
    )
    source_line(
        d,
        W,
        H,
        "Raportul Senatului, 1994 (Partea VII, VIII) · rechizitoriile din 2019 și 2022 · ORD-2010, ep. 67 · CAAT-1991 · SRI, Vol. 2 și 7. Pentru județe: totalul morților după 22 decembrie.",
    )
    finish_canvas(img, OUT_DIR / "fig2_graf_motor_bistratificat_hip017.png")


# ==============================================================================
# Fig. 40 -> fig3_doua_revolutii_decuplate_hip018.png (cele două faze)
# ==============================================================================
def make_fig3():
    W, H = 1860, 1020
    img, d = canvas(W, H)
    vx = 940
    line(d, vx, 24, vx, H - 24, color=RULE_STRONG, width=1.2)

    # ---------------- Panoul A: dispersia ----------------
    txt(d, M, 26, "A. Cele 40 de județe din provincie", FSB(29), INK)
    gx0, gy0, gx1, gy1 = M + 62, 122, vx - 36, 900
    max_x, max_y = 82.0, 94.0

    def sx(v):
        return gx0 + (v / max_x) * (gx1 - gx0)

    def sy(v):
        return gy1 - (v / max_y) * (gy1 - gy0)

    for xv in range(0, 81, 20):
        line(d, sx(xv), gy0, sx(xv), gy1, color=GRID, width=1.2)
        txt(d, sx(xv), gy1 + 14, str(xv), FR(24), MUTED, anchor="mt")
    for yv in range(0, 91, 10):
        line(d, gx0, sy(yv), gx1, sy(yv), color=GRID, width=1.2)
        if yv % 20 == 0:
            txt(d, gx0 - 14, sy(yv), str(yv), FR(24), MUTED, anchor="rm")
    line(d, gx0, gy1, gx1, gy1, color=INK, width=1.8)
    line(d, gx0, gy0, gx0, gy1, color=INK, width=1.8)
    txt(d, (gx0 + gx1) / 2, gy1 + 54, "Morți în Faza 1 (16–21 decembrie)", FB(24), INK, anchor="mt")
    txt(d, M, 78, "Morți în Faza 2 (22–27 decembrie)", FB(24), INK)

    pts_40 = [(v[2], v[3], k) for k, v in COUNTY_DATA.items() if k not in ("BUCURESTI", "ILFOV")]
    mx = sum(p[0] for p in pts_40) / len(pts_40)
    my = sum(p[1] for p in pts_40) / len(pts_40)
    slope = sum((p[0] - mx) * (p[1] - my) for p in pts_40) / sum((p[0] - mx) ** 2 for p in pts_40)
    intercept = my - slope * mx
    draw_dashed_poly(
        d,
        [(sx(0), sy(intercept)), (sx(80), sy(intercept + slope * 80))],
        OXFORD,
        width=2.6,
        dash=10,
        gap=7,
    )

    # Cele două rezultate statistice, în zona liberă a graficului
    tx = sx(33)
    rect(d, tx, sy(82), gx1, sy(47), fill=WHITE, outline=RULE_STRONG)
    rect(d, tx, sy(82), tx + 6, sy(47), fill=OXFORD)
    txt(d, tx + 24, sy(77.8), "Amploare: r = 0,141 (p = 0,11)", FB(24), OXFORD, anchor="lm")
    txt(d, tx + 24, sy(72.6), "Ordine: ρ = 0,443 (p = 0,0043)", FB(24), OXFORD, anchor="lm")
    txt(
        d, tx + 24, sy(67.6), "între 18 garnizoane: ρ = 0,194 (p = 0,44)", FR(22), INK2, anchor="lm"
    )
    line(d, tx + 24, sy(63.6), gx1 - 20, sy(63.6), color=RULE)
    txt(d, tx + 24, sy(59.4), "34 de județe fără morți în Faza 1:", FR(24), INK, anchor="lm")
    txt(d, tx + 24, sy(54.2), "225 din 373 de morți (60,3%)", FB(24), BURG, anchor="lm")
    txt(d, tx + 24, sy(49.8), "în Faza 2", FR(24), INK, anchor="lm")

    for pre, post, name in pts_40:
        col, r = WARM_BAR, 7.0
        if pre == 0 and post >= 10:
            col, r = BURG, 10.0
        elif name == "SIBIU":
            col, r = "#580F14", 11.5
        elif name in ("TIMIS", "CLUJ"):
            col, r = FOREST, 10.0
        elif post >= 15:
            col, r = OCHRE, 9.5
        circle(d, sx(pre), sy(post), r, fill=col, outline=PAPER, width=1.8)
    circle(d, sx(26), sy(0), 10, fill=PAPER, outline=FOREST, width=3.2)

    for xv, yv, label, dx, dy, anc, col in [
        (6, 86, "Sibiu", 20, 0, "lm", "#580F14"),
        (0, 68, "Brașov", 20, 0, "lm", BURG),
        (0, 35, "Brăila", 20, 0, "lm", BURG),
        (0, 26, "Buzău", 20, -3, "lm", BURG),
        (0, 22, "Dolj", 20, -5, "lm", BURG),
        (0, 19, "Arad", 20, -1, "lm", BURG),
        (75, 19, "Timiș", 0, 32, "mm", FOREST),
        (26, 12, "jud. Cluj", 18, 12, "lm", FOREST),
        (26, 0, "Cluj-Napoca (municipiu)", 20, -20, "lm", FOREST),
        (6, 4, "Mureș", 18, 2, "lm", INK2),
        (1, 16, "Caraș-Severin", 18, 3, "lm", OCHRE),
        (2, 11, "Alba", 16, -7, "lm", INK2),
    ]:
        txt(d, sx(xv) + dx, sy(yv) + dy, label, FB(24), col, anchor=anc)

    # ---------------- Panoul B: trecerea de la Faza 1 la Faza 2 ----------------
    rx0, rx1 = vx + 32, W - M
    txt(d, rx0, 26, "B. De la Faza 1 la Faza 2, număr de morți", FSB(29), INK)
    ly = 92
    circle(d, rx0 + 10, ly, 9, fill=OXFORD)
    txt(d, rx0 + 28, ly, "Faza 1", FR(24), OXFORD, anchor="lm")
    circle(d, rx0 + 160, ly, 9, fill=BURG)
    txt(d, rx0 + 178, ly, "Faza 2, creștere", FR(24), BURG, anchor="lm")
    circle(d, rx0 + 420, ly, 9, fill=FOREST)
    txt(d, rx0 + 438, ly, "Faza 2, scădere", FR(24), FOREST, anchor="lm")

    dx0, dx1 = rx0 + 178, rx1 - 150

    def dx_pos(v):
        return dx0 + (v / 90.0) * (dx1 - dx0)

    ax_y = 900
    for tv in (0, 20, 40, 60, 80):
        line(d, dx_pos(tv), 124, dx_pos(tv), ax_y, color=GRID, width=1.2)
        txt(d, dx_pos(tv), ax_y + 14, str(tv), FR(24), MUTED, anchor="mt")
    line(d, dx0, ax_y, dx1, ax_y, color=INK, width=1.6)
    txt(d, (dx0 + dx1) / 2, ax_y + 54, "Morți", FB(24), INK, anchor="mt")

    cy = 132
    for item in [
        ("SECTION", "Scădere după 22 decembrie", FOREST),
        ("Timiș", 75, 19, "−74,7%", FOREST),
        ("Cluj-Napoca", 26, 0, "−100,0%", FOREST),
        ("SECTION", "Creștere după 22 decembrie", BURG),
        ("Sibiu", 6, 86, "+1.333%", BURG),
        ("Brașov", 0, 68, "de la 0", BURG),
        ("Brăila", 0, 35, "de la 0", BURG),
        ("Buzău", 0, 26, "de la 0", BURG),
        ("Dolj", 0, 22, "de la 0", BURG),
        ("Constanța", 0, 18, "de la 0", BURG),
        ("Alba", 2, 11, "+450,0%", BURG),
    ]:
        if item[0] == "SECTION":
            _, stit, scol = item
            rect(d, rx0, cy, rx1, cy + 40, fill=STONE)
            rect(d, rx0, cy, rx0 + 6, cy + 40, fill=scol)
            txt(d, rx0 + 20, cy + 20, stit, FB(24), scol, anchor="lm")
            cy += 52
            continue
        lbl, v1, v2, badge, col = item
        my_ = cy + 32
        txt(d, dx0 - 22, my_, lbl, FSB(24), INK, anchor="rm")
        x1, x2 = dx_pos(v1), dx_pos(v2)
        if abs(x2 - x1) > 24:
            draw_arrow(
                d,
                x1,
                my_,
                x2 + (12 if x2 < x1 else -12),
                my_,
                color=col,
                width=4.2,
                head_len=15,
                head_w=9,
            )
        else:
            line(d, x1, my_, x2, my_, color=col, width=4.0)
        circle(d, x1, my_, 9, fill=OXFORD, outline=PAPER, width=1.8)
        circle(d, x2, my_, 10, fill=col, outline=PAPER, width=1.8)
        if v2 > v1:
            txt(d, x2 + 18, my_, str(v2), FB(24), col, anchor="lm")
        else:
            txt(d, x1 + 18, my_, f"{v1} → {v2}", FB(24), col, anchor="lm")
        txt(d, rx1, my_, badge, FB(24), col, anchor="rm")
        cy += 71

    finish_canvas(img, OUT_DIR / "fig3_doua_revolutii_decuplate_hip018.png")


# ==============================================================================
# Fig. 19 -> fig4_anatomia_pacii_perechi_oglinda_hip019.png (perechile de orașe)
# ==============================================================================
def make_fig4():
    W, H = 1860, 838
    img, d = canvas(W, H)
    hy = 20
    line(d, M, hy, W - M, hy, color=INK, width=2.0)
    bar_x0, bar_max = 372, 210
    col_xs = [826, 1106, 1386, 1676]
    txt(d, M + 14, hy + 34, "Oraș / județ", FB(22), INK, anchor="lm")
    txt(d, 282, hy + 21, "Cadre de", FB(21), INK, anchor="mm")
    txt(d, 282, hy + 47, "Securitate", FB(21), INK, anchor="mm")
    txt(d, bar_x0, hy + 21, "Morți după", FB(21), INK, anchor="lm")
    txt(d, bar_x0, hy + 47, "22 decembrie", FB(21), INK, anchor="lm")
    for x, a, b in zip(
        col_xs,
        ("C1", "C2", "C3", "C4"),
        ("comandă unică", "civili neînarmați", "evidența cadrelor", "verificare reciprocă"),
    ):
        txt(d, x, hy + 21, a, FB(22), INK, anchor="mm")
        txt(d, x, hy + 47, b, FR(21), INK2, anchor="mm")
    line(d, M, hy + 68, W - M, hy + 68, color=INK, width=1.2)

    DA, NU, PA, NC = "Da", "Nu", "Parțial", "Neconsemnat"
    rows = [
        ("PAIR", "Perechea A · la 20 km distanță"),
        (
            "Brăila",
            "95",
            35,
            False,
            (NU, "trei comandamente"),
            (NU, "arme, pe baza buletinului"),
            (NU, "parțial din 24 dec., după SRI"),
            (NU, "deplasări neanunțate"),
        ),
        (
            "Galați",
            "147",
            2,
            True,
            (PA, "conflict cu consiliul local"),
            (NC, ""),
            (DA, "prezenți zilnic"),
            (PA, "informații verificate"),
        ),
        ("PAIR", "Perechea B · ambele cu garnizoane majore"),
        (
            "Brașov",
            "194",
            68,
            False,
            (PA, "numai formal"),
            (NU, "595 înarmați de o unitate"),
            (PA, "circa 40 de absenți"),
            (NU, "fără frecvențe și parole"),
        ),
        (
            "Prahova",
            "190",
            0,
            True,
            (PA, "ordine printr-un singur canal"),
            (NC, "civili înarmați semnalați"),
            (DA, "prezenți la 23 dec., ora 8:00"),
            (PA, "contact direct, în parte"),
        ),
        ("PAIR", "Perechea C · la 30 km distanță, în același județ"),
        (
            "Turda",
            "(jud. Cluj)",
            13,
            False,
            (PA, "pichete și pază comune"),
            (NU, "arme, pe baza buletinului"),
            (PA, "12 ofițeri, sub protecție"),
            (PA, "nu, după parchetele militare"),
        ),
        (
            "Cluj-Napoca",
            "236",
            0,
            True,
            (DA, "Armata a 4-a"),
            (PA, "strânse din 24 dec."),
            (PA, "da din 23 dec."),
            (PA, "telefon, patrule"),
        ),
        ("PAIR", "Termen de control"),
        (
            "Sibiu",
            "143",
            86,
            False,
            (NU, "fără coordonare"),
            (PA, "arme la întreprinderi"),
            (NU, "ieșiți din sedii"),
            (NU, "dispozitiv neavertizat"),
        ),
    ]
    cy = hy + 72
    rh = 74
    for row in rows:
        if row[0] == "PAIR":
            rect(d, M, cy, W - M, cy + 32, fill=STONE)
            txt(d, M + 14, cy + 16, row[1], FB(21), OXFORD, anchor="lm")
            cy += 33
            continue
        city, dss_s, dead, calm, *conds = row
        mid = cy + rh / 2
        if calm:
            rect(d, M, cy, W - M, cy + rh, fill=FOREST_SOFT)
        line(d, M, cy + rh, W - M, cy + rh, color=RULE)
        txt(d, M + 14, mid, city, FSB(24), FOREST if calm else INK, anchor="lm")
        txt(d, 282, mid, dss_s, FR(23), INK2, anchor="mm")
        bw = max(4, dead / 90.0 * bar_max)
        bcol = FOREST if calm else BURG
        rect(d, bar_x0, mid - 13, bar_x0 + bw, mid + 13, fill=bcol)
        txt(
            d,
            bar_x0 + bw + 10,
            mid,
            "12–13" if city == "Turda" else str(dead),
            FB(24),
            bcol,
            anchor="lm",
        )
        for x, (state, sub) in zip(col_xs, conds):
            scol = {DA: FOREST, NU: BURG, PA: OCHRE, NC: INK2}[state]
            w = text_wh(d, state, FB(23))[0]
            sy = mid - 15 if sub else mid
            gx = x - (w + 34) / 2
            draw_switch_glyph(d, gx + 12, sy, state)
            txt(d, gx + 34, sy, state, FB(23), scol, anchor="lm")
            if sub:
                txt(d, x, mid + 18, sub, FR(21), INK2, anchor="mm")
        cy += rh + 1
    txt(
        d,
        M,
        cy + 22,
        "Cluj-Napoca: 236 de cadre în întregul județ Cluj, care include Turda. Codificare realizată de autor, după cunoașterea bilanțurilor.",
        FR(21),
        INK2,
        anchor="lm",
    )
    txt(
        d,
        M,
        cy + 52,
        "„Neconsemnat”: sursele nu descriu condiția; nu înseamnă că ea a lipsit. Temeiul fiecărei codificări: Anexa A.2.",
        FR(21),
        INK2,
        anchor="lm",
    )
    finish_canvas(img, OUT_DIR / "fig4_anatomia_pacii_perechi_oglinda_hip019.png")


# ==============================================================================
# Fig. 3 -> fig5_metodologie_pipeline.png (etapele de lucru)
# ==============================================================================
def make_fig5():
    W, H = 1860, 836  # 836 px = 78 mm, înălțimea maximă din PDF
    img, d = canvas(W, H)
    stages = [
        (
            "1",
            "Corpusul",
            OXFORD,
            "43 de surse",
            [
                "1.400.902 cuvinte, 77,9% în afara Fondului SRI",
                "33 de texte incluse în repository și 10 surse externe, indicate prin link",
                "patru straturi după data redactării, T0–T3",
            ],
            "Realizare: autorul și programul OCR",
        ),
        (
            "2",
            "Ipotezele",
            VIOLET,
            "29 de fișe de lucru, zece ipoteze",
            [
                "propuse de modelul de limbaj în cursul lecturii corpusului",
                "selectate de autor după patru criterii",
                "fiecare are tipul probei și criteriul de infirmare",
            ],
            "Realizare: autorul și modelul de limbaj",
        ),
        (
            "3",
            "Protocolul și codificarea",
            FOREST,
            "testele T1–T3, experimentele E1–E4",
            [
                "populația, regula, testul și pragul, scrise înaintea codificării",
                "texte mascate; orașul este recunoscut în 24,2% dintre răspunsuri",
                "testele pe județe nu au un protocol prealabil",
            ],
            "Realizare: autorul și modelul de limbaj",
        ),
        (
            "4",
            "Verificarea, după tipul probei",
            BURG,
            "trei tipuri de probă",
            [
                "statistică (I–III): șapte teste principale",
                "deterministă (IV–VII): căutare, recalculare, compararea textelor",
                "documentară (VIII–X): documentul care ar atesta afirmația, căutat în corpus",
            ],
            "Realizare: programul și lectura documentelor",
        ),
        (
            "5",
            "Verdictul",
            OXFORD,
            "zece verdicte",
            [
                "explicațiile concurente și contraprobele sunt examinate împreună cu probele",
                "limitele sunt indicate la fiecare ipoteză",
                "asocierea nu este prezentată drept cauză",
            ],
            "Realizare: autorul",
        ),
        (
            "6",
            "Controlul și evaluarea",
            OCHRE,
            "648 de texte între ghilimele",
            [
                "492 de citate din surse, regăsite la locul indicat; 156 declarate separat",
                "teste de regresie la fiecare modificare",
                "neefectuate: codificarea de către persoane, evaluarea de către un istoric",
            ],
            "Realizare: programul",
        ),
    ]
    gap, vgap = 30, 26
    cw = (W - 2 * M - 2 * gap) / 3.0
    ch = (H - 2 * M - vgap) / 2.0
    for i, (num, title, col, big, bullets, who) in enumerate(stages):
        r, c = divmod(i, 3)
        x0, y0 = M + c * (cw + gap), M + r * (ch + vgap)
        x1, y1 = x0 + cw, y0 + ch
        rect(d, x0, y0, x1, y1, fill=WHITE, outline=RULE)
        rect(d, x0, y0, x1, y0 + 7, fill=col)
        txt(d, x0 + 20, y0 + 50, num, FD(44), col, anchor="lm")
        txt(d, x0 + 62, y0 + 52, title, FSB(30), INK, anchor="lm")
        txt(d, x0 + 20, y0 + 102, big, FB(26), col, anchor="lm")
        line(d, x0 + 20, y0 + 128, x1 - 20, y0 + 128, color=RULE_STRONG)
        y = y0 + 146
        for b in bullets:
            circle(d, x0 + 25, y + 11, 4, fill=col)
            y = draw_wrapped(d, x0 + 40, y, b, FR(24), cw - 56, INK2, line_h=30) + 12
        assert y <= y1 - 48, (title, y, y1)
        rect(d, x0 + 1, y1 - 46, x1 - 1, y1 - 1, fill=STONE)
        assert d.textlength(who, font=FB(21)) / S <= cw - 40, who
        txt(d, x0 + 20, y1 - 23, who, FB(21), col, anchor="lm")
        if c < 2:
            draw_arrow(
                d,
                x1 + 2,
                y0 + 52,
                x1 + gap - 1,
                y0 + 52,
                color=INK,
                width=3.4,
                head_len=14,
                head_w=9,
            )
    finish_canvas(img, OUT_DIR / "fig5_metodologie_pipeline.png")


# ==============================================================================
# Fig. 26 -> fig6_audit_pista_sovietica_v2.png (patru verificări în documente)
# ==============================================================================
def make_fig6():
    W, H = 1860, 840
    img, d = canvas(W, H)
    vx, hy = 780, 392
    line(d, vx, 20, vx, H - 50, color=RULE_STRONG, width=1.2)
    line(d, M, hy, W - M, hy, color=RULE_STRONG, width=1.2)
    lx0, lx1 = M, vx - 32
    rx0, rx1 = vx + 32, W - M

    # 1. Malta
    txt(d, lx0, 22, "1. Malta: mențiuni în stenograma publicată", FSB(26), INK)
    y = 84
    for term, cnt, note, col in [
        ("Ceaușescu", "0", "", BURG),
        ("București", "0", "", BURG),
        ("România", "1", "într-o enumerare a lui George Bush", OXFORD),
    ]:
        line(d, lx0, y, lx1, y, color=RULE)
        circle(d, lx0 + 32, y + 43, 27, fill=WHITE if cnt == "0" else col, outline=col, width=2.8)
        txt(d, lx0 + 32, y + 43, cnt, FB(27), col if cnt == "0" else WHITE, anchor="mm")
        txt(d, lx0 + 80, y + 43, term, FSB(25), INK, anchor="lm")
        if note:
            txt(d, lx0 + 236, y + 43, note, FR(22), INK2, anchor="lm")
        y += 86
    txt(
        d,
        lx0,
        y + 20,
        "Concluzia depinde de caracterul complet al stenogramei.",
        FR(21),
        INK2,
        anchor="lm",
    )

    # 2. Intrări și estimări
    txt(d, rx0, 22, "2. Cetățeni sovietici: intrări înregistrate și estimări", FSB(26), INK)
    bx = rx0 + 430
    bmax = 460
    y = 78
    for lbl, sub, val, vtxt, col in [
        ("Intrări, decembrie 1988", "Senat, Partea I, L288", 30879, "30.879", PETROL),
        ("Intrări, decembrie 1989", "Senat, Partea I, L288", 67530, "67.530", PETROL),
        (
            "„Posibili combatanți”",
            "estimare, Senat, Partea III, L37",
            20000,
            "10.000–20.000",
            OCHRE,
        ),
        ("„Agenți”", "estimare, Opinii separate, L1391", 40000, "circa 40.000", OCHRE),
    ]:
        line(d, rx0, y, rx1, y, color=RULE)
        txt(d, rx0, y + 22, lbl, FB(23), INK, anchor="lm")
        txt(d, rx0, y + 49, sub, FR(21), MUTED, anchor="lm")
        bw = val / 67530.0 * bmax
        if val == 20000:
            half = 10000 / 67530.0 * bmax
            rect(d, bx, y + 18, bx + half, y + 52, fill=col)
            rect(d, bx + half, y + 18, bx + bw, y + 52, fill=OCHRE_SOFT, outline=OCHRE, width=2.0)
        else:
            rect(d, bx, y + 18, bx + bw, y + 52, fill=col)
        txt(d, bx + bw + 12, y + 35, vtxt, FB(24), col, anchor="lm")
        y += 68
    txt(d, rx0, y + 21, "Estimările nu indică o sursă primară.", FR(21), INK2, anchor="lm")

    # 3. Frontiera
    y = hy + 20
    txt(d, lx0, y, "3. Județele de la frontiera cu URSS", FSB(26), INK)
    y += 60
    bw_all = lx1 - lx0
    for lbl, part, whole, val in [
        ("7 din cele 40 de județe din provincie", 7, 40, None),
        ("3 din cei 373 de morți din provincie, după 22 dec.", 3, 373, None),
    ]:
        txt(d, lx0, y + 12, lbl, FB(23), INK, anchor="lm")
        rect(d, lx0, y + 34, lx1, y + 66, fill=STONE_DEEP)
        rect(d, lx0, y + 34, lx0 + bw_all * part / whole, y + 66, fill=PETROL)
        y += 96
    draw_wrapped(
        d,
        lx0,
        y + 6,
        "p = 0,0285; după corecție 0,0856, nesemnificativ. Șase dintre cele șapte județe nu au garnizoană majoră; cei doi factori nu pot fi separați.",
        FR(22),
        bw_all,
        INK2,
        line_h=30,
    )

    # 4. Cronologia ajutorului
    y = hy + 20
    txt(d, rx0, y, "4. Ajutorul militar în documentele consultate", FSB(26), INK)
    y += 54
    sxp = rx0 + 172
    ev = [
        (
            "20 dec.",
            "Moscova",
            OXFORD,
            "Șevardnadze: evenimentele se pot judeca numai după știrile agențiilor de presă, mai ales occidentale.",
        ),
        (
            "22 dec., 18:40",
            "Moscova",
            OXFORD,
            "La frontieră „nu se concentrează nici un fel de trupe”; „sprijin în orice domeniu” (cronologia MApN).",
        ),
        (
            "23 dec., 10:30",
            "București",
            BURG,
            "Televiziunea: „s-a luat legătura cu Ambasada Sovietică, care ne-a promis ajutor militar imediat”.",
        ),
        (
            "23 dec., prânz",
            "București",
            BURG,
            "Întrebare către gen. Moiseev; răspuns: „numai între cele două guverne” (cronologia MApN; martor, 2017).",
        ),
        (
            "24 dec.",
            "Moscova",
            OXFORD,
            "Aboimov: intervenția nu este avută în vedere nici teoretic. Gorbaciov: Frontul consideră necesar, pentru completarea stocului de muniții, „un ajutor din afara ţării”.",
        ),
    ]
    step = 67
    line(d, sxp, y + 14, sxp, y + 14 + 4 * step, color=RULE_STRONG, width=2.4)
    for dt, where, col, body in ev:
        txt(d, sxp - 20, y + 14, dt, FB(21), col, anchor="rm")
        txt(d, sxp - 20, y + 42, where, FR(21), col, anchor="rm")
        circle(d, sxp, y + 14, 9, fill=col, outline=PAPER, width=2.0)
        draw_wrapped(d, sxp + 24, y + 4, body, FR(22), rx1 - sxp - 24, INK2, line_h=29)
        y += step
    source_line(
        d,
        W,
        H,
        "ARH-1989-nsarchive, L1589–1592 · Raportul Senatului și Opinii separate (L1047–1049, L1107–1108), 1994 · ARH-1998, L532–541, L948–968 · rechizitoriile din 2019 (L4230–4234) și 2022 (p. 270).",
    )
    finish_canvas(img, OUT_DIR / "fig6_audit_pista_sovietica_v2.png")


# ==============================================================================
# Fig. 25 -> fig7_audit_matematic_si_cedo_v2.png (bilanțuri, erori, soluții)
# ==============================================================================
def make_fig7():
    W, H = 1860, 840
    img, d = canvas(W, H)
    vx, hy = 900, 392
    line(d, vx, 20, vx, hy, color=RULE_STRONG, width=1.2)
    line(d, M, hy, W - M, hy, color=RULE_STRONG, width=1.2)
    lx0, lx1 = M, vx - 32
    rx0, rx1 = vx + 32, W - M

    # 1. Bilanțurile
    txt(d, lx0, 22, "1. Morți și „victime” în documentele oficiale", FSB(26), INK)
    txt(d, lx1, 38, "scară logaritmică", FR(21), MUTED, anchor="rm")
    log_min, log_max = math.log10(200), math.log10(64000)
    bx, bmax = lx0 + 392, 310
    y = 74
    for lbl, val, vtxt, col in [
        ("Târgoviște, 25 dec. 1989, în sală", 64000, "64.000", BURG),
        ("Târgoviște, 25 dec. 1989, la TVR", 60000, ">60.000", BURG),
        ("Scrisoarea Parchetului, 2008", 1200, ">1.200", OCHRE),
        ("Opinii separate, 1994", 1104, "1.104", OXFORD),
        ("Rechizitoriul din 2019", 1006, "1.006", FOREST),
        ("Rechizitoriul din 2022", 1010, "1.010", FOREST),
    ]:
        line(d, lx0, y, lx1, y, color=RULE)
        txt(d, lx0, y + 26, lbl, FR(23), INK, anchor="lm")
        bw = (math.log10(val) - log_min) / (log_max - log_min) * bmax
        rect(d, bx, y + 11, bx + bw, y + 42, fill=col)
        txt(d, bx + bw + 12, y + 26, vtxt, FB(24), col, anchor="lm")
        y += 52

    # 2. Neconcordanțele
    txt(d, rx0, 22, "2. Neconcordanțe în textele oficiale", FSB(26), INK)
    y = 74
    for src, formula, note in [
        (
            "Opinii separate, L927",
            "495 + 1.275 = 1.770",
            "Răniții din București sunt trecuți 127, nu 1.275.",
        ),
        (
            "Senat, Partea IV, L781",
            "49 declarați, 51 enumerați",
            "Morții de la Otopeni: enumerarea depășește totalul declarat.",
        ),
        (
            "Senat, Partea IV, L657",
            "107 + 997 = 1.104",
            "Total național, datat „După 22 decembrie 1989” în capitolul despre București.",
        ),
        (
            "Rechizitoriul din 2019, L2553",
            "831 + 2.157 = 2.988",
            "În text, 890 (numărul celor reținuți) în loc de 831 de răniți.",
        ),
        (
            "Rechizitoriul din 2019, L2552, L4639",
            "853 și 862",
            "Morți după 22 decembrie: două totaluri; suma pe județe este 853.",
        ),
    ]:
        line(d, rx0, y, rx1, y, color=RULE)
        txt(d, rx0, y + 19, src, FB(23), INK, anchor="lm")
        txt(d, rx1, y + 19, formula, FB(24), BURG, anchor="rm")
        txt(d, rx0, y + 46, note, FR(22), INK2, anchor="lm")
        y += 63

    # 3. Soluțiile de neurmărire, pe axa timpului
    txt(
        d,
        M,
        hy + 18,
        "3. Cinci anchete examinate de CEDO: soluțiile de închidere și infirmarea lor",
        FSB(26),
        INK,
    )
    tx0, tx1 = M + 250, W - M - 330
    ay = hy + 94

    def X(yr):
        return tx0 + (yr - 1990.0) / 26.5 * (tx1 - tx0)

    rows_y0, step = ay + 8, 51
    by1 = rows_y0 + 5 * step
    rect(d, X(1990), ay - 32, X(2004), by1, fill=BURG_SOFT)
    txt(
        d,
        (X(1990) + X(2004)) / 2,
        ay - 17,
        "procurori militari, subordonați ierarhic (CEDO)",
        FR(21),
        BURG,
        anchor="mm",
    )
    line(d, tx0, by1, tx1, by1, color=INK, width=1.8)
    for yr in (1990, 1995, 2000, 2004, 2010, 2015):
        line(d, X(yr), ay, X(yr), by1 + 7, color=RULE_STRONG if yr != 2004 else BURG, width=1.2)
        txt(
            d,
            X(yr),
            by1 + 12,
            str(yr),
            FB(21) if yr == 2004 else FR(21),
            BURG if yr == 2004 else INK2,
            anchor="mt",
        )

    data = [
        ("Cluj-Napoca", [1992.79], 1997.73, "infirmată în 1997"),
        ("Brașov", [1994.99], 1999.66, "infirmată în 1999, ca incompletă"),
        ("București", [1995.72], 2004.93, "redeschis în 2004, 2011 și 2016"),
        ("Timișoara", [1996.24], 1997.82, "infirmată în 1997"),
        ("Târgu Secuiesc", None, None, "niciun document, 1992–1997"),
    ]
    for i, (city, closed, reopened, note) in enumerate(data):
        yy = rows_y0 + i * step + step / 2
        line(d, M, yy + step / 2, W - M, yy + step / 2, color=RULE)
        txt(d, M, yy, city, FSB(23), INK, anchor="lm")
        if closed:
            line(d, X(closed[0]), yy, X(reopened), yy, color=BURG, width=6.0)
            circle(d, X(closed[0]), yy, 10, fill=BURG, outline=WHITE, width=2.0)
            circle(d, X(reopened), yy, 10, fill=WHITE, outline=FOREST, width=4.0)
        else:
            draw_dashed_poly(
                d, [(X(1992.85), yy), (X(1997.85), yy)], OCHRE, width=6.0, dash=12, gap=7
            )
        if city == "București":
            for yr, inf in (
                (2010.80, 2011.29),
                (2015.79, 2016.26),
            ):  # 18.10.2010, 15.04.2011; 14.10.2015, 5.04.2016
                circle(d, X(inf), yy, 10, fill=WHITE, outline=FOREST, width=4.0)
                circle(d, X(yr), yy, 10, fill=BURG, outline=WHITE, width=2.0)
        txt(d, W - M, yy, note, FR(21), INK2, anchor="rm")

    ky = H - 24
    circle(d, M + 10, ky, 10, fill=BURG)
    txt(d, M + 28, ky, "soluție de închidere", FR(21), INK2, anchor="lm")
    circle(d, M + 270, ky, 9, fill=WHITE, outline=FOREST, width=4.0)
    txt(d, M + 288, ky, "infirmare sau redeschidere", FR(21), INK2, anchor="lm")
    draw_dashed_poly(d, [(M + 580, ky), (M + 630, ky)], OCHRE, width=6.0, dash=12, gap=7)
    txt(d, M + 642, ky, "inactivitate, la procurorii civili", FR(21), INK2, anchor="lm")
    txt(
        d,
        W - M,
        ky,
        "Surse: hotărârile CEDO, 2009–2016 · rechizitoriul din 2022, p. 325–331.",
        FR(20),
        MUTED,
        anchor="rm",
    )
    finish_canvas(img, OUT_DIR / "fig7_audit_matematic_si_cedo_v2.png")


# ==============================================================================
# Fig. 24 -> fig8_audit_nlp_terorist_20dec_v2.png (termenul „terorist”)
# ==============================================================================
def make_fig8():
    W, H = 1860, 840
    img, d = canvas(W, H)
    vx = 850
    line(d, vx, 20, vx, H - 50, color=RULE_STRONG, width=1.2)
    lx0, lx1 = M, vx - 32

    # A. Vocabularul
    txt(d, lx0, 22, "A. Frecvența termenilor, 20 decembrie", FSB(26), INK)
    cx = (lx0 + lx1) / 2
    hw, max_bar = 82, 262
    y = 78
    line(d, lx0, y, cx - hw, y, color=OXFORD, width=3.0)
    line(d, cx + hw, y, lx1, y, color=BURG, width=3.0)
    txt(d, cx - hw, y + 24, "Teleconferința, după-amiaza", FB(22), OXFORD, anchor="rm")
    txt(d, cx + hw, y + 24, "Cuvântarea TV, 19:00", FB(22), BURG, anchor="lm")
    y += 52
    for term, vl, vr, col in [
        ("Gorbaciov", 6, 0, OXFORD),
        ("Bush", 3, 0, OXFORD),
        ("Malta", 3, 0, OXFORD),
        ("SUA", 3, 0, OXFORD),
        ("Panama", 2, 0, OXFORD),
        ("huligan*", 1, 1, INK2),
        ("fascist*", 0, 3, BURG),
        ("terorist*", 0, 6, BURG),
    ]:
        if term == "huligan*":
            line(d, lx0, y + 4, lx1, y + 4, color=RULE_STRONG)
            y += 14
        mid = y + 32
        txt(d, cx, mid, term, FSB(23), col, anchor="mm")
        for v, sgn, c in ((vl, -1, OXFORD), (vr, 1, BURG)):
            base = cx + sgn * hw
            bw = v / 6.0 * (max_bar - 26)
            if v:
                xs = sorted((base, base + sgn * bw))
                rect(d, xs[0], mid - 17, xs[1], mid + 17, fill=c)
            txt(
                d,
                base + sgn * (bw + 10),
                mid,
                str(v),
                FB(24) if v else FR(24),
                c if v else MUTED,
                anchor="lm" if sgn > 0 else "rm",
            )
        y += 64
    txt(
        d,
        lx0,
        y + 30,
        "Primele cinci nume însumează 17 mențiuni, respectiv 0.",
        FR(22),
        INK2,
        anchor="lm",
    )
    txt(d, lx0, y + 60, "* orice formă a cuvântului", FR(22), INK2, anchor="lm")

    # B. Atestările anterioare
    rx0, rx1 = vx + 32, W - M
    txt(d, rx0, 22, "B. Atestările termenului înaintea cuvântării", FSB(26), INK)
    sxp = rx0 + 204
    y0, step = 84, 90
    chain = [
        (
            "30 august",
            "",
            PETROL,
            "Plan pentru o aplicație tactică",
            "„subunităţi de cercetare-diversiune şi terorişti”",
        ),
        (
            "5 și 16 dec.",
            "",
            PETROL,
            "Securitatea, trei documente",
            "„acţiuni de atentat, teroriste”; „grupări terorist-diversioniste”",
        ),
        (
            "17 dec., 15:15",
            "",
            OXFORD,
            "Marele Stat Major",
            "truse din „completele de luptă antiteroristă”",
        ),
        (
            "17 dec., seara",
            "notă ulterioară",
            PETROL,
            "IJMI Dâmbovița",
            "atac „diversionist-terorist”; notă întocmită după 22 decembrie",
        ),
        (
            "18 dec., 06:15",
            "",
            OXFORD,
            "Gen. Ștefan Gușă",
            "„elemente străine, specializate în acțiuni de diversiune și terorism”",
        ),
        (
            "18–19 dec.",
            "dată dedusă",
            OXFORD,
            "Ordin atribuit gen. Mihai Chițac",
            "„pentru a nu se permite formarea grupurilor de teroriști”",
        ),
        ("19 dec., 12–13", "", OXFORD, "Gen. Ilie Ceaușescu, la Timișoara", "„elemente teroriste”"),
        (
            "20 dec., 19:00",
            "",
            BURG,
            "Nicolae Ceaușescu, cuvântarea televizată",
            "termenul apare de șase ori",
        ),
    ]
    line(d, sxp, y0 + 14, sxp, y0 + 14 + 7 * step, color=RULE_STRONG, width=2.4)
    for i, (dt, extra, col, who, quote) in enumerate(chain):
        ny = y0 + i * step
        if i == 7:
            rect(d, rx0, ny - 16, rx1, ny + 66, fill=BURG_SOFT)
            line(d, sxp, ny - 16, sxp, ny + 14, color=RULE_STRONG, width=2.4)
        txt(d, sxp - 22, ny + 14, dt, FB(22), col, anchor="rm")
        if extra:
            txt(d, sxp - 22, ny + 42, extra, FR(21), MUTED, anchor="rm")
        circle(d, sxp, ny + 14, 10, fill=col, outline=PAPER, width=2.4)
        txt(d, sxp + 26, ny + 14, who, FSB(23), INK, anchor="lm")
        txt(d, sxp + 26, ny + 45, quote, FR(22), INK2, anchor="lm")
    source_line(
        d,
        W,
        H,
        "PRM-1989-wikisource, L90–148 · OFF-2022, p. 258 · Partea III, L121 · Opinii separate, L533, L605 · SRI, Vol. 3, f. 347, 352; Vol. 9, f. 123; Vol. 12, f. 45 · Sentința CSJ nr. 9/1999, L535–542.",
    )
    finish_canvas(img, OUT_DIR / "fig8_audit_nlp_terorist_20dec_v2.png")


# ==============================================================================
# Fig. 21 -> fig9_anatomia_bucurestiului_480_hip020.png (București și Ilfov)
# ==============================================================================
def make_fig9():
    W, H = 1860, 840
    img, d = canvas(W, H)
    vx, hy = 1010, 432
    line(d, vx, 20, vx, hy, color=RULE_STRONG, width=1.2)
    line(d, M, hy, W - M, hy, color=RULE_STRONG, width=1.2)
    lx0, lx1 = M, vx - 32
    rx0, rx1 = vx + 32, W - M

    # 1. Dispunerea trupelor
    txt(d, lx0, 22, "1. Cei 11.032 de militari, pe obiective", FSB(26), INK)
    bx, bmax = lx0 + 420, 440
    y = 76
    for lbl, mil, col in [
        ("Sediul MApN", 2173, BURG),
        ("Aeroporturile Otopeni și Băneasa", 1610, BURG),
        ("Televiziunea", 1591, BURG),
        ("Școala Băneasa, Radio, CAAT", 1381, OXFORD_MID),
        ("CC, Piața Palatului, Telefoane", 1229, OXFORD_MID),
        ("Alte 20 de obiective, alte locuri", 3048, WARM_BAR),
    ]:
        line(d, lx0, y, lx1, y, color=RULE)
        txt(d, lx0, y + 28, lbl, FR(23), INK, anchor="lm")
        bw = mil / 3048.0 * bmax
        rect(d, bx, y + 11, bx + bw, y + 45, fill=col)
        num = f"{mil:,}".replace(",", ".")
        txt(d, bx + bw + 12, y + 28, num, FB(24), col if col != WARM_BAR else INK2, anchor="lm")
        y += 57

    # 2. Răniții de la Televiziune
    txt(d, rx0, 22, "2. Răniții de la Televiziune, pe zile", FSB(26), INK)
    gx0, gx1, gy0, gy1 = rx0, rx1, 100, 360
    line(d, gx0, gy1, gx1, gy1, color=INK, width=1.8)
    slot = (gx1 - gx0) / 4.0
    for i, (lbl, val, col) in enumerate(
        [
            ("22–23 dec.", 231, BURG),
            ("24 dec.", 25, BURG),
            ("25 dec.", 6, OXFORD),
            ("26 dec.", 5, OXFORD),
        ]
    ):
        xc = gx0 + (i + 0.5) * slot
        top = gy1 - val / 231.0 * (gy1 - gy0)
        rect(d, xc - 52, top, xc + 52, gy1, fill=col)
        txt(d, xc, top - 10, str(val), FB(26), col, anchor="mb")
        txt(d, xc, gy1 + 12, lbl, FR(23), INK, anchor="mt")
    mx = gx0 + 2 * slot
    draw_dashed_poly(d, [(mx, 170), (mx, gy1)], INK2, width=2.2, dash=8, gap=6)
    txt(d, mx + 14, 184, "25 dec.: execuția", FR(22), INK2, anchor="lm")
    txt(d, mx + 14, 212, "soților Ceaușescu", FR(22), INK2, anchor="lm")

    # 3. Incidentele între unități proprii
    txt(
        d,
        M,
        hy + 18,
        "3. Șase incidente între unități proprii: cel puțin 74 din cei 480 de morți (15,4%). Termen de comparație: Boteni",
        FSB(26),
        INK,
    )
    ev = [
        ("22 dec., 23:30", "Sediul MApN", "7", "subunitate a Regimentului de Gardă", BURG),
        ("22 dec., circa 23:45", "Sediul MApN", "4", "parașutiști din Buzău", BURG),
        (
            "23 dec., circa 01:00",
            "Sediul MApN",
            "5",
            "studenți ai Academiei Tehnice Militare",
            BURG,
        ),
        ("23 dec., circa 04:00", "Televiziune", "3", "companie neanunțată, UM 02658", BURG),
        ("23 dec., 06:30", "Otopeni", "48", "trupe de Securitate; recunoaștere necomunicată", BURG),
        ("23/24 dec.", "Sediul MApN", "7", "echipaje USLA", BURG),
        ("23 dec., seara", "Boteni", "0", "trupe primite de comandantul bazei", FOREST),
    ]
    cw = (W - 2 * M) / 7.0
    y0 = hy + 76
    line(d, M, y0 + 46, M + 6 * cw - 16, y0 + 46, color=RULE_STRONG, width=2.4)
    for i, (dt, place, n, who, col) in enumerate(ev):
        x = M + i * cw
        if i == 6:
            rect(d, x - 10, y0 - 6, W - M, y0 + 262, fill=FOREST_SOFT)
        txt(d, x + 4, y0 + 16, dt, FB(22), col, anchor="lm")
        circle(d, x + 14, y0 + 46, 9, fill=col, outline=PAPER, width=2.2)
        txt(d, x + 4, y0 + 82, place, FSB(23), INK, anchor="lm")
        txt(d, x + 4, y0 + 134, n, FD(50), col, anchor="lm")
        nw = text_wh(d, n, FD(50))[0]
        txt(d, x + nw + 16, y0 + 142, "morți", FR(22), col, anchor="lm")
        draw_wrapped(d, x + 4, y0 + 180, who, FR(22), cw - 24, INK2, line_h=27)
    source_line(
        d,
        W,
        H,
        "OFF-2019, L2766–2840 · Raportul Senatului, Partea IV, L660–680, L692–698, L769–784, L809, L858–861 · OFF-2022, p. 113, 117–118, 154–155.",
    )
    finish_canvas(img, OUT_DIR / "fig9_anatomia_bucurestiului_480_hip020.png")


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    make_fig5()
    make_fig6()
    make_fig7()
    make_fig8()
    make_fig9()
