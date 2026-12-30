#!/usr/bin/env python3
"""Generează 5 planșe ale lucrării (fundal #FAF9F6, 2160 x 975 px, supraeșantionare Lanczos):
  - Figura 22 -> fig10_arbore_copiere_hip027.png       (HIP-027, Ipoteza IV)
  - Figura 23 -> fig11_selectie_biologica_hip022.png   (HIP-022, Ipoteza V)
  - Figura 27 -> fig12_asincronie_intuneric_hip028.png (HIP-028, Ipoteza IX)
  - Figura 28 -> fig13_semnatura_balistica_hip029.png  (HIP-029, Ipoteza X)
  - Figura 41 -> fig14_orbire_cibernetica_hip023.png   (HIP-023, Anexa E.8)

Numărul și legenda figurii sunt tipărite de lucrare sub imagine și nu apar în imagine.
Toate valorile sunt cele din working-paper/atlas-decembrie-1989-working-paper-v3.md.
Coordonatele sunt logice (1440 x 650); textul nu coboară sub MIN_PX la această lățime.
(Celelalte 9 planșe -> scripturi/generate_macro_figures.py)
"""

import csv
import pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_PUB = ROOT / "figuri"
OUT_PUB.mkdir(parents=True, exist_ok=True)

FONT_SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
FONT_SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"
FONT_MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

PAPER = "#FAF9F6"
STONE = "#F2EFE9"
STONE_DEEP = "#E6E0D6"
WHITE = "#FFFFFF"
RULE = "#D8D2C7"
RULE_STRONG = "#B5ADA0"
INK = "#16181D"
INK2 = "#3A3F4B"
MUTED = "#646A78"

BURG = "#8B1E24"
BURG_SOFT = "#F5E9EA"
OXFORD = "#1D3557"
OXFORD_SOFT = "#ECF0F5"
FOREST = "#245B43"
FOREST_SOFT = "#E9F1ED"
OCHRE = "#9C6718"
OCHRE_SOFT = "#F6F0E2"
PETROL = "#1B5E6E"
PETROL_SOFT = "#E7F1F3"
NIGHT_BG = "#EAECEF"
WARM_BAR = "#B8B0A2"

S = 3  # factor de desenare
EXPORT = 1.5  # factor de export: 1440 -> 2160 px
W, H = 1440, 650
M = 40
MIN_PX = 16


def _font(path, sz):
    if sz < MIN_PX:
        raise ValueError(f"text sub {MIN_PX} px: {sz}")
    return ImageFont.truetype(path, int(round(sz * S)))


def FSB(sz):
    return _font(FONT_SERIF_B, sz)


def FB(sz):
    return _font(FONT_SANS_B, sz)


def FR(sz):
    return _font(FONT_SANS_R, sz)


def FI(sz):
    return _font(FONT_SANS_I, sz)


def FMB(sz):
    return _font(FONT_MONO_B, sz)


def sc(v):
    return int(round(v * S))


def ro(n, dec=None):
    """Număr în format românesc: 12.600 sau 4,75."""
    s = f"{n:,}" if dec is None else f"{n:,.{dec}f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def canvas():
    im = Image.new("RGB", (W * S, H * S), PAPER)
    return im, ImageDraw.Draw(im)


def line(d, x0, y0, x1, y1, color=RULE, width=1.0):
    d.line([x0 * S, y0 * S, x1 * S, y1 * S], fill=color, width=max(1, sc(width)))


def dashed(d, x0, y0, x1, y1, color=RULE_STRONG, width=1.6, dash=8, gap=5):
    """Linie întreruptă, orizontală sau verticală."""
    n = max(abs(x1 - x0), abs(y1 - y0))
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    t = 0
    while t < n:
        e = min(t + dash, n)
        line(d, x0 + ux * t, y0 + uy * t, x0 + ux * e, y0 + uy * e, color, width)
        t += dash + gap


def rect(d, x0, y0, x1, y1, fill=None, outline=None, width=1.0, radius=0):
    box = [x0 * S, y0 * S, x1 * S, y1 * S]
    w = max(1, sc(width)) if outline else 0
    if radius > 0:
        d.rounded_rectangle(box, radius=sc(radius), fill=fill, outline=outline, width=w)
    else:
        d.rectangle(box, fill=fill, outline=outline, width=w)


def tw(d, s, font):
    return d.textlength(s, font=font) / S


def txt(d, x, y, s, font, fill=INK, anchor="la", maxw=None):
    """Scrie textul; semnalează eroare dacă depășește lățimea disponibilă."""
    if maxw is not None and tw(d, s, font) > maxw:
        raise ValueError(f"text prea lat ({tw(d, s, font):.0f} > {maxw}): {s}")
    d.text((x * S, y * S), s, font=font, fill=fill, anchor=anchor)


def arrow(d, x0, y0, x1, y1, color, width=3.0, dash=False):
    """Săgeată orizontală sau verticală."""
    n = max(abs(x1 - x0), abs(y1 - y0))
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 12 * ux, y1 - 12 * uy
    (dashed if dash else line)(d, x0, y0, bx, by, color, width)
    d.polygon(
        [
            (x1 * S, y1 * S),
            ((bx - 7 * uy) * S, (by - 7 * ux) * S),
            ((bx + 7 * uy) * S, (by + 7 * ux) * S),
        ],
        fill=color,
    )


def dot(d, x, y, r, fill, outline=WHITE, width=1.4):
    d.ellipse(
        [(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S],
        fill=fill,
        outline=outline,
        width=sc(width),
    )


def save_plate(im, name):
    final = im.resize((int(W * EXPORT), int(H * EXPORT)), Image.Resampling.LANCZOS)
    p1 = OUT_PUB / name
    final.save(p1, dpi=(300, 300), optimize=True)
    print(f"Saved {name}: {final.size} ({p1.stat().st_size:,} bytes)")


# ==============================================================================
# Figura 22 (HIP-027, Ipoteza IV): textele comune dintre documentele oficiale
# ==============================================================================
# Limitele capitolelor I–VII în volumul integral din 2019, în unități lexicale (CAP_2019I din analyze_pillar2_pillar3.py)
CAP_I, CAP_VIII = 921, 42730
SINTEZA_SOFT = "#A9C7B8"


def make_fig8_hip027():
    im, d = canvas()
    split_x = 952
    line(d, split_x, 24, split_x, H - 24, RULE, 1.2)

    # A. Textul comun, în ambele sensuri: fiecare bară este documentul întreg, cu pasajele la locul lor
    lx, rx1 = M, 924
    bw = rx1 - lx
    poz = []
    for f in ("pozitii_text_comun.csv", "pozitii_text_comun_2019_integral.csv"):
        with open(ROOT / "date" / f, encoding="utf-8", newline="") as fh:
            poz += list(csv.DictReader(fh))

    def randuri(doc, cu):
        return [r for r in poz if r["document"] == doc and r["comun_cu"] == cu]

    def suma(doc, cu, cat=None):
        return sum(
            int(r["sfarsit"]) - int(r["inceput"])
            for r in randuri(doc, cu)
            if cat in (None, r["categorie"])
        )

    def total(doc):
        return next(int(r["cuvinte_document"]) for r in poz if r["document"] == doc)

    def proc(n, t):
        return ro(100 * n / t, 1) + "%"

    def bara(y0, y1, doc, straturi):
        rect(d, lx, y0, rx1, y1, fill=STONE_DEEP)
        k = bw / total(doc)
        for cu, culori in straturi:
            for r in randuri(doc, cu):
                a, b = lx + int(r["inceput"]) * k, lx + int(r["sfarsit"]) * k
                rect(
                    d,
                    a,
                    y0,
                    max(b, a + 1 / S),
                    y1,
                    fill=culori if isinstance(culori, str) else culori[r["categorie"]],
                )

    def antet(y, titlu, doc):
        txt(d, lx, y, titlu, FB(19), INK)
        txt(
            d,
            rx1,
            y + 1,
            f"{ro(total(doc))} {'cuvinte' if 0 < total(doc) % 100 < 20 else 'de cuvinte'} = 100%",
            FR(17),
            INK2,
            anchor="ra",
        )

    def pondere(x, y, doc, cu, text, col, latime):
        n = suma(doc, cu)
        s_ = proc(n, total(doc))
        txt(d, x, y, s_, FSB(25), col)
        dx = tw(d, s_, FSB(25)) + 10
        txt(d, x + dx, y + 9, text.format(ro(n)), FR(17), col, maxw=latime - dx)

    txt(d, lx, 16, "A. Partea comună cu celelalte documente", FSB(20), OXFORD, maxw=bw)
    SEN, P19, P22, SIN = (
        "Senat 1994",
        "Rechizitoriu 2019 integral",
        "Rechizitoriu 2022",
        "Sinteza 1990-1994",
    )
    x2 = lx + bw / 2 + 6

    antet(52, "Raportul Comisiei Senatoriale (1994)", SEN)
    bara(78, 108, SEN, [("SRI", OXFORD), (P19, BURG)])
    pondere(lx, 112, SEN, "SRI", "provine din notele SRI: {} de cuvinte", OXFORD, bw / 2 - 10)
    pondere(x2, 112, SEN, P19, "se regăsește în rechizitoriul din 2019: {}", BURG, bw / 2 - 10)

    antet(166, "Rechizitoriul din 2019 (volumul I integral)", P19)
    cat = {
        "proza_neatribuita": BURG,
        "document_tert": OCHRE,
        "citat_senat": OXFORD,
        "sinteza_parchet": FOREST,
    }
    bara(192, 234, P19, [(SIN, SINTEZA_SOFT), (SEN, cat)])
    k19 = bw / total(P19)
    a, b = lx + CAP_I * k19, lx + CAP_VIII * k19
    c17 = sum(
        int(r["sfarsit"]) - int(r["inceput"])
        for r in randuri(P19, SEN)
        if int(r["inceput"]) < CAP_VIII
    )
    crest = suma(P19, SEN) - c17
    for x0, x1, t in [
        (a, b, f"cap. I–VII: {proc(c17, CAP_VIII - CAP_I)}"),
        (
            b + 5,
            rx1,
            f"evenimentele de după 22 decembrie, probele, dispozitivul: {proc(crest, total(P19) - (CAP_VIII - CAP_I))}",
        ),
    ]:
        line(d, x0, 242, x1, 242, INK2, 1.4)
        line(d, x0, 237, x0, 242, INK2, 1.4)
        line(d, x1, 237, x1, 242, INK2, 1.4)
        txt(d, (x0 + x1) / 2, 246, t, FR(17), INK2, anchor="ma", maxw=x1 - x0)
    pondere(lx, 270, P19, SEN, "comun cu Raportul: {} de cuvinte, din care:", BURG, bw / 2 + 40)
    rect(d, x2 + 62, 279, x2 + 77, 294, fill=SINTEZA_SOFT)
    pondere(x2 + 83, 270, P19, SIN, "citat din Sinteza*: {} cuvinte", FOREST, bw / 2 - 90)
    x = lx
    for c, t in [
        ("proza_neatribuita", "proză neatribuită"),
        ("citat_senat", "citate atribuite"),
        ("document_tert", "documente terțe"),
        ("sinteza_parchet", "sintezele Parchetului"),
    ]:
        rect(d, x, 313, x + 15, 328, fill=cat[c])
        s_ = f"{t}: {ro(suma(P19, SEN, c))}"
        txt(d, x + 21, 310, s_, FR(17), INK2)
        x += 21 + tw(d, s_, FR(17)) + 22

    antet(362, "Rechizitoriul din 2022 (volumul public)", P22)
    bara(388, 430, P22, [(P19, "#8FB3BC"), (SEN, BURG)])
    pondere(
        lx,
        434,
        P22,
        P19,
        "comun cu rechizitoriul din 2019: {} de cuvinte; din acesta reapar "
        + proc(suma(P19, P22), total(P19)),
        PETROL,
        bw,
    )
    pondere(
        lx,
        468,
        P22,
        SEN,
        "comun cu Raportul Senatului: {} de cuvinte, niciun citat atribuit",
        BURG,
        bw,
    )

    rect(d, lx, 520, rx1, 622, fill=OCHRE_SOFT, outline=OCHRE, width=1.2, radius=5)
    for j, (t, f, c) in enumerate(
        [
            (
                "Izvor comun dovedit: Sinteza, pentru 215 cuvinte. Pentru rest, direcția preluării este incertă.",
                FB(17),
                OCHRE,
            ),
            (
                "*Sinteza Parchetelor Militare (1990–1994), folosită și de Comisia Senatorială.",
                FR(17),
                INK2,
            ),
            (
                "Pasaje de cel puțin 12 cuvinte, fără dublă numărare. Între SRI și rechizitorii: niciunul.",
                FR(17),
                INK2,
            ),
        ]
    ):
        txt(d, lx + 16, 531 + j * 28, t, f, c, maxw=bw - 32)

    # B. Raportul Tismăneanu
    rx = split_x + 28
    rw = W - M - rx
    txt(d, rx, 16, "B. Raportul Tismăneanu (2006)", FSB(20), OXFORD)
    rect(d, rx, 58, W - M, 172, fill=STONE, outline=RULE_STRONG, width=1.5, radius=6)
    txt(d, rx + 40, 115, "1", FSB(56), BURG, anchor="mm")
    for j, (t, f, c) in enumerate(
        [
            ("pasaj comun cu restul corpusului", FB(18), BURG),
            ("19 cuvinte: definiția genocidului", FR(17), INK2),
            ("din Codul penal", FR(17), INK2),
        ]
    ):
        txt(d, rx + 80, 80 + j * 26, t, f, c, maxw=rw - 90)

    # C. Ordinea orașelor
    txt(d, rx, 204, "C. Abateri comune de la ordinea", FSB(20), OXFORD, maxw=rw)
    txt(d, rx, 231, "alfabetică: Senat și rechizitorii", FSB(20), OXFORD, maxw=rw)
    rows = [
        ("Buzău", "înainte de Brașov", "3!"),
        ("Constanța", "înainte de Caransebeș", "3!"),
        ("Lugoj", "înainte de Hunedoara", "2!"),
        ("Turda", "înainte de Târgu-Mureș", "3!"),
    ]
    y = 280
    for i, (a, b, perm) in enumerate(rows):
        h = 66 if i == 3 else 48
        rect(d, rx, y, W - M, y + h, fill=WHITE, outline=RULE_STRONG, width=1.0, radius=4)
        txt(d, rx + 16, y + 24, a, FB(18), BURG, anchor="lm")
        txt(d, rx + 118, y + 24, b, FR(18), INK, anchor="lm", maxw=230)
        if i == 3:
            txt(d, rx + 118, y + 47, "și de Târgoviște", FR(18), INK, anchor="lm")
        txt(d, W - M - 18, y + h / 2, perm, FMB(19), OXFORD, anchor="rm")
        y += h + 9
    rect(d, rx, 540, W - M, 612, fill=OXFORD_SOFT, outline=OXFORD, width=1.4, radius=5)
    txt(
        d,
        rx + rw / 2,
        563,
        "1 / (3! × 3! × 2! × 3!) = 1/432",
        FMB(18),
        OXFORD,
        anchor="mm",
        maxw=rw - 16,
    )
    txt(
        d,
        rx + rw / 2,
        591,
        "probabilitate orientativă: 0,0023",
        FR(17),
        INK2,
        anchor="mm",
        maxw=rw - 16,
    )

    save_plate(im, "fig10_arbore_copiere_hip027.png")


# ==============================================================================
# Figura 23 (HIP-022, Ipoteza V): mențiunile nominale ale actorilor
# ==============================================================================
def make_fig9_hip022():
    im, d = canvas()
    split_x = 1000
    line(d, split_x, 24, split_x, H - 24, RULE, 1.2)

    # A. Zece dintre cei 26 de actori
    lx = M
    txt(d, lx, 16, "A. Ponderea din mențiuni, pentru zece dintre cei 26 de actori", FSB(20), OXFORD)
    for x, lab, fl, oc, tc in [
        (lx, "Senat 1994", OXFORD, None, OXFORD),
        (lx + 140, "Parchet 2019", WARM_BAR, None, INK2),
        (lx + 300, "Parchet 2022", BURG, None, BURG),
        (lx + 460, "inculpat", BURG_SOFT, BURG, BURG),
    ]:
        rect(d, x, 54, x + 18, 70, fill=fl, outline=oc, width=1.0)
        txt(d, x + 25, 62, lab, FB(17), tc, anchor="lm")
    txt(d, split_x - 22, 45, "Raportul", FB(16), MUTED, anchor="ra")
    txt(d, split_x - 22, 63, "Tismăneanu", FB(16), MUTED, anchor="ra")

    with open(ROOT / "date" / "mentiuni_actori_rapoarte.csv", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    serii = [
        ("senat_1994", OXFORD, OXFORD),
        ("rechizitoriu_2019_integral", WARM_BAR, INK2),
        ("rechizitoriu_2022", BURG, BURG),
    ]
    tot = {c: sum(int(r[c]) for r in rows) for c, _, _ in serii}
    actori = [
        "Ion Iliescu",
        "Gelu Voican Voiculescu",
        "gl. Iosif Rus",
        "gl. Nicolae Militaru",
        "gl. Victor Stănculescu",
        "gl. Nicolae Eftimescu",
        "gl. Vasile Milea",
        "gl. Ștefan Gușă",
        "comandantul garnizoanei Sibiu",
        "gl. Constantin Nuță",
    ]
    data = [next(r for r in rows if r["actor"] == a) for a in actori]
    bx0 = lx + 222
    bmax = 530
    max_pct = 30.0
    y0, row_h = 86, 54
    for r in data:
        ind, absent = r["inculpat"] == "da", r["absent_din_tismaneanu"] == "da"
        name = r["actor"].replace("comandantul", "cmdt.")
        if ind:
            rect(d, lx - 8, y0, split_x - 14, y0 + row_h - 3, fill=BURG_SOFT)
        txt(
            d,
            lx,
            y0 + 25,
            name,
            FB(17.5) if ind else FR(17.5),
            BURG if ind else INK,
            anchor="lm",
            maxw=214,
        )
        for k, (c, col, tc) in enumerate(serii):
            pct = 100.0 * int(r[c]) / tot[c]
            by = y0 + 2 + k * 16
            w = max(2, bmax * pct / max_pct)
            rect(d, bx0, by, bx0 + w, by + 13, fill=col)
            txt(d, bx0 + w + 6, by + 6.5, f"{ro(pct, 1)}%", FB(16), tc, anchor="lm")
        if r["actor"].startswith("comandantul"):
            txt(
                d,
                bx0 + 110,
                y0 + 25,
                "ofițer de rang mediu, desemnat prin funcție",
                FR(16.5),
                MUTED,
                anchor="lm",
            )
        txt(
            d,
            split_x - 22,
            y0 + 25,
            "absent" if absent else "menționat",
            FR(16.5),
            MUTED if absent else FOREST,
            anchor="rm",
        )
        y0 += row_h
        if not ind:
            line(d, lx, y0 - 1.5, split_x - 22, y0 - 1.5, RULE, 0.8)
    line(d, bx0, 86, bx0, y0 - 2, RULE_STRONG, 1.2)

    # B. Ponderea celor trei inculpați
    rx = split_x + 26
    rw = W - M - rx
    txt(d, rx, 16, "B. Cei trei inculpați, împreună", FSB(20), OXFORD, maxw=rw)
    y = 58
    inc = {c: 100.0 * sum(int(r[c]) for r in rows if r["inculpat"] == "da") / tot[c] for c in tot}
    for lab, (c, col, tc) in zip(("Senat 1994", "Parchet 2019", "Parchet 2022"), serii):
        pct = inc[c]
        txt(d, rx, y + 17, lab, FB(17), tc, anchor="lm")
        w = 170 * pct / max(inc.values())
        rect(d, rx + 118, y, rx + 118 + w, y + 34, fill=col)
        txt(
            d,
            rx + 118 + w + 8,
            y + 17,
            f"{ro(pct, 1)}%",
            FB(20),
            tc,
            anchor="lm",
            maxw=rw - 118 - w - 8,
        )
        y += 44

    # C. Corelația de rang
    line(d, rx, 206, W - M, 206, RULE, 1.2)
    txt(d, rx, 218, "C. Corelația de rang cu Senatul", FSB(20), OXFORD, maxw=rw)
    cw = (rw - 14) / 2
    for i, (lab, val, col, bg) in enumerate(
        [("2019", "+0,399", INK2, STONE), ("2022", "+0,435", BURG, BURG_SOFT)]
    ):
        cx = rx + i * (cw + 14)
        rect(d, cx, 258, cx + cw, 340, fill=bg, outline=col, width=1.3, radius=6)
        txt(d, cx + cw / 2, 278, f"Parchet {lab}", FB(17), col, anchor="mm")
        txt(d, cx + cw / 2, 312, f"ρ = {val}", FMB(20), col, anchor="mm", maxw=cw - 10)
    txt(d, rx, 352, "26 de actori; în extrasul din 2019: +0,089", FR(17), INK2, maxw=rw)

    # D. Actori fără mențiuni nominale
    line(d, rx, 392, W - M, 392, RULE, 1.2)
    txt(d, rx, 404, "D. Actori mascați sau absenți", FSB(20), OXFORD, maxw=rw)
    y = 444
    for n, lab, col in [
        (7, "mascați în extrasul din 2019", INK2),
        (16, "absenți din Raportul Tismăneanu", OCHRE),
    ]:
        txt(d, rx, y, f"{n} din 26", FB(20), col)
        txt(d, rx + 96, y + 3, lab, FR(16.5), INK2, maxw=rw - 94)
        for i in range(26):
            x = rx + i * (rw / 26)
            rect(
                d,
                x,
                y + 34,
                x + rw / 26 - 3,
                y + 54,
                fill=col if i < n else WHITE,
                outline=col,
                width=1.0,
            )
        y += 86

    save_plate(im, "fig11_selectie_biologica_hip022.png")


# ==============================================================================
# Figura 27 (HIP-028, Ipoteza IX): ora primului foc terestru
# ==============================================================================
def make_fig10_hip028():
    im, d = canvas()
    px0, px1 = 232, W - M
    py0, py1 = 50, 596
    h_min, h_max = 11.2, 45.5

    def hx(h):
        return px0 + (px1 - px0) * (h - h_min) / (h_max - h_min)

    nights = ((hx(16.75), hx(31.83)), (hx(40.75), px1))

    # Legenda culorilor
    x = M
    for lab, col, hollow in [
        ("ziua", OCHRE, False),
        ("după apus, înaintea alarmelor TVR", OXFORD, False),
        ("în intervalul alarmelor", PETROL, False),
        ("după alarmele TVR", BURG, False),
        ("ora din rechizitoriul din 2022", BURG, True),
    ]:
        dot(d, x + 8, 26, 7.5, PAPER if hollow else col, col, 2.2)
        txt(d, x + 22, 26, lab, FR(17), INK2, anchor="lm")
        x += 22 + tw(d, lab, FR(17)) + 34

    for a, b in nights:
        rect(d, a, py0, b, py1, fill=NIGHT_BG)
    for xm, lab, col in [
        (hx(14.1), "22 dec., ziua", OCHRE),
        (
            (nights[0][0] + nights[0][1]) / 2,
            "noaptea 22/23 dec. (apus convențional: 16:45)",
            OXFORD,
        ),
        (hx(36.3), "23 dec., ziua", OCHRE),
        ((nights[1][0] + nights[1][1]) / 2, "23 dec., seara", OXFORD),
    ]:
        txt(d, xm, py0 + 15, lab, FB(17), col, anchor="mm")

    # (oraș, distanța față de București, ora, notă, culoare)
    cities = [
        ("Sibiu", "215 km", 12.00, "circa 12:00, foc asupra mulțimii", OCHRE),
        ("București", "0 km", 18.50, "18:30, Piața Palatului", OXFORD),
        ("Timișoara", "409 km", 19.00, "după 19:00, Piața Operei", OXFORD),
        (
            "Hunedoara",
            "293 km",
            20.67,
            "20:40, ținte aeriene raportate și atacuri asupra cazărmilor (Senat)",
            PETROL,
        ),
        ("Reșița", "343 km", 22.00, "22:00, foc asupra unităților militare (Senat)", BURG),
        ("Arad", "421 km", 23.00, "23:00, cartuș de avertisment; există versiuni concurente", BURG),
        ("Constanța", "203 km", None, "oră neconsemnată; tir naval și antiaerian", MUTED),
        ("Târgoviște", "75 km", 24.25, "00:15, UM 01417", BURG),
        ("Turda", "299 km", 26.00, "02:00, UM 01291", BURG),
        ("Brașov", "141 km", 26.50, "02:30, foc asupra unei Dacii 1300", BURG),
        (
            "Craiova",
            "183 km",
            29.50,
            "cel târziu 05:30, foc asupra unităților militare (Senat)",
            BURG,
        ),
        ("Brăila", "173 km", 41.00, "17:00 (Senat) sau 19:50 (rechizitoriul din 2022)", BURG),
        ("Buzău", "98 km", None, "nedatat, surse divergente", MUTED),
        ("Caransebeș", "324 km", None, "noaptea 24/25 dec., la peste două zile după Sibiu", BURG),
    ]
    step = 36.4
    ry0 = py0 + 53
    for i in range(len(cities)):
        line(d, px0, ry0 + i * step, px1, ry0 + i * step, RULE, 0.8)

    rect(d, hx(20.5), py0 + 30, hx(21.0), py1, fill="#EBCFD1")
    dashed(d, hx(12.1), py0 + 30, hx(12.1), py1, MUTED, 1.4)

    def nota(x, y, s, font, fill, anchor="lm"):
        """Text pe fond opac, ca liniile de reper să nu treacă prin litere."""
        w = tw(d, s, font)
        a = (x if anchor == "lm" else x - w) - 4
        b = a + w + 8
        rect(d, a, y - 11, b, y + 11, fill=PAPER)
        for n0, n1 in nights:
            if max(a, n0) < min(b, n1):
                rect(d, max(a, n0), y - 11, min(b, n1), y + 11, fill=NIGHT_BG)
        if b > px1 + 1:
            raise ValueError(f"notă ieșită din grafic: {s}")
        txt(d, x, y, s, font, fill, anchor=anchor)

    r = 8
    for i, (name, dist, hr, note, col) in enumerate(cities):
        ry = ry0 + i * step
        txt(d, M, ry, name, FB(18), MUTED if name == "Buzău" else INK, anchor="lm")
        txt(d, px0 - 14, ry, dist, FR(16.5), MUTED, anchor="rm")
        if name == "Constanța":
            # noaptea de 22/23 dec., de la apus la răsărit; sursa nu indică ora (Senat, Partea VII, L657–679)
            rect(
                d,
                hx(16.75),
                ry - 7,
                hx(31.83),
                ry + 7,
                fill=STONE,
                outline=RULE_STRONG,
                width=1.4,
                radius=4,
            )
            nota(hx(31.83) + 10, ry, note, FR(17), INK2)
        elif name == "Buzău":
            # seara de 22 dec. (OFF-2019 L1408) – 23 dec., circa 12:00 (Senat, Partea VII, L205)
            x0b, x1b = hx(16.75), hx(36.0)
            rect(d, x0b, ry - 8, x1b, ry + 8, fill=STONE)
            xs = x0b - 16
            while xs < x1b:
                t0 = max(0.0, (x0b - xs) / 16.0)
                t1 = min(1.0, (x1b - xs) / 16.0)
                if t0 < t1:
                    line(
                        d,
                        xs + 16 * t0,
                        ry + 8 - 16 * t0,
                        xs + 16 * t1,
                        ry + 8 - 16 * t1,
                        RULE_STRONG,
                        1.2,
                    )
                xs += 9
            rect(d, x0b, ry - 8, x1b, ry + 8, outline=RULE_STRONG, width=1.4)
            nota(x1b + 10, ry, note, FI(17), MUTED)
        elif name == "Caransebeș":
            nota(px1 - 34, ry, note, FR(17), INK2, anchor="rm")
            arrow(d, px1 - 28, ry, px1 - 2, ry, col, 3.0)
        elif name == "Brăila":
            nota(hx(hr) - 14, ry, note, FR(17), INK2, anchor="rm")
            dot(d, hx(hr), ry, r, col)
            dot(d, hx(43.83), ry, r, NIGHT_BG, col, 2.4)
        else:
            nota(
                max(hx(hr) + 14, hx(21.0) + 6) if name == "Hunedoara" else hx(hr) + 14,
                ry,
                note,
                FR(17),
                INK2,
            )
            dot(d, hx(hr), ry, r, col)

    nota(hx(21.0) + 8, ry0, "valul de alarme TVR (circa 20:30–21:00)", FB(17), BURG)
    nota(hx(12.1) + 8, ry0 + 13 * step, "plecarea lui N. Ceaușescu (12:06)", FI(16.5), MUTED)

    line(d, px0, py1, px1, py1, INK, 1.6)
    for h, lab in [
        (12, "12:00"),
        (16, "16:00"),
        (20, "20:00"),
        (24, "00:00"),
        (28, "04:00"),
        (32, "08:00"),
        (36, "12:00"),
        (40, "16:00"),
        (44, "20:00"),
    ]:
        line(d, hx(h), py1, hx(h), py1 + 7, INK, 1.4)
        txt(d, hx(h), py1 + 20, lab, FR(17), INK2, anchor="mm")

    save_plate(im, "fig12_asincronie_intuneric_hip028.png")


# ==============================================================================
# Figura 28 (HIP-029, Ipoteza X): muniția raportată la numărul morților
# Imaginea este tipărită mai îngust decât celelalte, deci textul este mai mare.
# ==============================================================================
def make_fig11_hip029():
    im, d = canvas()

    # A. Cartușe la un deces
    txt(d, M, 14, "A. Cartușe la un deces", FSB(25), OXFORD)
    bx0 = 372
    bmax = 560
    y = 66
    for loc, sub, val, calc, col in [
        (
            "România",
            "22–30 decembrie; trase de MApN",
            14702,
            "circa 12.600.000 de cartușe / 857 de morți",
            BURG,
        ),
        (
            "Otopeni",
            "cartușele unui singur regiment",
            9961,
            "478.141 de cartușe / 48 de morți",
            OCHRE,
        ),
        (
            "Brașov, centru",
            "noaptea 22/23 decembrie",
            7963,
            "310.559 de cartușe / 39 de morți",
            OXFORD,
        ),
    ]:
        txt(d, M, y + 16, loc, FB(23), INK, anchor="lm")
        txt(d, M, y + 43, sub, FR(20.5), INK2, anchor="lm", maxw=bx0 - M - 12)
        w = bmax * val / 14702
        rect(d, bx0, y, bx0 + w, y + 58, fill=col, radius=3)
        txt(d, bx0 + w - 16, y + 29, ro(val), FB(28), WHITE, anchor="rm")
        txt(d, bx0 + w + 16, y + 29, calc, FR(22), INK, anchor="lm", maxw=W - M - bx0 - w - 16)
        y += 78

    line(d, M, 316, W - M, 316, RULE, 1.4)
    split_x = 720
    line(d, split_x, 334, split_x, H - 24, RULE, 1.4)

    # B. Brașov, pe categorii de trăgători; suspecții
    rx1 = split_x - 30
    txt(d, M, 330, "B. Brașov: cartușe, pe categorii de trăgători", FSB(25), OXFORD)
    bw = rx1 - M
    w1 = bw * 0.869
    rect(d, M, 380, M + w1, 432, fill=OXFORD)
    rect(d, M + w1, 380, rx1, 432, fill=WARM_BAR)
    txt(d, M + w1 / 2, 406, "militarii MApN: 86,9%", FB(24), WHITE, anchor="mm")
    txt(d, rx1, 442, "celelalte categorii", FR(21), INK2, anchor="ra")

    txt(d, M, 488, "C. Suspecții de terorism", FSB(25), OXFORD)
    rect(d, M, 536, rx1, 616, fill=FOREST_SOFT, outline=FOREST, width=1.6, radius=6)
    txt(d, M + 20, 576, "1.425", FB(36), FOREST, anchor="lm")
    txt(
        d,
        M + 136,
        562,
        "de suspecți, niciun caz probat",
        FB(22),
        FOREST,
        anchor="lm",
        maxw=bw - 146,
    )
    txt(d, M + 136, 591, "potrivit rechizitoriilor", FR(21), INK2, anchor="lm")

    # D. Expertizele criminalistice cunoscute
    rx = split_x + 30
    txt(d, rx, 330, "D. Șase expertize criminalistice, 1990–1991", FSB(25), OXFORD, maxw=W - M - rx)
    y = 380
    for n, l1, l2, col in [
        (3, "muniție din dotarea armatei", "5,45 mm și 7,62 mm", OXFORD),
        (2, "muniție de vânătoare", "netrasă", WARM_BAR),
        (1, "glonț de 9 mm", "neatribuit", BURG),
    ]:
        for i in range(3):
            if i < n:
                rect(d, rx + i * 50, y + 6, rx + i * 50 + 42, y + 48, fill=col, radius=4)
        txt(d, rx + 176, y + 27, str(n), FB(34), INK2 if col == WARM_BAR else col, anchor="lm")
        txt(d, rx + 216, y + 14, l1, FB(22), INK, anchor="lm", maxw=W - M - rx - 216)
        txt(d, rx + 216, y + 42, l2, FR(21), INK2, anchor="lm")
        y += 68
    txt(
        d,
        rx,
        603,
        "Niciun obiect examinat nu este legat de o victimă.",
        FR(21),
        INK2,
        anchor="lm",
        maxw=W - M - rx,
    )

    save_plate(im, "fig13_semnatura_balistica_hip029.png")


# ==============================================================================
# Figura 41 (HIP-023, Anexa E.8): producția de energie raportată și cea reală
# ==============================================================================
def make_fig12_hip023():
    im, d = canvas()
    split_x = 850
    line(d, split_x, 24, split_x, H - 24, RULE, 1.2)

    # A. Producția de energie, 4 decembrie
    txt(d, M, 16, "A. Producția de energie la 4 decembrie 1989 (MW)", FSB(20), OXFORD)
    x = M
    for lab, col, tc in [
        ("programat", WARM_BAR, INK2),
        ("raportat", BURG, BURG),
        ("real, potrivit unei note a Securității", OXFORD, OXFORD),
    ]:
        rect(d, x, 54, x + 18, 70, fill=col)
        txt(d, x + 25, 62, lab, FB(17), tc, anchor="lm")
        x += 25 + tw(d, lab, FB(17)) + 30

    bx0 = 222
    scale = (split_x - 30 - bx0 - 70) / 8686
    groups = [
        (
            "Valori medii",
            [
                (("Cărbune",), [(4250, WARM_BAR), (3610, BURG), (2830, OXFORD)]),
                (("Patru", "hidrocentrale"), [(None, BURG), (550, OXFORD)]),
            ],
        ),
        (
            "La ora 06:30",
            [
                (("Cărbune",), [(3659, BURG), (3053, OXFORD)]),
                (("Hidrocentrale",), [(1132, BURG), (1996, OXFORD)]),
                (("Producție totală",), [(8489, BURG), (8686, OXFORD)]),
            ],
        ),
    ]
    y = 88
    bh, pitch = 24, 27
    for title, rows in groups:
        txt(d, M, y, title, FB(18.5), PETROL)
        line(d, M + tw(d, title, FB(18.5)) + 14, y + 12, split_x - 30, y + 12, RULE, 1.2)
        y += 33
        for labs, bars in rows:
            mid = y + (len(bars) * pitch - 3) / 2
            for j, l in enumerate(labs):
                txt(
                    d,
                    M,
                    mid + (j - (len(labs) - 1) / 2) * 21,
                    l,
                    FR(18),
                    INK,
                    anchor="lm",
                    maxw=bx0 - M - 8,
                )
            for val, col in bars:
                tc = INK2 if col == WARM_BAR else col
                if val is None:
                    rect(d, bx0, y, bx0 + 3, y + bh, fill=col)
                    txt(d, bx0 + 12, y + bh / 2, "neraportat", FB(18), tc, anchor="lm")
                else:
                    rect(d, bx0, y, bx0 + val * scale, y + bh, fill=col)
                    txt(d, bx0 + val * scale + 9, y + bh / 2, ro(val), FB(18), tc, anchor="lm")
                y += pitch
            y += 16
        y += 10

    rect(d, M, 566, split_x - 30, 616, fill=PETROL_SOFT, outline=PETROL, width=1.3, radius=5)
    txt(
        d,
        (M + split_x - 30) / 2,
        591,
        "Rezerva lacurilor, estimată: circa 70 de zile, apoi 50 (12–13 decembrie)",
        FB(18),
        PETROL,
        anchor="mm",
        maxw=split_x - 90,
    )

    # B. Diferența raportat - real, 4–8 decembrie (Anexa E.8)
    rx = split_x + 28
    rw = W - M - rx
    txt(d, rx, 16, "B. Raportat minus real, 4–8 decembrie (MW)", FSB(20), OXFORD, maxw=rw)
    x = rx
    for lab, col in [("cărbune", BURG), ("hidrocentrale", PETROL)]:
        rect(d, x, 54, x + 18, 70, fill=col)
        txt(d, x + 25, 62, lab, FB(17), col, anchor="lm")
        x += 25 + tw(d, lab, FB(17)) + 30
    serie = [  # zi, (cărbune raportat, real), (hidrocentrale raportat, real)
        (4, (3659, 3053), (1132, 1996)),
        (5, (3511, 3351), (808, 1986)),
        (6, (3456, 3194), (1065, 1740)),
        (7, (3794, 3620), (1154, 1677)),
        (8, (3240, 3234), (1618, 1704)),
    ]
    lab_w, val_w = 74, 74
    sc_b = (rw - lab_w - 2 * val_w) / (1178 + 606)
    x0 = rx + lab_w + val_w + 1178 * sc_b
    line(d, x0, 92, x0, 548, INK2, 1.6)
    y = 100
    for zi, carb, hidro in serie:
        txt(d, rx, y + 33, f"{zi} dec.", FB(18), INK, anchor="lm")
        for k, ((rap, real), col) in enumerate([(carb, BURG), (hidro, PETROL)]):
            dif, yy = rap - real, y + k * 34
            xa, xb = sorted((x0, x0 + dif * sc_b))
            rect(d, xa, yy, max(xb, xa + 2), yy + 30, fill=col)
            et = ("+" if dif > 0 else "−") + ro(abs(dif))
            txt(
                d,
                (xb + 8) if dif > 0 else (xa - 8),
                yy + 15,
                et,
                FB(18),
                col,
                anchor="lm" if dif > 0 else "rm",
            )
        y += 90
    rect(d, rx, 566, W - M, 616, fill=STONE, outline=RULE_STRONG, width=1.2, radius=5)
    txt(
        d,
        rx + rw / 2,
        591,
        "Cărbune: supraraportare; hidrocentrale: subraportare",
        FB(18),
        INK2,
        anchor="mm",
        maxw=rw - 16,
    )

    save_plate(im, "fig14_orbire_cibernetica_hip023.png")


if __name__ == "__main__":
    make_fig8_hip027()
    make_fig9_hip022()
    make_fig10_hip028()
    make_fig11_hip029()
    make_fig12_hip023()
