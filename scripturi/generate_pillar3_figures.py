#!/usr/bin/env python3
"""Generate 5 dedicated publication-grade 300 DPI editorial plates (2x Lanczos supersampling, #FAF9F6 paper)
for Working Paper v3.1 — Pilonul III (1 dedicated plate per chapter, 1-to-1 correspondence):
  - FIGURA 8  -> fig10_arbore_copiere_hip027.png          (Cap. 9  · Ipoteza VII  · HIP-027)
  - FIGURA 9  -> fig11_selectie_biologica_hip022.png      (Cap. 10 · Ipoteza VIII · HIP-022)
  - FIGURA 10 -> fig12_asincronie_intuneric_hip028.png    (Cap. 11 · Ipoteza IX   · HIP-028)
  - FIGURA 11 -> fig13_semnatura_balistica_hip029.png     (Cap. 12 · Ipoteza X    · HIP-029)
  - FIGURA 12 -> fig14_orbire_cibernetica_hip023.png      (Cap. 13 · Ipoteza XI   · HIP-023 + HIP-024)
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
    txt(d, W - M, H - 24, "Decembrie 1989 · Open Data · Working Paper v3.1", FMR(9.5), MUTED, anchor="ra")


# ==============================================================================
# FIGURA 8 — Cap. 9 · Ipoteza VII (HIP-027): Arborele copierii ascunse
# ==============================================================================
def make_fig8_hip027():
    W, H = 1440, 680
    im = Image.new("RGB", (W*S, H*S), PAPER)
    d = ImageDraw.Draw(im)

    header(
        d, W,
        "FIGURA 8  ·  PILONUL III  ·  IPOTEZA VII (HIP-027)",
        "„Arborele copierii ascunse” între cele 4 mari arhive oficiale ale statului",
        "7-gram text-reuse fingerprinting pe 1.221.222 token-uri (42 documente) și probabilitatea condiționată a celor 4 inversiuni alfabetice"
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
    txt(d, ax + 30, 277, "1.067 cuv. din SRI Vol. 7 → Senat Partea VIII (L71–100); avertisment lipsă probe eliminat (Vol. 4)", FR(10.4), INK2)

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

    rect(d, bx0, 592, bx1, 632, fill=OCHRE_SOFT, outline=OCHRE, width=1.1, radius=4)
    txt(d, bx0 + 14, 605, "Alternativă testabilă (infirmare): descendență comună din Sinteza Parchetelor Militare (1990–1994) — confirmă tot lipsa independenței.", FI(10.3), INK)

    # RIGHT TOP: Tismăneanu 2006 isolated silo
    rx = split_x + 28
    rw = W - M - rx
    txt(d, rx, 124, "B. Silozul izolat Tismăneanu & Cele 4 inversiuni", FSB(14.0), OXFORD)

    rect(d, rx, 160, W - M, 314, fill=STONE, outline=RULE_STRONG, width=1.5, radius=6)
    txt(d, rx + 20, 174, "T2 · RAPORTUL COMISIEI PREZIDENȚIALE TISMĂNEANU (2006)", FB(11.6), INK)
    txt(d, rx + 20, 195, "418.830 cuvinte (cel mai mare document din corpus)", FR(10.8), OXFORD)
    line(d, rx + 20, 218, W - M - 20, 218, RULE, 1.0)
    txt(d, rx + 24, 232, "0", FD(42), BURG)
    txt(d, rx + 76, 234, "cuvinte narative comune cu cele 41 de surse operaționale", FB(11.8), BURG)
    txt(d, rx + 76, 256, "Singurele 2 potriviri (34 cuv.): definiția art. 357 C.p. (19 cuv.) + titlu de carte (15 cuv.).", FR(10.3), INK2)
    txt(d, rx + 76, 276, "Reconstituire istorică-politică complet decuplată de arhivele militare/judiciare.", FI(10.1), MUTED)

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

    footer(d, W, H, "Surse: 42 documente publice (1.221.222 token-uri): SRI Fond 11408 (Vol. 1–13), OFF-1994 (Senat), OFF-2006 (Tismăneanu), OFF-2019 (Rechizitoriu 11/P/2014). Script: analyze_pillar2_pillar3.py.")
    save_plate(im, "fig10_arbore_copiere_hip027.png")


# ==============================================================================
# FIGURA 9 — Cap. 10 · Ipoteza VIII (HIP-022): Selecția biologică & GDPR
# ==============================================================================
def make_fig9_hip022():
    W, H = 1440, 680
    im = Image.new("RGB", (W*S, H*S), PAPER)
    d = ImageDraw.Draw(im)

    header(
        d, W,
        "FIGURA 9  ·  PILONUL III  ·  IPOTEZA VIII (HIP-022)",
        "Selecția biologică a vinovaților (1994–2019), anonimizarea GDPR și unghiul mort Tismăneanu",
        "Pondere (%) din mențiunile nominale pe N = 26 actori-cheie în Senat 1994 (N = 1.326), Parchet 2019 (N = 376) și Raportul Tismăneanu (2006)"
    )

    split_x = 960
    line(d, split_x, 122, split_x, H - 48, RULE, 1.0)

    # LEFT: Wide paired horizontal bar chart
    lx = M
    txt(d, lx, 124, "A. Decuplarea profilului actorilor-cheie: Senat 1994 vs. Parchet Militar 2019", FSB(14.0), OXFORD)
    rect(d, lx, 154, lx + 16, 166, fill=OXFORD)
    txt(d, lx + 22, 152, "Senat 1994 (N = 1.326 mențiuni)", FB(10.8), OXFORD)
    rect(d, lx + 275, 154, lx + 291, 166, fill=BURG)
    txt(d, lx + 297, 152, "Parchet Militar 2019 (N = 376 nominale)", FB(10.8), BURG)
    rect(d, lx + 595, 154, lx + 611, 166, fill=BURG_SOFT, outline=BURG, width=1.0)
    txt(d, lx + 617, 152, "Cei 3 inculpați trimiși în judecată (în viață)", FB(10.4), BURG)

    data = [
        ("Ion Iliescu *",           8.07, 35.11, "INCULPAT (viu)",      "OFF-2006: 50×"),
        ("Gelu Voican *",           2.87,  9.04, "INCULPAT (viu)",      "OFF-2006: 0×"),
        ("gl. Iosif Rus *",         0.98,  6.38, "INCULPAT (viu)",      "OFF-2006: 0×"),
        ("gl. Nicolae Militaru",    5.20, 10.11, "Clasat · deces '97",  "OFF-2006: 0×"),
        ("gl. Nicolae Eftimescu",   1.66,  5.05, "Clasat · deces '06",  "OFF-2006: 0×"),
        ("gl. Vasile Milea",       17.50,  5.32, "Clasat · deces '89",  "OFF-2006: 0×"),
        ("gl. Ștefan Gușă",        12.07,  0.53, "ABSENT dispozitiv",   "OFF-2006: 0×"),
        ("gl. Victor Stănculescu",  7.24,  0.00, "Mascat (...) · '16",  "OFF-2006: 1×"),
        ("gl. Constantin Nuță",     6.26,  0.00, "Deces 23 dec. '89",   "OFF-2006: 0×"),
        ("lt.col. Aurel Dragomir",  2.79,  0.00, "Mascat (...)",        "OFF-2006: 0×"),
    ]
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
        txt(d, bar_x0 + w_s + 6, y + 2, f"{sp:.1f}%", FMR(9.6), OXFORD)
        if w_p > 0:
            txt(d, bar_x0 + max(2, w_p) + 6, y + 16, f"{pp:.1f}%", FMB(9.8), BURG)
        txt(d, split_x - 28, y + 11, tag, FB(9.8) if is_ind else FR(9.8), BURG if is_ind else INK2, anchor="ra")
        y += row_h

    # RIGHT: 4 Stacked Diagnostic KPI Cards
    rx = split_x + 24
    rw = W - M - rx
    txt(d, rx, 124, "B. Diagnostic statistic & GDPR", FSB(14.0), OXFORD)

    cards = [
        ("CONCENTRARE PE CEI 3 INCULPAȚI VII", "11,9% → 50,5%", "Salt descriptiv 4,24× (fără χ² din cauza autocorelării)\n6 din 9 decidenți reținuți cu fapte erau deja decedați.", BURG, BURG_SOFT),
        ("DECUPLARE & SENSIBILITATE GDPR", "ρ = +0,040  /  +0,167", "Spearman pe toți N = 26 actori: ρ = +0,040\nExcluzând cei 7 mascați GDPR (N = 19): ρ = +0,167.", OXFORD, OXFORD_SOFT),
        ("UNGHI MORT MILITAR TISMĂNEANU", "13 / 23 = 0×", "Milea, Gușă, Militaru, Eftimescu, Hortopan, Chițac,\nRus, Voican, Trosca, Nuță, Dragomir absenți din OFF-2006.", OCHRE, OCHRE_SOFT),
        ("ANONIMIZARE ASIMETRICĂ CMS", "4 numiți · 5 mascați", "Gl. Mircea Mocanu: mascat L3309, scăpat în clar L5534!\nGl. Ștefan Gușă (160× Senat): absent complet din dispozitiv.", PETROL, PETROL_SOFT),
    ]
    cy = 160
    ch = 110
    for k, val, desc, col, bg in cards:
        rect(d, rx, cy, W - M, cy + ch, fill=bg, outline=col, width=1.3, radius=6)
        txt(d, rx + 16, cy + 12, k, FB(9.8), col)
        txt(d, rx + 16, cy + 31, val, FMB(18.5), col)
        for j, dl in enumerate(desc.split("\n")):
            txt(d, rx + 16, cy + 63 + j*17, dl, FR(10.0), INK2)
        cy += ch + 12

    footer(d, W, H, "Surse: OFF-1994 (Senat, 10 fișiere), OFF-2019 (Rechizitoriu 11/P/2014, L3301–3315 & dispozitiv L5462–5558), OFF-2006 (Tismăneanu + Anexa Biografică). Script: analyze_pillar2_pillar3.py.")
    save_plate(im, "fig11_selectie_biologica_hip022.png")


# ==============================================================================
# FIGURA 10 — Cap. 11 · Ipoteza IX (HIP-028): Asincronia 29-58h & Întuneric-TVR
# ==============================================================================
def make_fig10_hip028():
    W, H = 1440, 690
    im = Image.new("RGB", (W*S, H*S), PAPER)
    d = ImageDraw.Draw(im)

    header(
        d, W,
        "FIGURA 10  ·  PILONUL III  ·  IPOTEZA IX (HIP-028 · 100% NON-SRI)",
        "Asincronia de 29–58 ore a debutului focului terestru și efectul conjugat întuneric–TVR",
        "Ora primului foc terestru de Faza 2 pe toate cele 14 orașe cu datare documentată (22–24 dec. 1989) · 13 / 14 după apus (p_2s = 0,0237)"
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

    # Show 23 Dec 08:30-14:00 M.T.Tc. phone blackout band (HIP-017 sequence clarification!)
    rect(d, hx(32.5), py0 + 28, hx(38.0), py1, fill=OCHRE_SOFT)
    dashed_v(d, hx(32.5), py0 + 28, py1, OCHRE, 1.2)
    txt(d, (hx(32.5)+hx(38.0))/2, py0 + 30, "Tăiere telefoane\nS/TO (HIP-017)", FB(8.8), OCHRE, anchor="ma")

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
        ("Buzău (98 km)",        19.00, "19:00 · tiruri UM 02233 Crâng",                OXFORD),
        ("Reșița (343 km)",      22.00, "22:00 · garnizoană (după val TVR)",            BURG),
        ("Arad (421 km)",        23.00, "23:00 · 1 cartuș cpt. Memetea → 24:00",        BURG),
        ("Constanța (203 km)",   23.50, "noaptea 22/23 · tir naval/AA + Eforie",        BURG),
        ("Târgoviște (75 km)",   24.25, "00:15 · UM 01417",                             BURG),
        ("Turda (299 km)",       26.00, "02:00 · ceață densă UM 01291",                 BURG),
        ("Brașov (141 km)",      26.50, "02:30 · Dacia albă / civil I.E. (CEDO L90)",   BURG),
        ("Craiova (183 km)",     29.50, "05:30 · după noaptea de alarme",               BURG),
        ("Brăila (173 km)",      41.00, "17:00 (23 dec., +22,5h, exact la apus!)",      BURG),
    ]
    ry = py0 + 62
    step_y = 30.2
    for cname, hr, note, col in cities:
        line(d, px0, ry, px1, ry, RULE, 0.5)
        is_hi = any(k in cname for k in ("București", "Arad", "Brașov", "Brăila", "Sibiu"))
        txt(d, lx + 2, ry - 7, cname, FB(10.6) if is_hi else FR(10.6), INK)
        cx = hx(hr)
        if cname.startswith("Constanța"):
            rect(d, hx(21.5), ry - 5, hx(26.0), ry + 5, fill=BURG_SOFT, outline=BURG, width=1.4, radius=3)
            txt(d, hx(26.0) + 8, ry - 7, note, FR(9.8), INK2)
        else:
            r = 6.2
            d.ellipse([(cx-r)*S, (ry-r)*S, (cx+r)*S, (ry+r)*S], fill=col, outline=WHITE, width=sc(1.4))
            if hr > 34:
                txt(d, cx - 10, ry - 7, note, FB(9.9), col, anchor="ra")
            else:
                txt(d, cx + 10, ry - 7, note, FB(9.8) if ("Memetea" in note or "Dacia" in note or "diurnă" in note) else FR(9.8), col if ("Memetea" in note or "Dacia" in note or "diurnă" in note) else INK2)
        ry += step_y

    # RIGHT SIDEBAR: Exact statistics & chronology clarification
    rx = split_x + 22
    txt(d, rx, 124, "Teste exacte & sensibilitate", FSB(13.8), OXFORD)

    scards = [
        ("CONCENTRARE NOCTURNĂ", "13 / 14  (92,9%)", "vs. 62,8% noapte solstițiu:\np_2s = 0,0237 · p_1s = 0,0139\nSens. N=12: p_1s = 0,0307", BURG, BURG_SOFT),
        ("DISPERSIE TEMPORALĂ", "28,75 – 57,75 h", "Sibiu → Brăila (28,75 h)\n+ Caransebeș 24/25 dec. (57,75 h)\nMediană: 22 dec. 23:00 (IQR = 8 h)", OXFORD, OXFORD_SOFT),
        ("ZERO UNDĂ GEOGRAFICĂ", "ρ = −0,175", "Distanță față de București (N=12)\nProvincie (N=11): ρ = −0,318\nInfirmă propagarea radială.", PETROL, PETROL_SOFT),
        ("SECVENȚĂ 22 → 23 DEC.", "11/14 pe 22 dec.", "Întuneric + TVR aprind focul pe 22 dec.;\ntăierea telefoanelor (23 dec., HIP-017)\nblochează verificarea și stingerea.", OCHRE, OCHRE_SOFT),
    ]
    sy = 154
    sh = 104
    for k, val, sub, col, bg in scards:
        rect(d, rx, sy, W - M, sy + sh, fill=bg, outline=col, width=1.2, radius=5)
        txt(d, rx + 14, sy + 10, k, FB(9.4), col)
        txt(d, rx + 14, sy + 27, val, FMB(16.5), col)
        for j, sl in enumerate(sub.split("\n")):
            txt(d, rx + 14, sy + 53 + j*15, sl, FR(9.4), INK2)
        sy += sh + 10

    rect(d, rx, sy + 2, W - M, 634, fill=STONE, outline=RULE_STRONG, width=1.1, radius=5)
    txt(d, rx + 14, sy + 11, "CONTROALE NEGATIVE (0 atacuri F2):", FB(9.4), FOREST)
    txt(d, rx + 14, sy + 28, "Cluj-Napoca · Târgu-Mureș · Lugoj", FR(10.0), INK)

    footer(d, W, H, "Surse (100% non-SRI): OFF-1994 Partea III–VII, OFF-2019 (L2865), DOS-2011 CEDO (L86–90). Fereastra post-12:08 (52,2% noapte): p_1s = 0,00155. Script: analyze_pillar2_pillar3.py.")
    save_plate(im, "fig12_asincronie_intuneric_hip028.png")


# ==============================================================================
# FIGURA 11 — Cap. 12 · Ipoteza X (HIP-029): Semnătura balistică
# ==============================================================================
def make_fig11_hip029():
    W, H = 1440, 620
    im = Image.new("RGB", (W*S, H*S), PAPER)
    d = ImageDraw.Draw(im)

    header(
        d, W,
        "FIGURA 11  ·  PILONUL III  ·  IPOTEZA X (HIP-029 · 100% NON-SRI)",
        "Triada balistică a unui război fără adversar organizat: 14.617 cartușe/mort, 0 teroriști, 0 simulatoare",
        "Consumul oficial de muniție al forțelor armate (OFF-2019 & CEDO) raportat la victimele Fazei 2, la suspecții arestați și la probele materiale"
    )

    # Top row: 3 big KPI cards spanning full width
    cw = (W - 2*M - 28) // 3
    cards = [
        ("1. CONSUM TOTAL DE MUNIȚIE", "~12.600.000", "cartușe trase în 6 zile (OFF-2019 L2535–2540)\n+ 53 rachete antiaeriene · 78 ieșiri aviație & elicoptere", OXFORD, OXFORD_SOFT),
        ("2. INDICE BALISTIC FAZA 2", "14.617 / mort", "862 morți F2 (10.806 / mort raportat la 1.166 total)\nOtopeni: ~10.417 / mort propriu · Brașov: 4.535 / mort", BURG, BURG_SOFT),
        ("3. CONVERSIE & PROBE FIZICE", "0 / >1.000  (0,00%)", "0 teroriști uciși, capturați sau dovediți judiciar (L4517)\n0 simulatoare terestre găsite fizic după 30 ani (L4481)", FOREST, FOREST_SOFT),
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
    txt(d, lx, 272, "A. Comparație balistică pe teatre documentate (cartușe / mort F2)", FSB(13.8), OXFORD)
    bars = [
        ("România (total Faza 2)",       14617, "14.617 cart./mort  (~12,6 mil. / 862)",   BURG),
        ("Otopeni (1 reg., 1 noapte)",   10417, "~10.417 cart./mort  (~500.000 / 48)",     BURG),
        ("Brașov (municipiu, CEDO)",      4535, "4.535 cart./mort  (308.352 / 68)",        OXFORD),
        ("Cluj-Napoca (control GP)",         0, "6 / 40.940 cartușe (0,015%) → 0 morți!",  FOREST),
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
    txt(d, lx + 14, 531, "Notă metodologică (v3.1): fără etalon statistic extern pentru lupte urbane clasice, indicele de", FI(9.8), INK2)
    txt(d, lx + 14, 547, "14.617 cartușe/mort este diagnostic exclusiv ca triadă împreună cu 0/>1.000 teroriști și 0 simulatoare.", FI(9.8), INK2)

    # Bottom Right: Brașov firing breakdown (CEDO) + Simulator paradox
    rx = split_x + 26
    rw = W - M - rx
    txt(d, rx, 272, "B. Structura focului la Brașov (308.352 cartușe · CEDO) & Simulatoare", FSB(13.8), OXFORD)

    bx0, bx1, by0, by1 = rx, W - M, 312, 356
    bw = bx1 - bx0
    w_mapn = int(bw * 0.876)
    w_gp   = int(bw * 0.1205)
    rect(d, bx0, by0, bx0 + w_mapn, by1, fill=OXFORD)
    rect(d, bx0 + w_mapn, by0, bx0 + w_mapn + w_gp, by1, fill=OCHRE)
    rect(d, bx0 + w_mapn + w_gp, by0, bx1, by1, fill=BURG)
    txt(d, bx0 + w_mapn/2, by0 + 14, "MApN: 270.000 cartușe (87,6%)", FB(11.8), WHITE, anchor="ma")
    txt(d, bx0 + w_mapn + w_gp/2, by0 + 14, "GP 12,1%", FB(9.6), WHITE, anchor="ma")
    txt(d, rx, by1 + 10, "Gărzi Patriotice / civili: 37.273 cartușe (12,1%)", FR(10.2), OCHRE)
    txt(d, W - M, by1 + 10, "Trupe M.I. / Securitate: 1.079 cartușe (0,35%!) · 197 Miliție", FB(10.2), BURG, anchor="ra")

    # Simulator paradox card
    rect(d, rx, 404, W - M, 566, fill=OCHRE_SOFT, outline=OCHRE, width=1.3, radius=6)
    txt(d, rx + 18, 418, "PARADOXUL FIZIC AL SIMULATOARELOR TERESTRE (T2 Senat vs. T3 Parchet)", FB(10.8), OCHRE)
    txt(d, rx + 18, 442, "• Senat 1994 (P. IV L995, P. VII) invocă frecvent «simulatoare de foc» atribuite Securității.", FR(10.4), INK)
    txt(d, rx + 18, 463, "• Parchet 2019 (L4481–4502): «nu există nicio persoană care să fi văzut un simulator» și", FB(10.4), BURG)
    txt(d, rx + 26, 481, "nicio probă materială în dosare; singurele unități dotate legal erau 4 batalioane MApN.", FR(10.4), INK)
    txt(d, rx + 18, 505, "• Distinct de anomaliile aeriene / radar ale Stratului 2 (HIP-007) și de proiectilele atipice", FI(10.0), INK2)
    txt(d, rx + 26, 522, "izolate reținute în Stratul 2 (MApN/ATM, Turda, Reșița) — fără proporții de gherilă urbană.", FI(10.0), INK2)
    txt(d, rx + 18, 543, "• Audit aritmetic bonus (P. VII L866 Turda): 13 morți + 31 răniți = 44 ≠ 34 (eroare 21→31).", FMR(9.3), OXFORD)

    footer(d, W, H, "Surse (100% non-SRI): OFF-2019 (L2535–2540, L4481–4538), OFF-1994 (Partea IV, V, VII & Opinii separate L953), DOS-2011 CEDO. Script: analyze_pillar2_pillar3.py.")
    save_plate(im, "fig13_semnatura_balistica_hip029.png")


# ==============================================================================
# FIGURA 12 — Cap. 13 · Ipoteza XI (HIP-023 + HIP-024): Orbirea T0 & Control Negativ
# ==============================================================================
def make_fig12_hip023():
    W, H = 1440, 660
    im = Image.new("RGB", (W*S, H*S), PAPER)
    d = ImageDraw.Draw(im)

    header(
        d, W,
        "FIGURA 12  ·  PILONUL III  ·  IPOTEZA XI (HIP-023 & HIP-024)",
        "Orbirea cibernetică live a dictaturii (1–19 dec. 1989) și dublul control negativ",
        "Notele zilnice T0 ale Direcției a II-a Economice (UM 0617, SRI Vol. 9 & 11), testul arderii arhivelor (Vol. 12–13) și Contraspionaj (Vol. 10)"
    )

    split_x = 820
    line(d, split_x, 122, split_x, H - 48, RULE, 1.0)

    # LEFT: Cybernetic live screen spoofing + physical countdown
    lx = M
    lw = split_x - 24 - lx
    txt(d, lx, 124, "A. Dubla contabilitate live pe ecranele Guvernului (SRI Vol. 9, 4–19 dec.)", FSB(13.8), OXFORD)
    txt(d, lx, 146, "Producție energetică pe 4 dec. 1989 (MW) — modificarea artificială a terminalelor video din cabinete", FR(10.6), MUTED)

    gb_x0 = lx + 148
    gb_w = lw - 148 - 220
    max_mw = 4500.0
    rows_e = [
        ("Termocentrale\ncărbune (4 dec.)", [
            ("Programat (Decret)",         4250, WARM_BAR),
            ("Raportat Guvern + ecrane",   3610, BURG),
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
                txt(d, gb_x0 + 12, cy + 3, f"0 MW (OMIS TOTAL) · {blbl}", FB(10.2), BURG)
            cy += 27
        cy += 16

    rect(d, lx, 362, split_x - 24, 404, fill=BURG_SOFT, outline=BURG, width=1.2, radius=5)
    txt(d, lx + 14, 374, "+780 MW cărbune FICTIV afișat continuu pe ecranele Guvernului · −550 MW hidro ASCUNS (Vol. 9 L2750–2780)", FB(10.5), BURG)

    # 3 physical countdown cards
    b3_w = (lw - 20) // 3
    badges = [
        ("EPUIZARE HIDRO", "70 → 50 zile", "−200 mil. m³ apă în 10 zile\n(+1.200 MW pe 12 dec.)", PETROL, PETROL_SOFT),
        ("TERMOCENTRALA BRAZI", "35 ore păcură", "pe 12 dec. 1989 (Ploiești)\n135.000 t rezervă stat arse", BURG, BURG_SOFT),
        ("INDUSTRIE & CAPITALĂ", "651 uzine oprite", "București 19 dec.: 4.871 t carne\nrestanță · 0 t orez din 129 t", OCHRE, OCHRE_SOFT),
    ]
    for idx, (k, val, sub, col, bg) in enumerate(badges):
        bx = lx + idx * (b3_w + 10)
        rect(d, bx, 422, bx + b3_w, 536, fill=bg, outline=col, width=1.3, radius=6)
        txt(d, bx + b3_w/2, 434, k, FB(9.6), col, anchor="ma")
        txt(d, bx + b3_w/2, 456, val, FMB(16.0), col, anchor="ma")
        for j, sl in enumerate(sub.split("\n")):
            txt(d, bx + b3_w/2, 488 + j*16, sl, FR(9.6), INK2, anchor="ma")

    rect(d, lx, 554, split_x - 24, 606, fill=STONE, outline=RULE_STRONG, width=1.0, radius=4)
    txt(d, lx + 14, 564, "Limita longitudinală asumată (v3.1): seria UM 0617 documentează un fapt primar cert din dec. 1989;", FI(9.9), INK2)
    txt(d, lx + 14, 582, "comparația cu seriile dec. 1987–1988 va separa prăbușirea terminală de cronicitatea multianuală.", FI(9.9), INK2)

    # RIGHT: Double Negative Control (HIP-024)
    rx = split_x + 26
    rw = W - M - rx
    txt(d, rx, 124, "B. Dublu control negativ (HIP-024)", FSB(13.8), OXFORD)

    # Top right box: Archive burning negative control
    rect(d, rx, 156, W - M, 356, fill=WHITE, outline=OXFORD, width=1.3, radius=6)
    txt(d, rx + 16, 168, "1. Arderea arhivelor DSS pe 22 dec. vs. Morți Faza 2 (N = 40)", FB(11.2), OXFORD)
    txt(d, rx + 16, 188, "8 județe cu ardere la ordin (AR, AG, GR, HR, HD, IL, MH, SJ) vs. 32 fără", FR(9.9), MUTED)

    ab_x0 = rx + 166
    ab_w = W - M - 24 - ab_x0 - 115
    # Bar 1: Cu ardere (4.75)
    txt(d, rx + 16, 224, "Cu ardere arhive (8 jud.)", FB(10.2), FOREST)
    w1 = int(ab_w * 4.75 / 12.0)
    rect(d, ab_x0, 220, ab_x0 + w1, 244, fill=FOREST, radius=3)
    txt(d, ab_x0 + w1 + 8, 224, "4,75 morți/jud. (38 total)", FB(10.0), FOREST)
    # Bar 2: Fără ardere (10.47)
    txt(d, rx + 16, 266, "Restul provinciei (32 jud.)", FR(10.2), INK)
    w2 = int(ab_w * 10.47 / 12.0)
    rect(d, ab_x0, 262, ab_x0 + w2, 286, fill=OXFORD, radius=3)
    txt(d, ab_x0 + w2 + 8, 266, "10,47 morți/jud. (335 total)", FB(10.0), OXFORD)

    rect(d, rx + 16, 304, W - M - 16, 342, fill=FOREST_SOFT, outline=FOREST, width=1.0, radius=4)
    txt(d, (rx + W - M)//2, 316, "REZULTAT NUL: p_mean = 0,4804 · p_rank = 0,5616  (N=41: p_rank = 0,6697)", FMB(9.0), FOREST, anchor="ma")

    # Bottom right box: Vol. 10 Counterintelligence negative control
    rect(d, rx, 374, W - M, 606, fill=WHITE, outline=PETROL, width=1.3, radius=6)
    txt(d, rx + 16, 386, "2. Contraspionaj SRI Vol. 10 (1–17 dec. 1989): 0 rețele URSS", FB(11.2), PETROL)
    txt(d, rx + 16, 406, "Distribuția mențiunilor naționale în notele operative ale Direcției a III-a", FR(9.9), MUTED)

    ci_data = [
        ("German (RFG/RDG)", 14, OXFORD,  "14 mențiuni"),
        ("Francez",           6, OXFORD,  "6 mențiuni"),
        ("American (SUA)",    6, OXFORD,  "6 mențiuni"),
        ("Turc",              5, WARM_BAR,"5 mențiuni"),
        ("Sovietic (URSS)",   3, BURG,    "3 (doar remarci private în fabrici · 0 rețele!)"),
    ]
    cx0 = rx + 148
    cw_max = 175
    cy = 434
    for clbl, cnt, col, note in ci_data:
        txt(d, rx + 16, cy + 3, clbl, FB(10.0) if col == BURG else FR(10.0), col if col == BURG else INK)
        wb = max(6, int(cw_max * cnt / 15.0))
        rect(d, cx0, cy + 1, cx0 + wb, cy + 19, fill=col, radius=2)
        txt(d, cx0 + wb + 8, cy + 3, note, FB(9.6) if col == BURG else FR(9.6), col if col == BURG else INK2)
        cy += 29

    txt(d, rx + 16, 582, "Notă: fondurile UM 0110 (anti-KGB) și UM 0544 lipsesc din Vol. 1–13.", FI(9.6), MUTED)

    footer(d, W, H, "Surse: PRM-1989-sri-fond-11408-vol9 (P67–73, P20, P128), vol10, vol11, vol12, vol13; OFF-2019 (bilanț județe). Script: analyze_pillar2_pillar3.py.")
    save_plate(im, "fig14_orbire_cibernetica_hip023.png")


if __name__ == "__main__":
    make_fig8_hip027()
    make_fig9_hip022()
    make_fig10_hip028()
    make_fig11_hip029()
    make_fig12_hip023()
