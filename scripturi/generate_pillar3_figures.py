#!/usr/bin/env python3
"""Generate 5 publication-grade 300 DPI editorial plates (2x Lanczos supersampling, #FAF9F6 paper)
for Working Paper v3.2 (Partea I — Auditul surselor · Partea a II-a — Violența după 22 decembrie · Anexe):
  - FIGURA 1  -> fig10_arbore_copiere_hip027.png          (Partea I · Auditul surselor · HIP-027)
  - FIGURA 4  -> fig11_selectie_biologica_hip022.png      (Partea I · Auditul surselor · HIP-022)
  - FIGURA 12 -> fig12_asincronie_intuneric_hip028.png    (Anexa B · Cronologie descriptivă · HIP-028)
  - FIGURA 9  -> fig13_semnatura_balistica_hip029.png     (Partea a II-a · HIP-029)
  - FIGURA 10 -> fig14_orbire_cibernetica_hip023.png      (Partea a II-a · HIP-023 + Anexa A · HIP-024)
(Celelalte 9 planșe -> scripturi/generate_macro_figures.py)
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

def arrow_v(d, x, y0, y1, color=OXFORD, width=2.4):
    line(d, x, y0, x, y1 - 7, color, width)
    pts = [(x*S, y1*S), ((x-5.5)*S, (y1-10)*S), ((x+5.5)*S, (y1-10)*S)]
    d.polygon(pts, fill=color)

def save_plate(im, name):
    final = im.resize((im.width // S, im.height // S), Image.Resampling.LANCZOS)
    p1 = OUT_PUB / name
    final.save(p1, dpi=(300, 300), optimize=True)
    print(f"Saved {name}: {final.size} ({p1.stat().st_size:,} bytes)")

def header(d, W, kicker, title, subtitle):
    line(d, M, 24, W - M, 24, INK, 2.2)
    txt(d, M, 34, kicker, FB(11.5), PETROL)
    txt(d, M, 54, title, FD(21.5), INK)
    txt(d, M, 84, subtitle, FR(12.0), INK2)
    line(d, M, 108, W - M, 108, RULE, 1.0)

def footer(d, W, H, note):
    line(d, M, H - 36, W - M, H - 36, RULE, 1.0)
    txt(d, M, H - 24, note, FI(10.0), MUTED)
    txt(d, W - M, H - 24, "Decembrie 1989 · Open Data · Working Paper v3.2", FMR(9.5), MUTED, anchor="ra")


# ==============================================================================
# FIGURA 1 — Partea I · Auditul surselor (HIP-027): Arborele copierii ascunse
# ==============================================================================
def make_fig8_hip027():
    W, H = 1440, 680
    im = Image.new("RGB", (W*S, H*S), PAPER)
    d = ImageDraw.Draw(im)

    header(
        d, W,
        "FIGURA 1  ·  PARTEA I  ·  AUDITUL SURSELOR  ·  HIP-027",
        "„Arborele copierii ascunse” între cele 4 mari arhive oficiale ale statului",
        "7-gram text-reuse fingerprinting pe 38 de texte (1.185.296 token-uri) și probabilitatea condiționată a celor 4 inversiuni alfabetice"
    )

    split_x = 800
    line(d, split_x, 122, split_x, H - 48, RULE, 1.0)

    # LEFT: Phylogenetic pipeline SRI -> Senat -> Parchet
    lx = M
    txt(d, lx, 124, "A. Filiația liniară SRI – Senat – Parchet 2019 (pasaje de min. 12 cuv.)", FSB(14.0), OXFORD)
    bx0, bx1 = lx, 756
    ax = lx + 128

    rect(d, bx0, 160, bx1, 236, fill=OXFORD_SOFT, outline=OXFORD, width=1.6, radius=6)
    txt(d, bx0 + 18, 172, "T1 · ARHIVA SRI FOND 11408 (1991–1992)", FB(12.4), OXFORD)
    txt(d, bx0 + 18, 194, "13 volume declasificate (Vol. 1–13 · 310.090 cuvinte) · note județene și sinteze informative", FR(11.2), INK2)
    txt(d, bx0 + 18, 213, "Sursă-mamă pentru episoadele de dezinformare / radio (Vol. 4 Caraș-Severin, Vol. 7 Prahova)", FI(10.6), MUTED)

    arrow_v(d, ax, 236, 314, BURG, 3.2)
    rect(d, ax + 18, 248, bx1, 302, fill=BURG_SOFT, outline=BURG, width=1.2, radius=5)
    txt(d, ax + 30, 257, "1.201 cuvinte copiate verbatim (44 pasaje · 748 7-grame comune)", FB(11.2), BURG)
    txt(d, ax + 30, 277, "1.067 cuv. din SRI Vol. 7 → Senat Partea VIII (L71–100); un pasaj comun cu Vol. 4 (L106)", FR(10.4), INK2)

    rect(d, bx0, 316, bx1, 396, fill=WHITE, outline=INK, width=1.9, radius=6)
    txt(d, bx0 + 18, 328, "T2 · RAPORTUL COMISIEI SENATORIALE (1994)", FB(12.6), INK)
    txt(d, bx0 + 18, 351, "9 părți + Opinii separate (~290.000 cuvinte) — nod intermediar central al canonului oficial", FR(11.2), INK2)
    txt(d, bx0 + 18, 371, "Stabilește ordinea cvasi-alfabetică a celor 14 orașe provinciale cu 4 inversiuni distincte (Partea VII)", FI(10.6), MUTED)

    arrow_v(d, ax, 396, 488, BURG, 4.4)
    rect(d, ax + 18, 408, bx1, 476, fill=BURG_SOFT, outline=BURG, width=1.5, radius=5)
    txt(d, ax + 30, 417, "2.451 cuvinte copiate verbatim (104 pasaje · 1.692 7-grame comune)", FB(11.4), BURG)
    txt(d, ax + 30, 437, "Proză editorială preluată fără ghilimele și fără citare (P. I L234–235, P. V Cluj, P. VII Craiova)", FR(10.4), INK2)
    txt(d, ax + 30, 455, "+ exact aceleași 4 inversiuni non-alfabetice pe 14 orașe provinciale (p_cond = 1 / 432 = 0,00231)", FB(10.2), OXFORD)

    rect(d, bx0, 490, bx1, 574, fill=PETROL_SOFT, outline=PETROL, width=1.9, radius=6)
    txt(d, bx0 + 18, 502, "T3 · RECHIZITORIUL PARCHETULUI MILITAR 11/P/2014 (2019)", FB(12.4), PETROL)
    txt(d, bx0 + 18, 525, "Citează formal Senatul doar de 4 ori (L189, L665, L691, L1027), dar moștenește scheletul provincial", FR(11.2), INK2)
    txt(d, bx0 + 18, 545, "Copiere directă T1 SRI → T3 Parchet 2019: 0 pasaje ≥ 12 cuvinte (filiație filtrată prin Senat 1994)", FB(10.8), FOREST)

    rect(d, bx0, 584, bx1, 636, fill=OCHRE_SOFT, outline=OCHRE, width=1.1, radius=4)
    txt(d, bx0 + 14, 592, "Alternativă testabilă: descendență comună din Sinteza Parchetelor Militare (1990–1994) — tot fără independență.", FI(10.3), INK)
    txt(d, bx0 + 14, 611, "Concluziile care se sprijină doar pe acest lanț nu au trei confirmări independente.", FB(10.3), OCHRE)

    # RIGHT TOP: Tismăneanu 2006 isolated silo
    rx = split_x + 28
    rw = W - M - rx
    txt(d, rx, 124, "B. Silozul izolat Tismăneanu & Cele 4 inversiuni", FSB(14.0), OXFORD)

    rect(d, rx, 160, W - M, 314, fill=STONE, outline=RULE_STRONG, width=1.5, radius=6)
    txt(d, rx + 20, 174, "T3 · RAPORTUL COMISIEI PREZIDENȚIALE TISMĂNEANU (2006)", FB(11.6), INK)
    txt(d, rx + 20, 195, "418.830 cuvinte (cel mai mare document din corpus)", FR(10.8), OXFORD)
    line(d, rx + 20, 218, W - M - 20, 218, RULE, 1.0)
    txt(d, rx + 24, 232, "1", FD(42), BURG)
    txt(d, rx + 76, 234, "pasaj ≥ 12 cuvinte comun cu restul corpusului", FB(11.8), BURG)
    txt(d, rx + 76, 256, "19 cuvinte: definiția genocidului (art. 357 C.p.) · 84 de 7-grame unice comune (deduplicate).", FR(10.3), INK2)
    txt(d, rx + 76, 276, "Reconstituire istorico-politică practic decuplată de arhivele militare/judiciare.", FI(10.1), MUTED)

    # RIGHT BOTTOM: Conditional block-alphabetical probability diagram (p_cond = 1/432)
    rect(d, rx, 332, W - M, 632, fill=WHITE, outline=OXFORD, width=1.5, radius=6)
    txt(d, rx + 20, 346, "Amprenta filogenetică condiționată pe blocuri alfabetice (OFF-1994 P. VII × OFF-2019)", FB(11.4), OXFORD)
    txt(d, rx + 20, 366, "Model nul uniform (1/14!) respins ca nerealist; probabilitate condiționată exactă pe 4 blocuri:", FR(10.3), MUTED)

    blocks = [
        ("Blocul B  (3! = 6)",   "Brăila → Buzău → Brașov",               "Buzău înainte de Brașov"),
        ("Blocul C  (3! = 6)",   "Constanța → Caransebeș → Craiova",      "Constanța înainte de Caransebeș"),
        ("Blocul H/L (2! = 2)",  "Lugoj → Hunedoara",                     "Lugoj înainte de Hunedoara"),
        ("Blocul T  (3! = 6)",   "Turda → Târgu-Mureș → Târgoviște",      "Turda înainte de Tg.-Mureș / Târgoviște"),
    ]
    by = 394
    for bl, seq, inv in blocks:
        rect(d, rx + 18, by, W - M - 18, by + 40, fill=STONE, outline=RULE, width=0.8, radius=4)
        txt(d, rx + 28, by + 6, bl, FMB(10.0), OXFORD)
        txt(d, rx + 188, by + 6, seq, FB(10.5), BURG)
        txt(d, rx + 188, by + 22, f"inversiune clonată identic: {inv}", FI(9.6), INK2)
        by += 46

    rect(d, rx + 18, 582, W - M - 18, 620, fill=OXFORD_SOFT, outline=OXFORD, width=1.1, radius=4)
    txt(d, (rx + W - M)//2, 594, "p_cond = 1 / (3! × 3! × 2! × 3!) = 1 / 432 = 0,00231  (1 / 864 cu bloc A liber)", FMB(9.4), OXFORD, anchor="ma")

    footer(d, W, H, "Surse: 38 de texte (1.185.296 token-uri): SRI Fond 11408 (Vol. 1–13), OFF-1994 (Senat), OFF-2006 (Tismăneanu), OFF-2019 (Rechizitoriu 11/P/2014). Script: analyze_pillar2_pillar3.py.")
    save_plate(im, "fig10_arbore_copiere_hip027.png")


# ==============================================================================
# FIGURA 4 — Partea I · Auditul surselor (HIP-022): Selecția biologică & GDPR
# ==============================================================================
def make_fig9_hip022():
    W, H = 1440, 680
    im = Image.new("RGB", (W*S, H*S), PAPER)
    d = ImageDraw.Draw(im)

    header(
        d, W,
        "FIGURA 4  ·  PARTEA I  ·  AUDITUL SURSELOR  ·  HIP-022",
        "Mențiunile actorilor-cheie (1994–2019): inculpații în viață în 2019, anonimizarea și tăcerile raportului din 2006",
        "Pondere (%) din mențiunile nominale pe N = 26 actori-cheie în Senat 1994 (N = 1.326), Parchet 2019 (N = 375) și Raportul Tismăneanu (2006)"
    )

    split_x = 960
    line(d, split_x, 122, split_x, H - 48, RULE, 1.0)

    # LEFT: Wide paired horizontal bar chart
    lx = M
    txt(d, lx, 124, "A. Decuplarea profilului actorilor-cheie: Senat 1994 vs. Parchet Militar 2019", FSB(14.0), OXFORD)
    rect(d, lx, 154, lx + 16, 166, fill=OXFORD)
    txt(d, lx + 22, 152, "Senat 1994 (N = 1.326 mențiuni)", FB(10.8), OXFORD)
    rect(d, lx + 275, 154, lx + 291, 166, fill=BURG)
    txt(d, lx + 297, 152, "Parchet Militar 2019 (N = 375 nominale)", FB(10.8), BURG)
    rect(d, lx + 595, 154, lx + 611, 166, fill=BURG_SOFT, outline=BURG, width=1.0)
    txt(d, lx + 617, 152, "Cei 3 inculpați trimiși în judecată (în viață în 2019)", FB(10.4), BURG)

    # (nume, mențiuni Senat 1994 / 1.326, mențiuni Parchet 2019 / 375 — identic cu analyze_pillar2_pillar3.py)
    data_counts = [
        ("Ion Iliescu *",           107, 132, "INCULPAT 2019",      "OFF-2006: 50×"),
        ("Gelu Voican *",            38,  34, "INCULPAT 2019",      "OFF-2006: 0×"),
        ("gl. Iosif Rus *",          13,  24, "INCULPAT 2019",      "OFF-2006: 0×"),
        ("gl. Nicolae Militaru",     69,  38, "Clasat · deces '97",  "OFF-2006: 0×"),
        ("gl. Nicolae Eftimescu",    22,  19, "Clasat · deces '06",  "OFF-2006: 0×"),
        ("gl. Vasile Milea",        232,  20, "Clasat · deces '89",  "OFF-2006: 0×"),
        ("gl. Ștefan Gușă",         160,   2, "ABSENT dispozitiv",   "OFF-2006: 0×"),
        ("gl. Victor Stănculescu",   96,   0, "Mascat (...) · '16",  "OFF-2006: 1×"),
        ("gl. Constantin Nuță",      83,   0, "Deces 23 dec. '89",   "OFF-2006: 0×"),
        ("lt.col. Aurel Dragomir",   37,   0, "Mascat (...)",        "OFF-2006: 0×"),
    ]
    data = [(n, 100.0 * s / 1326, 100.0 * p / 375, t, ti) for n, s, p, t, ti in data_counts]
    bar_x0 = lx + 215
    bar_max_w = split_x - 28 - bar_x0 - 150
    max_pct = 38.0
    y = 186
    row_h = 42

    for tick in [0, 5, 10, 15, 20, 25, 30, 35]:
        gx = bar_x0 + int(bar_max_w * tick / max_pct)
        line(d, gx, 180, gx, y + len(data)*row_h - 6, RULE, 0.8)
        txt(d, gx, y + len(data)*row_h + 4, f"{tick}%", FMR(9.6), MUTED, anchor="ma")

    for name, sp, pp, tag, tism in data:
        is_ind = name.endswith("*")
        if is_ind:
            rect(d, lx - 4, y - 3, split_x - 22, y + row_h - 7, fill=BURG_SOFT, radius=4)
        txt(d, lx + 4, y + 3, name.replace(" *", ""), FB(11.4) if is_ind else FR(11.4), BURG if is_ind else INK)
        txt(d, lx + 4, y + 20, tism, FMR(9.2), BURG if "0×" in tism else MUTED)
        w_s = max(2, int(bar_max_w * sp / max_pct))
        w_p = int(bar_max_w * pp / max_pct)
        rect(d, bar_x0, y + 3, bar_x0 + w_s, y + 15, fill=OXFORD)
        if w_p > 0:
            rect(d, bar_x0, y + 17, bar_x0 + max(2, w_p), y + 29, fill=BURG)
        else:
            txt(d, bar_x0 + 4, y + 17, "0,0% (nominal)", FMR(9.2), MUTED)
        txt(d, bar_x0 + w_s + 6, y + 2, f"{sp:.1f}%".replace(".", ","), FMR(9.6), OXFORD)
        if w_p > 0:
            txt(d, bar_x0 + max(2, w_p) + 6, y + 16, f"{pp:.1f}%".replace(".", ","), FMB(9.8), BURG)
        txt(d, split_x - 28, y + 11, tag, FB(9.8) if is_ind else FR(9.8), BURG if is_ind else INK2, anchor="ra")
        y += row_h

    # RIGHT: 4 Stacked Diagnostic KPI Cards
    rx = split_x + 24
    rw = W - M - rx
    txt(d, rx, 124, "B. Diagnostic statistic & GDPR", FSB(14.0), OXFORD)

    cards = [
        ("CONCENTRARE PE CEI 3 INCULPAȚI (ÎN VIAȚĂ ÎN 2019)", "11,9% → 50,7%", "Senat 158 / 1.326 → Parchet 190 / 375: salt descriptiv 4,25×\n(fără χ² din cauza autocorelării mențiunilor).\n6 din 9 decidenți reținuți cu fapte erau deja decedați.", BURG, BURG_SOFT),
        ("DECUPLARE & SENSIBILITATE GDPR", "ρ = +0,075  /  +0,167", "Spearman pe toți N = 26 actori: ρ = +0,075\nExcluzând cei 7 mascați GDPR (N = 19): ρ = +0,167\nDoar nemascați cu mențiuni > 0 (N = 14): ρ = +0,462", OXFORD, OXFORD_SOFT),
        ("UNGHI MORT MILITAR · TISMĂNEANU (T3)", "16 / 26 = 0×", "Milea, Gușă, Militaru, Eftimescu, Hortopan, Chițac, Rus,\nVoican, cmd. USLA, Nuță, Dragomir ș.a. absenți din OFF-2006.\nMandatul comisiei: dictatura 1945–1989 (absență parțial așteptată).", OCHRE, OCHRE_SOFT),
        ("ANONIMIZARE ASIMETRICĂ CMS", "4 numiți · 5 mascați", "Gl. Mircea Mocanu: mascat la L3309, dar în clar la L5534.\nGl. Ștefan Gușă (160× Senat): absent din dispozitiv.", PETROL, PETROL_SOFT),
    ]
    cy = 156
    ch = 114
    for k, val, desc, col, bg in cards:
        rect(d, rx, cy, W - M, cy + ch, fill=bg, outline=col, width=1.3, radius=6)
        txt(d, rx + 16, cy + 10, k, FB(9.8), col)
        txt(d, rx + 16, cy + 27, val, FMB(18.5), col)
        for j, dl in enumerate(desc.split("\n")):
            txt(d, rx + 16, cy + 58 + j*16, dl, FR(9.6), INK2)
        cy += ch + 8

    footer(d, W, H, "Surse: OFF-1994 (Senat, 10 fișiere), OFF-2019 (Rechizitoriu 11/P/2014, L3301–3315 & dispozitiv L5462–5558), OFF-2006 (Tismăneanu + Anexa Biografică). Script: analyze_pillar2_pillar3.py.")
    save_plate(im, "fig11_selectie_biologica_hip022.png")


# ==============================================================================
# FIGURA 12 — Anexa B · Cronologie descriptivă (HIP-028): Asincronia debutului focului
# ==============================================================================
def make_fig10_hip028():
    W, H = 1440, 690
    im = Image.new("RGB", (W*S, H*S), PAPER)
    d = ImageDraw.Draw(im)

    header(
        d, W,
        "FIGURA 12  ·  ANEXA B  ·  CRONOLOGIE DESCRIPTIVĂ  ·  HIP-028",
        "Asincronia debutului focului terestru (22–23 dec. 1989): dispersie de 28,75 ore",
        "Ora primului foc terestru de Faza 2 în orașele cu datare documentată · 12 din 13 orașe datate: debut după apus (descriptiv) · Buzău nedatat"
    )

    split_x = 1005
    line(d, split_x, 122, split_x, H - 48, RULE, 1.0)

    lx = M
    px0, px1 = lx + 148, split_x - 28
    py0, py1 = 142, 594
    h_min, h_max = 11.0, 43.5

    def hx(h):
        return px0 + (px1 - px0) * (h - h_min) / (h_max - h_min)

    # Shaded night windows (solstice 16:45 - 07:50)
    rect(d, hx(16.75), py0, hx(31.83), py1, fill=NIGHT_BG)
    rect(d, hx(40.75), py0, px1, py1, fill=NIGHT_BG)
    txt(d, (hx(16.75)+hx(31.83))/2, py0 + 8, "NOAPTEA 22 / 23 DEC. (întuneric solstițiu: 16:45–07:50)", FB(10.5), OXFORD, anchor="ma")
    txt(d, hx(13.8), py0 + 8, "ZI 22 DEC.", FB(9.6), OCHRE, anchor="ma")
    txt(d, hx(36.3), py0 + 8, "ZI 23 DEC.", FB(9.6), OCHRE, anchor="ma")
    txt(d, (hx(40.75)+px1)/2, py0 + 8, "SEARA", FB(9.4), OXFORD, anchor="ma")

    # Key vertical milestones
    dashed_v(d, hx(12.13), py0 + 28, py1, MUTED, 1.2)
    txt(d, hx(12.13) + 4, py1 - 16, "Fuga 12:08", FI(9.4), MUTED)

    dashed_v(d, hx(20.50), py0 + 28, py1, BURG, 1.8)
    txt(d, hx(20.50) + 5, py0 + 28, "Val alarme TVR (20:30)", FB(10.0), BURG)

    # 23 dec.: tăierea legăturilor speciale — ora exactă nedocumentată (doar notă textuală, fără bandă orară)
    for j, part in enumerate(["23 dec., din dimineață —", "tăierea legăturilor speciale", "(ora exactă nedocumentată)"]):
        txt(d, hx(36.3), py0 + 26 + j*12, part, FI(8.8), OCHRE, anchor="ma")

    # X-axis
    ticks = [(12, "12:00\n22 dec"), (16, "16:00"), (20, "20:00"), (24, "00:00\n23 dec"), (28, "04:00"), (32, "08:00"), (36, "12:00"), (40, "16:00"), (43, "19:00")]
    line(d, px0, py1, px1, py1, INK, 1.3)
    for th, tlab in ticks:
        xx = hx(th)
        line(d, xx, py1, xx, py1 + 5, INK, 1.1)
        for j, part in enumerate(tlab.split("\n")):
            txt(d, xx, py1 + 9 + j*13, part, FMR(9.5), INK2, anchor="ma")

    cities = [
        ("Sibiu (215 km)",       12.25, "12:15 · excepție diurnă (Milea → IJMI)",       OCHRE),
        ("Hunedoara (293 km)",   18.00, "18:00 · ținte luminoase + foc terestru",       OXFORD),
        ("Timișoara (409 km)",   18.25, "~18:15 · «odată cu lăsarea întunericului»",    OXFORD),
        ("București (0 km)",     18.50, "18:30 · Piața Palatului (+30 min. MApN)",      OXFORD),
        ("Reșița (343 km)",      22.00, "22:00 · garnizoană (după val TVR)",            BURG),
        ("Arad (421 km)",        23.00, "23:00 · 1 cartuș (un căpitan) → 24:00",        BURG),
        ("Constanța (203 km)",   23.50, "noaptea 22/23 · tir naval/AA + Eforie",        BURG),
        ("Târgoviște (75 km)",   24.25, "00:15 · UM 01417",                             BURG),
        ("Turda (299 km)",       26.00, "02:00 · ceață densă UM 01291",                 BURG),
        ("Brașov (141 km)",      26.50, "02:30 · Dacia albă / civil I.E. (CEDO L90)",   BURG),
        ("Craiova (183 km)",     29.50, "05:30 · după noaptea de alarme",               BURG),
        ("Brăila (173 km)",      41.00, "17:00 · 23 dec. (+22,5 h), la apus",           BURG),
        ("Buzău (98 km)",        None,  "nedatat · surse divergente",                   MUTED),
    ]
    ry = py0 + 62
    step_y = 30.2
    for cname, hr, note, col in cities:
        line(d, px0, ry, px1, ry, RULE, 0.5)
        is_hi = any(k in cname for k in ("București", "Arad", "Brașov", "Brăila", "Sibiu"))
        txt(d, lx + 2, ry - 7, cname, FB(10.6) if is_hi else (FI(10.6) if hr is None else FR(10.6)), MUTED if hr is None else INK)
        if hr is None:
            # Buzău: interval de incertitudine hașurat (OFF-2019 L1408 „în seara” 22 dec. vs. Senat P. VII L205, 23 dec. ~12:00)
            x0b, x1b = hx(16.75), hx(36.0)
            rect(d, x0b, ry - 6, x1b, ry + 6, fill=STONE, outline=RULE_STRONG, width=1.0, radius=2)
            xs = x0b - 12
            while xs < x1b:
                t0 = max(0.0, (x0b - xs) / 12.0)
                t1 = min(1.0, (x1b - xs) / 12.0)
                if t0 < t1:
                    line(d, xs + 12*t0, ry + 6 - 12*t0, xs + 12*t1, ry + 6 - 12*t1, RULE_STRONG, 0.9)
                xs += 7
            txt(d, x1b + 8, ry - 7, note, FI(9.8), MUTED)
        elif cname.startswith("Constanța"):
            rect(d, hx(21.5), ry - 5, hx(26.0), ry + 5, fill=BURG_SOFT, outline=BURG, width=1.4, radius=3)
            txt(d, hx(26.0) + 8, ry - 7, note, FR(9.8), INK2)
        else:
            cx = hx(hr)
            r = 6.2
            d.ellipse([(cx-r)*S, (ry-r)*S, (cx+r)*S, (ry+r)*S], fill=col, outline=WHITE, width=sc(1.4))
            hi_note = any(k in note for k in ("căpitan", "Dacia", "diurnă"))
            if hr > 34:
                txt(d, cx - 10, ry - 7, note, FB(9.9), col, anchor="ra")
            else:
                txt(d, cx + 10, ry - 7, note, FB(9.8) if hi_note else FR(9.8), col if hi_note else INK2)
        ry += step_y

    # RIGHT SIDEBAR: descriptive reading (fără teste inferențiale)
    rx = split_x + 22
    txt(d, rx, 124, "Lectură descriptivă & sensibilitate", FSB(13.8), OXFORD)

    scards = [
        ("DEBUT DUPĂ APUS (DESCRIPTIV)", "12 / 13 orașe datate", "Excepție diurnă: Sibiu (12:15, Milea → IJMI)\nBuzău nedatat: OFF-2019 L1408 vs. Senat P. VII L205\nFără test inferențial (orașe neindependente)", BURG, BURG_SOFT),
        ("DISPERSIE TEMPORALĂ", "28,75 h  (57,75 h)", "Sibiu 22 dec. 12:15 → Brăila 23 dec. 17:00\n57,75 h incl. Caransebeș (24/25 dec.,\nîn afara axei grafice)", OXFORD, OXFORD_SOFT),
        ("GRADIENT MODERAT VEST → EST", "ρ = +0,491", "Spearman: ora debutului vs. distanța de Timișoara\nvs. distanța de București: ρ = −0,291 (N = 11)\nprovincie (N = 10): ρ = −0,479", PETROL, PETROL_SOFT),
        ("SECVENȚĂ 22 → 23 DEC.", "seara / noaptea 22/23", "Toate debuturile datate, cu excepția Sibiului,\nBrăilei și Caransebeșului, cad în seara sau\nîn noaptea de 22/23 decembrie (vezi axa).", OCHRE, OCHRE_SOFT),
    ]
    sy = 152
    sh = 100
    for k, val, sub, col, bg in scards:
        rect(d, rx, sy, W - M, sy + sh, fill=bg, outline=col, width=1.2, radius=5)
        txt(d, rx + 14, sy + 10, k, FB(9.4), col)
        txt(d, rx + 14, sy + 26, val, FMB(16.5), col)
        for j, sl in enumerate(sub.split("\n")):
            txt(d, rx + 14, sy + 52 + j*14.5, sl, FR(9.4), INK2)
        sy += sh + 8

    rect(d, rx, sy + 2, W - M, sy + 50, fill=STONE, outline=RULE_STRONG, width=1.1, radius=5)
    txt(d, rx + 14, sy + 11, "CONTROALE NEGATIVE (0 atacuri F2):", FB(9.4), FOREST)
    txt(d, rx + 14, sy + 28, "Cluj-Napoca · Târgu-Mureș · Lugoj", FR(10.0), INK)

    footer(d, W, H, "Surse: OFF-1994 Partea III–VII (P. VII L205), OFF-2019 (L1408, L2865), DOS-2011 CEDO (L86–90). Cronologie descriptivă, fără teste inferențiale. Script: analyze_pillar2_pillar3.py.")
    save_plate(im, "fig12_asincronie_intuneric_hip028.png")


# ==============================================================================
# FIGURA 9 — Partea a II-a (HIP-029): Semnătura balistică
# ==============================================================================
def make_fig11_hip029():
    W, H = 1440, 620
    im = Image.new("RGB", (W*S, H*S), PAPER)
    d = ImageDraw.Draw(im)

    header(
        d, W,
        "FIGURA 9  ·  PARTEA a II-a  ·  HIP-029",
        "Muniția consumată și numărul morților după 22 decembrie",
        "Consumul oficial de muniție (OFF-2019 & CEDO) raportat la victimele Fazei 2, la suspecții arestați și la probele materiale · descriptiv, fără etalon extern"
    )

    # Top row: 3 big KPI cards spanning full width
    cw = (W - 2*M - 28) // 3
    cards = [
        ("1. CONSUM TOTAL DE MUNIȚIE", "~12.600.000", "cartușe trase 16–27 dec. (OFF-2019 L2535–2540)\n+ 53 (OFF-2019) / 58 (CAAT) rachete AA · 78 ieșiri aviație", OXFORD, OXFORD_SOFT),
        ("2. INDICE BALISTIC (ORIENTATIV)", "14.771 / mort", "~12.600.000 / 853 morți F2 (alternativ 862 → 14.617)\nnumărătorul acoperă 16–27 dec., numitorul doar F2", BURG, BURG_SOFT),
        ("3. CONVERSIE & PROBE FIZICE", "0 / > 1.000", "0 teroriști dovediți, potrivit rechizitoriului (L4517)\n0 simulatoare terestre găsite fizic după 30 ani (L4481)", FOREST, FOREST_SOFT),
    ]
    for idx, (k, val, sub, col, bg) in enumerate(cards):
        cx0 = M + idx * (cw + 14)
        rect(d, cx0, 126, cx0 + cw, 248, fill=bg, outline=col, width=1.5, radius=6)
        txt(d, cx0 + cw/2, 138, k, FB(10.5), col, anchor="ma")
        txt(d, cx0 + cw/2, 162, val, FMB(24.0), col, anchor="ma")
        for j, sl in enumerate(sub.split("\n")):
            txt(d, cx0 + cw/2, 203 + j*17, sl, FR(10.0), INK2, anchor="ma")

    # Bottom split
    split_x = 735
    line(d, split_x, 268, split_x, H - 48, RULE, 1.0)

    # Bottom Left: Comparative bar chart (Cartușe per mort F2 & Control Cluj)
    lx = M
    txt(d, lx, 272, "A. Comparație pe teatre documentate (cartușe / mort, orientativ)", FSB(13.8), OXFORD)
    bars = [
        ("România (Faza 2)",             14771, "~14.771 cart./mort  (~12,6 mil. / 853)",   BURG),
        ("Otopeni (1 reg., 1 noapte)",   10417, "~10.417 cart./mort  (~500.000 / 48)",     BURG),
        ("Brașov (centru, 22/23 dec.)",   7963, "7.963 cart./mort  (310.559 / 39 · CEDO §48)", OXFORD),
        ("Cluj-Napoca (control GP)",         0, "6 / 40.940 cartușe (0,015%) → 0 morți",  FOREST),
    ]
    bx0 = lx + 205
    bmax = split_x - 28 - bx0 - 210
    y = 312
    for lbl, val, note, col in bars:
        txt(d, lx, y + 8, lbl, FB(10.8) if col == FOREST else FR(10.8), col if col == FOREST else INK)
        if val > 0:
            wb = max(4, int(bmax * val / 15000.0))
            rect(d, bx0, y + 4, bx0 + wb, y + 30, fill=col, radius=3)
            txt(d, bx0 + wb + 10, y + 9, note, FB(10.0) if col == BURG else FR(10.0), col)
        else:
            rect(d, bx0, y + 4, bx0 + 5, y + 30, fill=FOREST)
            txt(d, bx0 + 14, y + 9, note, FB(10.2), FOREST)
        y += 52

    rect(d, lx, 522, split_x - 24, 566, fill=STONE, outline=RULE_STRONG, width=1.0, radius=4)
    txt(d, lx + 14, 531, "Notă metodologică (v3.2): fără etalon extern pentru lupte urbane; numărătorul acoperă 16–27 dec.,", FI(9.8), INK2)
    txt(d, lx + 14, 547, "numitorul doar F2 — indicele se citește doar împreună cu 0 / > 1.000 teroriști și 0 simulatoare.", FI(9.8), INK2)

    # Bottom Right: Brașov firing breakdown (CEDO) + Simulator paradox
    rx = split_x + 26
    rw = W - M - rx
    txt(d, rx, 272, "B. Brașov, centru, noaptea 22/23 dec. (CEDO §48) & simulatoare", FSB(13.8), OXFORD)

    bx0, bx1, by0, by1 = rx, W - M, 312, 356
    bw = bx1 - bx0
    w_mapn = int(bw * 270000 / 310559)
    w_gp   = int(bw * 39480 / 310559)
    rect(d, bx0, by0, bx0 + w_mapn, by1, fill=OXFORD)
    rect(d, bx0 + w_mapn, by0, bx0 + w_mapn + w_gp, by1, fill=OCHRE)
    rect(d, bx0 + w_mapn + w_gp, by0, bx1, by1, fill=BURG)
    txt(d, bx0 + w_mapn/2, by0 + 14, "MApN: 270.000 cartușe (86,94%)", FB(11.8), WHITE, anchor="ma")
    txt(d, bx0 + w_mapn + w_gp/2, by0 + 14, "12,71%", FB(9.6), WHITE, anchor="ma")
    txt(d, rx, by1 + 8, "Gărzi patriotice și civili: 39.480 (12,71%)", FR(10.2), OCHRE)
    txt(d, W - M, by1 + 8, "Trupe MI: 1.079 cartușe (0,35%)", FB(10.2), BURG, anchor="ra")
    txt(d, rx, by1 + 26, "Total 310.559 cartușe · 39 morți în centru → 7.963 cartușe per mort", FB(10.2), OXFORD)

    # Simulator paradox card
    rect(d, rx, 408, W - M, 566, fill=OCHRE_SOFT, outline=OCHRE, width=1.3, radius=6)
    txt(d, rx + 18, 420, "PARADOXUL FIZIC AL SIMULATOARELOR TERESTRE (T2 Senat vs. T3 Parchet)", FB(10.8), OCHRE)
    txt(d, rx + 18, 443, "• Senat 1994 (P. IV L995, P. VII) invocă frecvent «simulatoare de foc» atribuite Securității.", FR(10.4), INK)
    txt(d, rx + 18, 463, "• Parchet 2019 (L4481–4502): «nu există nicio persoană care să fi văzut un simulator» și", FB(10.4), BURG)
    txt(d, rx + 26, 481, "nicio probă materială în dosare; singurele unități dotate legal erau 4 batalioane MApN.", FR(10.4), INK)
    txt(d, rx + 18, 505, "• Distinct de anomaliile aeriene / radar ale Stratului 2 (HIP-007) și de proiectilele atipice", FI(10.0), INK2)
    txt(d, rx + 26, 522, "izolate reținute în Stratul 2 (MApN/ATM, Turda, Reșița) — fără proporții de gherilă urbană.", FI(10.0), INK2)
    txt(d, rx + 18, 543, "• Audit aritmetic suplimentar (P. VII L866 Turda): 13 morți + 31 răniți = 44 ≠ 34 (eroare 21→31).", FMR(9.3), OXFORD)

    footer(d, W, H, "Surse: OFF-2019 (L2535–2552, L4481–4538), OFF-1994 (Partea IV, V, VII & Opinii separate L953), DOS-2011 CEDO (Asociația 21 Decembrie, §48). Script: analyze_pillar2_pillar3.py.")
    save_plate(im, "fig13_semnatura_balistica_hip029.png")


# ==============================================================================
# FIGURA 10 — Partea a II-a (HIP-023) + Anexa A (HIP-024): Orbirea T0 & control negativ
# ==============================================================================
def make_fig12_hip023():
    W, H = 1440, 680
    im = Image.new("RGB", (W*S, H*S), PAPER)
    d = ImageDraw.Draw(im)

    header(
        d, W,
        "FIGURA 10  ·  PARTEA a II-a  ·  HIP-023 (+ ANEXA A · HIP-024)",
        "Datele despre energie raportate Guvernului (1–19 dec. 1989) și controalele din Anexa A",
        "Notele zilnice T0 ale Direcției a II-a Economice (UM 0617, SRI Vol. 9 & 11), testul distrugerii arhivelor (Vol. 2–3, 12–13) și Contraspionaj (Vol. 10)"
    )

    split_x = 820
    line(d, split_x, 122, split_x, H - 48, RULE, 1.0)

    # LEFT: Cybernetic live screen spoofing + physical countdown
    lx = M
    lw = split_x - 24 - lx
    txt(d, lx, 124, "A. Dubla contabilitate pe terminalele Guvernului (SRI Vol. 9, 4–19 dec.)", FSB(13.8), OXFORD)
    txt(d, lx, 146, "Producție energetică pe 4 dec. 1989 (MW) — modificarea cifrelor afișate pe terminalele din cabinetele Guvernului", FR(10.6), MUTED)

    gb_x0 = lx + 148
    gb_w = lw - 148 - 220
    max_mw = 4500.0
    rows_e = [
        ("Termocentrale\ncărbune (4 dec.)", [
            ("Programat (Decret)",         4250, WARM_BAR),
            ("Raportat Guvern (terminale)", 3610, BURG),
            ("Producție REALĂ",            2830, OXFORD),
        ]),
        ("Hidrocentrale\nsupra-uzinate", [
            ("Raportat la Guvern",            0, BURG),
            ("Extras REAL neaprobat",       550, PETROL),
        ]),
    ]
    cy = 182
    for grp_lbl, bars in rows_e:
        for j, gl in enumerate(grp_lbl.split("\n")):
            txt(d, lx, cy + 12 + j*15, gl, FB(10.6), INK)
        for blbl, val, col in bars:
            w_b = int(gb_w * val / max_mw)
            if w_b > 0:
                rect(d, gb_x0, cy, gb_x0 + w_b, cy + 20, fill=col, radius=2)
                txt(d, gb_x0 + w_b + 8, cy + 3, f"{val:,} MW · {blbl}".replace(",", "."), FB(10.2) if col in (BURG, OXFORD, PETROL) else FR(10.2), col if col != WARM_BAR else INK2)
            else:
                rect(d, gb_x0, cy, gb_x0 + 5, cy + 20, fill=col)
                txt(d, gb_x0 + 12, cy + 3, f"0 MW (neraportat) · {blbl}", FB(10.2), BURG)
            cy += 27
        cy += 16

    rect(d, lx, 362, split_x - 24, 404, fill=BURG_SOFT, outline=BURG, width=1.2, radius=5)
    txt(d, lx + 14, 374, "+780 MW cărbune peste producția reală, afișați pe terminalele Guvernului · 550 MW hidro neraportați (Vol. 9 L2750–2780)", FB(10.2), BURG)

    # 3 physical countdown cards
    b3_w = (lw - 20) // 3
    badges = [
        ("EPUIZARE HIDRO", "70 → 50 zile", "−200 mil. m³ apă în 10 zile\n(+1.200 MW pe 12 dec.)", PETROL, PETROL_SOFT),
        ("TERMOCENTRALA BRAZI", "35 ore păcură", "pe 12 dec. 1989 (Ploiești)\n135.000 t rezervă stat arse", BURG, BURG_SOFT),
        ("INDUSTRIE & CAPITALĂ", "651 întreprinderi", "București 19 dec.: 4.871 t carne\nrestanță · 0 t orez din 129 t", OCHRE, OCHRE_SOFT),
    ]
    for idx, (k, val, sub, col, bg) in enumerate(badges):
        bx = lx + idx * (b3_w + 10)
        rect(d, bx, 434, bx + b3_w, 552, fill=bg, outline=col, width=1.3, radius=6)
        txt(d, bx + b3_w/2, 446, k, FB(9.6), col, anchor="ma")
        txt(d, bx + b3_w/2, 468, val, FMB(16.0), col, anchor="ma")
        for j, sl in enumerate(sub.split("\n")):
            txt(d, bx + b3_w/2, 502 + j*16, sl, FR(9.6), INK2, anchor="ma")

    rect(d, lx, 580, split_x - 24, 632, fill=STONE, outline=RULE_STRONG, width=1.0, radius=4)
    txt(d, lx + 14, 590, "Limita longitudinală asumată (v3.2): seria UM 0617 este un document primar din dec. 1989;", FI(9.9), INK2)
    txt(d, lx + 14, 608, "comparația cu seriile dec. 1987–1988 va separa prăbușirea terminală de cronicitatea multianuală.", FI(9.9), INK2)

    # RIGHT: Double Negative Control (Anexa A · HIP-024)
    rx = split_x + 26
    rw = W - M - rx
    txt(d, rx, 124, "B. Dublu control negativ (Anexa A · HIP-024)", FSB(13.8), OXFORD)

    # Top right box: archive destruction negative control
    rect(d, rx, 156, W - M, 366, fill=WHITE, outline=OXFORD, width=1.3, radius=6)
    txt(d, rx + 16, 168, "1. Distrugerea arhivelor DSS (22 dec.) vs. morți Faza 2 (N = 40)", FB(11.2), OXFORD)
    txt(d, rx + 16, 189, "8 județe au raportat distrugerea arhivelor (AR, AG, GR, HR, HD, IL, MH, SJ):", FR(9.7), MUTED)
    txt(d, rx + 16, 204, "5 ardere explicită; Giurgiu «distruse din ordin»; Ialomița, Sălaj «distruse».", FR(9.7), MUTED)

    ab_x0 = rx + 176
    ab_w = W - M - 24 - ab_x0 - 115
    txt(d, rx + 16, 234, "Cu distrugere raportată (8)", FB(10.0), FOREST)
    w1 = int(ab_w * 4.75 / 12.0)
    rect(d, ab_x0, 230, ab_x0 + w1, 254, fill=FOREST, radius=3)
    txt(d, ab_x0 + w1 + 8, 234, "4,75 morți/jud. (38 total)", FB(10.0), FOREST)
    txt(d, rx + 16, 272, "Restul provinciei (32 jud.)", FR(10.0), INK)
    w2 = int(ab_w * 10.47 / 12.0)
    rect(d, ab_x0, 268, ab_x0 + w2, 292, fill=OXFORD, radius=3)
    txt(d, ab_x0 + w2 + 8, 272, "10,47 morți/jud. (335 total)", FB(10.0), OXFORD)

    rect(d, rx + 16, 306, W - M - 16, 354, fill=OCHRE_SOFT, outline=OCHRE, width=1.0, radius=4)
    txt(d, (rx + W - M)//2, 315, "NECONCLUDENT (putere statistică redusă)", FB(10.0), OCHRE, anchor="ma")
    txt(d, (rx + W - M)//2, 334, "p_mean = 0,4820 · p_rank = 0,5672 (N = 40) · p_rank = 0,6697 (N = 41)", FMB(9.0), OCHRE, anchor="ma")

    # Bottom right box: Vol. 10 Counterintelligence negative control
    rect(d, rx, 380, W - M, 632, fill=WHITE, outline=PETROL, width=1.3, radius=6)
    txt(d, rx + 16, 392, "2. Contraspionaj SRI Vol. 10 (1–17 dec. 1989)", FB(11.2), PETROL)
    txt(d, rx + 16, 412, "Nicio rețea sovietică semnalată în aceste note · mențiuni naționale (Direcția a III-a)", FR(9.7), MUTED)

    ci_data = [
        ("german (RFG/RDG)", 14, OXFORD,  "= 14"),
        ("francez",           6, OXFORD,  "= 6"),
        ("american (SUA)",    6, OXFORD,  "= 6"),
        ("turc",              5, WARM_BAR,"= 5"),
        ("sovietic (URSS)",   3, BURG,    "= 3 (vezi nota)"),
    ]
    cx0 = rx + 148
    cw_max = 175
    cy = 436
    for clbl, cnt, col, note in ci_data:
        txt(d, rx + 16, cy + 2, clbl, FB(10.0) if col == BURG else FR(10.0), col if col == BURG else INK)
        wb = max(6, int(cw_max * cnt / 15.0))
        rect(d, cx0, cy + 1, cx0 + wb, cy + 16, fill=col, radius=2)
        txt(d, cx0 + wb + 8, cy + 2, note, FB(9.8) if col == BURG else FR(9.8), col if col == BURG else INK2)
        cy += 24

    notes_v10 = [
        ("„sovietic” = 3: 2 mențiuni despre specialiști sovietici + 1 remarcă a unui specialist", INK2),
        ("est-german despre «Moldova sovietică»; 124 din 455 de specialiști străini din obiectivele", INK2),
        ("economice erau din URSS (cel mai mare grup).", INK2),
        ("Notă: fondurile UM 0110 (anti-KGB) și UM 0544 lipsesc din Vol. 1–13.", MUTED),
    ]
    for j, (nl, ncol) in enumerate(notes_v10):
        txt(d, rx + 16, 560 + j*16, nl, FI(9.4) if ncol == MUTED else FR(9.4), ncol)

    footer(d, W, H, "Surse: PRM-1989-sri-fond-11408-vol9 (P67–73, P20, P128), vol10, vol11, vol12, vol13; OFF-2019 (bilanț județe). Script: analyze_pillar2_pillar3.py.")
    save_plate(im, "fig14_orbire_cibernetica_hip023.png")


if __name__ == "__main__":
    make_fig8_hip027()
    make_fig9_hip022()
    make_fig10_hip028()
    make_fig11_hip029()
    make_fig12_hip023()
