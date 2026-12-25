#!/usr/bin/env python3
"""Generate 2 publication-grade 300 DPI editorial plates (2x Lanczos supersampling, #FAF9F6 paper)
for Working Paper v3.1 — Pilonul III (Decembrie 1989):
  - fig10_arbore_copiere_si_selectie_biologica.png (Tests A + HIP-022)
  - fig11_asincronie_intuneric_balistica_si_colaps.png (Tests B + C + HIP-023)
"""
import pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_PUB = ROOT / "figuri"
OUT_PUB.mkdir(parents=True, exist_ok=True)

FONT_DISPLAY = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf"
FONT_SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
FONT_SERIF_R = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
FONT_SANS_B  = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_SANS_R  = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_SANS_I  = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"
FONT_MONO_B  = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
FONT_MONO_R  = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

PAPER       = "#FAF9F6"
STONE       = "#F2EFE9"
STONE_DEEP  = "#E6E0D6"
WHITE       = "#FFFFFF"
RULE        = "#D8D2C7"
RULE_STRONG = "#B5ADA0"
INK         = "#16181D"
INK2        = "#3A3F4B"
MUTED       = "#646A78"

BURG        = "#8B1E24"
BURG_SOFT   = "#F5E9EA"
OXFORD      = "#1D3557"
OXFORD_SOFT = "#ECF0F5"
FOREST      = "#245B43"
FOREST_SOFT = "#E9F1ED"
OCHRE       = "#9C6718"
OCHRE_SOFT  = "#F6F0E2"
PETROL      = "#1B5E6E"
PETROL_SOFT = "#E7F1F3"
NIGHT_BG    = "#EAECEF"
WARM_BAR    = "#B8B0A2"

S = 2
M = 44

def FD(sz):  return ImageFont.truetype(FONT_DISPLAY, int(round(sz * S)))
def FSB(sz): return ImageFont.truetype(FONT_SERIF_B, int(round(sz * S)))
def FSR(sz): return ImageFont.truetype(FONT_SERIF_R, int(round(sz * S)))
def FB(sz):  return ImageFont.truetype(FONT_SANS_B, int(round(sz * S)))
def FR(sz):  return ImageFont.truetype(FONT_SANS_R, int(round(sz * S)))
def FI(sz):  return ImageFont.truetype(FONT_SANS_I, int(round(sz * S)))
def FMB(sz): return ImageFont.truetype(FONT_MONO_B, int(round(sz * S)))
def FMR(sz): return ImageFont.truetype(FONT_MONO_R, int(round(sz * S)))

def sc(v): return int(round(v * S))

def line(d, x0, y0, x1, y1, color=RULE, width=1.0):
    d.line([x0*S, y0*S, x1*S, y1*S], fill=color, width=max(1, sc(width)))

def dashed_v(d, x, y0, y1, color=RULE_STRONG, width=1.2, dash=6, gap=4):
    y = y0
    while y < y1:
        line(d, x, y, x, min(y + dash, y1), color, width)
        y += dash + gap

def rect(d, x0, y0, x1, y1, fill=None, outline=None, width=1.0, radius=0):
    box = [x0*S, y0*S, x1*S, y1*S]
    w = max(1, sc(width)) if outline else 0
    if radius > 0:
        d.rounded_rectangle(box, radius=sc(radius), fill=fill, outline=outline, width=w)
    else:
        d.rectangle(box, fill=fill, outline=outline, width=w)

def txt(d, x, y, s, font, fill=INK, anchor="la"):
    d.text((x*S, y*S), s, font=font, fill=fill, anchor=anchor)

def arrow_h(d, x0, y, x1, color=OXFORD, width=2.4):
    line(d, x0, y, x1 - 7, y, color, width)
    pts = [(x1*S, y*S), ((x1-9)*S, (y-5)*S), ((x1-9)*S, (y+5)*S)]
    d.polygon(pts, fill=color)

def arrow_v(d, x, y0, y1, color=OXFORD, width=2.4):
    line(d, x, y0, x, y1 - 7, color, width)
    pts = [(x*S, y1*S), ((x-5)*S, (y1-9)*S), ((x+5)*S, (y1-9)*S)]
    d.polygon(pts, fill=color)

def save_plate(im, name):
    final = im.resize((im.width // S, im.height // S), Image.Resampling.LANCZOS)
    p1 = OUT_PUB / name
    final.save(p1, dpi=(300, 300), optimize=True)
    print(f"Saved {name}: {final.size} ({p1.stat().st_size:,} bytes)")

def header(d, W, kicker, title, subtitle):
    line(d, M, 24, W - M, 24, INK, 2.2)
    txt(d, M, 34, kicker, FB(11.5), BURG)
    txt(d, M, 54, title, FD(22), INK)
    txt(d, M, 84, subtitle, FR(12.2), INK2)
    line(d, M, 108, W - M, 108, RULE, 1.0)

def footer(d, W, H, note):
    line(d, M, H - 36, W - M, H - 36, RULE, 1.0)
    txt(d, M, H - 24, note, FI(10.2), MUTED)
    txt(d, W - M, H - 24, "Decembrie 1989 · Open Data · Working Paper v3.1", FMR(9.6), MUTED, anchor="ra")


# ==============================================================================
# PLATE A1: Arborele copierii ascunse (Test A) + Selecția biologică (HIP-022)
# ==============================================================================
def make_fig10():
    W, H = 1440, 760
    im = Image.new("RGB", (W*S, H*S), PAPER)
    d = ImageDraw.Draw(im)

    header(
        d, W,
        "FIGURA 8 · PILONUL III · IPOTEZELE VII–VIII (HIP-027 & HIP-022)",
        "Filiația textuală a rapoartelor de stat și selecția biologică a vinovaților",
        "7-gram text-reuse fingerprinting pe 1.221.222 token-uri (42 documente) și distribuția normalizată a 26 actori-cheie (1994–2019)"
    )

    # Vertical split
    split_x = 740
    line(d, split_x, 122, split_x, H - 50, RULE, 1.0)

    # ---- LEFT PANEL: Phylogenetic Text-Reuse Tree ----
    lx, lw = M, split_x - M - 26
    txt(d, lx, 124, "A. Arborele copierii ascunse între instituții (Test A)", FSB(14.5), OXFORD)
    txt(d, lx, 146, "Perechi din instituții distincte · pasaje continue ≥ 12 cuvinte · p_cond = 1 / 432 (0,0023)", FR(11.0), MUTED)

    # Nodes (Top -> Bottom pipeline on left; Tismăneanu silo on right side of left panel)
    bx0, bx1 = lx + 4, lx + 436
    # Node 1: T1 SRI
    rect(d, bx0, 178, bx1, 254, fill=OXFORD_SOFT, outline=OXFORD, width=1.6, radius=6)
    txt(d, bx0 + 14, 190, "T1 · ARHIVA SRI FOND 11408 (1991–1992)", FB(11.8), OXFORD)
    txt(d, bx0 + 14, 211, "13 volume declasificate (Vol. 1–13) · note județene", FR(11.0), INK2)
    txt(d, bx0 + 14, 230, "Sursă-mamă pentru dezinformare / radio (Vol. 4, 7)", FI(10.5), MUTED)

    # Arrow 1 -> 2
    ax = bx0 + 108
    arrow_v(d, ax, 254, 326, BURG, 3.0)
    rect(d, ax + 12, 266, bx1 + 38, 314, fill=BURG_SOFT, outline=BURG, width=1.0, radius=4)
    txt(d, ax + 20, 274, "1.201 cuvinte copiate (44 pasaje · 748 7-grame)", FB(10.3), BURG)
    txt(d, ax + 20, 293, "1.067 cuv. Vol. 7 → P. VIII; caveat eliminat (Vol. 4)", FR(9.8), INK2)

    # Node 2: T2 SENAT
    rect(d, bx0, 328, bx1, 412, fill=WHITE, outline=INK, width=1.8, radius=6)
    txt(d, bx0 + 14, 340, "T2 · RAPORTUL SENATULUI (1994)", FB(12.2), INK)
    txt(d, bx0 + 14, 362, "9 părți + Opinii separate (~290.000 cuvinte)", FR(11.0), INK2)
    txt(d, bx0 + 14, 382, "Nod intermediar central · ordine proprie a 14 orașe (P. VII)", FI(10.5), MUTED)

    # Arrow 2 -> 3
    arrow_v(d, ax, 412, 496, BURG, 4.2)
    rect(d, ax + 12, 422, bx1 + 48, 486, fill=BURG_SOFT, outline=BURG, width=1.4, radius=4)
    txt(d, ax + 20, 430, "2.451 cuvinte copiate (104 pasaje · 1.692 7-grame)", FB(10.4), BURG)
    txt(d, ax + 20, 449, "Proză editorială necitită ca citat (P. I L234–235, Cluj, Craiova)", FR(9.7), INK2)
    txt(d, ax + 20, 466, "+ 4 inversiuni alfabetice identice pe 14 orașe (p_cond = 1/432)", FB(9.5), OXFORD)

    # Node 3: T3 PARCHET 2019
    rect(d, bx0, 498, bx1, 578, fill=PETROL_SOFT, outline=PETROL, width=1.8, radius=6)
    txt(d, bx0 + 14, 510, "T3 · RECHIZITORIUL PARCHETULUI MILITAR (2019)", FB(11.8), PETROL)
    txt(d, bx0 + 14, 532, "Dosar 11/P/2014 · citează formal Senatul doar de 4 ori", FR(11.0), INK2)
    txt(d, bx0 + 14, 552, "Copiere directă din T1 SRI: 0 pasaje ≥ 12 cuvinte", FB(10.5), FOREST)

    # Silo box on right of left panel: Tismăneanu 2006
    sx0, sx1 = bx1 + 56, split_x - 20
    rect(d, sx0, 178, sx1, 412, fill=STONE, outline=RULE_STRONG, width=1.4, radius=6)
    txt(d, (sx0+sx1)//2, 196, "T2 · RAPORTUL", FB(11.4), INK, anchor="ma")
    txt(d, (sx0+sx1)//2, 213, "TISMĂNEANU (2006)", FB(11.4), INK, anchor="ma")
    line(d, sx0 + 16, 234, sx1 - 16, 234, RULE, 1.0)
    txt(d, (sx0+sx1)//2, 248, "418.830 cuvinte", FMB(11.5), OXFORD, anchor="ma")
    txt(d, (sx0+sx1)//2, 274, "0", FD(36), BURG, anchor="ma")
    txt(d, (sx0+sx1)//2, 322, "cuvinte narative", FB(10.8), BURG, anchor="ma")
    txt(d, (sx0+sx1)//2, 338, "comune cu cele 41", FB(10.8), BURG, anchor="ma")
    txt(d, (sx0+sx1)//2, 354, "surse operaționale", FB(10.8), BURG, anchor="ma")
    txt(d, (sx0+sx1)//2, 382, "(doar art. 357 C.p. + 1 titlu)", FI(9.6), MUTED, anchor="ma")

    # Summary callout under Left Panel
    rect(d, lx, 602, split_x - 24, 694, fill=OCHRE_SOFT, outline=OCHRE, width=1.2, radius=5)
    txt(d, lx + 14, 613, "CONCLUZIE FILOGENETICĂ (p_cond = 1 / 432 = 0,00231 · BLOCURI ALFABETICE):", FB(10.6), OCHRE)
    txt(d, lx + 14, 634, "Senatul (1994) și Parchetul (2019) NU sunt două coroborări independente pe faptele", FR(11.0), INK)
    txt(d, lx + 14, 652, "din provincie: Rechizitoriul a moștenit scheletul redacțional al Raportului Senatorial,", FR(11.0), INK)
    txt(d, lx + 14, 670, "schimbând în același timp complet lista vinovaților (Spearman ρ = +0,040, dreapta).", FR(11.0), INK)

    # ---- RIGHT PANEL: Biological Selection of Defendants (HIP-022) ----
    rx = split_x + 28
    rw = W - M - rx
    txt(d, rx, 124, "B. Decuplarea actorilor: Senat 1994 vs. Parchet 2019 (HIP-022)", FSB(14.5), OXFORD)
    txt(d, rx, 146, "Pondere (%) din mențiunile nominale (N = 26 actori-cheie) · Spearman ρ = +0,040", FR(11.2), MUTED)

    # Legend
    rect(d, rx, 174, rx + 14, 186, fill=OXFORD)
    txt(d, rx + 20, 173, "Senat 1994 (N = 1.326)", FB(10.5), OXFORD)
    rect(d, rx + 185, 174, rx + 199, 186, fill=BURG)
    txt(d, rx + 205, 173, "Parchet Militar 2019 (N = 376, nominal)", FB(10.5), BURG)

    # Paired horizontal bars for top diagnostic actors
    # (label, senat_pct, parchet_pct, tag, tism_cnt)
    data = [
        ("Ion Iliescu *",           8.07, 35.11, "INCULPAT (viu)",     "Tism: 50"),
        ("Gelu Voican *",           2.87,  9.04, "INCULPAT (viu)",     "Tism: 0"),
        ("gl. Iosif Rus *",         0.98,  6.38, "INCULPAT (viu)",     "Tism: 0"),
        ("gl. Nicolae Militaru",    5.20, 10.11, "Clasat (deces '97)", "Tism: 0"),
        ("gl. Nicolae Eftimescu",   1.66,  5.05, "Clasat (deces '06)", "Tism: 0"),
        ("gl. Vasile Milea",       17.50,  5.32, "Clasat (deces '89)", "Tism: 0"),
        ("gl. Ștefan Gușă",        12.07,  0.53, "ABSENT dispozitiv",  "Tism: 0"),
        ("gl. Victor Stănculescu",  7.24,  0.00, "Mascat (...) '16",   "Tism: 1"),
        ("gl. Constantin Nuță",     6.26,  0.00, "Deces '89",          "Tism: 0"),
        ("lt.col. Aurel Dragomir",  2.79,  0.00, "Mascat (...)",       "Tism: 0"),
    ]
    bar_x0 = rx + 178
    bar_max_w = rw - 178 - 118
    max_pct = 38.0
    y = 204
    row_h = 37
    # Grid lines
    for tick in [0, 10, 20, 30]:
        gx = bar_x0 + int(bar_max_w * tick / max_pct)
        line(d, gx, 198, gx, y + len(data)*row_h - 6, RULE, 0.8)
        txt(d, gx, y + len(data)*row_h + 2, f"{tick}%", FMR(9.5), MUTED, anchor="ma")

    for name, sp, pp, tag, tism in data:
        is_ind = name.endswith("*")
        if is_ind:
            rect(d, rx - 4, y - 3, W - M, y + row_h - 6, fill=BURG_SOFT, radius=3)
        txt(d, rx + 2, y + 3, name.replace(" *", ""), FB(10.8) if is_ind else FR(10.8), BURG if is_ind else INK)
        txt(d, rx + 2, y + 18, tism, FMR(9.0), BURG if tism == "Tism: 0" else MUTED)
        w_s = max(2, int(bar_max_w * sp / max_pct))
        w_p = int(bar_max_w * pp / max_pct)
        rect(d, bar_x0, y + 2, bar_x0 + w_s, y + 13, fill=OXFORD)
        if w_p > 0:
            rect(d, bar_x0, y + 15, bar_x0 + max(2, w_p), y + 26, fill=BURG)
        else:
            txt(d, bar_x0 + 4, y + 15, "0,0%", FMR(9.0), MUTED)
        # Value labels
        txt(d, bar_x0 + w_s + 5, y + 1, f"{sp:.1f}%", FMR(9.0), OXFORD)
        if w_p > 0:
            txt(d, bar_x0 + max(2, w_p) + 5, y + 14, f"{pp:.1f}%", FMB(9.2), BURG)
        # Status tag on right
        txt(d, W - M - 4, y + 9, tag, FB(9.3) if is_ind else FR(9.3), BURG if is_ind else INK2, anchor="ra")
        y += row_h

    # KPI summary strip bottom right
    ky0, ky1 = 602, 694
    rect(d, rx, ky0, rx + 200, ky1, fill=BURG_SOFT, outline=BURG, width=1.2, radius=5)
    txt(d, rx + 100, ky0 + 12, "CEI 3 INCULPAȚI VII", FB(9.8), BURG, anchor="ma")
    txt(d, rx + 100, ky0 + 30, "11,9% → 50,5%", FMB(16.0), BURG, anchor="ma")
    txt(d, rx + 100, ky0 + 57, "salt descriptiv 4,24×", FMR(9.8), INK2, anchor="ma")
    txt(d, rx + 100, ky0 + 72, "(3 vii inculpați vs. 6 morți)", FI(9.3), MUTED, anchor="ma")

    rect(d, rx + 212, ky0, rx + 412, ky1, fill=OXFORD_SOFT, outline=OXFORD, width=1.2, radius=5)
    txt(d, rx + 312, ky0 + 12, "CORELAȚIE RANGURI", FB(9.8), OXFORD, anchor="ma")
    txt(d, rx + 312, ky0 + 30, "ρ = +0,040", FMB(17.0), OXFORD, anchor="ma")
    txt(d, rx + 312, ky0 + 57, "fără 7 GDPR: ρ = +0,167", FMR(9.5), INK2, anchor="ma")
    txt(d, rx + 312, ky0 + 72, "(N=26 · nemascați N=19)", FI(9.3), MUTED, anchor="ma")

    rect(d, rx + 424, ky0, W - M, ky1, fill=STONE, outline=RULE_STRONG, width=1.2, radius=5)
    txt(d, (rx + 424 + W - M)//2, ky0 + 12, "UNGHI MORT TISMĂNEANU", FB(9.5), INK, anchor="ma")
    txt(d, (rx + 424 + W - M)//2, ky0 + 30, "13 / 23 = 0×", FMB(16.0), BURG, anchor="ma")
    txt(d, (rx + 424 + W - M)//2, ky0 + 57, "comandanți militari", FR(9.8), INK2, anchor="ma")
    txt(d, (rx + 424 + W - M)//2, ky0 + 72, "absenți din OFF-2006", FI(9.5), MUTED, anchor="ma")

    footer(d, W, H, "Surse: 42 documente publice (1.221.222 token-uri): SRI Fond 11408 (Vol. 1–13), OFF-1994 (Senat), OFF-2006 (Tismăneanu), OFF-2019 (Rechizitoriu 11/P/2014), CEDO.")
    save_plate(im, "fig10_arbore_copiere_si_selectie_biologica.png")


# ==============================================================================
# PLATE A2: Asincronia 29-58h & Întuneric (Test B) + Balistică (Test C) + Orbire (HIP-023)
# ==============================================================================
def make_fig11():
    W, H = 1440, 790
    im = Image.new("RGB", (W*S, H*S), PAPER)
    d = ImageDraw.Draw(im)

    header(
        d, W,
        "FIGURA 9 · PILONUL III · IPOTEZELE IX–XI (HIP-028, HIP-029 & HIP-023)",
        "Infirmarea „Orei H” coordonate, 14.617 cartușe/mort și falsificarea ecranelor Guvernului",
        "Analiză crono-spațială pe 14 orașe (22–24 dec.), audit balistic național (12,6 mil. cartușe) și dubla contabilitate energetică T0 (SRI Vol. 9)"
    )

    split_x = 800
    line(d, split_x, 122, split_x, H - 50, RULE, 1.0)

    # ---- LEFT PANEL: 13 exact-hour cities onset timeline (22 Dec 10:00 -> 23 Dec 20:00 + Caransebeș inset) ----
    lx = M
    txt(d, lx, 124, "A. Ora primului foc terestru de Faza 2 (N = 14 orașe · Test B)", FSB(14.2), OXFORD)
    txt(d, lx, 146, "13 / 14 după apus (p_2s = 0,0237; N=12: p_1s = 0,031) · distanță Buc. ρ = −0,175 (zero undă)", FR(10.6), MUTED)

    # Timeline x-axis: hours since 22 Dec 00:00, from 11.0 (22 Dec 11:00) to 43.0 (23 Dec 19:00)
    px0, px1 = lx + 128, split_x - 32
    py0, py1 = 186, 610
    h_min, h_max = 11.0, 43.0

    def hx(h):
        return px0 + (px1 - px0) * (h - h_min) / (h_max - h_min)

    # Shade darkness windows: Night 1 (22 Dec 16:45 = 16.75 to 23 Dec 07:50 = 31.83) and Night 2 (23 Dec 16:45 = 40.75 to 43.0)
    rect(d, hx(16.75), py0, hx(31.83), py1, fill=NIGHT_BG)
    rect(d, hx(40.75), py0, px1, py1, fill=NIGHT_BG)
    txt(d, (hx(16.75)+hx(31.83))/2, py0 + 6, "NOAPTEA 22 / 23 DEC. (întuneric solstițiu: 16:45–07:50)", FB(9.6), OXFORD, anchor="ma")
    txt(d, hx(13.8), py0 + 6, "ZI 22 DEC.", FB(9.0), OCHRE, anchor="ma")
    txt(d, hx(36.2), py0 + 6, "ZI 23 DEC.", FB(9.0), OCHRE, anchor="ma")
    txt(d, (hx(40.75)+px1)/2, py0 + 6, "SEARA", FB(8.8), OXFORD, anchor="ma")

    # Vertical reference markers
    dashed_v(d, hx(12.13), py0 + 24, py1, MUTED, 1.1)
    txt(d, hx(12.13) + 3, py1 - 14, "Fuga 12:08", FI(8.8), MUTED)

    dashed_v(d, hx(18.50), py0 + 24, py1, OXFORD, 1.3)
    dashed_v(d, hx(20.50), py0 + 24, py1, BURG, 1.5)
    txt(d, hx(20.50) + 4, py0 + 24, "Val alarme TVR (20:30)", FB(9.5), BURG)

    # X-axis ticks
    ticks = [(12, "12:00"), (16, "16:00"), (20, "20:00"), (24, "00:00\n23 dec"), (28, "04:00"), (32, "08:00"), (36, "12:00"), (40, "16:00")]
    line(d, px0, py1, px1, py1, INK, 1.2)
    for th, tlab in ticks:
        xx = hx(th)
        line(d, xx, py1, xx, py1 + 5, INK, 1.0)
        for j, part in enumerate(tlab.split("\n")):
            txt(d, xx, py1 + 8 + j*12, part, FMR(9.2), INK2, anchor="ma")

    # Plot 12 cities on 11..43h scale (plus Constanța interval + Caransebeș note)
    cities = [
        ("Sibiu (215 km)",       12.25, "12:15 · excepție diurnă",               OCHRE, False),
        ("Hunedoara (293 km)",   18.00, "18:00 · ținte + foc terestru",          OXFORD, True),
        ("Timișoara (409 km)",   18.25, "~18:15 · la lăsarea întunericului",     OXFORD, True),
        ("București (0 km)",     18.50, "18:30 · Piața Palatului (+30m MApN)",   OXFORD, True),
        ("Buzău (98 km)",        19.00, "19:00 · UM 02233 Crâng",                OXFORD, True),
        ("Reșița (343 km)",      22.00, "22:00 · garnizoană",                    BURG, True),
        ("Arad (421 km)",        23.00, "23:00 · 1 cartuș cpt. Memetea → 24:00", BURG, True),
        ("Constanța (203 km)",   23.50, "noaptea 22/23 · tir naval + Eforie",    BURG, True),
        ("Târgoviște (75 km)",   24.25, "00:15 · UM 01417",                      BURG, True),
        ("Turda (299 km)",       26.00, "02:00 · ceață densă UM 01291",          BURG, True),
        ("Brașov (141 km)",      26.50, "02:30 · Dacia albă / I.E. → 03:00",     BURG, True),
        ("Craiova (183 km)",     29.50, "05:30 · după seara de zvonuri",         BURG, True),
        ("Brăila (173 km)",      41.00, "17:00 (23 dec., +22,5h!)",              BURG, True),
    ]
    ry = py0 + 44
    step_y = 28.5
    for cname, hr, note, col, is_dark in cities:
        line(d, px0, ry, px1, ry, RULE, 0.5)
        txt(d, lx + 2, ry - 6, cname, FB(10.0) if "București" in cname or "Arad" in cname or "Brașov" in cname or "Brăila" in cname else FR(10.0), INK)
        cx = hx(hr)
        if cname.startswith("Constanța"):
            # Interval bar for night 22/23
            rect(d, hx(21.5), ry - 4, hx(26.0), ry + 4, fill=BURG_SOFT, outline=BURG, width=1.2, radius=3)
            txt(d, hx(26.0) + 6, ry - 6, note, FR(9.3), INK2)
        else:
            r = 5.5
            d.ellipse([(cx-r)*S, (ry-r)*S, (cx+r)*S, (ry+r)*S], fill=col, outline=WHITE, width=sc(1.2))
            if hr > 34:
                txt(d, cx - 9, ry - 6, note, FB(9.5), col, anchor="ra")
            else:
                txt(d, cx + 9, ry - 6, note, FB(9.4) if "Memetea" in note or "Dacia" in note else FR(9.4), col if ("Memetea" in note or "Dacia" in note or "diurnă" in note) else INK2)
        ry += step_y

    # Bottom annotation box under timeline
    rect(d, lx, 646, split_x - 30, 730, fill=STONE, outline=RULE_STRONG, width=1.2, radius=5)
    txt(d, lx + 14, 656, "DISPERSIE TOTALĂ: 28,75 ORE (57,75 ORE CU CARANSEBEȘ, 24/25 DEC.) · MEDIANĂ: 22 DEC. 23:00 (IQR = 8h)", FB(10.2), OXFORD)
    txt(d, lx + 14, 676, "Controale negative provinciale fără atacuri teroriste F2: Cluj-Napoca (0 morți), Târgu-Mureș (fără acțiuni teroriste), Lugoj.", FR(10.3), INK2)
    txt(d, lx + 14, 695, "Concluzie: absența simultaneității infirmă „Ora H”; efect conjugat întuneric (92,9%) + alarme TVR + scântei locale.", FB(10.2), BURG)

    # ---- RIGHT PANEL TOP: Ballistic Signature (Test C) ----
    rx = split_x + 26
    rw = W - M - rx
    txt(d, rx, 124, "B. Semnătura balistică fără adversar organizat (HIP-029)", FSB(13.6), OXFORD)
    txt(d, rx, 146, "Consum oficial de muniție vs. rata de conversie a „teroriștilor”", FR(11.0), MUTED)

    # 3 big KPI cards top right
    cw = (rw - 20) // 3
    cards = [
        ("MUNIȚIE TRASĂ", "12,6 mil.", "cartușe + 53 rachete AA\n+ 78 ieșiri aviație/elic.", OXFORD, OXFORD_SOFT),
        ("CARTUȘE / MORT F2", "14.617", "Otopeni: ~10.417 / mort\nBrașov: 4.535 / mort", BURG, BURG_SOFT),
        ("TERORIȘTI DOVEDIȚI", "0 / >1.000", "arestați (0,00% conversie)\n0 simulatoare fizice (T3)", FOREST, FOREST_SOFT),
    ]
    for idx, (k, val, sub, col, bg) in enumerate(cards):
        cx0 = rx + idx * (cw + 10)
        rect(d, cx0, 174, cx0 + cw, 276, fill=bg, outline=col, width=1.4, radius=5)
        txt(d, cx0 + cw/2, 184, k, FB(9.6), col, anchor="ma")
        txt(d, cx0 + cw/2, 204, val, FMB(19.5), col, anchor="ma")
        for j, sl in enumerate(sub.split("\n")):
            txt(d, cx0 + cw/2, 238 + j*15, sl, FR(9.5), INK2, anchor="ma")

    # Stacked horizontal share bar for Brașov ammo (87.6% MApN | 12.1% GP | 0.35% MI)
    txt(d, rx, 294, "Structura focului la Brașov (308.352 cartușe, 68 morți F2 · CEDO & P. VII):", FB(10.6), INK)
    bx0, bx1, by0, by1 = rx, W - M, 316, 344
    bw = bx1 - bx0
    w_mapn = int(bw * 0.876)
    w_gp   = int(bw * 0.1205)
    rect(d, bx0, by0, bx0 + w_mapn, by1, fill=OXFORD)
    rect(d, bx0 + w_mapn, by0, bx0 + w_mapn + w_gp, by1, fill=OCHRE)
    rect(d, bx0 + w_mapn + w_gp, by0, bx1, by1, fill=BURG)
    txt(d, bx0 + w_mapn/2, by0 + 8, "MApN: 270.000 cartușe (87,6%)", FB(10.5), WHITE, anchor="ma")
    txt(d, bx0 + w_mapn + w_gp/2, by0 + 8, "GP 12%", FB(9.2), WHITE, anchor="ma")
    txt(d, bx1, by1 + 6, "MI / Securitate: 1.079 cartușe (0,35%) · Control Cluj GP: 6 / 40.940 (0,015%) → 0 morți", FR(9.8), BURG, anchor="ra")

    # Divider between Right Top and Right Bottom
    line(d, rx, 384, W - M, 384, RULE_STRONG, 1.2)

    # ---- RIGHT PANEL BOTTOM: Cybernetic Self-Blinding (HIP-023) ----
    txt(d, rx, 398, "C. Orbirea cibernetică a dictaturii (1–19 dec. · HIP-023)", FSB(14.2), OXFORD)
    txt(d, rx, 420, "SRI Vol. 9 (T0, P67–69): falsificarea live a ecranelor video din cabinetele Guvernului", FR(10.8), MUTED)

    # Grouped bar comparison on 4 Dec 1989 (MW): Coal (Planned 4250, Reported 3610, Actual 2830) & Hydro unapproved (Reported 0, Actual 550)
    gy0 = 456
    gb_x0 = rx + 124
    gb_w = rw - 124 - 165
    max_mw = 4500.0

    rows_e = [
        ("Cărbune (4 dec.)", [
            ("Programat (Decret)", 4250, WARM_BAR),
            ("Raportat Guvern + ecrane", 3610, BURG),
            ("Producție REALĂ", 2830, OXFORD),
        ]),
        ("Hidro supra-uzinat", [
            ("Raportat la Guvern", 0, BURG),
            ("Real (Lotru/Vidraru/etc.)", 550, PETROL),
        ]),
    ]
    cy = gy0
    for grp_lbl, bars in rows_e:
        txt(d, rx, cy + 10, grp_lbl, FB(10.5), INK)
        for blbl, val, col in bars:
            w_b = int(gb_w * val / max_mw)
            if w_b > 0:
                rect(d, gb_x0, cy, gb_x0 + w_b, cy + 16, fill=col)
                txt(d, gb_x0 + w_b + 6, cy + 1, f"{val:,} MW · {blbl}".replace(",", "."), FB(9.6) if col in (BURG, OXFORD, PETROL) else FR(9.6), col if col != WARM_BAR else INK2)
            else:
                rect(d, gb_x0, cy, gb_x0 + 4, cy + 16, fill=col)
                txt(d, gb_x0 + 10, cy + 1, f"0 MW (OMIS TOTAL) · {blbl}", FB(9.8), BURG)
            cy += 21
        cy += 10

    # Highlight +780 MW phantom coal callout + 3 countdown badges
    rect(d, rx, 600, W - M, 636, fill=BURG_SOFT, outline=BURG, width=1.1, radius=4)
    txt(d, rx + 12, 609, "+780 MW cărbune FICTIV afișat live pe ecranele Guvernului · −550 MW hidro ASCUNS (Vol. 9 L2750–2771)", FB(10.1), BURG)

    # 3 physical countdown badges
    b3_w = (rw - 20) // 3
    badges = [
        ("EPUIZARE HIDRO", "70 → 50 zile", "−200 mil. m³ apă în 10 zile\n(+1.200 MW pe 12 dec.)", PETROL, PETROL_SOFT),
        ("TERMOC. BRAZI", "35 ore rămase", "pe 12 dec. 1989 (Ploiești)\n135.000 t păcură rezervă arse", BURG, BURG_SOFT),
        ("INDUSTRIE & ARHIVE", "651 uzine / p=0,48", "651 fabrici oprite (T0)\nArdere arhive F2: p=0,48", OCHRE, OCHRE_SOFT),
    ]
    for idx, (k, val, sub, col, bg) in enumerate(badges):
        bx = rx + idx * (b3_w + 10)
        rect(d, bx, 646, bx + b3_w, 730, fill=bg, outline=col, width=1.2, radius=5)
        txt(d, bx + b3_w/2, 654, k, FB(9.4), col, anchor="ma")
        txt(d, bx + b3_w/2, 672, val, FMB(13.5), col, anchor="ma")
        for j, sl in enumerate(sub.split("\n")):
            txt(d, bx + b3_w/2, 696 + j*13, sl, FR(9.1), INK2, anchor="ma")

    footer(d, W, H, "Surse: OFF-1994 Partea III–VII & Opinii separate, OFF-2019 (L2535–2540, L4481–4538), DOS-2011 CEDO, PRM-1989-sri-fond-11408-vol9 (P67–73, P128) & vol11.")
    save_plate(im, "fig11_asincronie_intuneric_balistica_si_colaps.png")


if __name__ == "__main__":
    make_fig10()
    make_fig11()
