#!/usr/bin/env python3
"""
Generează cele 4 figuri vector-supersampled (300 DPI, 2x antialiasing LANCZOS, fonturi Noto Sans)
pentru articolul de sinteză al celor 4 macro-ipoteze (HIP-016 – HIP-019):

  1. fig1_harta_romania_hip016.png         — Harta României pe 42 de județe + Paradoxul URSS/Moldova/DSS
  2. fig2_graf_motor_bistratificat_hip017.png — Graf cauzal: Orbirea comunicațională (23 dec.) & Motorul bistratificat
  3. fig3_doua_revolutii_decuplate_hip018.png — Scatter r=0,126 + grafic inversiune Faza 1 vs. Faza 2
  4. fig4_anatomia_pacii_perechi_oglinda_hip019.png — Perechi-oglindă + Matricea celor 4 comutatoare + bara 72%

Surse geometrice: geoBoundaries ROU ADM1 (CC BY 4.0) — pipeline/data/rou_adm1.geojson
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

FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_ITAL = "/usr/share/fonts/truetype/noto/NotoSans-Italic.ttf"
FONT_BI = "/usr/share/fonts/truetype/noto/NotoSans-BoldItalic.ttf"

S = 2  # 2x supersampling for crisp antialiased vectors & typography


def F(size, bold=False, italic=False):
    path = FONT_BI if (bold and italic) else (FONT_BOLD if bold else (FONT_ITAL if italic else FONT_REG))
    return ImageFont.truetype(path, int(round(size * S)))


def sc(v):
    return int(round(v * S))


def pt(x, y):
    return (x * S, y * S)


def rect(draw, x0, y0, x1, y1, fill=None, outline=None, width=1, radius=0):
    box = [x0 * S, y0 * S, x1 * S, y1 * S]
    w = max(1, int(round(width * S))) if outline else 0
    if radius > 0:
        draw.rounded_rectangle(box, radius=radius * S, fill=fill, outline=outline, width=w)
    else:
        draw.rectangle(box, fill=fill, outline=outline, width=w)


def text_wh(draw, txt, font):
    bb = draw.textbbox((0, 0), txt, font=font)
    return (bb[2] - bb[0]) / S, (bb[3] - bb[1]) / S


def draw_text(draw, x, y, txt, font, fill="#1A222D", anchor="lt"):
    draw.text((x * S, y * S), txt, font=font, fill=fill, anchor=anchor)


def wrap_text(draw, txt, font, max_w):
    words = txt.split()
    lines, cur = [], []
    for w in words:
        cand = " ".join(cur + [w])
        cw, _ = text_wh(draw, cand, font)
        if cw <= max_w or not cur:
            cur.append(w)
        else:
            lines.append(" ".join(cur))
            cur = [w]
    if cur:
        lines.append(" ".join(cur))
    return lines


def draw_wrapped(draw, x, y, txt, font, max_w, fill="#1A222D", line_h=18, align="left"):
    lines = wrap_text(draw, txt, font, max_w)
    cy = y
    for ln in lines:
        if align == "center":
            draw_text(draw, x + max_w / 2, cy, ln, font, fill=fill, anchor="mt")
        elif align == "right":
            draw_text(draw, x + max_w, cy, ln, font, fill=fill, anchor="rt")
        else:
            draw_text(draw, x, cy, ln, font, fill=fill, anchor="lt")
        cy += line_h
    return cy


def draw_arrow(draw, x0, y0, x1, y1, color="#163A63", width=3, head_len=13, head_w=8):
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    if L < 1e-6:
        return
    ux, uy = dx / L, dy / L
    # Stop shaft slightly inside arrowhead
    sx1 = x1 - ux * (head_len * 0.75)
    sy1 = y1 - uy * (head_len * 0.75)
    draw.line([x0 * S, y0 * S, sx1 * S, sy1 * S], fill=color, width=max(1, int(round(width * S))))
    # Arrowhead triangle
    px, py = -uy, ux
    bx, by = x1 - ux * head_len, y1 - uy * head_len
    tri = [
        (x1 * S, y1 * S),
        ((bx + px * head_w) * S, (by + py * head_w) * S),
        ((bx - px * head_w) * S, (by - py * head_w) * S),
    ]
    draw.polygon(tri, fill=color)


def draw_dashed_poly(draw, pts_xy, color, width=3.5, dash=12, gap=8):
    w = max(1, int(round(width * S)))
    for i in range(len(pts_xy) - 1):
        x0, y0 = pts_xy[i]
        x1, y1 = pts_xy[i + 1]
        seg = math.hypot(x1 - x0, y1 - y0)
        if seg < 1e-3:
            continue
        ux, uy = (x1 - x0) / seg, (y1 - y0) / seg
        d = 0.0
        while d < seg:
            d2 = min(d + dash, seg)
            draw.line(
                [(x0 + ux * d) * S, (y0 + uy * d) * S, (x0 + ux * d2) * S, (y0 + uy * d2) * S],
                fill=color,
                width=w,
            )
            d += dash + gap


def finish_canvas(img, out_path):
    w, h = img.size
    final = img.resize((w // S, h // S), Image.Resampling.LANCZOS)
    final.save(out_path, dpi=(300, 300), optimize=True)
    print(f"[OK] {out_path.name} ({final.size[0]}x{final.size[1]}, {out_path.stat().st_size // 1024} KB)")


# ==============================================================================
# DATASET (identic cu pipeline/analyze_macro_hypotheses.py)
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
    """Signed area and centroid of a 2D polygon ring [(x,y), ...]."""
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


def death_color(n, is_cap=False):
    if is_cap:
        return "#5B1020", "#FFFFFF"
    if n == 0:
        return "#EBF0F6", "#334155"
    if n <= 4:
        return "#FCE4CC", "#334155"
    if n <= 15:
        return "#F39C6B", "#1E293B"
    if n <= 30:
        return "#D63B32", "#FFFFFF"
    return "#991B1B", "#FFFFFF"


# ==============================================================================
# FIGURA 1 — HARTA ROMÂNIEI (42 JUDEȚE) + PARADOXUL URSS / MOLDOVA / DSS
# ==============================================================================
def make_fig1():
    W, H = 1860, 1020
    img = Image.new("RGB", (W * S, H * S), "#FFFFFF")
    d = ImageDraw.Draw(img)

    # Outer frame + top header bar
    rect(d, 0, 0, W, H, fill="#FFFFFF")
    rect(d, 0, 0, W, 76, fill="#102A46")
    draw_text(d, 28, 16, "FIGURA 4  |  Harta letalității post-22 decembrie 1989 pe cele 42 de județe (HIP-016)", F(23, bold=True), "#FFFFFF")
    draw_text(d, 28, 48, "Surse: Rechizitoriul Parchetului Militar 2019 (853 morți post-22 dec.) × Efective teritoriale DSS la 22.12.1989 (SRI Fond 11408, Vol. 9 pag. 4) | Geometrie: geoBoundaries ROU ADM1", F(12.5), "#CBD5E1")

    geo = json.loads(GEO_PATH.read_text(encoding="utf-8"))

    # Equirectangular projection with cos(45.9 deg) aspect ratio
    cos_lat = math.cos(math.radians(45.9))
    min_lon, max_lon = 20.15, 29.85
    min_lat, max_lat = 43.55, 48.35

    map_x0, map_y0, map_w, map_h = 34, 98, 1185, 815
    span_x = (max_lon - min_lon) * cos_lat
    span_y = max_lat - min_lat
    scale = min(map_w / span_x, map_h / span_y)
    ox = map_x0 + (map_w - span_x * scale) / 2
    oy = map_y0 + (map_h - span_y * scale) / 2

    def proj(lon, lat):
        x = ox + (lon - min_lon) * cos_lat * scale
        y = oy + (max_lat - lat) * scale
        return (x, y)

    # Subtle map panel background
    rect(d, 22, 92, 1235, 998, fill="#FAFBFD", outline="#D4DEE9", width=1.4, radius=10)

    # Draw subtle background label for Marea Neagră and neighboring borders (1989 names!)
    bx_sea, by_sea = proj(29.35, 44.35)
    draw_text(d, bx_sea, by_sea, "MAREA", F(13, bold=True, italic=True), "#6088AD", anchor="mm")
    draw_text(d, bx_sea, by_sea + 17, "NEAGRĂ", F(13, bold=True, italic=True), "#6088AD", anchor="mm")
    draw_text(d, *proj(21.1, 47.45), "UNGARIA", F(13, bold=True), "#94A3B8", anchor="mm")
    draw_text(d, *proj(20.8, 44.8), "IUGOSLAVIA", F(13, bold=True), "#94A3B8", anchor="mm")
    draw_text(d, *proj(24.7, 43.55), "BULGARIA", F(13, bold=True), "#94A3B8", anchor="mm")
    draw_text(d, *proj(28.55, 47.40), "U.R.S.S. (1989)", F(15, bold=True), "#0F766E", anchor="mm")
    draw_text(d, *proj(25.15, 48.32), "U.R.S.S.", F(14, bold=True), "#0F766E", anchor="mm")

    # Sort so BUCURESTI draws AFTER ILFOV
    features = sorted(geo["features"], key=lambda f: 1 if f["properties"]["shapeName"] == "BUCURESTI" else 0)

    centroids = {}
    for feat in features:
        name = feat["properties"]["shapeName"]
        iso, dss, pre, post, reg, border, burn, hub, bul = COUNTY_DATA[name]
        fill_c, txt_c = death_color(post, is_cap=(name in ("BUCURESTI", "ILFOV")))
        geom = feat["geometry"]
        polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]

        best_area, best_c = -1.0, (0, 0)
        for poly in polys:
            outer = [proj(lon, lat) for lon, lat in poly[0]]
            pts_scaled = [(x * S, y * S) for x, y in outer]
            outline_c = "#FFFFFF" if name == "BUCURESTI" else ("#0F766E" if border == "URSS" else "#7D8FA3")
            w_out = 2.2 if name == "BUCURESTI" else (1.8 if border == "URSS" else 1.1)
            d.polygon(pts_scaled, fill=fill_c, outline=outline_c, width=max(1, int(round(w_out * S))))
            ar, cx, cy = poly_area_centroid(outer)
            if ar > best_area:
                best_area, best_c = ar, (cx, cy)
        centroids[name] = (best_c[0], best_c[1], iso, post, txt_c, border, bul, reg)

    # Highlight USSR border arc (approximate outer contour along MM -> SV -> BT -> IS -> VS -> GL -> TL)
    ussr_arc_geo = [
        (23.12, 47.96), (23.75, 48.03), (24.42, 47.94), (24.90, 47.73),
        (25.35, 47.95), (26.15, 48.08), (26.65, 48.24), (27.10, 48.10),
        (27.32, 47.62), (27.72, 47.20), (28.14, 46.60), (28.18, 45.80),
        (28.08, 45.46), (28.35, 45.45), (28.95, 45.42), (29.65, 45.22),
    ]
    ussr_arc_xy = [proj(lon, lat) for lon, lat in ussr_arc_geo]
    draw_dashed_poly(d, ussr_arc_xy, "#0F766E", width=4.5, dash=14, gap=8)

    # Custom tiny offsets for cramped counties so ZERO labels overlap
    offsets = {
        "BUCURESTI": (0, 0),
        "ILFOV": (0, -28),
        "GIURGIU": (-10, 12),
        "DAMBOVITA": (-4, 6),
        "PRAHOVA": (4, -4),
        "IALOMITA": (12, 4),
        "BRAILA": (2, 0),
        "GALATI": (0, 2),
        "COVASNA": (2, 2),
        "SIBIU": (0, 2),
        "BRASOV": (0, 2),
        "CLUJ": (-4, 2),
        "SALAJ": (0, 0),
        "BISTRITA-NASAUD": (0, 2),
        "TULCEA": (-18, 8),
        "MEHEDINTI": (12, 0),
        "BOTOSANI": (-6, 8),
    }

    for name, (cx, cy, iso, post, txt_c, border, bul, reg) in centroids.items():
        if name in ("BUCURESTI", "ILFOV"):
            continue  # drawn with dedicated clean callout badge
        dx, dy = offsets.get(name, (0, 0))
        x, y = cx + dx, cy + dy
        is_big = post >= 16 or name in ("PRAHOVA", "IASI", "BACAU", "GALATI", "SUCEAVA")
        f_iso = F(12.5 if is_big else 11, bold=True)
        f_num = F(12 if is_big else 10.5, bold=(post >= 10))
        star = "★" if bul else ""
        draw_text(d, x, y - 7, f"{iso}{star}", f_iso, txt_c, anchor="mm")
        draw_text(d, x, y + 8, f"{post}", f_num, txt_c, anchor="mm")

    # Dedicated clean callout for București + Ilfov (480 deaths)
    bx, by = proj(26.10, 44.43)
    d.ellipse([(bx - 6) * S, (by - 6) * S, (bx + 6) * S, (by + 6) * S], fill="#FFFFFF", outline="#5B1020", width=sc(2.5))
    cap_box = (878, 836, 1218, 916)
    draw_arrow(d, 878, 865, bx + 10, by + 6, color="#5B1020", width=2.4, head_len=10, head_w=6)
    rect(d, *cap_box, fill="#5B1020", outline="#3D0914", width=1.5, radius=8)
    draw_text(d, 894, 848, "București (409) + Ilfov (71) ★", F(13.5, bold=True), "#FFFFFF")
    draw_text(d, 894, 871, "480 morți | 1.181 răniți (56,3% din RO)", F(12), "#FDE68A")
    draw_text(d, 894, 891, "Exclus din testele provinciale (N=40)", F(10.5, italic=True), "#E2E8F0")

    # USSR Border Callout Banner (Top-Right of Map, clear of Botoșani!)
    rect(d, 878, 102, 1226, 206, fill="#F0FDFA", outline="#0F766E", width=2.2, radius=8)
    draw_text(d, 892, 112, "PARADOXUL FRONTIEREI URSS & MOLDOVEI", F(11.3, bold=True), "#0F766E")
    draw_text(d, 892, 134, "• 7 jud. frontieră URSS (811 DSS): 3 morți", F(11, bold=True), "#134E4A")
    draw_text(d, 892, 154, "  (0,35% RO — 30× sub interior, p = 0,0285)", F(10.2), "#115E59")
    draw_text(d, 892, 176, "• Toată Moldova (8 jud., 934 DSS): 6 morți", F(11, bold=True), "#134E4A")

    # Legend bar at bottom-left of map panel
    rect(d, 40, 928, 1218, 984, fill="#FFFFFF", outline="#CBD5E1", width=1.1, radius=6)
    draw_text(d, 54, 947, "Morți post-22 dec.:", F(12, bold=True), "#102A46", anchor="lm")
    swatches = [
        ("#EBF0F6", "#334155", "0 (16 jud.)"),
        ("#FCE4CC", "#334155", "1–4"),
        ("#F39C6B", "#1E293B", "5–15"),
        ("#D63B32", "#FFFFFF", "16–30"),
        ("#991B1B", "#FFFFFF", "35–86"),
        ("#5B1020", "#FFFFFF", "480 (Cap.)"),
    ]
    lx = 205
    for bg, tc, lbl in swatches:
        rect(d, lx, 937, lx + 26, 957, fill=bg, outline="#94A3B8", width=0.8, radius=3)
        draw_text(d, lx + 32, 947, lbl, F(11.5, bold=True), "#1E293B", anchor="lm")
        w_l, _ = text_wh(d, lbl, F(11.5, bold=True))
        lx += 48 + w_l
    draw_text(d, 54, 970, "★ = Înarmare civili pe buletin (5 zone = 72% din morții RO)    |    Contur verde punctat = Frontiera URSS (1989)", F(11), "#475569", anchor="lm")

    # ==========================================================================
    # RIGHT PANEL: DSS SIZE FALSIFICATION (6 Mamuți pașnici vs 4 Noduri sângeroase)
    # ==========================================================================
    rx0, rx1 = 1254, 1838
    rect(d, rx0, 92, rx1, 998, fill="#FAFBFD", outline="#D4DEE9", width=1.4, radius=10)
    draw_text(d, rx0 + 18, 108, "Testul tezei „Securității județene”", F(17, bold=True), "#102A46")
    draw_text(d, rx0 + 18, 134, "Corelația efectiv DSS vs. morți: r = 0,313 (R² = 9,8%)", F(12.5, bold=True), "#475569")

    # Card 1: 6 Mamuți DSS pașnici
    c1y0, c1y1 = 166, 510
    rect(d, rx0 + 16, c1y0, rx1 - 16, c1y1, fill="#F0FDF4", outline="#15803D", width=1.8, radius=8)
    rect(d, rx0 + 16, c1y0, rx1 - 16, c1y0 + 46, fill="#15803D", radius=8)
    rect(d, rx0 + 16, c1y0 + 34, rx1 - 16, c1y0 + 46, fill="#15803D")
    draw_text(d, rx0 + 30, c1y0 + 12, "6 „MAMUȚI” DSS PAȘNICI: 976 cadre → 3 morți", F(13.5, bold=True), "#FFFFFF")
    draw_text(d, rx0 + 30, c1y0 + 54, "0,31 morți / 100 cadre DSS (de 135× mai puțin!)", F(12, bold=True), "#166534")

    peaceful_6 = [
        ("Prahova (nod)", 190, 0),
        ("Bihor (nod)",   173, 1),
        ("Iași (nod/URSS)", 162, 1),
        ("Bacău (aviație)", 159, 0),
        ("Argeș",         147, 1),
        ("Suceava (URSS)",145, 0),
    ]
    by = c1y0 + 88
    bar_x = rx0 + 168
    max_bar_w = 310
    for lbl, dss_n, dead_n in peaceful_6:
        draw_text(d, rx0 + 28, by + 11, lbl, F(12, bold=True), "#1E293B", anchor="lm")
        # DSS bar (slate blue)
        w_dss = (dss_n / 200.0) * max_bar_w
        rect(d, bar_x, by, bar_x + w_dss, by + 14, fill="#64748B", radius=2)
        draw_text(d, bar_x + w_dss + 6, by + 7, f"{dss_n} DSS", F(10.5), "#475569", anchor="lm")
        # Deaths bar (emerald/red tiny)
        w_d = max(4, (dead_n / 90.0) * max_bar_w) if dead_n > 0 else 2
        rect(d, bar_x, by + 17, bar_x + w_d, by + 29, fill="#15803D", radius=2)
        draw_text(d, bar_x + w_d + 6, by + 23, f"{dead_n} morți", F(11, bold=True), "#15803D", anchor="lm")
        by += 42

    # Card 2: 4 Noduri militare sângeroase
    c2y0, c2y1 = 528, 804
    rect(d, rx0 + 16, c2y0, rx1 - 16, c2y1, fill="#FEF2F2", outline="#B91C1C", width=1.8, radius=8)
    rect(d, rx0 + 16, c2y0, rx1 - 16, c2y0 + 46, fill="#B91C1C", radius=8)
    rect(d, rx0 + 16, c2y0 + 34, rx1 - 16, c2y0 + 46, fill="#B91C1C")
    draw_text(d, rx0 + 30, c2y0 + 12, "4 NODURI SÂNGEROASE: 518 cadre → 215 morți", F(13.5, bold=True), "#FFFFFF")
    draw_text(d, rx0 + 30, c2y0 + 54, "41,5 morți / 100 cadre DSS (jumătate efectiv DSS!)", F(12, bold=True), "#991B1B")

    bloody_4 = [
        ("Sibiu",          143, 86),
        ("Brașov ★",       194, 68),
        ("Brăila ★",        95, 35),
        ("Buzău",           86, 26),
    ]
    by = c2y0 + 88
    for lbl, dss_n, dead_n in bloody_4:
        draw_text(d, rx0 + 28, by + 11, lbl, F(12.5, bold=True), "#1E293B", anchor="lm")
        w_dss = (dss_n / 200.0) * max_bar_w
        rect(d, bar_x, by, bar_x + w_dss, by + 14, fill="#64748B", radius=2)
        draw_text(d, bar_x + w_dss + 6, by + 7, f"{dss_n} DSS", F(10.5), "#475569", anchor="lm")
        w_d = (dead_n / 90.0) * max_bar_w
        rect(d, bar_x, by + 17, bar_x + w_d, by + 29, fill="#B91C1C", radius=2)
        draw_text(d, bar_x + w_d + 6, by + 23, f"{dead_n} morți", F(11.5, bold=True), "#991B1B", anchor="lm")
        by += 44

    # Bottom Summary KPI Box
    rect(d, rx0 + 16, 822, rx1 - 16, 984, fill="#EEF4FC", outline="#164F8A", width=1.8, radius=8)
    draw_text(d, rx0 + 30, 834, "CONCLUZII STATISTICE (N = 40 provincie)", F(13, bold=True), "#102A46")
    kpis = [
        ("• Noduri militare MApN (18 jud.):", "93,0% din morți (p = 0,0001)", "#991B1B"),
        ("• Înarmare pe buletin (4 jud.):", "5,0× mai mulți morți (p = 0,0016)", "#991B1B"),
        ("• Ardere arhive 22 dec. (8 jud.):", "Fără corelație (p = 0,5672)", "#334155"),
        ("• Transilvania vs. Moldova / 100 DSS:", "13,63 vs. 0,64 (de 21,3×!)", "#164F8A"),
    ]
    ky = 864
    for k, v, col in kpis:
        draw_text(d, rx0 + 30, ky, k, F(11.5, bold=True), "#1E293B")
        draw_text(d, rx0 + 278, ky, v, F(11.5, bold=True), col)
        ky += 28

    finish_canvas(img, OUT_DIR / "fig1_harta_romania_hip016.png")


# ==============================================================================
# FIGURA 2 — GRAF CAUZAL: ORBIREA COMUNICAȚIONALĂ (23 DEC.) & MOTORUL BISTRATIFICAT
# ==============================================================================
def make_fig2():
    W, H = 1860, 960
    img = Image.new("RGB", (W * S, H * S), "#FFFFFF")
    d = ImageDraw.Draw(img)

    rect(d, 0, 0, W, 74, fill="#102A46")
    draw_text(d, 28, 15, "FIGURA 3  |  Graf cauzal: Orbirea comunicațională (23 dec.) și Motorul Bistratificat (HIP-017)", F(22.5, bold=True), "#FFFFFF")
    draw_text(d, 28, 46, "Reconstituire din Raportul Senatorial 1994 (Partea VII, L133–L134, L303–L315, L677–L747, L815, L848) × SRI Fond 11408 (Vol. 4, Vol. 5, Vol. 7)", F(12.2), "#CBD5E1")

    # LEVEL 1: Central Trigger Node (Top Center)
    tx0, ty0, tx1, ty1 = 330, 96, 1530, 238
    rect(d, tx0, ty0, tx1, ty1, fill="#FEF2F2", outline="#991B1B", width=2.8, radius=12)
    rect(d, tx0, ty0, tx1, ty0 + 38, fill="#991B1B", radius=12)
    rect(d, tx0, ty0 + 26, tx1, ty0 + 38, fill="#991B1B")
    draw_text(d, 930, ty0 + 19, "CATALIZATOR CENTRAL  —  ORBIREA COMUNICAȚIONALĂ AUTO-INDUSĂ (23 DECEMBRIE 1989)", F(14.5, bold=True), "#FFFFFF", anchor="mm")
    draw_text(d, 930, ty0 + 62, "Propunere gen. DSS Stelian Pintilie  →  Aprobare gen. Ștefan Gușă (MStM)  +  Ordin gen. Victor Stănculescu → col. ing. Victor Danci (Unitatea „R”)", F(13, bold=True), "#7F1D1D", anchor="mm")
    draw_text(d, 930, ty0 + 90, "• Tăierea pentru mai multe zile a tuturor liniilor guvernamentale „S”, „T.O.” și MI între București și județele afectate (OFF-1994 Partea VII, L134)", F(12.2), "#1E293B", anchor="mm")
    draw_text(d, 930, ty0 + 114, "• Coroborat T1 (Vol. 7 & Vol. 4): paralizia goniometriei Unității „R” + tăiere simultană pe 23 dec. la Arad (tanc trimis pe mr. Marcu), Brăila, Gorj, Reșița", F(12.2), "#334155", anchor="mm")

    # Arrows down from Catalyst to Layer 1 & Layer 2
    draw_arrow(d, 640, ty1, 640, 286, color="#991B1B", width=3.5, head_len=14, head_w=9)
    draw_text(d, 654, 256, "Imposibilitatea verificării orizontale", F(11.5, bold=True, italic=True), "#991B1B")
    draw_arrow(d, 1340, ty1, 1340, 286, color="#B45309", width=3.0, head_len=13, head_w=8)
    draw_text(d, 1354, 256, "Amplificare disproporționată", F(11.5, bold=True, italic=True), "#B45309")

    # LEVEL 2 LEFT: STRATUL 1 — AMPLIFICATOR SISTEMIC
    s1x0, s1y0, s1x1, s1y1 = 32, 290, 1210, 622
    rect(d, s1x0, s1y0, s1x1, s1y1, fill="#EEF4FC", outline="#164F8A", width=2.4, radius=12)
    rect(d, s1x0, s1y0, s1x1, s1y0 + 38, fill="#164F8A", radius=12)
    rect(d, s1x0, s1y0 + 26, s1x1, s1y0 + 38, fill="#164F8A")
    draw_text(d, (s1x0 + s1x1) / 2, s1y0 + 19, "STRATUL 1  —  AMPLIFICATORUL SISTEMIC (marea majoritate a muniției și victimelor)", F(14, bold=True), "#FFFFFF", anchor="mm")

    # 3 sub-cards inside Stratul 1
    subcards = [
        (50, 344, 418, 602, "1. TVR & Blocaj Informațional", "#1D4ED8", [
            "• 4 încercări USLA de a anunța dezarmarea",
            "  nedifuzate pe TV (22–23 dec., Vol. 5).",
            "• Refuz tehnic al telexului TVR față de",
            "  Direcția a II-a (23–25 dec.).",
            "• Brașov: televizor color + stație de",
            "  amplificare în geamul CJP în fața a",
            "  >2.000 persoane înarmate (L303–315).",
        ]),
        (434, 344, 808, 602, "2. Cascada Radar & Rachete AA", "#0369A1", [
            "• 34+ episoade de alarme radar false",
            "  doar în Partea VII a Raportului 1994.",
            "• Craiova: 28 rachete AA trase (17+11);",
            "  15 ieșiri/avion demonstrează direct că",
            "  țintele erau simulări radioelectronice.",
            "• Medgidia: 6 rachete KUB; trageri fără",
            "  nicio aeronavă doborâtă la Reșița/Gorj.",
        ]),
        (824, 344, 1192, 602, "3. Dislocări Militare Orbe", "#1E40AF", [
            "• Eforie Sud: Marina trimite UM 02039",
            "  neanunțat peste forțe proprii (1 of. ucis).",
            "• Arad: TAB Lipova trage 86 găuri în",
            "  ABI-ul Miliției (cpt. Duma ucis).",
            "• Brăila: 3 comandamente rivale; UM",
            "  01478 ucide 7 oameni din patrulă proprie.",
            "• Arad: 202 militari Ineu trimiși pe criză.",
        ]),
    ]
    for x0, y0, x1, y1, title, col, bullets in subcards:
        rect(d, x0, y0, x1, y1, fill="#FFFFFF", outline="#93C5FD", width=1.6, radius=8)
        rect(d, x0, y0, x1, y0 + 34, fill="#DBEAFE", radius=8)
        rect(d, x0, y0 + 24, x1, y0 + 34, fill="#DBEAFE")
        draw_text(d, (x0 + x1) / 2, y0 + 17, title, F(12.8, bold=True), col, anchor="mm")
        by = y0 + 46
        for b in bullets:
            is_bullet = b.startswith("•")
            draw_text(d, x0 + 12, by, b, F(11.3, bold=("28 rachete" in b or "86 găuri" in b or ">2.000" in b)), "#1E293B")
            by += 28 if is_bullet else 24

    # LEVEL 2 RIGHT: STRATUL 2 — SCÂNTEI BALISTICE REZIDUALE
    s2x0, s2y0, s2x1, s2y1 = 1236, 290, 1828, 622
    rect(d, s2x0, s2y0, s2x1, s2y1, fill="#FFFBEB", outline="#B45309", width=2.4, radius=12)
    rect(d, s2x0, s2y0, s2x1, s2y0 + 38, fill="#B45309", radius=12)
    rect(d, s2x0, s2y0 + 26, s2x1, s2y0 + 38, fill="#B45309")
    draw_text(d, (s2x0 + s2x1) / 2, s2y0 + 19, "STRATUL 2  —  SCÂNTEI BALISTICE REZIDUALE", F(14, bold=True), "#FFFFFF", anchor="mm")
    draw_text(d, s2x0 + 18, s2y0 + 50, "Reținute onest — respinge dogma „nu a tras nimeni”:", F(12, bold=True, italic=True), "#92400E")

    sparks = [
        ("Turda (UM 01291, 22–24 dec., L848):", "Tiruri letale de precizie la cap și gât (lt.maj. Șt. Rus lovit în frunte prin casca de oțel) în ceață densă, din exterior."),
        ("Reșița (UM 01920, 23 dec. 20:00, L815):", "Autoturism ARO neidentificat conduce o coloană de ambulanțe chemată fals, ucide santinela și dispare."),
        ("Arad (Calea A. Vlaicu, L129):", "Foc mortal dintr-o Dacia 1300 albă fără număr asupra patrulei mixte (plt. Clepe ucis, 3 răniți)."),
    ]
    sy = s2y0 + 82
    for hdr, body in sparks:
        rect(d, s2x0 + 16, sy, s2x1 - 16, sy + 70, fill="#FFFFFF", outline="#FCD34D", width=1.4, radius=7)
        draw_text(d, s2x0 + 28, sy + 9, hdr, F(11.8, bold=True), "#92400E")
        draw_wrapped(d, s2x0 + 28, sy + 30, body, F(11), s2x1 - s2x0 - 54, "#334155", line_h=16)
        sy += 80

    # Multiplication badge between Stratul 1 and Stratul 2
    d.ellipse([1202 * S, 434 * S, 1244 * S, 476 * S], fill="#991B1B", outline="#FFFFFF", width=sc(3))
    draw_text(d, 1223, 455, "×", F(26, bold=True), "#FFFFFF", anchor="mm")

    # LEVEL 3: DIVERGENT OUTCOMES (NON-CROSSING CLEAN ARROWS!)
    # Arrow 1: Stratul 1 -> Outcome A (left vertical crimson)
    draw_arrow(d, 460, s1y1, 460, 688, color="#B91C1C", width=4.0, head_len=15, head_w=10)
    draw_text(d, 474, 646, "Fără comutatoare locale (C1–C4 = NU)", F(11.2, bold=True), "#B91C1C")

    # Arrow 2: Stratul 2 -> Outcome A (clean diagonal from bottom-left of Stratul 2 into right of Outcome A, NO crossing!)
    draw_arrow(d, 1265, s2y1, 905, 688, color="#B45309", width=3.2, head_len=14, head_w=9)
    draw_text(d, 1045, 642, "Detonator psihologic → panică armată", F(11.0, bold=True), "#92400E", anchor="rm")

    # Outcome A (Crimson): Self-Sustaining Friendly Fire Loop
    ox0, oy0, ox1, oy1 = 32, 692, 1020, 934
    rect(d, ox0, oy0, ox1, oy1, fill="#FEF2F2", outline="#B91C1C", width=2.8, radius=12)
    rect(d, ox0, oy0, ox1, oy0 + 40, fill="#B91C1C", radius=12)
    rect(d, ox0, oy0 + 28, ox1, oy0 + 40, fill="#B91C1C")
    draw_text(d, (ox0 + ox1) / 2, oy0 + 20, "REZULTAT A (Fără comutatoare locale): BUCLĂ AUTO-ÎNTREȚINUTĂ DE FRIENDLY FIRE", F(13.2, bold=True), "#FFFFFF", anchor="mm")
    draw_text(d, ox0 + 24, oy0 + 54, "853 MORȚI  |  2.157 RĂNIȚI  (22–27 decembrie 1989 — de ~5,5× mai mult decât în 16–21 dec.)", F(13.5, bold=True), "#991B1B")
    out_a_lines = [
        "• Brașov: 310.559 cartușe trase (99,65% MApN + GP/civili; doar 0,35% MI) → 68 morți, 147 răniți.",
        "• Sibiu: 86 morți, 241 răniți (război direct sediu-la-sediu UM 01512 vs. IJMI); Brăila: 35 morți fără probe de teroriști.",
        "• București+Ilfov: 480 morți (Otopeni, MApN/USLA — 43,75% din toți morții DSS la nivel național sunt USLA).",
        "• Oprire bruscă pe 25 dec.: execuția de la Târgoviște + M.O. nr. 2 (predarea armelor civile până la 17:00 + comandă unică MApN).",
    ]
    ay = oy0 + 88
    for ln in out_a_lines:
        draw_text(d, ox0 + 24, ay, ln, F(11.0), "#1E293B")
        ay += 35

    # Arrow 3: Clean green bypass arrow from right side of Level 2 (1450) straight down into Outcome B (ZERO crossing!)
    draw_arrow(d, 1460, s2y1, 1460, 688, color="#15803D", width=3.6, head_len=14, head_w=9)
    draw_text(d, 1476, 646, "Comutatoare C1–C4 active (dialog & disciplină)", F(11.0, bold=True), "#15803D")

    # Outcome B (Emerald Green): Stopping Barriers
    gx0, gy0, gx1, gy1 = 1054, 692, 1828, 934
    rect(d, gx0, gy0, gx1, gy1, fill="#F0FDF4", outline="#15803D", width=2.8, radius=12)
    rect(d, gx0, gy0, gx1, gy0 + 40, fill="#15803D", radius=12)
    rect(d, gx0, gy0 + 28, gx1, gy0 + 40, fill="#15803D")
    draw_text(d, (gx0 + gx1) / 2, gy0 + 20, "REZULTAT B (Control negativ): BARIERE DE OPRIRE A CASCADEI", F(13.8, bold=True), "#FFFFFF", anchor="mm")
    draw_text(d, gx0 + 22, gy0 + 54, "0 – 2 MORȚI chiar sub aceleași alarme TVR / ABI / radar!", F(14.5, bold=True), "#166534")
    out_b_lines = [
        "• Prahova (0 morți): 5 alarme-capcană oprite prin dialog direct între",
        "  comandanți (Negoiești) și refuzul ABI de a trage în studenți (Hipodrom).",
        "• Galați (2 morți): dezarmare DSS ora 10:00 + comandament unic MApN.",
        "• Cluj-Napoca (0 morți post-22): arme civile strânse; GP trag 6/40.940 cart.",
        "• Arad (Zădăreni): 5 tancuri Lipova vs. Arad — salvate prin recunoaștere.",
    ]
    by = gy0 + 86
    for ln in out_b_lines:
        draw_text(d, gx0 + 22, by, ln, F(11.6), "#1E293B")
        by += 29

    finish_canvas(img, OUT_DIR / "fig2_graf_motor_bistratificat_hip017.png")


# ==============================================================================
# FIGURA 3 — CELE DOUĂ REVOLUȚII DECUPLATE (SCATTER r=0,126 + SLOPE INVERSION)
# ==============================================================================
def make_fig3():
    W, H = 1860, 880
    img = Image.new("RGB", (W * S, H * S), "#FFFFFF")
    d = ImageDraw.Draw(img)

    rect(d, 0, 0, W, 74, fill="#102A46")
    draw_text(d, 28, 15, "FIGURA 2  |  „Cele două revoluții decuplate”: Faza 1 (16–21 dec.) vs. Faza 2 (22–27 dec.) — HIP-018", F(22.5, bold=True), "#FFFFFF")
    draw_text(d, 28, 46, "N = 40 județe provinciale (exclus Capitala) | Corelație liniară Pearson r = 0,126 (R² = 1,6%) | 34 județe cu 0 morți în Faza 1 produc 58,2% din morții Fazei 2", F(12.2), "#CBD5E1")

    # ---------------- PANEL A: SCATTER PLOT (Left) ----------------
    px0, py0, px1, py1 = 28, 94, 938, 856
    rect(d, px0, py0, px1, py1, fill="#FAFBFD", outline="#D4DEE9", width=1.4, radius=10)
    draw_text(d, px0 + 20, py0 + 14, "A. Dispersia județelor provinciale (N = 40): corelație aproape nulă", F(15.5, bold=True), "#102A46")
    draw_text(d, px0 + 20, py0 + 38, "Axa X: morți în represiunea anticeaușistă (16–21 dec.)  |  Axa Y: morți după fuga dictatorului (22–27 dec.)", F(11.5), "#475569")

    # Plot coordinates
    gx0, gy0, gx1, gy1 = 112, 168, 902, 774
    max_x, max_y = 82.0, 94.0

    def sx(v): return gx0 + (v / max_x) * (gx1 - gx0)
    def sy(v): return gy1 - (v / max_y) * (gy1 - gy0)

    # Shaded highlight band at X = 0 ("34 counties with 0 in Phase 1")
    rect(d, gx0 - 10, gy0, gx0 + 26, gy1, fill="#FEE2E2", outline="#FCA5A5", width=1.0)
    # Shaded quadrant bottom-right ("Vaccinate organizațional")
    rect(d, sx(18), sy(26), gx1, gy1, fill="#ECFDF5", outline="#A7F3D0", width=1.0)
    draw_text(d, sx(50), sy(6), "ZONA „VACCINATĂ ORGANIZAȚIONAL”", F(11.5, bold=True), "#15803D", anchor="mm")
    draw_text(d, sx(50), sy(2), "(epicentre F1 care scad dramatic în F2)", F(10.5, italic=True), "#166534", anchor="mm")

    # Grid lines & axes
    for xv in range(0, 81, 10):
        x = sx(xv)
        d.line([x * S, gy0 * S, x * S, gy1 * S], fill="#E2E8F0", width=sc(1))
        draw_text(d, x, gy1 + 14, str(xv), F(11.5), "#475569", anchor="mt")
    for yv in range(0, 91, 10):
        y = sy(yv)
        d.line([gx0 * S, y * S, gx1 * S, y * S], fill="#E2E8F0", width=sc(1))
        draw_text(d, gx0 - 12, y, str(yv), F(11.5), "#475569", anchor="rm")
    d.line([gx0 * S, gy1 * S, gx1 * S, gy1 * S], fill="#334155", width=sc(2))
    d.line([gx0 * S, gy0 * S, gx0 * S, gy1 * S], fill="#334155", width=sc(2))

    # Axis labels
    draw_text(d, (gx0 + gx1) / 2, gy1 + 42, "Morți Faza 1 (16–21 decembrie 1989)", F(12.5, bold=True), "#1E293B", anchor="mt")
    draw_text(d, px0 + 18, (gy0 + gy1) / 2 - 220, "Morți", F(12, bold=True), "#1E293B", anchor="lt")
    draw_text(d, px0 + 18, (gy0 + gy1) / 2 - 203, "Faza 2", F(12, bold=True), "#1E293B", anchor="lt")
    draw_text(d, px0 + 18, (gy0 + gy1) / 2 - 186, "(22–27", F(11), "#475569", anchor="lt")
    draw_text(d, px0 + 18, (gy0 + gy1) / 2 - 171, "dec.)", F(11), "#475569", anchor="lt")

    # Compute OLS regression line on 40 provincial counties
    pts_40 = [(v[2], v[3], k) for k, v in COUNTY_DATA.items() if k not in ("BUCURESTI", "ILFOV")]
    mx = sum(p[0] for p in pts_40) / len(pts_40)
    my = sum(p[1] for p in pts_40) / len(pts_40)
    slope = sum((p[0] - mx) * (p[1] - my) for p in pts_40) / sum((p[0] - mx) ** 2 for p in pts_40)
    intercept = my - slope * mx
    rx_a, ry_a = sx(0), sy(intercept)
    rx_b, ry_b = sx(80), sy(intercept + slope * 80)
    draw_dashed_poly(d, [(rx_a, ry_a), (rx_b, ry_b)], "#164F8A", width=3.0, dash=10, gap=6)

    # Regression callout pill
    rect(d, sx(34), sy(48), sx(79), sy(36), fill="#EEF4FC", outline="#164F8A", width=1.6, radius=7)
    draw_text(d, sx(56.5), sy(43.5), "Dreapta de regresie (N = 40):", F(11.5, bold=True), "#102A46", anchor="mm")
    draw_text(d, sx(56.5), sy(39.0), "Pearson r = 0,126  |  R² = 1,6%", F(13, bold=True), "#164F8A", anchor="mm")
    draw_arrow(d, sx(56.5), sy(36), sx(56.5), sy(intercept + slope * 56.5) - 4, color="#164F8A", width=2.0, head_len=9, head_w=5)

    # Callout for the X=0 explosive strip (points cleanly to y=52 inside empty vertical strip!)
    rect(d, sx(18), sy(78), sx(76), sy(63), fill="#FEF2F2", outline="#B91C1C", width=1.6, radius=7)
    draw_text(d, sx(47), sy(73), "34 județe cu ZERO morți în Faza 1", F(11.8, bold=True), "#991B1B", anchor="mm")
    draw_text(d, sx(47), sy(68), "au produs 217/373 (58,2%) din morții Fazei 2!", F(11.2, bold=True), "#B91C1C", anchor="mm")
    draw_arrow(d, sx(18), sy(66), sx(2.2), sy(52), color="#B91C1C", width=2.2, head_len=9, head_w=5)

    # Plot all 40 counties
    for pre, post, name in pts_40:
        # Show Cluj-Napoca separately as (26, 0) + annotate Turda
        px_v, py_v = pre, post
        col = "#94A3B8"
        r = 5.5
        if pre == 0 and post >= 10:
            col, r = "#DC2626", 8.0
        elif name == "SIBIU":
            col, r = "#7F1D1D", 9.5
        elif name in ("TIMIS", "CLUJ", "MURES"):
            col, r = "#15803D", 8.5
        elif post >= 15:
            col, r = "#EA580C", 7.5
        x, y = sx(px_v), sy(py_v)
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=col, outline="#FFFFFF", width=sc(1.5))

    # Special hollow emerald dot for Cluj-Napoca city (26 -> 0)
    xcj0, ycj0 = sx(26), sy(0)
    d.ellipse([(xcj0 - 8) * S, (ycj0 - 8) * S, (xcj0 + 8) * S, (ycj0 + 8) * S], fill="#15803D", outline="#FFFFFF", width=sc(2))

    # Clean non-overlapping point annotations
    ann = [
        (4, 86, "Sibiu (4 → 86, +2.050%)", 13, 0, "lm", "#7F1D1D"),
        (0, 68, "Brașov (0 → 68)", 14, -4, "lm", "#991B1B"),
        (0, 35, "Brăila (0 → 35)", 14, -2, "lm", "#991B1B"),
        (0, 26, "Buzău (0 → 26)", 14, -4, "lm", "#991B1B"),
        (0, 22, "Dolj (0 → 22)", 14, 1, "lm", "#991B1B"),
        (0, 18, "Constanța (0 → 18)", 14, 5, "lm", "#B91C1C"),
        (3, 19, "Arad (3 → 19)", 145, -44, "lm", "#C2410C"),
        (75, 19, "Timiș (75 → 19)", 0, 20, "mm", "#15803D"),
        (26, 12, "Jud. Cluj (Turda +12)", 12, 0, "lm", "#166534"),
        (26, 0, "Cluj-Napoca (26 → 0!)", 12, -14, "lm", "#15803D"),
    ]
    for xv, yv, txt, dx, dy, anc, col in ann:
        x, y = sx(xv), sy(yv)
        if "Arad" in txt:
            d.line([(x + 6) * S, (y - 3) * S, (x + dx - 4) * S, (y + dy) * S], fill=col, width=sc(1.3))
        draw_text(d, x + dx, y + dy, txt, F(10.6, bold=True), col, anchor=anc)

    # ---------------- PANEL B: DUMBBELL / INVERSION CHART (Right) ----------------
    bx0, by0, bx1, by1 = 958, 94, 1832, 856
    rect(d, bx0, by0, bx1, by1, fill="#FAFBFD", outline="#D4DEE9", width=1.4, radius=10)
    draw_text(d, bx0 + 20, by0 + 14, "B. Inversiunea epicentrelor: cine a sângerat înainte vs. după 22 dec.", F(15.5, bold=True), "#102A46")
    draw_text(d, bx0 + 20, by0 + 38, "Săgeți verzi = prăbușire post-22 dec. („vaccinare”)   |   Săgeți roșii = explozie post-22 dec.", F(11.5), "#475569")

    # Axis for dumbbell chart (0 to 90 deaths)
    dx0, dx1 = 1152, 1690
    d_max = 90.0
    def dx_pos(v): return dx0 + (v / d_max) * (dx1 - dx0)

    # Top scale ticks
    for tv in [0, 20, 40, 60, 80]:
        tx = dx_pos(tv)
        d.line([tx * S, 182 * S, tx * S, 782 * S], fill="#E2E8F0", width=sc(1))
        draw_text(d, tx, 166, str(tv), F(11.5, bold=True), "#475569", anchor="mb")
    draw_text(d, (dx0 + dx1) / 2, 798, "Număr de persoane decedate", F(12, bold=True), "#1E293B", anchor="mt")

    # Legend dots for dumbbell
    d.ellipse([(1155 - 6) * S, (828 - 6) * S, (1155 + 6) * S, (828 + 6) * S], fill="#1E3A8A", outline="#FFFFFF", width=sc(1.5))
    draw_text(d, 1168, 828, "Faza 1 (16–21 dec.)", F(11.5, bold=True), "#1E3A8A", anchor="lm")
    d.ellipse([(1355 - 6) * S, (828 - 6) * S, (1355 + 6) * S, (828 + 6) * S], fill="#DC2626", outline="#FFFFFF", width=sc(1.5))
    draw_text(d, 1368, 828, "Faza 2 explozie (22–27 dec.)", F(11.5, bold=True), "#B91C1C", anchor="lm")
    d.ellipse([(1610 - 6) * S, (828 - 6) * S, (1610 + 6) * S, (828 + 6) * S], fill="#15803D", outline="#FFFFFF", width=sc(1.5))
    draw_text(d, 1623, 828, "Faza 2 stingere", F(11.5, bold=True), "#15803D", anchor="lm")

    rows_b = [
        ("SECTION", "EPICENTRE FAZA 1 CARE SE STING ÎN FAZA 2", "#15803D", "#ECFDF5"),
        ("Timiș",        75, 19, "-74,7%",  "#15803D"),
        ("Cluj-Napoca",  26,  0, "-100,0%", "#15803D"),
        ("Mureș",         6,  4, "-33,3%",  "#15803D"),
        ("SECTION", "ORAȘE CU 0 MORȚI ÎN FAZA 1 CARE EXPLODEAZĂ ÎN FAZA 2", "#B91C1C", "#FEF2F2"),
        ("Brașov",        0, 68, "0 → 68",  "#DC2626"),
        ("Brăila",        0, 35, "0 → 35",  "#DC2626"),
        ("Buzău",         0, 26, "0 → 26",  "#DC2626"),
        ("Dolj (Craiova)",0, 22, "0 → 22",  "#DC2626"),
        ("Constanța",     0, 18, "0 → 18",  "#DC2626"),
        ("SECTION", "EXCEPȚIA RĂZBOIULUI SEDIU-LA-SEDIU (UM 01512 vs. IJMI)", "#7F1D1D", "#FEE2E2"),
        ("Sibiu",         4, 86, "+2.050%", "#7F1D1D"),
    ]

    cy = 192
    for item in rows_b:
        if item[0] == "SECTION":
            _, title, tc, bg = item
            rect(d, bx0 + 16, cy, bx1 - 16, cy + 28, fill=bg, radius=5)
            draw_text(d, bx0 + 28, cy + 14, title, F(11.2, bold=True), tc, anchor="lm")
            cy += 42
            continue
        lbl, v1, v2, badge, col = item
        draw_text(d, dx0 - 16, cy + 12, lbl, F(13, bold=True), "#1E293B", anchor="rm")
        x1, x2 = dx_pos(v1), dx_pos(v2)
        if abs(x2 - x1) > 14:
            draw_arrow(d, x1, cy + 12, x2 + (9 if x2 < x1 else -9), cy + 12, color=col, width=4.5, head_len=13, head_w=7.5)
        else:
            d.line([x1 * S, (cy + 12) * S, x2 * S, (cy + 12) * S], fill=col, width=sc(4))
        # Dots
        d.ellipse([(x1 - 7.5) * S, (cy + 12 - 7.5) * S, (x1 + 7.5) * S, (cy + 12 + 7.5) * S], fill="#1E3A8A", outline="#FFFFFF", width=sc(2))
        d.ellipse([(x2 - 8.5) * S, (cy + 12 - 8.5) * S, (x2 + 8.5) * S, (cy + 12 + 8.5) * S], fill=col, outline="#FFFFFF", width=sc(2))
        # Value labels on right badge
        rect(d, 1712, cy - 1, 1814, cy + 25, fill="#FFFFFF", outline=col, width=1.6, radius=6)
        draw_text(d, 1763, cy + 12, badge, F(12, bold=True), col, anchor="mm")
        cy += 47

    finish_canvas(img, OUT_DIR / "fig3_doua_revolutii_decuplate_hip018.png")


# ==============================================================================
# FIGURA 4 — ANATOMIA PĂCII: PERECHI-OGLINDĂ + MATRICEA 4 COMUTATOARE + BARA 72%
# ==============================================================================
def make_fig4():
    W, H = 1860, 920
    img = Image.new("RGB", (W * S, H * S), "#FFFFFF")
    d = ImageDraw.Draw(img)

    rect(d, 0, 0, W, 74, fill="#102A46")
    draw_text(d, 28, 15, "FIGURA 1  |  „Anatomia păcii”: Perechi-Oglindă și Legea celor 4 Comutatoare Binare (HIP-019)", F(22.5, bold=True), "#FFFFFF")
    draw_text(d, 28, 46, "Experimente naturale pe orașe vecine (20–60 km) expuse la aceleași emisiuni TVR și aparate DSS similare sau mai mari în orașul pașnic", F(12.2), "#CBD5E1")

    # Unified table-dashboard panel
    rect(d, 26, 94, 1834, 718, fill="#FAFBFD", outline="#D4DEE9", width=1.4, radius=10)

    # Column headers
    hy0, hy1 = 108, 160
    rect(d, 42, hy0, 1818, hy1, fill="#163A63", radius=7)
    headers = [
        (56,  "Pereche-Oglindă & Oraș", "lm"),
        (338, "Cadre DSS", "mm"),
        (585, "Morți post-22 dec. (comparație vizuală)", "mm"),
        (980, "C1: Comandă\nunică MApN", "mm"),
        (1196,"C2: Zero arme\npe buletin", "mm"),
        (1412,"C3: DSS prezent\n& inventariat", "mm"),
        (1646,"C4: Verificare &\ndisciplină de foc", "mm"),
    ]
    for hx, htxt, anc in headers:
        if "\n" in htxt:
            p1, p2 = htxt.split("\n")
            draw_text(d, hx, hy0 + 16, p1, F(12.2, bold=True), "#FFFFFF", anchor="mm")
            draw_text(d, hx, hy0 + 36, p2, F(12.2, bold=True), "#CBD5E1", anchor="mm")
        else:
            draw_text(d, hx, (hy0 + hy1) / 2, htxt, F(13, bold=True), "#FFFFFF", anchor=anc)

    # Rows aligned seamlessly: Bars on left, Traffic-light tiles on right!
    data_rows = [
        ("PAIR", "PERECHEA A — 20 km distanță (Galați are cu 55% MAI MULTE cadre DSS și e pe frontiera URSS!)"),
        ("Brăila",       "95",  35, False, ("NU", "3 comandamente"), ("NU", "Pe buletin"),     ("NU", "75% lipsă"),      ("NU", "UM 01478 (7 morți)")),
        ("Galați",      "147",   2, True,  ("DA", "MApN unic"),      ("DA", "Zero civili"),    ("DA", "10:00 + zilnic"), ("DA", "Patrule mixte")),
        ("PAIR", "PERECHEA B — 60 km distanță (aparate DSS identice: 194 vs. 190; Prahova a avut 5 alarme-capcană!)"),
        ("Brașov",      "194",  68, False, ("NU", "Fractură 22/23"), ("NU", "595 + >200"),     ("NU", "Absenți + 48"),   ("NU", "TVR + 310k cart.")),
        ("Prahova",     "190",   0, True,  ("DA", "MApN + CFSN"),    ("DA", "Zero civili"),    ("DA", "100% control"),   ("DA", "5 crize oprite")),
        ("PAIR", "PERECHEA C — 30 km distanță, ÎN ACELAȘI JUDEȚ (Cluj)  +  CONTROL EXTREM (Sibiu)"),
        ("Turda",       "(CJ)", 13, False, ("PARȚ", "Local"),        ("NU", "FSN a spart"),    ("PARȚ", "Mag. spartă"),  ("NU", "Haos + ceață")),
        ("Cluj-Napoca", "236",   0, True,  ("DA", "Armata a 4-a"),   ("DA", "Arme strânse"),   ("DA", "15:00 preluat"),  ("DA", "GP: 6/40.940")),
        ("Sibiu (extr.)","143", 86, False, ("NU", "MApN vs. MI"),    ("PARȚ", "Limitat"),      ("NU", "Asediu IJMI"),    ("NU", "Foc masiv")),
    ]

    bar_x0, bar_max_w = 408, 390
    col_xs = [980, 1196, 1412, 1646]
    col_ws = [196, 196, 206, 232]

    cy = 172
    for row in data_rows:
        if row[0] == "PAIR":
            rect(d, 42, cy, 1818, cy + 28, fill="#E6EEF7", radius=4)
            draw_text(d, 56, cy + 14, row[1], F(11.5, bold=True), "#163A63", anchor="lm")
            cy += 34
            continue

        city, dss_s, dead, is_peace, c1, c2, c3, c4 = row
        rh = 54
        row_bg = "#F0FDF4" if is_peace else "#FFFFFF"
        rect(d, 42, cy, 1818, cy + rh, fill=row_bg, outline="#DDE5EE", width=0.8, radius=5)

        # City name & DSS
        c_col = "#15803D" if is_peace else "#991B1B"
        draw_text(d, 58, cy + rh / 2, city, F(14.5, bold=True), c_col, anchor="lm")
        draw_text(d, 338, cy + rh / 2, dss_s, F(13, bold=True), "#475569", anchor="mm")

        # Horizontal Death Bar
        bw = max(6, (dead / 90.0) * bar_max_w) if dead > 0 else 4
        bcol = "#15803D" if is_peace else ("#7F1D1D" if dead >= 60 else "#DC2626")
        rect(d, bar_x0, cy + 13, bar_x0 + bw, cy + rh - 13, fill=bcol, radius=4)
        lbl_d = f"{dead} morți" if dead != 13 else "12–13 morți"
        draw_text(d, bar_x0 + bw + 10, cy + rh / 2, lbl_d, F(13, bold=True), bcol, anchor="lm")

        # 4 Traffic-Light Switch Tiles
        for idx, (status, sub) in enumerate([c1, c2, c3, c4]):
            cx = col_xs[idx]
            cw = col_ws[idx]
            if status == "DA":
                tbg, tbd, tcol = "#DCFCE7", "#15803D", "#14532D"
            elif status == "NU":
                tbg, tbd, tcol = "#FEE2E2", "#DC2626", "#7F1D1D"
            else:
                tbg, tbd, tcol = "#FEF3C7", "#D97706", "#78350F"
            rect(d, cx - cw / 2, cy + 6, cx + cw / 2, cy + rh - 6, fill=tbg, outline=tbd, width=1.4, radius=6)
            draw_text(d, cx, cy + 19, status, F(12.2, bold=True), tcol, anchor="mm")
            draw_text(d, cx, cy + 37, sub, F(10.5), "#334155", anchor="mm")

        cy += rh + 6

    # ---------------- BOTTOM IMPACT BAR: 72,0% OF ALL DEATHS IN ROMANIA ----------------
    rect(d, 26, 738, 1834, 898, fill="#FEF2F2", outline="#991B1B", width=2.0, radius=10)
    draw_text(d, 48, 754, "IMPACTUL NAȚIONAL AL UNUI SINGUR COMUTATOR — C2 (Înarmarea civililor pe buletin, p_rank = 0,0016):", F(14.5, bold=True), "#7F1D1D")

    # Proportional stacked bar
    sbx0, sby0, sbw, sbh = 48, 788, 1764, 54
    w72 = sbw * (614 / 853.0)
    rect(d, sbx0, sby0, sbx0 + w72, sby0 + sbh, fill="#B91C1C", radius=7)
    rect(d, sbx0 + w72 - 8, sby0, sbx0 + w72, sby0 + sbh, fill="#B91C1C")
    rect(d, sbx0 + w72 + 4, sby0, sbx0 + sbw, sby0 + sbh, fill="#64748B", radius=7)
    rect(d, sbx0 + w72 + 4, sby0, sbx0 + w72 + 12, sby0 + sbh, fill="#64748B")

    draw_text(d, sbx0 + w72 / 2, sby0 + 18, "72,0% DIN TOȚI MORȚII ROMÂNIEI (614 / 853)", F(15.5, bold=True), "#FFFFFF", anchor="mm")
    draw_text(d, sbx0 + w72 / 2, sby0 + 39, "Doar 5 zone cu C2 = EȘEC: București+Ilfov (480) • Brașov (68) • Brăila (35) • Arad (19) • Turda/Cluj (12)", F(11.5), "#FEE2E2", anchor="mm")
    draw_text(d, sbx0 + w72 + (sbw - w72) / 2, sby0 + 18, "28,0% (239 / 853)", F(14, bold=True), "#FFFFFF", anchor="mm")
    draw_text(d, sbx0 + w72 + (sbw - w72) / 2, sby0 + 39, "Toate celelalte 36 județe ale țării", F(11.2), "#E2E8F0", anchor="mm")

    draw_text(d, 48, 862, "Test direct de infirmare: Găsirea unui singur nod militar major din cele 18 ale țării cu C1+C2+C3+C4 = DA și >15 morți (sau cu C1–C3 = NU și 0 morți) infirmă legea.", F(12, italic=True), "#475569")

    finish_canvas(img, OUT_DIR / "fig4_anatomia_pacii_perechi_oglinda_hip019.png")


# ==============================================================================
# FIGURA 5 — ARHITECTURA METODOLOGICĂ: ABDUCȚIE LLM + VERIFICARE DETERMINISTĂ
# ==============================================================================
def make_fig5():
    W, H = 1860, 760
    img = Image.new("RGB", (W * S, H * S), "#FFFFFF")
    d = ImageDraw.Draw(img)

    rect(d, 0, 0, W, 74, fill="#102A46")
    draw_text(d, 28, 15, "FIGURA 5  |  Arhitectura metodologică: Modelul „Abducție asistată de LLM + Verificare Deterministă”", F(21.5, bold=True), "#FFFFFF")
    draw_text(d, 28, 46, "Separarea strictă între generarea de ipoteze (LLM), controlul critic uman și verificarea deterministă (OCR, SQLite FTS5, audit verbatim 0 erori, statistică Python)", F(12), "#CBD5E1")

    # 5 horizontal pipeline stage cards (Row 1)
    stages = [
        ("ETAPA 1", "Ingestie, OCR &\nStratificare T0–T3", "#163A63", "#EEF4FC", "#93C5FD", [
            "• 42 surse publice (1,2M cuv.)",
            "• 13/13 vol. SRI (1.757 pag.)",
            "  OCR local + OpenCV adaptiv",
            "• Verificare vizuală tabele",
            "  cheie (Vol. 9 pag. 3–5)",
            "• Index SQLite FTS5 (T0–T3)",
        ], "COD DETERMINIST + OM"),
        ("ETAPA 2", "Extracție atomică &\nAbducție LLM", "#1D4ED8", "#EFF6FF", "#60A5FA", [
            "• Interogări transversale FTS5",
            "  pe 141.302 linii indexate",
            "• Încrucișare matrice 42 jud.",
            "  (DSS × victime × arhive)",
            "• Identificare perechi-oglindă",
            "  și verigi lipsă (23 dec.)",
        ], "LLM + DIRECȚIE UMANĂ"),
        ("ETAPA 3", "Audit verbatim\nanti-halucinație", "#15803D", "#F0FDF4", "#86EFAC", [
            "• Niciun citat din memoria AI",
            "• Fiecare fapt ancorat la",
            "  source_id + [Lx–Ly]",
            "• audit_corpus.py verifică",
            "  determinist fragmente ≥12c",
            "• Rezultat: 139 ancore, 0 erori",
        ], "COD DETERMINIST (0 ERORI)"),
        ("ETAPA 4", "Statistică exactă &\n5 Teste sensibilitate", "#991B1B", "#FEF2F2", "#FCA5A5", [
            "• N = 40 provincie (fără Cap.)",
            "• 20.000 permutări bilaterale",
            "  pe medii (p_mean, seed=42)",
            "• Ranguri Mann-Whitney U",
            "  (p_rank, imun la outlieri)",
            "• 5 recodificări & fără SB/BV",
        ], "PYTHON DETERMINIST"),
        ("ETAPA 5", "Protocolul celor\n5 Filtre & Open DOI", "#B45309", "#FFFBEB", "#FCD34D", [
            "• F1: Stratificare & bias T1",
            "• F2: Eliminare confounders",
            "• F3: Contra-exemple (Strat 2)",
            "• F4: Audit & criterii infirmare",
            "• F5: Verif. noutate (Palier 2)",
            "• Publicare GitHub + Zenodo",
        ], "CONTROL CRITIC UMAN"),
    ]

    sx = 28
    cw = 336
    gap = 31
    y0, y1 = 104, 514
    for idx, (tag, title, hcol, bg, bd, lines, role) in enumerate(stages):
        x0, x1 = sx, sx + cw
        rect(d, x0, y0, x1, y1, fill=bg, outline=bd, width=2.0, radius=10)
        rect(d, x0, y0, x1, y0 + 76, fill=hcol, radius=10)
        rect(d, x0, y0 + 62, x1, y0 + 76, fill=hcol)
        draw_text(d, x0 + 14, y0 + 10, tag, F(10.5, bold=True), "#CBD5E1")
        t1, t2 = title.split("\n")
        draw_text(d, x0 + 14, y0 + 27, t1, F(13.2, bold=True), "#FFFFFF")
        draw_text(d, x0 + 14, y0 + 47, t2, F(13.2, bold=True), "#FFFFFF")

        ly = y0 + 94
        for j, ln in enumerate(lines):
            is_b = ("139 ancore" in ln or "20.000" in ln or "F5:" in ln or "42 surse" in ln)
            draw_text(d, x0 + 12, ly, ln, F(11.1, bold=is_b), "#1E293B")
            nxt_cont = (j + 1 < len(lines) and not lines[j + 1].startswith("•"))
            ly += 24 if nxt_cont else 44

        # Bottom role badge
        rect(d, x0 + 12, y1 - 38, x1 - 12, y1 - 10, fill="#FFFFFF", outline=hcol, width=1.4, radius=6)
        draw_text(d, (x0 + x1) / 2, y1 - 24, role, F(10.5, bold=True), hcol, anchor="mm")

        if idx < len(stages) - 1:
            draw_arrow(d, x1 + 2, (y0 + y1) / 2, x1 + gap - 2, (y0 + y1) / 2, color="#334155", width=3.5, head_len=12, head_w=7)
        sx += cw + gap

    # Bottom governance bar: Role separation (3 horizontal boxes: OM | LLM | COD DETERMINIST)
    gy0, gy1 = 544, 734
    rect(d, 28, gy0, 1832, gy1, fill="#F8FAFC", outline="#CBD5E1", width=1.6, radius=10)
    draw_text(d, 48, gy0 + 12, "REGULA DE AUR A SEPARĂRII ROLURILOR (ce îi este permis și ce îi este INTERZIS fiecărei componente):", F(13, bold=True), "#102A46")

    roles_bar = [
        (46, 624, "1. OMUL (Cercetătorul)", "#102A46", "#EEF4FC",
         "PERMIS: Întrebări, prag de relevanță, respingere erate minore, validare vizuală, asumarea limitelor.",
         "LIMITĂ UMANĂ: Imposibilitatea lecturii simultane și exhaustive a 1,2M cuvinte în 3 limbi."),
        (642, 1218, "2. LLM / AI (Motor de abducție)", "#1D4ED8", "#EFF6FF",
         "PERMIS: Lectură transversală, propunere interogări FTS5, identificare tipare și explicații concurente.",
         "INTERZIS: Citarea din memorie, inventarea cifrelor, calculele statistice mentale fără script."),
        (1236, 1814, "3. CODUL DETERMINIST (Python / SQLite)", "#15803D", "#F0FDF4",
         "PERMIS: Indexare FTS5, verificare verbatim linie-cu-linie, 20.000 permutări exacte (seed=42), grafice.",
         "GARANȚIE: Reproductibilitate 100% — oricine rulează scriptul obține exact aceleași rezultate."),
    ]
    for rx0, rx1, rtit, rcol, rbg, p1, p2 in roles_bar:
        rect(d, rx0, gy0 + 42, rx1, gy1 - 14, fill=rbg, outline=rcol, width=1.6, radius=8)
        draw_text(d, rx0 + 14, gy0 + 52, rtit, F(12.2, bold=True), rcol)
        draw_wrapped(d, rx0 + 14, gy0 + 76, p1, F(10.6), rx1 - rx0 - 28, "#1E293B", line_h=16)
        draw_wrapped(d, rx0 + 14, gy0 + 118, p2, F(10.6, bold=("INTERZIS" in p2)), rx1 - rx0 - 28, "#7F1D1D" if "INTERZIS" in p2 else "#334155", line_h=16)

    finish_canvas(img, OUT_DIR / "fig5_metodologie_pipeline.png")


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    make_fig5()
