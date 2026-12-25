#!/usr/bin/env python3
"""
Generează cele 9 planșe editoriale (300 DPI, 2× supersampling Lanczos, estetică academică
Financial Times / Nature / Tufte, armonizată cu site-ul interactiv pe hârtie #FAF9F6)
pentru Working Paper v3.2 — Partea I (Auditul surselor), Partea a II-a (Violența după 22 decembrie,
analiză exploratorie) și Anexe:

  FIGURA 2   -> fig7_audit_matematic_si_cedo_v2.png             (Partea I · HIP-011 + HIP-013)
  FIGURA 3   -> fig8_audit_nlp_terorist_20dec_v2.png            (Partea I · HIP-003)
  FIGURA 5   -> fig4_anatomia_pacii_perechi_oglinda_hip019.png  (Partea a II-a · HIP-019)
  FIGURA 6A  -> fig3_doua_revolutii_decuplate_hip018.png        (Partea a II-a · HIP-018)
  FIGURA 6B  -> fig1_harta_romania_hip016.png                   (Partea a II-a · HIP-016)
  FIGURA 7   -> fig2_graf_motor_bistratificat_hip017.png        (Partea a II-a · HIP-017 + HIP-007)
  FIGURA 8   -> fig9_anatomia_bucurestiului_480_hip020.png      (Partea a II-a · Modulul București · HIP-020)
  FIGURA 11  -> fig5_metodologie_pipeline.png                   (Metodologie)
  FIGURA 13  -> fig6_audit_pista_sovietica_v2.png               (Anexa C · HIP-012 + HIP-010 + HIP-005)
  (FIGURILE 1, 4, 9, 10, 12 -> scripturi/generate_pillar3_figures.py)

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
FONT_SANS_B  = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_SANS_R  = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_SANS_I  = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"
FONT_MONO_B  = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
FONT_MONO_R  = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

# Harmonized Archival Editorial Palette (matches index.html CSS custom properties)
PAPER       = "#FAF9F6"
STONE       = "#F2EFE9"
STONE_DEEP  = "#E6E0D6"
WHITE       = "#FFFFFF"
RULE        = "#D8D2C7"
RULE_STRONG = "#B5ADA0"
GRID        = "#E8E3DA"
INK         = "#16181D"
INK2        = "#3A3F4B"
MUTED       = "#646A78"

BURG        = "#8B1E24"
BURG_MID    = "#B5484B"
BURG_SOFT   = "#F5E9EA"
OXFORD      = "#1D3557"
OXFORD_MID  = "#4A6B8A"
OXFORD_SOFT = "#ECF0F5"
FOREST      = "#245B43"
FOREST_MID  = "#4E826A"
FOREST_SOFT = "#E9F1ED"
OCHRE       = "#9C6718"
OCHRE_SOFT  = "#F6F0E2"
PETROL      = "#1B5E6E"
PETROL_SOFT = "#E7F1F3"
VIOLET      = "#5C4D7D"
WARM_BAR    = "#C4BDB0"

S = 2  # 2x Lanczos supersampling for razor-sharp vectors and typography
M = 48  # Outer editorial horizontal margin


def FD(size): return ImageFont.truetype(FONT_DISPLAY, int(round(size * S)))
def FSB(size): return ImageFont.truetype(FONT_SERIF_B, int(round(size * S)))
def FSR(size): return ImageFont.truetype(FONT_SERIF_R, int(round(size * S)))
def FSI(size): return ImageFont.truetype(FONT_SERIF_I, int(round(size * S)))
def FB(size): return ImageFont.truetype(FONT_SANS_B, int(round(size * S)))
def FR(size): return ImageFont.truetype(FONT_SANS_R, int(round(size * S)))
def FI(size): return ImageFont.truetype(FONT_SANS_I, int(round(size * S)))
def FMB(size): return ImageFont.truetype(FONT_MONO_B, int(round(size * S)))
def FMR(size): return ImageFont.truetype(FONT_MONO_R, int(round(size * S)))


def sc(v): return int(round(v * S))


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
    d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=fill, outline=outline, width=w)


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


def draw_wrapped(d, x, y, s, font, max_w, fill=INK2, line_h=21, align="left"):
    cy = y
    for ln in wrap(d, s, font, max_w):
        if align == "center":
            txt(d, x + max_w / 2, cy, ln, font, fill=fill, anchor="mt")
        elif align == "right":
            txt(d, x + max_w, cy, ln, font, fill=fill, anchor="rt")
        else:
            txt(d, x, cy, ln, font, fill=fill, anchor="lt")
        cy += line_h
    return cy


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
                [(x0 + ux * dist) * S, (y0 + uy * dist) * S, (x0 + ux * d2) * S, (y0 + uy * d2) * S],
                fill=color, width=w,
            )
            dist += dash + gap


def editorial_canvas(W, H, kicker, title, subtitle, accent=BURG):
    """Creates warm archival paper canvas with Economist/FT masthead rule."""
    img = Image.new("RGB", (W * S, H * S), PAPER)
    d = ImageDraw.Draw(img)
    # Top full-width ink hairline + flush left accent bar
    line(d, M, 28, W - M, 28, color=INK, width=1.4)
    rect(d, M, 24, M + 96, 30, fill=accent)
    # Kicker, Display Serif headline, clean subtitle
    txt(d, M, 40, kicker, FB(13.0), accent)
    txt(d, M, 61, title, FD(29.5), INK)
    txt(d, M, 104, subtitle, FR(15.2), INK2)
    line(d, M, 134, W - M, 134, color=RULE_STRONG, width=1.1)
    return img, d, 152


def editorial_footer(d, W, H, source_text):
    fy = H - 44
    line(d, M, fy, W - M, fy, color=RULE, width=1.0)
    txt(d, M, fy + 13, source_text, FR(12.5), MUTED)
    txt(d, W - M, fy + 12, "Decembrie 1989 · Open Data · Working Paper v3.2", FSI(13.0), MUTED, anchor="rt")


def finish_canvas(img, out_path):
    w, h = img.size
    final = img.resize((w // S, h // S), Image.Resampling.LANCZOS)
    final.save(out_path, dpi=(300, 300), optimize=True)
    print(f"[OK] {out_path.name} ({final.size[0]}x{final.size[1]}, {out_path.stat().st_size // 1024} KB)")


def draw_switch_glyph(d, cx, cy, state):
    """Tufte-style editorial switch glyph: filled forest circle (DA), crisp burgundy cross (NU), half-ochre circle (PARȚ)."""
    r = 10.5
    if state == "DA":
        circle(d, cx, cy, r, fill=FOREST)
        # subtle crisp white check mark inside
        d.line([(cx - 4.5) * S, (cy + 0.5) * S, (cx - 1.2) * S, (cy + 4.0) * S], fill=WHITE, width=sc(2.3))
        d.line([(cx - 1.5) * S, (cy + 3.8) * S, (cx + 4.8) * S, (cy - 3.6) * S], fill=WHITE, width=sc(2.3))
    elif state == "NU":
        circle(d, cx, cy, r, fill=BURG_SOFT, outline=BURG, width=2.0)
        d.line([(cx - 4.2) * S, (cy - 4.2) * S, (cx + 4.2) * S, (cy + 4.2) * S], fill=BURG, width=sc(2.3))
        d.line([(cx + 4.2) * S, (cy - 4.2) * S, (cx - 4.2) * S, (cy + 4.2) * S], fill=BURG, width=sc(2.3))
    else:
        circle(d, cx, cy, r, fill=OCHRE_SOFT, outline=OCHRE, width=2.0)
        d.pieslice([(cx - r + 1.5) * S, (cy - r + 1.5) * S, (cx + r - 1.5) * S, (cy + r - 1.5) * S], start=90, end=270, fill=OCHRE)


# ==============================================================================
# DATASET (identic cu scripturi/analyze_macro_hypotheses.py)
# ==============================================================================
# shapeName -> (iso_short, dss, pre22, post22, region, border, burn, hub, buletin)
COUNTY_DATA = {
    "ALBA":            ("AB",  97,  0, 11, "Transilvania", "INT",  0, 0, 0),
    "ARAD":            ("AR", 133,  3, 19, "Banat-Cris",   "HU",   1, 1, 1),
    "ARGES":           ("AG", 147,  0,  1, "Muntenia-OD",  "INT",  1, 0, 0),
    "BACAU":           ("BC", 159,  0,  0, "Moldova",      "INT",  0, 1, 0),
    "BIHOR":           ("BH", 173,  0,  1, "Banat-Cris",   "HU",   0, 1, 0),
    "BISTRITA-NASAUD": ("BN",  73,  0,  0, "Transilvania", "INT",  0, 0, 0),
    "BOTOSANI":        ("BT",  79,  0,  0, "Moldova",      "URSS", 0, 0, 0),
    "BRAILA":          ("BR",  95,  0, 35, "Muntenia-OD",  "INT",  0, 1, 1),
    "BRASOV":          ("BV", 194,  0, 68, "Transilvania", "INT",  0, 1, 1),
    "BUCURESTI":       ("B",  570, 48,409, "Capitala",     "INT",  0, 1, 1),
    "BUZAU":           ("BZ",  86,  0, 26, "Muntenia-OD",  "INT",  0, 1, 0),
    "CALARASI":        ("CL",  72,  0,  0, "Muntenia-OD",  "BG",   0, 0, 0),
    "CARAS-SEVERIN":   ("CS", 130,  1, 16, "Banat-Cris",   "YU",   0, 1, 0),
    "CLUJ":            ("CJ", 236, 26, 12, "Transilvania", "INT",  0, 1, 1),
    "CONSTANTA":       ("CT", 272,  0, 18, "Muntenia-OD",  "BG",   0, 1, 0),
    "COVASNA":         ("CV",  72,  0,  1, "Transilvania", "INT",  0, 0, 0),
    "DAMBOVITA":       ("DB",  88,  0, 10, "Muntenia-OD",  "INT",  0, 1, 0),
    "DOLJ":            ("DJ", 168,  0, 22, "Muntenia-OD",  "BG",   0, 1, 0),
    "GALATI":          ("GL", 147,  0,  2, "Moldova",      "URSS", 0, 0, 0),
    "GIURGIU":         ("GR",  59,  0,  3, "Muntenia-OD",  "BG",   1, 0, 0),
    "GORJ":            ("GJ",  83,  0,  0, "Muntenia-OD",  "INT",  0, 0, 0),
    "HARGHITA":        ("HR",  85,  0,  1, "Transilvania", "INT",  1, 0, 0),
    "HUNEDOARA":       ("HD", 165,  0,  7, "Transilvania", "INT",  1, 1, 0),
    "IALOMITA":        ("IL",  64,  0,  6, "Muntenia-OD",  "INT",  1, 0, 0),
    "IASI":            ("IS", 162,  0,  1, "Moldova",      "URSS", 0, 1, 0),
    "ILFOV":           ("IF",   0,  0, 71, "Capitala",     "INT",  0, 1, 1),
    "MARAMURES":       ("MM", 120,  0,  0, "Transilvania", "URSS", 0, 0, 0),
    "MEHEDINTI":       ("MH",  97,  0,  1, "Muntenia-OD",  "YU",   1, 0, 0),
    "MURES":           ("MS", 146,  6,  4, "Transilvania", "INT",  0, 1, 0),
    "NEAMT":           ("NT",  93,  0,  0, "Moldova",      "INT",  0, 0, 0),
    "OLT":             ("OT",  79,  0,  0, "Muntenia-OD",  "BG",   0, 0, 0),
    "PRAHOVA":         ("PH", 190,  0,  0, "Muntenia-OD",  "INT",  0, 1, 0),
    "SALAJ":           ("SJ",  63,  0,  0, "Transilvania", "INT",  1, 0, 0),
    "SATU MARE":       ("SM", 107,  0,  0, "Banat-Cris",   "HU",   0, 0, 0),
    "SIBIU":           ("SB", 143,  4, 86, "Transilvania", "INT",  0, 1, 0),
    "SUCEAVA":         ("SV", 145,  0,  0, "Moldova",      "URSS", 0, 0, 0),
    "TELEORMAN":       ("TR",  85,  0,  0, "Muntenia-OD",  "BG",   0, 0, 0),
    "TIMIS":           ("TM", 250, 75, 19, "Banat-Cris",   "YU",   0, 1, 0),
    "TULCEA":          ("TL",  78,  0,  0, "Muntenia-OD",  "URSS", 0, 0, 0),
    "VALCEA":          ("VL",  84,  0,  0, "Muntenia-OD",  "INT",  0, 0, 0),
    "VASLUI":          ("VS",  80,  0,  0, "Moldova",      "URSS", 0, 0, 0),
    "VRANCEA":         ("VN",  69,  0,  3, "Moldova",      "INT",  0, 1, 0),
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
# FIGURA 6B -> fig1_harta_romania_hip016.png (Harta 42 județe + Testul DSS)
# ==============================================================================
def make_fig1():
    W, H = 1860, 1060
    img, d, top = editorial_canvas(
        W, H,
        "FIGURA 6B  ·  PARTEA a II-a  ·  HIP-016",
        "Harta letalității post-22 decembrie 1989 și testul „Securității județene”",
        "Morți 22–27 dec. pe 42 de județe (Parchet 2019) × ofițeri DSS teritoriali (SRI Vol. 9; fără Trupele de Securitate, USLA, Dir. V) · N = 40",
        accent=BURG,
    )

    geo = json.loads(GEO_PATH.read_text(encoding="utf-8"))

    # Equirectangular projection tuned for Romania (45.9 deg N)
    cos_lat = math.cos(math.radians(45.9))
    min_lon, max_lon = 20.15, 29.85
    min_lat, max_lat = 43.55, 48.35

    map_x0, map_y0, map_w, map_h = M - 14, top + 2, 1135, 692
    span_x = (max_lon - min_lon) * cos_lat
    span_y = max_lat - min_lat
    scale = min(map_w / span_x, map_h / span_y)
    ox = map_x0 + (map_w - span_x * scale) / 2
    oy = map_y0 + (map_h - span_y * scale) / 2

    def proj(lon, lat):
        return (ox + (lon - min_lon) * cos_lat * scale, oy + (max_lat - lat) * scale)

    # Geographic neighbor labels (tasteful muted italic serif)
    txt(d, *proj(29.38, 44.32), "Marea Neagră", FSI(14.5), OXFORD_MID, anchor="mm")
    txt(d, *proj(21.00, 47.42), "UNGARIA", FB(12.0), RULE_STRONG, anchor="mm")
    txt(d, *proj(20.75, 44.78), "IUGOSLAVIA", FB(12.0), RULE_STRONG, anchor="mm")
    txt(d, *proj(23.15, 43.55), "BULGARIA", FB(12.0), RULE_STRONG, anchor="mm")
    txt(d, *proj(28.58, 47.20), "U.R.S.S. (1989)", FB(14.0), PETROL, anchor="mm")
    txt(d, *proj(25.15, 48.32), "U.R.S.S.", FB(13.0), PETROL, anchor="mm")

    features = sorted(geo["features"], key=lambda f: 1 if f["properties"]["shapeName"] == "BUCURESTI" else 0)
    centroids = {}
    for feat in features:
        name = feat["properties"]["shapeName"]
        iso, dss, pre, post, reg, border, burn, hub, bul = COUNTY_DATA[name]
        fill_c, txt_c = death_color_archival(post, is_cap=(name in ("BUCURESTI", "ILFOV")))
        geom = feat["geometry"]
        polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]

        best_area, best_c = -1.0, (0, 0)
        for poly in polys:
            outer = [proj(lon, lat) for lon, lat in poly[0]]
            pts_scaled = [(x * S, y * S) for x, y in outer]
            outline_c = PAPER if name == "BUCURESTI" else (PETROL if border == "URSS" else "#FFFFFF")
            w_out = 2.0 if name == "BUCURESTI" else (1.7 if border == "URSS" else 1.1)
            d.polygon(pts_scaled, fill=fill_c, outline=outline_c, width=max(1, sc(w_out)))
            ar, cx, cy = poly_area_centroid(outer)
            if ar > best_area:
                best_area, best_c = ar, (cx, cy)
        centroids[name] = (best_c[0], best_c[1], iso, post, txt_c, border, bul, reg)

    # Dashed USSR frontier contour (1989)
    ussr_arc_geo = [
        (23.12, 47.96), (23.75, 48.03), (24.42, 47.94), (24.90, 47.73),
        (25.35, 47.95), (26.15, 48.08), (26.65, 48.24), (27.10, 48.10),
        (27.32, 47.62), (27.72, 47.20), (28.14, 46.60), (28.18, 45.80),
        (28.08, 45.46), (28.35, 45.45), (28.95, 45.42), (29.65, 45.22),
    ]
    draw_dashed_poly(d, [proj(lon, lat) for lon, lat in ussr_arc_geo], PETROL, width=3.6, dash=12, gap=7)

    offsets = {
        "BUCURESTI": (0, 0), "ILFOV": (0, -28), "GIURGIU": (-12, 12), "DAMBOVITA": (-4, 6),
        "PRAHOVA": (4, -4), "IALOMITA": (12, 4), "BRAILA": (2, 0), "GALATI": (0, 2),
        "COVASNA": (2, 2), "SIBIU": (0, 2), "BRASOV": (0, 2), "CLUJ": (-4, 2),
        "SALAJ": (0, 0), "BISTRITA-NASAUD": (0, 2), "TULCEA": (-18, 8), "MEHEDINTI": (12, 0),
        "BOTOSANI": (-6, 8),
    }

    for name, (cx, cy, iso, post, txt_c, border, bul, reg) in centroids.items():
        if name in ("BUCURESTI", "ILFOV"):
            continue
        dx, dy = offsets.get(name, (0, 0))
        x, y = cx + dx, cy + dy
        is_key = post >= 16 or name in ("PRAHOVA", "IASI", "BACAU", "GALATI", "SUCEAVA")
        f_iso = FB(12.6 if is_key else 11.2)
        f_num = FMB(12.4 if is_key else 10.8)
        star = "*" if bul else ""
        txt(d, x, y - 7, f"{iso}{star}", f_iso, txt_c, anchor="mm")
        txt(d, x, y + 8, str(post), f_num, txt_c, anchor="mm")

    # Minimalist editorial leader callout: București + Ilfov (placed cleanly below southern border, ZERO overlap with CT/CL/Marea Neagră!)
    bx, by = proj(26.10, 44.43)
    circle(d, bx, by, 5.5, fill=WHITE, outline="#4A0D13", width=2.4)
    line(d, bx + 2, by + 6, 755, 818, color="#4A0D13", width=1.7)
    rect(d, 590, 818, 945, 906, fill=WHITE, outline=RULE_STRONG, width=1.0)
    rect(d, 590, 818, 595, 906, fill="#4A0D13")
    txt(d, 608, 827, "București (409) + Ilfov (71)*", FSB(15.2), "#4A0D13")
    txt(d, 608, 853, "480 morți · 1.181 răniți (56,3% RO)", FB(13.2), INK)
    txt(d, 608, 877, "Exclus din testele provinciale (N = 40)", FI(12.4), MUTED)

    # Minimalist editorial callout: USSR frontier & Moldova (clear of Botoșani!)
    rect(d, 868, top + 2, 1188, top + 136, fill=PETROL_SOFT, outline=PETROL, width=1.0)
    rect(d, 868, top + 2, 873, top + 136, fill=PETROL)
    txt(d, 884, top + 11, "FRONTIERA URSS (7 JUDEȚE)", FB(12.2), PETROL)
    txt(d, 884, top + 34, "7 jud. frontieră (811 DSS): 3 morți", FB(13.2), INK)
    txt(d, 884, top + 56, "p_rank = 0,0285 → p_Holm = 0,0856", FR(12.2), INK2)
    txt(d, 884, top + 76, "nesemnificativ; 6 din 7 fără nod militar", FR(12.2), INK2)
    txt(d, 884, top + 104, "Moldova (8 jud.): 6 morți (0,70%)", FB(12.8), PETROL)

    # Clean horizontal map legend (no rounded card!)
    ly = 930
    line(d, M, ly - 10, 1175, ly - 10, color=RULE, width=1.0)
    txt(d, M, ly + 10, "Morți post-22 dec.:", FB(13.2), INK, anchor="lm")
    swatches = [
        ("#EFECE4", "0 (16 jud.)"),
        ("#E6C9BA", "1–4"),
        ("#CE8D7F", "5–15"),
        ("#A84748", "16–35"),
        ("#6E151B", "36–86"),
        ("#4A0D13", "480 (Cap.)"),
    ]
    lx = M + 158
    for bg, lbl in swatches:
        rect(d, lx, ly + 1, lx + 24, ly + 19, fill=bg, outline=RULE_STRONG, width=0.8)
        txt(d, lx + 30, ly + 10, lbl, FR(13.0), INK, anchor="lm")
        w_l, _ = text_wh(d, lbl, FR(13.0))
        lx += 48 + w_l
    txt(d, M, ly + 42, "* = distribuire de arme către civili (5 zone = 72,0% din morții RO)    ·    Linie punctată = frontiera URSS (1989)", FR(12.8), MUTED, anchor="lm")

    # Vertical hairline separating Map from Right Statistical Contrast
    vx = 1208
    line(d, vx, top, vx, H - 56, color=RULE_STRONG, width=1.1)

    # RIGHT PANEL: Testul tezei Securității județene (dual-bar Tufte contrast)
    rx0, rx1 = vx + 30, W - M
    txt(d, rx0, top + 2, "Testul tezei „Securității județene”", FSB(20.0), INK)
    txt(d, rx0, top + 31, "Ofițeri DSS teritoriali vs. morți: Pearson r = 0,313 (p_perm = 0,043)", FB(13.2), MUTED)
    txt(d, rx0, top + 51, "Spearman ρ = 0,411 (p_perm = 0,0089)", FB(13.2), MUTED)
    top = top + 18

    # Small inline legend for dual bars
    rect(d, rx0, top + 60, rx0 + 18, top + 71, fill=WARM_BAR)
    txt(d, rx0 + 25, top + 65, "Ofițeri DSS teritoriali", FR(12.6), INK2, anchor="lm")
    rect(d, rx0 + 205, top + 60, rx0 + 223, top + 71, fill=FOREST)
    txt(d, rx0 + 230, top + 65, "Morți (grup pașnic)", FR(12.6), FOREST, anchor="lm")
    rect(d, rx0 + 395, top + 60, rx0 + 413, top + 71, fill=BURG)
    txt(d, rx0 + 420, top + 65, "Morți (noduri)", FR(12.6), BURG, anchor="lm")

    # Group 1: 6 aparate DSS pașnice
    g1y = top + 92
    line(d, rx0, g1y, rx1, g1y, color=FOREST, width=2.2)
    txt(d, rx0, g1y + 10, "6 aparate DSS mari, puține victime", FB(14.5), FOREST)
    txt(d, rx1, g1y + 10, "976 DSS → 3 morți (0,31/100)", FMB(13.0), FOREST, anchor="rt")

    peaceful_6 = [
        ("Prahova (nod)", 190, 0),
        ("Bihor (nod)",   173, 1),
        ("Iași (URSS)",   162, 1),
        ("Bacău (nod)",   159, 0),
        ("Argeș",         147, 1),
        ("Suceava (URSS)",145, 0),
    ]
    bar_x = rx0 + 148
    max_bw = 325
    by = g1y + 42
    for lbl, dss_n, dead_n in peaceful_6:
        txt(d, rx0, by + 13, lbl, FB(13.5), INK, anchor="lm")
        w_dss = (dss_n / 200.0) * max_bw
        rect(d, bar_x, by + 1, bar_x + w_dss, by + 12, fill=WARM_BAR)
        txt(d, bar_x + w_dss + 8, by + 6, f"{dss_n} DSS", FR(12.2), MUTED, anchor="lm")
        w_d = max(5, (dead_n / 90.0) * max_bw) if dead_n > 0 else 3
        rect(d, bar_x, by + 15, bar_x + w_d, by + 26, fill=FOREST)
        txt(d, bar_x + w_d + 8, by + 20, f"{dead_n} morți", FB(12.6), FOREST, anchor="lm")
        by += 40

    # Group 2: 4 noduri sângeroase
    g2y = by + 12
    line(d, rx0, g2y, rx1, g2y, color=BURG, width=2.2)
    txt(d, rx0, g2y + 10, "4 noduri militare cu letalitate ridicată", FB(14.5), BURG)
    txt(d, rx1, g2y + 10, "518 DSS → 215 morți (135×)", FMB(13.0), BURG, anchor="rt")

    bloody_4 = [
        ("Sibiu",     143, 86),
        ("Brașov*",   194, 68),
        ("Brăila*",    95, 35),
        ("Buzău",      86, 26),
    ]
    by = g2y + 42
    for lbl, dss_n, dead_n in bloody_4:
        txt(d, rx0, by + 13, lbl, FB(14.0), INK, anchor="lm")
        w_dss = (dss_n / 200.0) * max_bw
        rect(d, bar_x, by + 1, bar_x + w_dss, by + 12, fill=WARM_BAR)
        txt(d, bar_x + w_dss + 8, by + 6, f"{dss_n} DSS", FR(12.2), MUTED, anchor="lm")
        w_d = (dead_n / 90.0) * max_bw
        rect(d, bar_x, by + 15, bar_x + w_d, by + 26, fill=BURG)
        txt(d, bar_x + w_d + 8, by + 20, f"{dead_n} morți", FB(13.2), BURG, anchor="lm")
        by += 44

    # Bottom Statistical Ledger (clean ruled rows, zero plastic boxes)
    ly = by + 10
    line(d, rx0, ly, rx1, ly, color=INK, width=1.6)
    txt(d, rx0, ly + 9, "TESTE PE PROVINCIE (N = 40 · 20.000 PERMUTĂRI · HOLM–BONFERRONI)", FB(12.0), OXFORD)
    kpis = [
        ("Noduri militare MApN (18 jud.)", "93,0% · p_Holm = 0,0007", BURG),
        ("Arme către civili (4 jud.)", "p_Holm 0,0096; în noduri 0,083", BURG),
        ("Frontiera URSS (7 jud.)", "p_rank 0,0285 → p_Holm 0,0856", MUTED),
        ("Distrugere arhive (8 jud.)", "p_mean 0,4820 · p_rank 0,5672", MUTED),
        ("Transilvania vs. Moldova / 100 DSS", "13,63 vs. 0,64 (21,3×)", OXFORD),
    ]
    ky = ly + 36
    for k, v, col in kpis:
        line(d, rx0, ky - 7, rx1, ky - 7, color=RULE, width=0.8)
        txt(d, rx0, ky + 2, k, FR(13.0), INK)
        txt(d, rx1, ky + 2, v, FMB(12.6), col, anchor="rt")
        ky += 30
    txt(d, rx0, ky - 2, "Arhive: neconcludent (putere statistică redusă). URSS: nesemnificativ.", FI(12.0), MUTED)

    editorial_footer(d, W, H, "Surse: Rechizitoriul Parchetului Militar 2019 (853 morți post-22 dec.) · Fond SRI 11408 Vol. 9 pag. 4 (ofițeri DSS teritoriali) · Geometrie: geoBoundaries ROU ADM1 (CC BY 4.0).")
    finish_canvas(img, OUT_DIR / "fig1_harta_romania_hip016.png")


# ==============================================================================
# FIGURA 3 -> fig2_graf_motor_bistratificat_hip017.png (Orbirea 23 dec. + Almaz-2)
# ==============================================================================
def make_fig2():
    W, H = 1860, 1050
    img, d, top = editorial_canvas(
        W, H,
        "FIGURA 7  ·  PARTEA a II-a  ·  HIP-017 + HIP-007",
        "Comunicații întrerupte, alarme și incidente locale: modelul propus",
        "Tăierea liniilor guvernamentale, cinci observații CAAT greu de explicat prin simulatoare și divergența rezultatelor asociată condițiilor locale C1–C4",
        accent=BURG,
    )

    # ---------------- TIER 1: CATALIZATOR (Left 60%) + INFIRMARE 22 DEC (Right 38%) ----------------
    t1_y0, t1_y1 = top + 4, top + 160
    mid_x = 1140
    # Left panel: Catalyst
    rect(d, M, t1_y0, mid_x - 16, t1_y1, fill=BURG_SOFT)
    rect(d, M, t1_y0, M + 5, t1_y1, fill=BURG)
    txt(d, M + 22, t1_y0 + 13, "CATALIZATOR CENTRAL  ·  ORBIREA COMUNICAȚIONALĂ (23 DECEMBRIE 1989)", FB(13.0), BURG)
    txt(d, M + 22, t1_y0 + 38, "Propunere gen. Stelian Pintilie · aprobare gen. Șt. Gușă · execuție: Ministerul Telecomunicațiilor (L134)", FSB(14.5), INK)
    draw_wrapped(d, M + 22, t1_y0 + 70, "• Tăierea pentru mai multe zile a legăturilor guvernamentale „S”, „T.O.” și MI între București și județe (OFF-1994 Partea VII, L134).", FR(13.8), mid_x - M - 58, INK2, line_h=20)
    draw_wrapped(d, M + 22, t1_y0 + 114, "• Sincron pe 23 dec. (SRI Vol. 7 & Vol. 4): paralizia goniometriei Unității „R” + cădere simultan la Arad (tanc trimis asupra comandantului garnizoanei), Brăila, Gorj, Reșița.", FR(13.8), mid_x - M - 58, INK2, line_h=20)

    # Right panel: Chronological refutation of OFF-2019 (HIP-007)
    rect(d, mid_x + 12, t1_y0, W - M, t1_y1, fill=OXFORD_SOFT)
    rect(d, mid_x + 12, t1_y0, mid_x + 17, t1_y1, fill=OXFORD)
    txt(d, mid_x + 32, t1_y0 + 13, "CONTRADICȚIE CU OFF-2019 L3121 (HIP-007)", FB(13.0), OXFORD)
    txt(d, mid_x + 32, t1_y0 + 38, "Fără monopol MApN din 22 dec.", FSB(15.8), INK)
    draw_wrapped(d, mid_x + 32, t1_y0 + 68, "Documentarul MApN S2150/R/1994 (P. IV, L631–638): rețea guvernamentală tăiată oficial abia 25 dec. 11:00; interceptare MI & CAAT abia 25 dec. 22:00. Pe 22 dec. 23:30, gen. Vlad suna pe linia „S” la Aviație (L131).", FR(13.4), W - M - mid_x - 48, INK2, line_h=20)

    # Clean vertical flow arrows from Tier 1 to Tier 2
    t2_y0, t2_y1 = t1_y1 + 44, t1_y1 + 422
    draw_arrow(d, 580, t1_y1 + 4, 580, t2_y0 - 4, color=BURG, width=2.8, head_len=11, head_w=7)
    txt(d, 594, t1_y1 + 14, "Imposibilitatea verificării orizontale între garnizoane", FI(13.5), BURG)
    draw_arrow(d, 1480, t1_y1 + 4, 1480, t2_y0 - 4, color=OCHRE, width=2.4, head_len=10, head_w=6)
    txt(d, 1494, t1_y1 + 14, "Amplificare disproporționată", FI(13.5), OCHRE)

    # ---------------- TIER 2: STRATUL 1 (Left 63%)  ×  STRATUL 2 (Right 33%) ----------------
    s1_x0, s1_x1 = M, 1184
    s2_x0, s2_x1 = 1244, W - M

    # Stratul 1 frame (clean white with top Oxford bar + thin bottom hairline)
    rect(d, s1_x0, t2_y0, s1_x1, t2_y1, fill=WHITE, outline=RULE, width=1.0)
    rect(d, s1_x0, t2_y0, s1_x1, t2_y0 + 5, fill=OXFORD)
    txt(d, s1_x0 + 22, t2_y0 + 18, "STRATUL 1  ·  AMPLIFICATORUL SISTEMIC & DIVERSIUNEA HIBRIDĂ", FB(13.2), OXFORD)
    txt(d, s1_x1 - 22, t2_y0 + 18, "Explicație propusă pentru cea mai mare parte a victimelor", FI(13.0), MUTED, anchor="rt")
    line(d, s1_x0 + 22, t2_y0 + 46, s1_x1 - 22, t2_y0 + 46, color=RULE, width=1.0)

    # 3 crisp hairline-divided columns inside Stratul 1
    col_w = (s1_x1 - s1_x0 - 44) / 3.0
    s1_cols = [
        ("1. TVR & Blocaj informațional", [
            ("4 încercări USLA", "de a anunța dezarmarea, nedifuzate pe TV (22–23 dec., Vol. 5)."),
            ("Telex TVR blocat", "față de Direcția a II-a (23–25 dec.)."),
            ("Brașov (L303–315):", "TV color + amplificare la geamul CJP în fața a >2.000 înarmați."),
        ]),
        ("2. 5 anomalii CAAT vs. Almaz-2", [
            ("MIG în zbor:", "„bruiaj activ” la bord (L129) — greu de explicat prin injecție la sol Almaz-2."),
            ("53 / 58 rachete (0 epave):", "53 în OFF-2019, 58 în raportul CAAT (OFF-1994); 28 Craiova (15 ieșiri/avion, L744) + 6 KUB Medgidia; bruiaj rus Reșița (L824); altitudini CAAT: 70+12+47+5+8 = 142%."),
            ("Intern (OFF-2019):", "revopsire cocarde Boteni & foc la Ghencea fără ordin MStM."),
        ]),
        ("3. Dislocări militare orbe", [
            ("Arad (L130, L138):", "TAB Lipova trage 86 găuri în ABI Miliție (un căpitan ucis); 202 militari Ineu pe criză."),
            ("Brăila (L186):", "3 comandamente rivale; UM 01478 ucide 7 oameni proprii."),
            ("Eforie Sud:", "UM 02039 trimisă neanunțat peste forțe proprii (1 of. ucis)."),
        ]),
    ]
    for idx, (ctit, items) in enumerate(s1_cols):
        cx0 = s1_x0 + 22 + idx * col_w
        if idx > 0:
            line(d, cx0 - 12, t2_y0 + 58, cx0 - 12, t2_y1 - 20, color=RULE, width=1.0)
        txt(d, cx0, t2_y0 + 60, ctit, FSB(15.2), INK)
        iy = t2_y0 + 92
        for bold_lead, body in items:
            txt(d, cx0, iy, "▪ " + bold_lead, FB(13.3), OXFORD)
            iy = draw_wrapped(d, cx0 + 14, iy + 21, body, FR(13.2), col_w - 30, INK2, line_h=19) + 14

    # Multiplication badge between Stratul 1 and Stratul 2
    mx = (s1_x1 + s2_x0) / 2
    my = (t2_y0 + t2_y1) / 2
    circle(d, mx, my, 21, fill=INK)
    txt(d, mx, my - 1, "×", FB(26.0), PAPER, anchor="mm")

    # Stratul 2 frame (Ochre accent)
    rect(d, s2_x0, t2_y0, s2_x1, t2_y1, fill=OCHRE_SOFT, outline=RULE, width=1.0)
    rect(d, s2_x0, t2_y0, s2_x1, t2_y0 + 5, fill=OCHRE)
    txt(d, s2_x0 + 22, t2_y0 + 18, "STRATUL 2  ·  SCÂNTEI BALISTICE REZIDUALE", FB(13.2), OCHRE)
    txt(d, s2_x0 + 22, t2_y0 + 44, "Reținute explicit — contrazic teza „nu a tras nimeni”:", FI(13.2), INK2)
    line(d, s2_x0 + 22, t2_y0 + 70, s2_x1 - 22, t2_y0 + 70, color=RULE_STRONG, width=0.9)

    sparks = [
        ("Turda · UM 01291 (L848)", "Tiruri de precizie la cap și gât în ceață densă (un locotenent-major lovit în frunte prin casca de oțel)."),
        ("Reșița · UM 01920 (L815)", "ARO neidentificat conduce coloană de ambulanțe chemată fals, ucide santinela și dispare."),
        ("Arad · Calea A. Vlaicu (L129)", "Foc letal dintr-o Dacia 1300 albă fără număr asupra patrulei mixte (un plutonier ucis, 3 răniți)."),
    ]
    sy = t2_y0 + 84
    for sh, sb in sparks:
        txt(d, s2_x0 + 22, sy, sh, FSB(14.8), OCHRE)
        sy = draw_wrapped(d, s2_x0 + 22, sy + 24, sb, FR(13.3), s2_x1 - s2_x0 - 44, INK2, line_h=19) + 18

    # ---------------- TIER 3: DIVERGENT OUTCOMES (NON-CROSSING CLEAN ARROWS) ----------------
    t3_y0, t3_y1 = t2_y1 + 52, H - 62
    out_split = 1042

    # Clean non-crossing arrows
    draw_arrow(d, 460, t2_y1 + 4, 460, t3_y0 - 4, color=BURG, width=3.0, head_len=12, head_w=7.5)
    txt(d, 476, t2_y1 + 17, "Fără condițiile locale (C1–C4 = NU)", FB(13.2), BURG)

    draw_arrow(d, 1280, t2_y1 + 4, 920, t3_y0 - 4, color=OCHRE, width=2.4, head_len=11, head_w=6.5)
    txt(d, 1085, t2_y1 + 14, "Detonator psihologic → panică armată", FI(13.0), OCHRE, anchor="rm")

    draw_arrow(d, 1460, t2_y1 + 4, 1460, t3_y0 - 4, color=FOREST, width=3.0, head_len=12, head_w=7.5)
    txt(d, 1476, t2_y1 + 17, "Cu condițiile C1–C4 îndeplinite", FB(13.2), FOREST)

    # Outcome A (Left): Friendly Fire Loop
    rect(d, M, t3_y0, out_split - 18, t3_y1, fill=BURG_SOFT, outline=RULE, width=1.0)
    rect(d, M, t3_y0, out_split - 18, t3_y0 + 5, fill=BURG)
    txt(d, M + 22, t3_y0 + 18, "REZULTAT A  ·  BUCLĂ AUTO-ÎNTREȚINUTĂ DE FRIENDLY FIRE", FB(13.0), BURG)
    txt(d, M + 22, t3_y0 + 44, "853 morți  ·  2.157 răniți  (22–27 dec. — ~5,5× peste 16–21 dec.)", FD(20.5), BURG)
    oa = [
        "• Brașov: 310.559 cartușe în noaptea 22/23 dec., în centru (0,35% MI) → 39 morți acolo (CEDO §48); 68 în județ. Sibiu: 86 morți (UM 01512 vs. IJMI).",
        "• București+Ilfov: 480 morți (43,75% din morții DSS ai țării sunt USLA); Brăila: 35 morți fără probe teroriști.",
        "• La TVR, răniții scad cu 89,2% deja pe 24 dec.; pe 25 dec., M.O. nr. 2 cere predarea armelor până la 17:00.",
    ]
    oy = t3_y0 + 86
    for ln in oa:
        oy = draw_wrapped(d, M + 22, oy, ln, FR(13.4), out_split - 18 - M - 44, INK2, line_h=19) + 12

    # Outcome B (Right): Stopping Barriers
    rect(d, out_split + 14, t3_y0, W - M, t3_y1, fill=FOREST_SOFT, outline=RULE, width=1.0)
    rect(d, out_split + 14, t3_y0, W - M, t3_y0 + 5, fill=FOREST)
    txt(d, out_split + 36, t3_y0 + 18, "REZULTAT B  ·  CONTROL NEGATIV: BARIERE DE OPRIRE", FB(13.0), FOREST)
    txt(d, out_split + 36, t3_y0 + 44, "0 – 2 morți  sub aceleași alarme TVR / radar", FD(20.5), FOREST)
    ob = [
        "• Prahova (0 morți): 5 alarme-capcană oprite prin dialog direct (Negoiești) și refuzul ABI de a trage (Hipodrom).",
        "• Galați (2 morți): DSS dezarmată pe 22 dec. + comandament unic MApN.",
        "• Cluj-Napoca (0 morți post-22): arme civile strânse; GP trag doar 6 / 40.940 cartușe.",
    ]
    oy = t3_y0 + 86
    for ln in ob:
        oy = draw_wrapped(d, out_split + 36, oy, ln, FR(13.4), W - M - out_split - 58, INK2, line_h=19) + 12

    editorial_footer(d, W, H, "Surse: Raport Senatorial 1994 (P. IV L631–638; P. VII L133–134, L303–315, L744–852; P. VIII L119–141) · Rechizitoriu 2019 (L3121, L3699, L3808) · SRI Vol. 4, 5, 7.")
    finish_canvas(img, OUT_DIR / "fig2_graf_motor_bistratificat_hip017.png")


# ==============================================================================
# FIGURA 6A -> fig3_doua_revolutii_decuplate_hip018.png (Scatter + Dumbbell)
# ==============================================================================
def make_fig3():
    W, H = 1860, 940
    img, d, top = editorial_canvas(
        W, H,
        "FIGURA 6A  ·  PARTEA a II-a  ·  HIP-018",
        "Cele două faze ale violenței: 16–21 dec. și 22–27 dec.",
        "N = 40 județe provinciale · Pearson r = 0,126 (p_perm = 0,12) · Spearman ρ = 0,467 (p_perm = 0,0016) · 34 județe cu 0 morți în F1 produc 58,2% din F2",
        accent=BURG,
    )

    vx = 928
    line(d, vx, top, vx, H - 56, color=RULE_STRONG, width=1.1)

    # ---------------- PANEL A: SCATTER PLOT (Left) ----------------
    txt(d, M, top + 2, "A. Dispersia județelor provinciale (N = 40)", FSB(19.0), INK)
    txt(d, M, top + 29, "Rangurile județelor sunt moderat corelate; se decuplează magnitudinea", FR(13.8), MUTED)

    gx0, gy0, gx1, gy1 = M + 68, top + 72, vx - 34, H - 122
    max_x, max_y = 82.0, 94.0

    def sx(v): return gx0 + (v / max_x) * (gx1 - gx0)
    def sy(v): return gy1 - (v / max_y) * (gy1 - gy0)

    # Subtle shaded zones
    rect(d, gx0 - 10, gy0, gx0 + 24, gy1, fill=BURG_SOFT)
    rect(d, sx(18), sy(26), gx1, gy1, fill=FOREST_SOFT)
    txt(d, sx(60), sy(6.6), "ZONA „STABILIZARE ORGANIZAȚIONALĂ ANTERIOARĂ”", FB(12.0), FOREST, anchor="mm")
    txt(d, sx(60), sy(2.4), "epicentre F1 cu mai puține victime în F2", FI(12.2), FOREST, anchor="mm")

    # Gridlines & crisp ink axes
    for xv in range(0, 81, 10):
        x = sx(xv)
        line(d, x, gy0, x, gy1, color=GRID, width=1.0)
        txt(d, x, gy1 + 12, str(xv), FMR(12.6), MUTED, anchor="mt")
    for yv in range(0, 91, 10):
        y = sy(yv)
        line(d, gx0, y, gx1, y, color=GRID, width=1.0)
        txt(d, gx0 - 12, y, str(yv), FMR(12.6), MUTED, anchor="rm")
    line(d, gx0, gy1, gx1, gy1, color=INK, width=1.6)
    line(d, gx0, gy0, gx0, gy1, color=INK, width=1.6)

    txt(d, (gx0 + gx1) / 2, gy1 + 38, "Morți Faza 1 (16–21 decembrie 1989)", FB(13.6), INK, anchor="mt")
    txt(d, M, gy0 - 6, "Morți F2", FB(13.0), INK, anchor="lt")
    txt(d, M, gy0 + 12, "(22–27", FR(12.2), MUTED, anchor="lt")
    txt(d, M, gy0 + 27, "dec.)", FR(12.2), MUTED, anchor="lt")

    # OLS line
    pts_40 = [(v[2], v[3], k) for k, v in COUNTY_DATA.items() if k not in ("BUCURESTI", "ILFOV")]
    mx = sum(p[0] for p in pts_40) / len(pts_40)
    my = sum(p[1] for p in pts_40) / len(pts_40)
    slope = sum((p[0] - mx) * (p[1] - my) for p in pts_40) / sum((p[0] - mx) ** 2 for p in pts_40)
    intercept = my - slope * mx
    draw_dashed_poly(d, [(sx(0), sy(intercept)), (sx(80), sy(intercept + slope * 80))], OXFORD, width=2.4, dash=9, gap=6)

    # Editorial callout: OLS regression
    rect(d, sx(32), sy(50), sx(79), sy(31), fill=WHITE, outline=RULE_STRONG, width=1.0)
    rect(d, sx(32), sy(50), sx(32) + 4, sy(31), fill=OXFORD)
    txt(d, sx(35), sy(48), "N = 40 județe provinciale:", FB(12.6), INK2)
    txt(d, sx(35), sy(43.2), "Pearson r = 0,126 (p_perm = 0,12)", FMB(13.4), OXFORD)
    txt(d, sx(35), sy(38.4), "Spearman ρ = 0,467 (p_perm = 0,0016)", FMB(13.4), BURG)
    draw_arrow(d, sx(55), sy(31), sx(55), sy(intercept + slope * 55) - 5, color=OXFORD, width=1.8, head_len=9, head_w=5)

    # Editorial callout: X=0 explosive strip
    rect(d, sx(19), sy(78), sx(78), sy(61), fill=WHITE, outline=RULE_STRONG, width=1.0)
    rect(d, sx(19), sy(78), sx(19) + 4, sy(61), fill=BURG)
    txt(d, sx(22), sy(74.5), "34 de județe cu 0 morți în Faza 1", FB(13.6), BURG)
    txt(d, sx(22), sy(68.0), "produc 217 / 373 (58,2%) din Faza 2", FB(13.2), INK)
    draw_arrow(d, sx(19), sy(67), sx(2.3), sy(52), color=BURG, width=2.0, head_len=9, head_w=5)

    # Plot dots
    for pre, post, name in pts_40:
        col, r = WARM_BAR, 5.5
        if pre == 0 and post >= 10:
            col, r = BURG, 8.2
        elif name == "SIBIU":
            col, r = "#580F14", 9.8
        elif name in ("TIMIS", "CLUJ", "MURES"):
            col, r = FOREST, 8.5
        elif post >= 15:
            col, r = OCHRE, 7.6
        circle(d, sx(pre), sy(post), r, fill=col, outline=PAPER, width=1.6)

    # Dedicated Cluj-Napoca city point (26 -> 0)
    circle(d, sx(26), sy(0), 8.2, fill=FOREST, outline=PAPER, width=1.8)

    ann = [
        (4, 86, "Sibiu (4 → 86, +2.050%)", 14, 0, "lm", "#580F14"),
        (0, 68, "Brașov (0 → 68)", 16, -2, "lm", BURG),
        (0, 35, "Brăila (0 → 35)", 16, -2, "lm", BURG),
        (0, 26, "Buzău (0 → 26)", 16, -4, "lm", BURG),
        (0, 22, "Dolj (0 → 22)", 16, -4, "lm", BURG),
        (0, 18, "Constanța (0 → 18)", 16, 12, "lm", BURG_MID),
        (3, 19, "Arad (3 → 19)", 155, -2, "lm", OCHRE),
        (75, 19, "Timiș (75 → 19)", -6, 22, "mm", FOREST),
        (26, 12, "Jud. Cluj (Turda +12)", 14, -2, "lm", FOREST),
        (26, 0, "Cluj-Napoca (26 → 0)", -14, -11, "rm", FOREST),
    ]
    for xv, yv, label, dx, dy, anc, col in ann:
        x, y = sx(xv), sy(yv)
        if "Arad" in label:
            line(d, x + 9, y, x + dx - 8, y + dy, color=col, width=1.3)
        txt(d, x + dx, y + dy, label, FB(12.8), col, anchor=anc)

    # ---------------- PANEL B: DUMBBELL INVERSION CHART (Right) ----------------
    rx0, rx1 = vx + 32, W - M
    txt(d, rx0, top + 2, "B. Inversiunea epicentrelor (Faza 1 vs. Faza 2)", FSB(19.0), INK)
    txt(d, rx0, top + 29, "Punct bleumarin = F1 (16–21 dec.) · Săgeată = evoluția post-22 dec.", FR(13.8), MUTED)

    dx0, dx1 = rx0 + 165, rx1 - 120
    d_max = 90.0
    def dx_pos(v): return dx0 + (v / d_max) * (dx1 - dx0)

    # Top scale ticks
    for tv in [0, 20, 40, 60, 80]:
        tx = dx_pos(tv)
        line(d, tx, top + 82, tx, H - 122, color=GRID, width=1.0)
        txt(d, tx, top + 68, str(tv), FMR(12.6), MUTED, anchor="mb")
    line(d, dx0, H - 122, dx1, H - 122, color=INK, width=1.4)
    txt(d, (dx0 + dx1) / 2, H - 104, "Număr de persoane decedate", FB(13.4), INK, anchor="mt")

    # Inline legend below axis
    ly = H - 72
    circle(d, rx0 + 8, ly, 6.5, fill=OXFORD)
    txt(d, rx0 + 22, ly, "Faza 1 (16–21 dec.)", FR(13.0), OXFORD, anchor="lm")
    circle(d, rx0 + 235, ly, 6.5, fill=BURG)
    txt(d, rx0 + 249, ly, "Faza 2 creștere", FR(13.0), BURG, anchor="lm")
    circle(d, rx0 + 435, ly, 6.5, fill=FOREST)
    txt(d, rx0 + 449, ly, "Faza 2 scădere", FR(13.0), FOREST, anchor="lm")

    rows_b = [
        ("SECTION", "EPICENTRE FAZA 1 CU SCĂDERE ÎN FAZA 2", FOREST),
        ("Timiș",         75, 19, "-74,7%",  FOREST),
        ("Cluj-Napoca",   26,  0, "-100,0%", FOREST),
        ("Mureș",          6,  4, "-33,3%",  FOREST),
        ("SECTION", "ORAȘE CU 0 MORȚI ÎN FAZA 1 ȘI CREȘTERE ÎN FAZA 2", BURG),
        ("Brașov",         0, 68, "0 → 68",  BURG),
        ("Brăila",         0, 35, "0 → 35",  BURG),
        ("Buzău",          0, 26, "0 → 26",  BURG),
        ("Dolj (Craiova)", 0, 22, "0 → 22",  BURG),
        ("Constanța",      0, 18, "0 → 18",  BURG),
        ("SECTION", "EXCEPȚIA RĂZBOIULUI SEDIU-LA-SEDIU (UM 01512 VS. IJMI)", "#580F14"),
        ("Sibiu",          4, 86, "+2.050%", "#580F14"),
    ]

    cy = top + 92
    for item in rows_b:
        if item[0] == "SECTION":
            _, stit, scol = item
            rect(d, rx0, cy, rx1, cy + 26, fill=STONE)
            rect(d, rx0, cy, rx0 + 4, cy + 26, fill=scol)
            txt(d, rx0 + 14, cy + 13, stit, FB(12.0), scol, anchor="lm")
            cy += 38
            continue
        lbl, v1, v2, badge, col = item
        txt(d, dx0 - 16, cy + 12, lbl, FSB(15.0), INK, anchor="rm")
        x1, x2 = dx_pos(v1), dx_pos(v2)
        if abs(x2 - x1) > 15:
            draw_arrow(d, x1, cy + 12, x2 + (9 if x2 < x1 else -9), cy + 12, color=col, width=3.8, head_len=12, head_w=7)
        else:
            line(d, x1, cy + 12, x2, cy + 12, color=col, width=3.4)
        circle(d, x1, cy + 12, 7.2, fill=OXFORD, outline=PAPER, width=1.8)
        circle(d, x2, cy + 12, 8.2, fill=col, outline=PAPER, width=1.8)
        txt(d, rx1, cy + 12, badge, FMB(14.0), col, anchor="rm")
        cy += 48

    editorial_footer(d, W, H, "Surse: Comisia Senatorială 1994 (bilanțuri Faza 1: 115 morți provincie) × Rechizitoriul Parchetului Militar 2019 (Faza 2: 373 morți provincie).")
    finish_canvas(img, OUT_DIR / "fig3_doua_revolutii_decuplate_hip018.png")


# ==============================================================================
# FIGURA 5 -> fig4_anatomia_pacii_perechi_oglinda_hip019.png (Anatomia păcii)
# ==============================================================================
def make_fig4():
    W, H = 1860, 1060
    img, d, top = editorial_canvas(
        W, H,
        "FIGURA 5  ·  PARTEA a II-a  ·  HIP-019",
        "Orașe vecine, bilanțuri diferite: patru condiții locale (C1–C4)",
        "Comparații exploratorii între orașe vecine (20–60 km) expuse la aceleași emisiuni TVR și aparate DSS similare sau mai mari în orașul pașnic",
        accent=BURG,
    )

    # Clean Tufte/FT editorial table header (no dark banner!)
    hy = top + 6
    line(d, M, hy, W - M, hy, color=INK, width=1.8)
    cols = [
        (M + 6,  "ORAȘ / JUDEȚ", "lm"),
        (305,    "CADRE DSS", "mm"),
        (410,    "MORȚI POST-22 DEC. (SCARĂ PROPORȚIONALĂ)", "lm"),
        (988,    "C1 · COMANDĂ\nUNICĂ MApN", "mm"),
        (1204,   "C2 · FĂRĂ ARME\nLA CIVILI", "mm"),
        (1420,   "C3 · DSS PREZENT\n& INVENTARIAT", "mm"),
        (1666,   "C4 · VERIFICARE\n& DISCIPLINĂ FOC", "mm"),
    ]
    for hx, htxt, anc in cols:
        if "\n" in htxt:
            p1, p2 = htxt.split("\n")
            txt(d, hx, hy + 18, p1, FB(12.2), INK, anchor="mm")
            txt(d, hx, hy + 36, p2, FR(12.0), MUTED, anchor="mm")
        else:
            txt(d, hx, hy + 27, htxt, FB(12.4), INK, anchor=anc)
    line(d, M, hy + 52, W - M, hy + 52, color=INK, width=1.1)

    data_rows = [
        ("PAIR", "PERECHEA A · 20 km distanță — Galați avea cu 55% mai multe cadre DSS și se află pe frontiera URSS"),
        ("Brăila",       "95",  35, False, ("NU",   "3 comandamente"), ("NU",   "Arme pe buletin"),  ("NU",   "75% absenți"),      ("NU",   "UM 01478 · 7 morți")),
        ("Galați",      "147",   2, True,  ("DA",   "MApN unic"),      ("DA",   "Zero civili"),      ("DA",   "22 dec. + zilnic"),   ("DA",   "Patrule mixte")),
        ("PAIR", "PERECHEA B · 60 km distanță — aparate DSS identice (194 vs. 190); Prahova a trecut prin 5 alarme-capcană"),
        ("Brașov",      "194",  68, False, ("NU",   "Fractură 22/23"), ("NU",   "595 + >200 civ."),  ("NU",   "Absenți + 48"),     ("NU",   "TVR + 310k cart.*")),
        ("Prahova",     "190",   0, True,  ("DA",   "MApN + CFSN"),    ("DA",   "Zero civili"),      ("DA",   "100% control"),     ("DA",   "5 crize oprite")),
        ("PAIR", "PERECHEA C · 30 km distanță (în același județ Cluj)  +  Control extrem (Sibiu)"),
        ("Turda",       "(CJ)", 13, False, ("PARȚ", "Local"),          ("NU",   "FSN sparge mag."),  ("PARȚ", "Mag. spartă"),      ("NU",   "Haos + foc ceață")),
        ("Cluj-Napoca", "236",   0, True,  ("DA",   "Armata a 4-a"),   ("DA",   "Arme strânse"),     ("DA",   "15:00 preluat"),    ("DA",   "GP: 6 / 40.940")),
        ("Sibiu",       "143",  86, False, ("NU",   "MApN vs. MI"),    ("PARȚ", "Limitat"),          ("NU",   "Asediu IJMI"),      ("NU",   "Foc masiv sedii")),
    ]

    bar_x0, bar_max = 410, 345
    col_xs = [988, 1204, 1420, 1666]

    cy = hy + 60
    for row in data_rows:
        if row[0] == "PAIR":
            rect(d, M, cy, W - M, cy + 28, fill=STONE)
            txt(d, M + 14, cy + 14, row[1], FB(12.6), OXFORD, anchor="lm")
            cy += 34
            continue

        city, dss_s, dead, is_peace, c1, c2, c3, c4 = row
        rh = 64
        if is_peace:
            rect(d, M, cy, W - M, cy + rh, fill=FOREST_SOFT)
        line(d, M, cy + rh, W - M, cy + rh, color=RULE, width=0.9)

        # City name & DSS
        c_col = FOREST if is_peace else INK
        txt(d, M + 14, cy + rh / 2, city, FSB(18.0), c_col, anchor="lm")
        txt(d, 305, cy + rh / 2, dss_s, FMR(15.0), MUTED, anchor="mm")

        # Crisp horizontal death bar
        bw = max(5, (dead / 90.0) * bar_max) if dead > 0 else 4
        bcol = FOREST if is_peace else ("#580F14" if dead >= 60 else BURG)
        rect(d, bar_x0, cy + 20, bar_x0 + bw, cy + rh - 20, fill=bcol)
        lbl_d = f"{dead} morți" if dead != 13 else "12–13 morți"
        txt(d, bar_x0 + bw + 12, cy + rh / 2, lbl_d, FMB(14.5), bcol, anchor="lm")

        # 4 Tufte switch markers + 1 crisp caption line underneath
        for idx, (state, sub) in enumerate([c1, c2, c3, c4]):
            cx = col_xs[idx]
            draw_switch_glyph(d, cx, cy + 22, state)
            sub_col = FOREST if state == "DA" else (BURG if state == "NU" else OCHRE)
            txt(d, cx, cy + 48, sub, FR(13.0), sub_col if state != "DA" else INK2, anchor="mm")

        cy += rh + 2

    # Legend for switch glyphs
    cy += 12
    draw_switch_glyph(d, M + 14, cy + 10, "DA")
    txt(d, M + 32, cy + 10, "Condiție îndeplinită (DA)", FR(13.2), INK, anchor="lm")
    draw_switch_glyph(d, M + 250, cy + 10, "NU")
    txt(d, M + 268, cy + 10, "Condiție neîndeplinită (NU)", FR(13.2), INK, anchor="lm")
    draw_switch_glyph(d, M + 510, cy + 10, "PARȚ")
    txt(d, M + 528, cy + 10, "Parțial / fragmentat", FR(13.2), INK, anchor="lm")
    txt(d, W - M, cy + 10, "* Brașov: 310.559 cartușe = noaptea 22/23 dec., centrul orașului (39 morți acolo, CEDO §48); 68 = total județ.", FI(12.6), MUTED, anchor="rm")

    # ---------------- BOTTOM STRIP: IMPACT OF C2 (72.0% OF ALL ROMANIAN DEATHS) ----------------
    sy = cy + 36
    line(d, M, sy, W - M, sy, color=INK, width=1.6)
    txt(d, M, sy + 14, "IMPACTUL NAȚIONAL AL CONDIȚIEI C2  ·  DISTRIBUIREA DE ARME CĂTRE CIVILI (p_rank = 0,0016; doar între noduri militare: 0,083, nesemnificativ)", FB(13.2), BURG)

    sbx0, sby0, sbw, sbh = M, sy + 44, W - 2 * M, 50
    w72 = sbw * (614 / 853.0)
    rect(d, sbx0, sby0, sbx0 + w72 - 3, sby0 + sbh, fill=BURG)
    rect(d, sbx0 + w72 + 3, sby0, sbx0 + sbw, sby0 + sbh, fill=WARM_BAR)

    txt(d, sbx0 + w72 / 2, sby0 + sbh / 2, "72,0% din morții României  (614 / 853)  —  doar 5 zone cu C2 = NU", FB(16.5), WHITE, anchor="mm")
    txt(d, sbx0 + w72 + (sbw - w72) / 2, sby0 + sbh / 2, "28,0%  (239 / 853)  —  36 județe", FB(15.0), INK, anchor="mm")

    txt(d, M, sby0 + sbh + 14, "Cele 5 zone cu distribuire de arme către civili (la Arad, pe tabel nominal):  București + Ilfov (480)  ·  Brașov (68)  ·  Brăila (35)  ·  Arad (19)  ·  Turda / Cluj (12)", FR(13.8), INK2)

    editorial_footer(d, W, H, "Surse: Raport Senatorial 1994 (P. V L291; P. VII L160–192, L303–315, L844) · CEDO 2011 (Brașov §48) · Rechizitoriu 2019 · SRI Vol. 2 (Galați) & Vol. 7 (Prahova, bias T1 asumat).")
    finish_canvas(img, OUT_DIR / "fig4_anatomia_pacii_perechi_oglinda_hip019.png")


# ==============================================================================
# FIGURA 11 -> fig5_metodologie_pipeline.png (Arhitectura metodologică v3.2)
# ==============================================================================
def make_fig5():
    W, H = 1860, 880
    img, d, top = editorial_canvas(
        W, H,
        "FIGURA 11  ·  METODOLOGIE",
        "Arhitectura „Abducție asistată de LLM + Verificare Deterministă” (v3.2)",
        "Separarea strictă între generarea de ipoteze (LLM), controlul critic uman și verificarea reproductibilă (FTS5, 7-gram, 152 ancore verificate automat)",
        accent=OXFORD,
    )

    # ---------------- UPPER TIER: 5 ARCHITECTURAL COLUMNS WITH HAIRLINES ----------------
    stages = [
        ("01", "Ingestie, OCR &\nStratificare T0–T3", OXFORD, [
            "42 surse analizate (1,2M cuv., 74,2% non-SRI).",
            "33 texte incluse în repo + 9 surse externe.",
            "13 vol. SRI OCR local + verificare vizuală Vol. 9.",
            "Index SQLite FTS5 pe straturile T0–T3.",
        ], "COD + CONTROL UMAN"),
        ("02", "Abducție LLM\nși structura lucrării", OXFORD_MID, [
            "Lectură transversală RO / EN / FR pe 1,2M cuv.",
            "Partea I — auditul surselor (copiere, cifre, CEDO, lexic).",
            "Partea a II-a — analiză exploratorie (județe, perechi-oglindă, București).",
            "Anexe — pista sovietică, cronologie descriptivă, control negativ.",
        ], "LLM + DIRECȚIE UMANĂ"),
        ("03", "Audit verbatim și verificare\nautomată a citatelor", FOREST, [
            "Niciun citat sau cifră preluată din memoria modelului.",
            "Normalizare NFKD pe segmente ≥12 caractere.",
            "152 ancore verificate automat (existența citatului, nu interpretarea).",
            "audit_corpus.py verifică existența fiecărui citat în sursă.",
        ], "COD DETERMINIST"),
        ("04", "Statistică exactă &\naudit textual", BURG, [
            "N = 40/41: 20.000 permutări (p_mean, Mann-Whitney).",
            "5 teste de sensibilitate (fără Sibiu & Brașov).",
            "7-gram text-reuse (p_cond = 1/432), corecție Holm–Bonferroni.",
            "Audit lexical/aritmetic, CEDO & serie zilnică T0.",
        ], "PYTHON DETERMINIST"),
        ("05", "Protocolul 5 Filtre\n& Open DOI", OCHRE, [
            "F1–F2: stratificare T0–T3, bias T1, confounders.",
            "F3: control negativ & contra-exemple (Strat 2, arhive).",
            "F4: reproductibilitate completă (seed = 42).",
            "F5: Evaluare critică de către istorici specialiști.",
        ], "CONTROL CRITIC UMAN"),
    ]

    uy0, uy1 = top + 10, 526
    total_w = W - 2 * M
    col_w = total_w / 5.0

    for idx, (num, title, col, bullets, role) in enumerate(stages):
        x0 = M + idx * col_w
        x1 = x0 + col_w
        pad_l = 0 if idx == 0 else 22
        pad_r = 0 if idx == 4 else 22
        if idx > 0:
            line(d, x0, uy0 + 8, x0, uy1 - 8, color=RULE, width=1.0)
        # Top accent bar + large display numeral
        rect(d, x0 + pad_l, uy0, x0 + pad_l + 52, uy0 + 4, fill=col)
        txt(d, x0 + pad_l, uy0 + 12, num, FD(30.0), col)
        if idx < 4:
            draw_arrow(d, x1 - 24, uy0 + 30, x1 - 4, uy0 + 30, color=RULE_STRONG, width=2.0, head_len=8, head_w=5)
        t1, t2 = title.split("\n")
        txt(d, x0 + pad_l, uy0 + 58, t1, FSB(16.8), INK)
        txt(d, x0 + pad_l, uy0 + 82, t2, FSB(16.8), INK)
        line(d, x0 + pad_l, uy0 + 114, x1 - pad_r, uy0 + 114, color=RULE, width=0.9)

        by = uy0 + 128
        avail_w = col_w - pad_l - pad_r
        for b in bullets:
            circle(d, x0 + pad_l + 4, by + 8, 2.6, fill=col)
            by = draw_wrapped(d, x0 + pad_l + 15, by, b, FR(13.4), avail_w - 16, INK2, line_h=19.5) + 12

        # Clean bottom role tag
        rect(d, x0 + pad_l, uy1 - 36, x1 - pad_r, uy1 - 8, fill=STONE)
        txt(d, (x0 + pad_l + x1 - pad_r) / 2, uy1 - 22, role, FMB(11.6), col, anchor="mm")

    # ---------------- LOWER TIER: 3-COLUMN ROLE SEPARATION LEDGER ----------------
    ly0, ly1 = 564, H - 62
    line(d, M, ly0, W - M, ly0, color=INK, width=1.6)
    txt(d, M, ly0 + 12, "REGULA DE AUR A SEPARĂRII ROLURILOR  —  CE ESTE PERMIS ȘI CE ESTE STRICT INTERZIS", FB(12.8), INK)

    roles = [
        ("1. Omul (Cercetătorul)", INK,
         "PERMIS: Întrebări, structura lucrării (Partea I, Partea a II-a, Anexe), validare vizuală Vol. 9, respingere artefacte, asumarea limitelor.",
         "LIMITĂ: Imposibilitatea lecturii simultane și exhaustive a 1,2M de cuvinte în 3 limbi."),
        ("2. LLM / AI (Motor de abducție)", OXFORD,
         "PERMIS: Lectură transversală pe corpus, propunere interogări FTS5, detectare contradicții și contra-ipoteze.",
         "INTERZIS STRICT: Citarea din memorie, inventarea cifrelor, calculele statistice mentale."),
        ("3. Cod determinist (Python · SQLite)", FOREST,
         "PERMIS: Indexare FTS5, verificare NFKD linie cu linie, 20.000 permutări (seed = 42), audit aritmetic/lexical.",
         "REPRODUCTIBILITATE: oricine rulează scripturile obține aceleași rezultate."),
    ]
    rcol_w = total_w / 3.0
    ry = ly0 + 44
    for idx, (rtit, rcol, p1, p2) in enumerate(roles):
        rx0 = M + idx * rcol_w
        pad_l = 0 if idx == 0 else 26
        pad_r = 0 if idx == 2 else 26
        if idx > 0:
            line(d, rx0, ry, rx0, ly1 - 4, color=RULE, width=1.0)
        rect(d, rx0 + pad_l, ry, rx0 + pad_l + 44, ry + 3.5, fill=rcol)
        txt(d, rx0 + pad_l, ry + 12, rtit, FSB(16.2), rcol)
        ny = draw_wrapped(d, rx0 + pad_l, ry + 42, p1, FR(13.4), rcol_w - pad_l - pad_r, INK2, line_h=19.5) + 10
        p2_col = BURG if "INTERZIS" in p2 else (FOREST if "REPRODUCTIBILITATE" in p2 else MUTED)
        draw_wrapped(d, rx0 + pad_l, ny, p2, FB(13.2) if "INTERZIS" in p2 else FR(13.2), rcol_w - pad_l - pad_r, p2_col, line_h=19.5)

    editorial_footer(d, W, H, "Scripturi deschise (MIT): analyze_macro_hypotheses.py · analyze_pillar2_pillar3.py · audit_corpus.py · generate_*_figures.py · DOI: 10.5281/zenodo.25481446.")
    finish_canvas(img, OUT_DIR / "fig5_metodologie_pipeline.png")


# ==============================================================================
# FIGURA 13 -> fig6_audit_pista_sovietica_v2.png (Anexa C, 2×2)
# ==============================================================================
def make_fig6():
    W, H = 1860, 1060
    img, d, top = editorial_canvas(
        W, H,
        "FIGURA 13  ·  ANEXA C  ·  HIP-012 + HIP-010 + HIP-005",
        "Auditul pe 4 niveluri al „pistei sovietice”: Malta, Moscova, „turiștii” și frontiera URSS",
        "Sursele publicate consultate nu conțin dovada unei operațiuni coordonate de Kremlin; creșterea intrărilor sovietice este însă consemnată oficial",
        accent=FOREST,
    )

    vx = 930
    hy = 580
    # Crisp 2x2 crosshairs (no rounded card borders!)
    line(d, vx, top, vx, H - 56, color=RULE_STRONG, width=1.1)
    line(d, M, hy, W - M, hy, color=RULE_STRONG, width=1.1)

    # ---------------- Q1 (TOP-LEFT): AUDIT LEXICAL FTS5 MALTA & OFF-2019 ----------------
    q1x0, q1x1 = M, vx - 30
    txt(d, q1x0, top + 2, "1. Audit lexical FTS5: Malta (T0) & Rechizitoriul 2019", FSB(18.5), INK)
    txt(d, q1x0, top + 30, "Frecvența exactă în stenograma Bush–Gorbaciov (86.013 car.) și în OFF-2019 (5.603 linii)", FR(13.4), MUTED)

    rows_m = [
        ("„Ceausescu”", "Stenograma Malta (NSAEBB298)", "0", BURG, "Nemenționat în stenograma publicată."),
        ("„Bucharest”", "Stenograma Malta (NSAEBB298)", "0", BURG, "Nicio referire la București."),
        ("„Romania”",   "Stenograma Malta (L1591)",     "1", OXFORD, "Bush asigură ne-intruziunea occidentală."),
        ("„Aboimov”",   "Rechizitoriul Parchet 2019",   "0", OCHRE, "Jurnalul MAE URSS (24 dec.) nu este citat."),
        ("„Moiseev”",   "Rechizitoriul Parchet 2019",   "1", OXFORD, "Convorbirea cu gen. Gușă apare la L4261, cu numele mascat „(…)”."),
    ]
    ry = top + 74
    for term, src, cnt, col, note in rows_m:
        line(d, q1x0, ry - 8, q1x1, ry - 8, color=RULE, width=0.8)
        # Clean circular tally badge
        circle(d, q1x0 + 22, ry + 20, 19, fill=col if cnt == "1" else WHITE, outline=col, width=2.2)
        txt(d, q1x0 + 22, ry + 20, cnt, FMB(17.5), WHITE if cnt == "1" else col, anchor="mm")
        txt(d, q1x0 + 56, ry + 4, term, FSB(15.6), INK)
        txt(d, q1x0 + 195, ry + 6, src, FR(13.0), MUTED)
        txt(d, q1x0 + 56, ry + 28, note, FR(13.4), col if cnt == "0" else OXFORD)
        ry += 66

    # ---------------- Q2 (TOP-RIGHT): INFLAȚIA ÎN 4 TREPTE (0 -> 40.000) ----------------
    q2x0, q2x1 = vx + 32, W - M
    txt(d, q2x0, top + 2, "2. „Turiștii sovietici”: cifre oficiale care nu măsoară același lucru", FSB(18.5), INK)
    txt(d, q2x0, top + 30, "Intrări la frontieră (înregistrate) vs. estimări fără tabel-sursă (HIP-005) · bare la scară liniară", FR(13.4), MUTED)

    steps_inf = [
        ("T0 · CPEx 17 dec. 1989", "0 mențiuni", 3, FOREST,
         "Stenograma nu conține nicio mențiune despre turiști sovietici."),
        ("T2 · Senat Partea I (L288) · intrări în dec. 1988", "30.879", 282, PETROL,
         "Cetățeni sovietici intrați în luna corespondentă a anului 1988."),
        ("T2 · Senat Partea I (L288) · intrări în dec. 1989", "67.530", 617, PETROL,
         "×2,2, în timp ce totalul intrărilor de străini scade: 300.879 → 231.967."),
        ("T2 · Senat Partea III (L37)", "10.000–20.000", 183, OCHRE,
         "«posibili combatanți» — estimare fără tabel-sursă (bara: 20.000)."),
        ("T2 · Senat Opinii separate (L1391)", "40.000", 365, BURG,
         "«agenți sovietici» — estimare fără sursă primară indicată."),
    ]
    sy = top + 64
    for st_src, st_val, bw, col, st_note in steps_inf:
        txt(d, q2x0, sy, st_src, FB(13.4), INK)
        # Bar track + proportional bar
        rect(d, q2x0, sy + 23, q2x1, sy + 46, fill=STONE)
        rect(d, q2x0, sy + 23, q2x0 + bw, sy + 46, fill=col)
        if bw > 600:
            txt(d, q2x0 + bw - 12, sy + 35, st_val, FMB(14.5), WHITE, anchor="rm")
        else:
            txt(d, q2x0 + bw + 12, sy + 35, st_val, FMB(14.5), col, anchor="lm")
        txt(d, q2x0, sy + 50, st_note, FR(12.6), INK2)
        sy += 72

    # ---------------- Q3 (BOTTOM-LEFT): ASIMETRIA 22–24 DEC. ----------------
    q3y = hy + 20
    txt(d, q1x0, q3y, "3. Asimetria 22–24 dec.: apeluri de la București, reținere la Moscova", FSB(18.5), INK)
    txt(d, q1x0, q3y + 28, "Două surse T0 distincte: documentele de la București și jurnalul Aboimov (HIP-010)", FR(13.4), MUTED)

    mid_q3 = q1x0 + (q1x1 - q1x0) / 2
    col3_y = q3y + 64
    line(d, mid_q3, col3_y, mid_q3, H - 64, color=RULE, width=1.0)

    # Left sub-col: București T0
    rect(d, q1x0, col3_y, mid_q3 - 18, col3_y + 4, fill=BURG)
    txt(d, q1x0, col3_y + 14, "BUCUREȘTI T0 (22–23 dec.)", FB(13.0), BURG)
    buc = [
        "• CC 22 dec. (L87, L130): Militaru spune că FSN «acționează de 6 luni»; Iliescu contactează Ambasada URSS.",
        "• M.O. nr. 1 (pct. 9): angajament «în primul rînd» față de Tratatul de la Varșovia.",
        "• TVR 23 dec. 10:30 (L4231): anunț «ajutor militar imediat» sovietic; gen. Gușă blochează cererea la MStM.",
    ]
    by = col3_y + 44
    for b in buc:
        by = draw_wrapped(d, q1x0, by, b, FR(13.3), mid_q3 - 20 - q1x0, INK2, line_h=19.5) + 14

    # Right sub-col: Moscova T0
    rect(d, mid_q3 + 18, col3_y, q1x1, col3_y + 4, fill=OXFORD)
    txt(d, mid_q3 + 18, col3_y + 14, "MOSCOVA T0 (24 dec. · Aboimov)", FB(13.0), OXFORD)
    mos = [
        "• Malta → 24 dec.: URSS respinge inclusiv sondajul ambasadorului SUA Matlock («Doctrina Brejnev e acum a voastră ca dar»).",
        "• Confuzie reală (L905): «Nu am primit niciun răspuns clar; CFSN pare să nu aibă idei clare».",
        "• București (L884): Misiunea Comercială URSS atacată și parțial ocupată sub foc (2 sovietici răniți).",
    ]
    my = col3_y + 44
    for m in mos:
        my = draw_wrapped(d, mid_q3 + 18, my, m, FR(13.3), q1x1 - (mid_q3 + 18), INK2, line_h=19.5) + 14

    # ---------------- Q4 (BOTTOM-RIGHT): TESTUL GEOGRAFIC FRONTIERA URSS ----------------
    txt(d, q2x0, q3y, "4. Testul geografic al frontierei URSS (N = 40 provincie)", FSB(18.5), INK)
    txt(d, q2x0, q3y + 28, "Efect confundat: 6 din cele 7 județe de frontieră nu au nod militar major", FR(13.4), MUTED)

    bars_u = [
        ("Interiorul țării (25 județe)", 12.90, BURG, "12,90 morți / jud.  (322 morți total)"),
        ("Moldova istorică (8 județe)",   0.75, OXFORD, "0,75 morți / jud.  (6 morți = 0,70% RO)"),
        ("Frontieră URSS (7 județe)",     0.43, PETROL, "0,43 morți / jud.  (3 morți = 0,35% RO)"),
    ]
    uy = q3y + 72
    u_max = 14.0
    u_bar_w = 510
    for lbl, val, col, vtxt in bars_u:
        txt(d, q2x0, uy, lbl, FB(14.0), INK)
        rect(d, q2x0, uy + 24, q2x0 + u_bar_w, uy + 50, fill=STONE)
        bw = max(12, (val / u_max) * u_bar_w)
        rect(d, q2x0, uy + 24, q2x0 + bw, uy + 50, fill=col)
        txt(d, q2x0 + bw + 14, uy + 37, vtxt, FMB(13.2), col, anchor="lm")
        uy += 76

    # 3 crisp editorial KPIs at bottom right (ruled top, no neon borders!)
    ky = uy + 8
    line(d, q2x0, ky, q2x1, ky, color=RULE, width=1.0)
    k3 = [
        ("3 morți", "pe toată frontiera URSS\n(7 jud. · 811 DSS)", PETROL),
        ("p_Holm = 0,0856", "p_rank = 0,0285 înainte\nde corecție: nesemnificativ", OXFORD),
        ("0,70% RO", "din morții post-22 dec.\nîn cele 8 județe din Moldova", FOREST),
    ]
    kw = (q2x1 - q2x0) / 3.0
    for idx, (kv, kd, kc) in enumerate(k3):
        kx = q2x0 + idx * kw
        if idx > 0:
            line(d, kx - 8, ky + 12, kx - 8, H - 64, color=RULE, width=0.9)
        txt(d, kx + 6, ky + 16, kv, FD(22.0), kc)
        draw_wrapped(d, kx + 6, ky + 50, kd, FR(12.8), kw - 20, INK2, line_h=17)

    editorial_footer(d, W, H, "Surse: National Security Archive (NSAEBB298 Malta) · CWIHP Bulletin 10 (Jurnal Aboimov, 24 dec.) · AMAE/CPEx/CC/M.O. 1 · Senat 1994 · Parchet 2019.")
    finish_canvas(img, OUT_DIR / "fig6_audit_pista_sovietica_v2.png")


# ==============================================================================
# FIGURA 2 -> fig7_audit_matematic_si_cedo_v2.png (Audit matematic & 6 CEDO)
# ==============================================================================
def make_fig7():
    W, H = 1860, 1060
    img, d, top = editorial_canvas(
        W, H,
        "FIGURA 2  ·  PARTEA I  ·  AUDITUL SURSELOR  ·  HIP-011 + HIP-013",
        "Auditul matematic al bilanțurilor oficiale (1989–2019) și 6 hotărâri CEDO",
        "Oscilația cifrelor (64.000 → 1.006), erori aritmetice verificate programatic, soluțiile de neurmărire și consumul de muniție la Brașov",
        accent=FOREST,
    )

    vx = 922
    hy = 564
    line(d, vx, top, vx, H - 56, color=RULE_STRONG, width=1.1)
    line(d, M, hy, W - M, hy, color=RULE_STRONG, width=1.1)

    # ---------------- Q1 (TOP-LEFT): OSCILAȚIA CIFRELOR (64.000 -> 1.006) ----------------
    q1x0, q1x1 = M, vx - 30
    txt(d, q1x0, top + 2, "1. Oscilația oficială a victimelor (de la 64.000 la 1.006)", FSB(18.5), INK)
    txt(d, q1x0, top + 30, "Supradimensionare ~60× la Târgoviște și salt de +200 morți chiar în Parchet (2008 vs. 2019)", FR(13.2), MUTED)

    # Log-scaled horizontal bars so both 64,000 and 1,006 read truthfully!
    vic_rows = [
        ("Târgoviște · sală judecată (25 dec. 13:20)",  64000, "64.000 victime  (400 mil. $)", BURG),
        ("Comunicat TVR post-execuție (25 dec. 14:50)", 60000, ">60.000 victime  (>1 mld. $)", BURG_MID),
        ("Parchet Militar ÎCCJ · adresă CEDO (2008)",    1200, ">1.200 morți  /  >5.000 răniți", OCHRE),
        ("Senat Opinii sep. (1994) & Tismăneanu (2006)", 1104, "1.104 morți  (85,3% post-22)", OXFORD),
        ("Rechizitoriul Parchetului Militar (2019)",     1006, "1.006 morți  (84,8% post-22)", FOREST),
    ]
    vy = top + 70
    max_bw = 460
    log_min, log_max = math.log10(200), math.log10(75000)
    for vlbl, vnum, vtxt, vcol in vic_rows:
        txt(d, q1x0, vy, vlbl, FB(13.4), INK)
        rect(d, q1x0, vy + 22, q1x0 + max_bw, vy + 46, fill=STONE)
        frac = (math.log10(vnum) - log_min) / (log_max - log_min)
        bw = max(24, frac * max_bw)
        rect(d, q1x0, vy + 22, q1x0 + bw, vy + 46, fill=vcol)
        txt(d, q1x0 + max_bw + 14, vy + 34, vtxt, FMB(13.0), vcol, anchor="lm")
        vy += 64
    txt(d, q1x0, vy + 2, "Notă: barele sunt reprezentate pe scară logaritmică (log₁₀) pentru a arăta simultan saltul de 60× și diferențele fine.", FI(12.3), MUTED)

    # ---------------- Q2 (TOP-RIGHT): CRONOLOGIA BLOCAJULUI CEDO (1990–2016) ----------------
    q2x0, q2x1 = vx + 32, W - M
    txt(d, q2x0, top + 2, "2. Cronologia soluțiilor de neurmărire (6 hotărâri CEDO)", FSB(18.5), INK)
    txt(d, q2x0, top + 30, "Procurorii militari făceau parte din ierarhia militară, cel puțin până în 2004 (Elena Apostol, L94)", FR(13.2), MUTED)

    # Horizontal time axis 1990 .. 2016
    tx0, tx1 = q2x0 + 20, q2x1 - 24
    ax_y = top + 114
    def yr_x(yr): return tx0 + ((yr - 1990.0) / 26.0) * (tx1 - tx0)

    # Shaded eras
    rect(d, yr_x(1990), top + 72, yr_x(2004), ax_y + 18, fill=BURG_SOFT)
    rect(d, yr_x(2004), top + 72, yr_x(2016), ax_y + 18, fill=FOREST_SOFT)
    txt(d, (yr_x(1990) + yr_x(2004)) / 2, top + 86, "1990–2004 · IERARHIA MILITARĂ (NUP-URI)", FB(11.8), BURG, anchor="mm")
    txt(d, (yr_x(2004) + yr_x(2016)) / 2, top + 86, "DUPĂ 2004 · NUP-URI INFIRMATE, DOSARE CONEXATE", FB(11.6), FOREST, anchor="mm")

    line(d, tx0, ax_y, tx1, ax_y, color=INK, width=1.6)
    line(d, yr_x(2004), top + 68, yr_x(2004), ax_y + 6, color=FOREST, width=2.4)
    for y_tick in [1990, 1992, 1994, 1996, 2000, 2004, 2009, 2011, 2016]:
        xx = yr_x(y_tick)
        line(d, xx, ax_y - 5, xx, ax_y + 5, color=INK, width=1.3)
        txt(d, xx, ax_y + 11, str(y_tick), FMB(11.6) if y_tick == 2004 else FMR(11.6), FOREST if y_tick == 2004 else INK2, anchor="mt")

    # Plotted milestone dots on the timeline
    for y_m, col_m in [(1992.8, OXFORD), (1994.7, BURG), (1995.5, BURG), (1996.3, OCHRE), (2004.5, FOREST), (2009.8, FOREST), (2011.4, FOREST), (2016.2, FOREST)]:
        circle(d, yr_x(y_m), ax_y, 4.6, fill=col_m, outline=WHITE, width=1.3)

    # Clean 5-theater ledger below timeline
    theaters = [
        ("15 oct. 1992", "Cluj-Napoca (Lăpușan)", "NUP „tireurs non-identifiés” (26 morți, 52 răniți) → redeschis 1997.", OXFORD),
        ("28 dec. 1994", "Brașov (Asoc. 21 Dec.)", "NUP „eroare de fapt” + ordin interzicere autopsii (medic militar C., L76).", BURG),
        ("20 sept. 1995", "București (Asoc. 21 Dec.)", "NUP fără jurnale militare/balistică; 126 NUP infirmate, conexate la 97/P/1990 (§36).", BURG),
        ("29 mar. 1996", "Timișoara (Șandru)", "NUP (72 morți, 253 răniți) + recurs în anulare (2001) după condamnări.", OCHRE),
        ("1992–1997",    "Harghita–Covasna (Agache)", "Dosar dispărut; contraexemplu: 6 cadre MI ucise fără uz de armă (L90).", PETROL),
    ]
    ty = ax_y + 44
    for dt, th, desc, col in theaters:
        line(d, q2x0, ty - 6, q2x1, ty - 6, color=RULE, width=0.8)
        txt(d, q2x0, ty + 4, dt, FMB(12.6), col)
        txt(d, q2x0 + 130, ty + 4, th, FB(13.4), INK)
        txt(d, q2x0 + 130, ty + 24, desc, FR(12.8), INK2)
        ty += 49

    # ---------------- Q3 (BOTTOM-LEFT): 4 ERORI ARITMETICE VERIFICATE ----------------
    q3y = hy + 18
    txt(d, q1x0, q3y, "3. Patru erori aritmetice verificate programatic (HIP-011)", FSB(18.5), INK)
    txt(d, q1x0, q3y + 28, "Inconsistențe interne care se verifică direct în textele oficiale", FR(13.2), MUTED)

    errs = [
        ("01", "Târgoviște (25 dec. · 60 min)", "64.000 / 400 mil. $ → >60.000 / >1 mld. $",
         "Sală (L135, L196) vs. TVR (L347); «Cu drept de recurs» (L362); decret antedatat 24 dec. vs. numire 26 dec."),
        ("02", "Senat Partea IV (L657)", "107 + 997 = 1.104 ≠ București (480–495)",
         "Totalul NAȚIONAL al întregii Revoluții (1.104 morți / 3.352 răniți) lipit eronat drept bilanț al Capitalei."),
        ("03", "Senat Opinii sep. (L902, L927)", "127 ≠ 1.275 răniți · 1.146+727 = 1.873 ≠ 1.425",
         "Trunchiere cifră răniți București și eroare +448 la numărul suspecților în aceeași frază."),
        ("04", "Rechizitoriul 2019 (L2553–3877)", "890 + 2.157 = 3.047 ≠ 2.988 (+59 răniți)",
         "Plus 3 bilanțuri incompatibile pe inculpați: 853/2.157 (Iliescu), 853/2.150 (Cico), 814/2.135 (Iosif Rus)."),
    ]
    ey = q3y + 66
    for num, src, formula, desc in errs:
        line(d, q1x0, ey - 8, q1x1, ey - 8, color=RULE, width=0.8)
        txt(d, q1x0, ey + 2, num, FD(21.0), BURG)
        txt(d, q1x0 + 44, ey + 2, src, FB(13.5), INK)
        txt(d, q1x1, ey + 2, formula, FMB(12.4), BURG, anchor="rt")
        draw_wrapped(d, q1x0 + 44, ey + 26, desc, FR(12.9), q1x1 - q1x0 - 44, INK2, line_h=17.5)
        ey += 86

    # ---------------- Q4 (BOTTOM-RIGHT): BALISTICA BRAȘOV (CEDO 2011) ----------------
    txt(d, q2x0, q3y, "4. Muniția consumată la Brașov, citată de CEDO (310.559 cartușe)", FSB(18.5), INK)
    txt(d, q2x0, q3y + 28, "Noaptea de 22/23 dec. în centrul Brașovului (Asoc. 21 Decembrie 2011, §48): 39 morți, 82 răniți", FR(13.2), MUTED)

    sbx0, sby0, sbw, sbh = q2x0, q3y + 72, q2x1 - q2x0, 56
    w_mapn = sbw * (270000 / 310559.0)
    w_gp   = sbw * (39480 / 310559.0)
    rect(d, sbx0, sby0, sbx0 + w_mapn - 2, sby0 + sbh, fill=BURG)
    rect(d, sbx0 + w_mapn + 1, sby0, sbx0 + w_mapn + w_gp - 2, sby0 + sbh, fill=OCHRE)
    rect(d, sbx0 + w_mapn + w_gp + 1, sby0, sbx0 + sbw, sby0 + sbh, fill=OXFORD)
    txt(d, sbx0 + w_mapn / 2, sby0 + sbh / 2, "MApN: 270.000 cartușe (86,94%) + >100 grenade", FB(15.2), WHITE, anchor="mm")
    txt(d, sbx0 + w_mapn + w_gp / 2, sby0 + sbh / 2, "12,7%", FMB(13.0), WHITE, anchor="mm")

    # 3 clean typographic KPI columns below stacked bar
    ky = sby0 + sbh + 24
    kw = (q2x1 - q2x0) / 3.0
    b_kpis = [
        ("270.000", "MApN · 86,94%\nmitraliere & >100 grenade", BURG),
        ("39.480", "GP & civili · 12,71%\n600 puști ZB distribuite", OCHRE),
        ("1.079", "«trupele de miliție din Securitate» · 0,35%\n+ ordin anti-autopsii (L76)", OXFORD),
    ]
    for idx, (bv, bd, bc) in enumerate(b_kpis):
        kx = q2x0 + idx * kw
        if idx > 0:
            line(d, kx - 10, ky, kx - 10, ky + 90, color=RULE, width=0.9)
        txt(d, kx + 4, ky, bv, FD(26.0), bc)
        draw_wrapped(d, kx + 4, ky + 38, bd, FR(13.2), kw - 18, INK2, line_h=18.5)

    # Bottom synthesis strip (left forest rule) + Agache counter-narrative control
    ny = ky + 108
    rect(d, q2x0, ny, q2x1, ny + 72, fill=FOREST_SOFT)
    rect(d, q2x0, ny, q2x0 + 5, ny + 72, fill=FOREST)
    draw_wrapped(
        d, q2x0 + 20, ny + 12,
        "COMPARAȚIE DESCRIPTIVĂ (CEDO × HIP-019): Brașov (600 puști ZB la civili + 39.480 cartușe GP + 270.000 MApN → 39 morți în centru, 68 în județ) vs. Cluj-Napoca (arme civile strânse + doar 6 cartușe GP din 40.940 → 0 morți post-22 dec.).",
        FR(13.2), q2x1 - q2x0 - 34, INK, line_h=19,
    )
    ny2 = ny + 84
    rect(d, q2x0, ny2, q2x1, H - 62, fill=PETROL_SOFT)
    rect(d, q2x0, ny2, q2x0 + 5, H - 62, fill=PETROL)
    draw_wrapped(
        d, q2x0 + 20, ny2 + 12,
        "CONTRAEXEMPLU (Agache c. României, L90): În Harghita–Covasna (22–23 dec.), 38 posturi de miliție au fost distruse și 6 cadre MI/DSS au fost ucise (incl. linșajul mr. Agache) fără ca acestea să fi făcut uz de armă.",
        FR(13.0), q2x1 - q2x0 - 34, INK2, line_h=18.5,
    )

    editorial_footer(d, W, H, "Surse: Stenograma Târgoviște (25 dec. 1989) · Raport Senat 1994 · Raport Tismăneanu 2006 · 6 hotărâri CEDO HUDOC (2009–2016) · Rechizitoriu 2019.")
    finish_canvas(img, OUT_DIR / "fig7_audit_matematic_si_cedo_v2.png")


# ==============================================================================
# FIGURA 3 -> fig8_audit_nlp_terorist_20dec_v2.png (Audit NLP 20 dec. + Lanț 5 trepte)
# ==============================================================================
def make_fig8():
    W, H = 1860, 990
    img, d, top = editorial_canvas(
        W, H,
        "FIGURA 3  ·  PARTEA I  ·  AUDITUL SURSELOR  ·  HIP-003",
        "Circulația termenului „terorist” și inversiunea discursivă în <2 ore (20 dec.)",
        "Auditul lexical pe textele verbatim T0 (17:30 vs. 19:00) contrazice două afirmații din Rechizitoriul 2019 (sub rezerva colaționării cu originalul)",
        accent=FOREST,
    )

    vx = 948
    line(d, vx, top, vx, H - 56, color=RULE_STRONG, width=1.1)

    # ---------------- PANEL A (LEFT): DIVERGING MIRROR BAR CHART ----------------
    lx0, lx1 = M, vx - 32
    txt(d, lx0, top + 2, "A. Inversiunea lexicală în <2 ore (20 dec. 1989)", FSB(19.0), INK)
    txt(d, lx0, top + 30, "Frecvență exactă în textele T0 (PRM-1989-wikisource-10-20dec, L90–L148)", FR(13.4), MUTED)

    cx = (lx0 + lx1) / 2
    hy = top + 72
    # Column headers above mirror bars (clean top rules, no chunky colored bars!)
    line(d, lx0, hy, cx - 76, hy, color=OXFORD, width=2.6)
    txt(d, (lx0 + cx - 76) / 2, hy + 10, "TELECONFERINȚA (~17:30)", FB(13.0), OXFORD, anchor="mt")
    line(d, cx + 76, hy, lx1, hy, color=BURG, width=2.6)
    txt(d, (cx + 76 + lx1) / 2, hy + 10, "CUVÂNTAREA TV (19:00)", FB(13.0), BURG, anchor="mt")
    txt(d, cx, hy + 10, "TERMEN", FB(12.2), MUTED, anchor="mt")

    terms = [
        ("Gorbaciov", 6, 0, "geo"),
        ("Bush",      3, 0, "geo"),
        ("Malta",     3, 0, "geo"),
        ("SUA",       3, 0, "geo"),
        ("Panama",    2, 0, "geo"),
        ("Budapesta", 2, 1, "geo"),
        ("DIVIDER",   0, 0, "div"),
        ("huligan*",  1, 1, "neu"),
        ("fascist*",  0, 3, "rep"),
        ("terorist*", 0, 6, "rep"),
    ]
    ty = hy + 46
    max_bar = 295
    for term, vl, vr, kind in terms:
        if kind == "div":
            line(d, lx0, ty + 6, lx1, ty + 6, color=RULE_STRONG, width=1.0)
            txt(d, lx0, ty + 14, "Total marile puteri: 17 → 0", FB(12.2), OXFORD)
            txt(d, lx1, ty + 14, "terorist* + fascist*: 0 → 9", FB(12.2), BURG, anchor="rt")
            ty += 42
            continue

        lbl_col = OXFORD if kind == "geo" else (BURG if kind == "rep" else INK2)
        txt(d, cx, ty + 15, term, FSB(15.2), lbl_col, anchor="mm")

        # Left bar (Teleconferința)
        lx_base = cx - 78
        rect(d, lx_base - max_bar, ty + 4, lx_base, ty + 26, fill=STONE)
        if vl > 0:
            bw = (vl / 6.0) * max_bar
            rect(d, lx_base - bw, ty + 4, lx_base, ty + 26, fill=OXFORD)
            txt(d, lx_base - bw - 10, ty + 15, str(vl), FMB(14.0), OXFORD, anchor="rm")
        else:
            txt(d, lx_base - 10, ty + 15, "0", FMR(13.2), RULE_STRONG, anchor="rm")

        # Right bar (Cuvântarea TV)
        rx_base = cx + 78
        rect(d, rx_base, ty + 4, rx_base + max_bar, ty + 26, fill=STONE)
        if vr > 0:
            bw = (vr / 6.0) * max_bar
            rect(d, rx_base, ty + 4, rx_base + bw, ty + 26, fill=BURG)
            txt(d, rx_base + bw + 10, ty + 15, str(vr), FMB(14.0), BURG, anchor="lm")
        else:
            txt(d, rx_base + 10, ty + 15, "0", FMR(13.2), RULE_STRONG, anchor="lm")

        ty += 45

    # Bottom left callouts (Infirmare 1 + Panama sync)
    cy = ty + 14
    rect(d, lx0, cy, lx1, cy + 128, fill=BURG_SOFT)
    rect(d, lx0, cy, lx0 + 5, cy + 128, fill=BURG)
    txt(d, lx0 + 20, cy + 13, "NECONCORDANȚA 1  ·  VS. RECHIZITORIUL 2019 (L544–548)", FB(12.8), BURG)
    draw_wrapped(
        d, lx0 + 20, cy + 38,
        "OFF-2019 susține că Ceaușescu i-a numit „teroriști” pe manifestanți în teleconferință. Textul publicat al teleconferinței (L90–106) are 0 apariții ale termenului „terorist*” și 17 referiri la marile puteri (în ziua invaziei SUA în Panama), absente din cuvântarea de la ora 19:00.",
        FR(13.5), lx1 - lx0 - 36, INK, line_h=20,
    )

    # ---------------- PANEL B (RIGHT): CLEAN VERTICAL TIMELINE SPINE ----------------
    rx0, rx1 = vx + 34, W - M
    txt(d, rx0, top + 2, "B. Lanțul cronologic în 5 trepte ÎNAINTE de 20 dec. 19:00", FSB(19.0), INK)
    txt(d, rx0, top + 30, "Neconcordanța 2 (vs. OFF-2019 L261): termenul circula deja în aparatul militar", FR(13.4), MUTED)

    spine_x = rx0 + 148
    chain = [
        ("17 DEC. 15:15", "Marele Stat Major (MApN)", OXFORD,
         "Ordonă pregătirea truselor din «completele de luptă antiteroristă» la Timișoara (Senat Partea III, L121)."),
        ("17 DEC. SEARA", "IJMI Dâmbovița (Trupe Securitate)", PETROL,
         "Alarmează paza obiectivelor contra unui atac «diversionist-terorist» (SRI Vol. 12, f. 45; dată dedusă din context)."),
        ("18 DEC. 06:15", "Gen. Ștefan Gușă către Min. Vasile Milea", OXFORD,
         "Raportează prezența unor «elemente străine, specializate în acțiuni de diversiune și terorism» (Opinii sep., L533)."),
        ("18–19 DEC.",    "Gen. Mihai Chițac · Divizia 18 Mecanizată", BURG,
         "Jurnalul de operațiuni (vol. 1, p. 65 — citat în Sentința CSJ 9/1999, L535–542; dată dedusă): cere manevre «pentru a nu se permite formarea grupurilor de teroriști»."),
        ("19 DEC. 12:00", "Gen. Ilie Ceaușescu (UM 01024 Timișoara)", OCHRE,
         "Declară cadrelor că tulburările sunt provocate de «elemente teroriste» — cu 31h înaintea discursului TV (L605)."),
        ("20 DEC. 19:00", "Nicolae Ceaușescu · Cuvântarea Radio-TV", INK,
         "Nu introduce termenul «pentru prima dată»: îl preia public (6× terorist, 3× fascist) un vocabular deja folosit intern."),
    ]

    sy0 = top + 82
    step_h = 122
    # Vertical editorial spine line
    line(d, spine_x, sy0 + 10, spine_x, sy0 + (len(chain) - 1) * step_h + 10, color=RULE_STRONG, width=2.0)

    for idx, (dt, who, col, desc) in enumerate(chain):
        ny = sy0 + idx * step_h
        is_last = (idx == len(chain) - 1)
        if is_last:
            rect(d, rx0, ny - 14, rx1, ny + 96, fill=STONE)
            rect(d, rx0, ny - 14, rx0 + 4, ny + 96, fill=INK)
        # Timestamp left of spine
        txt(d, spine_x - 20, ny + 8, dt, FMB(12.8), col, anchor="rm")
        # Crisp node on spine
        circle(d, spine_x, ny + 8, 8.5 if is_last else 7.0, fill=col, outline=PAPER, width=2.2)
        # Actor + description right of spine
        txt(d, spine_x + 24, ny - 4, who, FSB(15.6), col if not is_last else INK)
        draw_wrapped(d, spine_x + 24, ny + 22, desc, FR(13.4), rx1 - spine_x - 32, INK2, line_h=19.5)

    editorial_footer(d, W, H, "Surse: Teleconferința & Cuvântarea 20 dec. T0 · Sentința CSJ nr. 9/1999 (Divizia 18) · Senat 1994 (P. III, Opinii sep.) · CWIHP e-Dossier 5 (Aboimov) · Rechizitoriu 2019.")
    finish_canvas(img, OUT_DIR / "fig8_audit_nlp_terorist_20dec_v2.png")


# ==============================================================================
# FIGURA 8 -> fig9_anatomia_bucurestiului_480_hip020.png (Modul Special București)
# ==============================================================================
def make_fig9():
    W, H = 1860, 1060
    img, d, top = editorial_canvas(
        W, H,
        "FIGURA 8  ·  PARTEA a II-a  ·  MODULUL BUCUREȘTI  ·  HIP-020",
        "Anatomia Bucureștiului (480 morți = 56,3% din RO): dispozitivul, focarele și curba TVR",
        "Dispunerea a 11.032 militari și 274 blindate (OFF-2019), scăderea cu 89,2% a răniților pe 24 dec. și efectul de pârghie N=40 vs. N=41",
        accent=BURG,
    )

    vx = 935
    hy = 564
    line(d, vx, top, vx, H - 56, color=RULE_STRONG, width=1.1)
    line(d, M, hy, W - M, hy, color=RULE_STRONG, width=1.1)

    # ---------------- Q1 (TOP-LEFT): SUPRA-CONCENTRAREA MApN PE OBIECTIVE (OFF-2019) ----------------
    q1x0, q1x1 = M, vx - 30
    txt(d, q1x0, top + 2, "1. Masarea trupelor MApN în București (OFF-2019, L2766–2840)", FSB(18.2), INK)
    txt(d, q1x0, top + 30, "11.032 militari · 166 tancuri · 108 TAB-uri din 15 garnizoane (vs. Regulament Tc-3 art. 462)", FR(13.2), MUTED)

    dep_rows = [
        ("Sediul MApN (Drumul Taberei)", 2173, "2.173 mil. · 63 tanc · 49 TAB", BURG),
        ("Televiziunea Română (TVR)",    1591, "1.591 mil. · 12 tanc (+14 uzine GP)", BURG),
        ("Aeroport Otopeni + Băneasa",   1610, "1.610 mil. · 19 tanc · 4 TAB", BURG_MID),
        ("CC + P. Palatului + Telefoane",1229, "1.229 mil. · 54 tanc · 21 TAB", OCHRE),
        ("Șc. Băneasa + Radio + CAAT",   1381, "1.381 mil. · 1 tanc · 3 TAB", OXFORD),
        ("Alte 21 obiective & patrule",  3048, "3.048 mil. · 17 tanc · 19 TAB", WARM_BAR),
    ]
    bar_x = q1x0 + 252
    bar_max = 315
    dy = top + 72
    for lbl, mil, note, col in dep_rows:
        txt(d, q1x0, dy + 13, lbl, FB(13.2), INK, anchor="lm")
        rect(d, bar_x, dy + 3, bar_x + bar_max, dy + 25, fill=STONE)
        bw = (mil / 3100.0) * bar_max
        rect(d, bar_x, dy + 3, bar_x + bw, dy + 25, fill=col)
        txt(d, bar_x + bar_max + 12, dy + 14, note, FMB(11.8), col if col != WARM_BAR else INK2, anchor="lm")
        dy += 48

    # Compact footer inside Q1
    rect(d, q1x0, dy + 8, q1x1, hy - 18, fill=BURG_SOFT)
    rect(d, q1x0, dy + 8, q1x0 + 4, hy - 18, fill=BURG)
    draw_wrapped(
        d, q1x0 + 16, dy + 16,
        "40,9% din blindatele Capitalei (112/274) se aflau la sediul MApN (OFF-2019).",
        FR(12.8), q1x1 - q1x0 - 28, INK, line_h=18,
    )

    # ---------------- Q2 (TOP-RIGHT): CURBA ZILNICĂ A RĂNIȚILOR LA TVR (22–26 DEC.) ----------------
    q2x0, q2x1 = vx + 32, W - M
    txt(d, q2x0, top + 2, "2. Curba zilnică a răniților la TVR: scădere cu 89,2% pe 24 dec.", FSB(18.2), INK)
    txt(d, q2x0, top + 30, "Focarul cu cele mai mari pierderi (78 morți, 267 răniți · OFF-1994 P. IV L859–862): scăderea precedă execuția", FR(13.0), MUTED)

    # Vertical bar chart area
    cx0, cy0, cx1, cy1 = q2x0 + 54, top + 84, q2x1 - 24, hy - 116
    max_v = 250.0
    def cy_v(v): return cy1 - (v / max_v) * (cy1 - cy0)

    for gv in [0, 50, 100, 150, 200, 250]:
        yy = cy_v(gv)
        line(d, cx0, yy, cx1, yy, color=GRID, width=1.0)
        txt(d, cx0 - 10, yy, str(gv), FMR(11.8), MUTED, anchor="rm")
    line(d, cx0, cy1, cx1, cy1, color=INK, width=1.5)
    line(d, cx0, cy0, cx0, cy1, color=INK, width=1.5)

    tvr_days = [
        ("22–23 dec.\n(primele 27h)", 231, "231 (86,5%)", BURG),
        ("24 dec.\n(pre-Târgoviște)",  25, "25 (−89,2%)", OCHRE),
        ("25 dec.\n(M.O. nr. 2)",       6, "6 (2,2%)",    OXFORD),
        ("26 dec.\n(stabilizare)",      5, "5 (1,9%)",    FOREST),
    ]
    slot_w = (cx1 - cx0) / 4.0
    for idx, (dlbl, val, vtxt, col) in enumerate(tvr_days):
        bx_c = cx0 + (idx + 0.5) * slot_w
        bw = 78
        top_y = cy_v(val)
        rect(d, bx_c - bw / 2, top_y, bx_c + bw / 2, cy1, fill=col)
        txt(d, bx_c, top_y - 10, vtxt, FMB(13.4), col, anchor="mb")
        p1, p2 = dlbl.split("\n")
        txt(d, bx_c, cy1 + 10, p1, FB(12.6), INK, anchor="mt")
        txt(d, bx_c, cy1 + 28, p2, FR(11.8), MUTED, anchor="mt")

    # Vertical dashed milestone marker between 24 dec. and 25 dec. (Execuție 14:50 + M.O. nr. 2 17:00)
    mx_25 = cx0 + 2.0 * slot_w
    draw_dashed_poly(d, [(mx_25, cy0 + 4), (mx_25, cy1)], FOREST, width=2.0, dash=6, gap=5)
    txt(d, mx_25 + 8, cy0 + 8, "25 dec.: Târgoviște (14:50)", FB(12.0), FOREST)
    txt(d, mx_25 + 8, cy0 + 25, "& M.O. nr. 2 predare arme (17:00)", FR(11.8), FOREST)

    # T0 Iliescu corroboration strip below chart
    rect(d, q2x0, hy - 64, q2x1, hy - 16, fill=FOREST_SOFT)
    rect(d, q2x0, hy - 64, q2x0 + 4, hy - 16, fill=FOREST)
    txt(d, q2x0 + 16, hy - 54, "COROBORARE T0 (M.O. nr. 2, 25 dec., L108 — Ion Iliescu):", FB(12.2), FOREST)
    txt(d, q2x0 + 16, hy - 35, "„...actelor teroriste care au continuat — deși, precum vedeți, sînt în slăbire...”", FSI(13.2), INK)

    # ---------------- Q3 (BOTTOM-LEFT): CRONOLOGIA CELOR 4 FOCARE & TRIPLA AMBUSCADĂ ----------------
    q3y = hy + 18
    txt(d, q1x0, q3y, "3. Cele 4 focare majore & tripla ambuscadă fratricidă la MApN", FSB(18.2), INK)
    txt(d, q1x0, q3y + 28, "Coloane proprii trimise noaptea, fără legături radio și fără anunțarea pazei", FR(13.0), MUTED)

    spine_x = q1x0 + 136
    events = [
        ("22 DEC. 18:00", "Piața Palatului / CC · blindate înainte de foc", OCHRE,
         "«Efective importante de blindate grele» trimise când «nu se trăgea»; incidentele încep la 18:30 (L2861–2866)."),
        ("22 DEC. 23:45", "MApN #1 · Parașutiști UM 01171 Buzău (4M / 7R)", BURG,
         "Chemați de DIA MApN — primiți cu foc la Poarta 2 de paza ministerului neanunțată (OFF-1994 L662)."),
        ("23 DEC. 01:00", "MApN #2 · 347 studenți ATM în 6 autobuze (5M / 8R)", BURG,
         "75 min. mai târziu, fără parolă și fără șef de coloană; 4 loviți în cap + 1 glonț atipic (L593, L678)."),
        ("23 DEC. 06:30", "Otopeni · 48 morți (40M+8C), 15 răniți = 67,6% din Ilfov", "#580F14",
         "Întârziere 7h + alarmă TVR 03:00–04:00 + legătură radio pierdută (ofițerul din primul camion) + 2 focuri de avertisment."),
        ("23/24 DEC.",    "MApN #3 · 2 ABI USLA (7M / 2R = 43,75% DSS RO)", BURG,
         "Chemați din biroul gen. Militaru fără a anunța tancurile; cadavre lăsate la vedere (L3102); pe ABI-uri, inscripție cu cretă (L3111)."),
    ]
    ey0 = q3y + 68
    step = 69
    line(d, spine_x, ey0 + 8, spine_x, ey0 + (len(events) - 1) * step + 8, color=RULE_STRONG, width=1.8)
    for idx, (dt, who, col, desc) in enumerate(events):
        ny = ey0 + idx * step
        txt(d, spine_x - 16, ny + 8, dt, FMB(12.0), col, anchor="rm")
        circle(d, spine_x, ny + 8, 6.2, fill=col, outline=PAPER, width=2.0)
        txt(d, spine_x + 18, ny - 4, who, FB(13.4), col)
        draw_wrapped(d, spine_x + 18, ny + 17, desc, FR(12.5), q1x1 - spine_x - 20, INK2, line_h=17)

    # ---------------- Q4 (BOTTOM-RIGHT): LEVERAGE N=40 vs N=41 + PARADOX DSS + 4 ERORI ----------------
    txt(d, q2x0, q3y, "4. Efectul de pârghie (N = 40 vs. N = 41) & Audit aritmetic", FSB(18.2), INK)
    txt(d, q2x0, q3y + 28, "De ce Capitala se analizează separat de corelațiile liniare, cu efect redus asupra testelor pe ranguri", FR(13.0), MUTED)

    # Mini comparison table N=40 vs N=41
    ty = q3y + 64
    line(d, q2x0, ty, q2x1, ty, color=INK, width=1.4)
    txt(d, q2x0 + 4, ty + 14, "INDICATOR STATISTIC", FB(11.6), INK, anchor="lm")
    txt(d, q2x0 + 385, ty + 14, "N = 40 (PROV.)", FB(11.6), OXFORD, anchor="rm")
    txt(d, q2x0 + 575, ty + 14, "N = 41 (+ B+IF)", FB(11.6), BURG, anchor="rm")
    txt(d, q2x1, ty + 14, "LECTURĂ", FB(11.6), INK, anchor="rt")
    line(d, q2x0, ty + 28, q2x1, ty + 28, color=INK, width=0.9)

    comp_rows = [
        ("DSS vs. Morți (Pearson r / R²)",    "0,313 (9,8%)",   "0,974 (94,9%)", "Pârghie; 0,818 cu DSS = 570", BURG),
        ("DSS vs. Morți (Spearman rho)",      "0,411",          "0,454",          "Stabil la valoarea extremă",         OXFORD),
        ("Noduri MApN (% / p_rank)",          "93,0% (0,0001)", "97,0% (<0,0001)","Robust în ambele variante",          FOREST),
        ("Arme civili / Frontieră URSS",     "0,0016 / 0,0285","0,0004 / 0,0237","URSS: p_Holm = 0,0856",       MUTED),
    ]
    ry = ty + 36
    for ind, v40, v41, eff, col in comp_rows:
        line(d, q2x0, ry + 26, q2x1, ry + 26, color=RULE, width=0.8)
        txt(d, q2x0 + 4, ry + 11, ind, FR(12.6), INK, anchor="lm")
        txt(d, q2x0 + 385, ry + 11, v40, FMR(12.4), INK2, anchor="rm")
        txt(d, q2x0 + 575, ry + 11, v41, FMB(12.4), col, anchor="rm")
        txt(d, q2x1, ry + 11, eff, FR(12.2), col, anchor="rt")
        ry += 32

    # Paradox DSS + 3 brand-new arithmetic discrepancies in Bucharest docs
    ay = ry + 14
    txt(d, q2x0, ay, "PIERDERILE DSS ÎN CAPITALĂ & AUDITUL ARITMETIC (HIP-020)", FB(12.2), OXFORD)
    a_items = [
        ("Pierderi DSS:", "6.536 cadre în București (57,3% RO), dar 7/16 morți DSS ai țării sunt USLA uciși venind la MApN."),
        ("OFF-2019 TAB:", "11.032 mil. și 166 tancuri se verifică exact, dar suma TAB = 96 ≠ 108 declarate (−12)."),
        ("OFF-1994 TVR:", "61+213 = 274 ≠ 267 răniți (L860); Otopeni L781: 51 ≠ 49 morți. Defalcarea zilnică 56/25/10 numără „victime”, nu morți."),
        ("Stratul 2 + CEDO:", "De reținut: foc bloc A2/B3, glonț atipic ATM, Misiune URSS (2 răniți); NUP Buc. 1995 anulat 2004."),
    ]
    iy = ay + 24
    for lead, body in a_items:
        txt(d, q2x0, iy, "• " + lead, FB(12.5), BURG if "OFF-" in lead else OXFORD)
        iy = draw_wrapped(d, q2x0 + 132, iy, body, FR(12.4), q2x1 - q2x0 - 134, INK2, line_h=17.5) + 8

    editorial_footer(d, W, H, "Surse: Rechizitoriul Parchetului Militar 2019 (L2562, L2766–2952, L3102, L3868) · Senat 1994 P. IV (L591–861) · M.O. nr. 2 (25 dec., L98–108) · CEDO 2011 · SRI Vol. 5 & Vol. 9.")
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
