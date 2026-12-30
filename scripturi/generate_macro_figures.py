#!/usr/bin/env python3
"""
Generează 9 dintre figurile lucrării (PNG, 300 DPI, desenate la dimensiune dublă și micșorate
prin filtrul Lanczos). Numerele sunt cele din lucrare, în ordinea apariției; numele fișierelor nu
se schimbă odată cu ele. Legenda fiecărei figuri este tipărită sub imagine, de aceea imaginile nu
conțin număr, titlu sau trimitere la capitol.

  Fig. 3   -> fig5_metodologie_pipeline.png                   (Metodologie)
  Fig. 18  -> fig1_harta_romania_hip016.png                   (Ipoteza I · HIP-016)
  Fig. 19  -> fig4_anatomia_pacii_perechi_oglinda_hip019.png  (Ipoteza II · HIP-019)
  Fig. 20  -> fig2_graf_motor_bistratificat_hip017.png        (Ipoteza III · HIP-017 + HIP-007)
  Fig. 21  -> fig9_anatomia_bucurestiului_480_hip020.png      (București · HIP-020)
  Fig. 24  -> fig8_audit_nlp_terorist_20dec_v2.png            (Ipoteza VI · HIP-003)
  Fig. 25  -> fig7_audit_matematic_si_cedo_v2.png             (Ipoteza VII · HIP-011 + HIP-013)
  Fig. 26  -> fig6_audit_pista_sovietica_v2.png     (Ipoteza VIII · HIP-012 + HIP-010 + HIP-005)
  Fig. 40  -> fig3_doua_revolutii_decuplate_hip018.png        (Ipoteza I · HIP-018)
  (Fig. 22, 23, 27, 28 și 41 -> scripturi/generate_pillar3_figures.py)

Datele și textele figurilor sunt scrise în program; numai contururile județelor se citesc din
fișier. Coordonatele și mărimile sunt în pixeli ai imaginii finale; înmulțirea cu SCARA se face
în funcțiile de desen.

Lizibilitate: în PDF imaginea are cel mult 78 mm înălțime și 173 mm lățime.
La 1860 px lățime, textul are cel puțin 20 px (23 px în Fig. 18 și 40, mai înalte).

Surse geometrice: geoBoundaries ROU ADM1 (CC BY 4.0) — date/rou_adm1.geojson
Rulare (scrie în figuri/):
    python3 scripturi/generate_macro_figures.py
"""

import json
import math
import pathlib
from collections import namedtuple

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
GEO_PATH = ROOT / "date" / "rou_adm1.geojson"
OUT_DIR = ROOT / "figuri"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Fonturile: toate au diacriticele românești și semnele matematice folosite
FONT_DISPLAY = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf"
FONT_SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
FONT_SERIF_R = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
FONT_SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
FONT_SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"
FONT_MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
FONT_MONO_R = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

# Paleta, aceeași cu variabilele CSS din index.html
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
BURG_SOFT = "#F5E9EA"
OXFORD = "#1D3557"
OXFORD_MID = "#4A6B8A"
FOREST = "#245B43"
FOREST_SOFT = "#E9F1ED"
OCHRE = "#9C6718"
OCHRE_SOFT = "#F6F0E2"
PETROL = "#1B5E6E"
VIOLET = "#5C4D7D"
WARM_BAR = "#C4BDB0"

SCARA = 2  # imaginea se desenează de două ori mai mare și se micșorează la sfârșit
LATIME = 1860  # lățimea tuturor figurilor
MARGINE = 24  # marginea orizontală


# ==============================================================================
# Funcțiile de desen. Parametrii fill, outline, width și anchor au înțelesul din Pillow.
# ==============================================================================


def incarca_font(cale, marime):
    return ImageFont.truetype(cale, int(round(marime * SCARA)))


def display(marime):
    return incarca_font(FONT_DISPLAY, marime)


def serif_aldin(marime):
    return incarca_font(FONT_SERIF_B, marime)


def serif(marime):
    return incarca_font(FONT_SERIF_R, marime)


def serif_cursiv(marime):
    return incarca_font(FONT_SERIF_I, marime)


def sans_aldin(marime):
    return incarca_font(FONT_SANS_B, marime)


def sans(marime):
    return incarca_font(FONT_SANS_R, marime)


def sans_cursiv(marime):
    return incarca_font(FONT_SANS_I, marime)


def mono_aldin(marime):
    return incarca_font(FONT_MONO_B, marime)


def mono(marime):
    return incarca_font(FONT_MONO_R, marime)


def panza(inaltime):
    """Pânză pe fond de hârtie, fără antet: legenda este tipărită sub imagine."""
    imagine = Image.new("RGB", (LATIME * SCARA, inaltime * SCARA), PAPER)
    return imagine, ImageDraw.Draw(imagine)


def finish_canvas(imagine, cale):
    """Micșorează imaginea la dimensiunea finală și o scrie."""
    latime, inaltime = imagine.size
    finala = imagine.resize((latime // SCARA, inaltime // SCARA), Image.Resampling.LANCZOS)
    finala.save(cale, dpi=(300, 300), optimize=True)
    kiloocteti = cale.stat().st_size // 1024
    print(f"[OK] {cale.name} ({finala.size[0]}x{finala.size[1]}, {kiloocteti} KB)")


def la_scara(puncte):
    return [(x * SCARA, y * SCARA) for x, y in puncte]


def grosime(width):
    """Grosimea unei linii la scara desenului, de cel puțin un pixel."""
    return max(1, int(round(width * SCARA)))


def linie(desen, x0, y0, x1, y1, fill=RULE, width=1.0):
    desen.line(la_scara([(x0, y0), (x1, y1)]), fill=fill, width=grosime(width))


def despartitor(desen, x0, y0, x1, y1):
    """Linia dintre două panouri ale aceleiași figuri."""
    linie(desen, x0, y0, x1, y1, fill=RULE_STRONG, width=1.2)


def linie_intrerupta(desen, x0, y0, x1, y1, fill, width, segment, pauza):
    """Linie din segmente de lungimea dată, despărțite prin pauze."""
    lungime = math.hypot(x1 - x0, y1 - y0)
    if lungime < 1e-3:
        return
    directie_x, directie_y = (x1 - x0) / lungime, (y1 - y0) / lungime
    inceput = 0.0
    while inceput < lungime:
        sfarsit = min(inceput + segment, lungime)
        linie(
            desen,
            x0 + directie_x * inceput,
            y0 + directie_y * inceput,
            x0 + directie_x * sfarsit,
            y0 + directie_y * sfarsit,
            fill=fill,
            width=width,
        )
        inceput += segment + pauza


def sageata(desen, x0, y0, x1, y1, fill=INK, width=2.2, lungime_varf=11, latime_varf=6.5):
    """Săgeată cu vârf triunghiular; linia se oprește în interiorul vârfului."""
    lungime = math.hypot(x1 - x0, y1 - y0)
    if lungime < 1e-6:
        return
    directie_x, directie_y = (x1 - x0) / lungime, (y1 - y0) / lungime
    capat_x = x1 - directie_x * (lungime_varf * 0.72)
    capat_y = y1 - directie_y * (lungime_varf * 0.72)
    linie(desen, x0, y0, capat_x, capat_y, fill=fill, width=width)

    baza_x, baza_y = x1 - directie_x * lungime_varf, y1 - directie_y * lungime_varf
    lateral_x, lateral_y = -directie_y * latime_varf, directie_x * latime_varf
    varf = [
        (x1, y1),
        (baza_x + lateral_x, baza_y + lateral_y),
        (baza_x - lateral_x, baza_y - lateral_y),
    ]
    desen.polygon(la_scara(varf), fill=fill)


def dreptunghi(desen, x0, y0, x1, y1, fill=None, outline=None, width=1.0):
    desen.rectangle(
        la_scara([(x0, y0), (x1, y1)]),
        fill=fill,
        outline=outline,
        width=grosime(width) if outline else 0,
    )


def caseta(desen, x0, y0, x1, y1, fundal, culoare, banda):
    """Dreptunghi cu o bandă colorată pe marginea de sus."""
    dreptunghi(desen, x0, y0, x1, y1, fill=fundal, outline=RULE)
    dreptunghi(desen, x0, y0, x1, y0 + banda, fill=culoare)


def cerc(desen, x, y, raza, fill=None, outline=None, width=1.0):
    desen.ellipse(
        la_scara([(x - raza, y - raza), (x + raza, y + raza)]),
        fill=fill,
        outline=outline,
        width=grosime(width) if outline else 0,
    )


def txt(desen, x, y, text, font, fill=INK, anchor="lt"):
    """Scrie un text. Pentru harta în engleză, figuri_en.py înlocuiește această funcție cu una
    care traduce textul; de aceea toate textele hărții trec pe aici."""
    desen.text((x * SCARA, y * SCARA), text, font=font, fill=fill, anchor=anchor)


def nota(desen, x, y, text, marime):
    """Text explicativ pe un rând, centrat pe verticală în y."""
    txt(desen, x, y, text, sans(marime), INK2, anchor="lm")


def linia_surselor(desen, inaltime, surse):
    txt(desen, MARGINE, inaltime - 20, "Surse: " + surse, sans(20), MUTED, anchor="lm")


def latime_text(desen, text, font):
    stanga, _, dreapta, _ = desen.textbbox((0, 0), text, font=font)
    return (dreapta - stanga) / SCARA


def imparte_pe_randuri(desen, text, font, latime):
    """Rândurile unui paragraf, fiecare cel mult de lățimea dată."""
    randuri, rand = [], []
    for cuvant in text.split():
        if rand and latime_text(desen, " ".join([*rand, cuvant]), font) > latime:
            randuri.append(" ".join(rand))
            rand = []
        rand.append(cuvant)
    if rand:
        randuri.append(" ".join(rand))
    return randuri


def paragraf(desen, x, y, text, font, latime, interlinie):
    """Scrie un paragraf și întoarce ordonata de sub el.

    Rândurile sunt ancorate pe linia de bază, ca distanța dintre ele să fie egală.
    """
    linia_de_baza = y + 0.75 * font.size / SCARA
    for rand in imparte_pe_randuri(desen, text, font, latime):
        txt(desen, x, linia_de_baza, rand, font, INK2, anchor="ls")
        linia_de_baza += interlinie
        y += interlinie
    return y


# ==============================================================================
# Datele județelor (aceleași cu cele din scripturi/analyze_macro_hypotheses.py)
# ==============================================================================

# Cheia este numele județului din rou_adm1.geojson.
#   cadre: cadrele teritoriale de Securitate
#   morti_faza_1, morti_faza_2: morții dinainte și de după 22 decembrie
#   arhive (arderea lor la ordin), garnizoana (majoră), buletin (arme date civililor): 1 = da
Judet = namedtuple(
    "Judet",
    "sigla cadre morti_faza_1 morti_faza_2 regiune frontiera arhive garnizoana buletin",
)

COUNTY_DATA = {
    "ALBA": Judet("AB", 97, 2, 11, "Transilvania", "INT", 0, 0, 0),
    "ARAD": Judet("AR", 133, 0, 19, "Banat-Cris", "HU", 1, 1, 1),
    "ARGES": Judet("AG", 147, 0, 1, "Muntenia-OD", "INT", 1, 0, 0),
    "BACAU": Judet("BC", 159, 0, 0, "Moldova", "INT", 0, 1, 0),
    "BIHOR": Judet("BH", 173, 0, 1, "Banat-Cris", "HU", 0, 1, 0),
    "BISTRITA-NASAUD": Judet("BN", 73, 0, 0, "Transilvania", "INT", 0, 0, 0),
    "BOTOSANI": Judet("BT", 79, 0, 0, "Moldova", "URSS", 0, 0, 0),
    "BRAILA": Judet("BR", 95, 0, 35, "Muntenia-OD", "INT", 0, 1, 1),
    "BRASOV": Judet("BV", 194, 0, 68, "Transilvania", "INT", 0, 1, 1),
    "BUCURESTI": Judet("B", 570, 48, 409, "Capitala", "INT", 0, 1, 1),
    "BUZAU": Judet("BZ", 86, 0, 26, "Muntenia-OD", "INT", 0, 1, 0),
    "CALARASI": Judet("CL", 72, 0, 0, "Muntenia-OD", "BG", 0, 0, 0),
    "CARAS-SEVERIN": Judet("CS", 130, 1, 16, "Banat-Cris", "YU", 0, 1, 0),
    "CLUJ": Judet("CJ", 236, 26, 12, "Transilvania", "INT", 0, 1, 1),
    "CONSTANTA": Judet("CT", 272, 0, 18, "Muntenia-OD", "BG", 0, 1, 0),
    "COVASNA": Judet("CV", 72, 0, 1, "Transilvania", "INT", 0, 0, 0),
    "DAMBOVITA": Judet("DB", 88, 0, 10, "Muntenia-OD", "INT", 0, 1, 0),
    "DOLJ": Judet("DJ", 168, 0, 22, "Muntenia-OD", "BG", 0, 1, 0),
    "GALATI": Judet("GL", 147, 0, 2, "Moldova", "URSS", 0, 0, 0),
    "GIURGIU": Judet("GR", 59, 0, 3, "Muntenia-OD", "BG", 1, 0, 0),
    "GORJ": Judet("GJ", 83, 0, 0, "Muntenia-OD", "INT", 0, 0, 0),
    "HARGHITA": Judet("HR", 85, 0, 1, "Transilvania", "INT", 1, 0, 0),
    "HUNEDOARA": Judet("HD", 165, 0, 7, "Transilvania", "INT", 1, 1, 0),
    "IALOMITA": Judet("IL", 64, 0, 6, "Muntenia-OD", "INT", 1, 0, 0),
    "IASI": Judet("IS", 162, 0, 1, "Moldova", "URSS", 0, 1, 0),
    "ILFOV": Judet("IF", 0, 0, 71, "Capitala", "INT", 0, 1, 1),
    "MARAMURES": Judet("MM", 120, 0, 0, "Transilvania", "URSS", 0, 0, 0),
    "MEHEDINTI": Judet("MH", 97, 0, 1, "Muntenia-OD", "YU", 1, 0, 0),
    "MURES": Judet("MS", 146, 6, 4, "Transilvania", "INT", 0, 1, 0),
    "NEAMT": Judet("NT", 93, 0, 0, "Moldova", "INT", 0, 0, 0),
    "OLT": Judet("OT", 79, 0, 0, "Muntenia-OD", "BG", 0, 0, 0),
    "PRAHOVA": Judet("PH", 190, 0, 0, "Muntenia-OD", "INT", 0, 1, 0),
    "SALAJ": Judet("SJ", 63, 0, 0, "Transilvania", "INT", 1, 0, 0),
    "SATU MARE": Judet("SM", 107, 0, 0, "Banat-Cris", "HU", 0, 0, 0),
    "SIBIU": Judet("SB", 143, 6, 86, "Transilvania", "INT", 0, 1, 0),
    "SUCEAVA": Judet("SV", 145, 0, 0, "Moldova", "URSS", 0, 0, 0),
    "TELEORMAN": Judet("TR", 85, 0, 0, "Muntenia-OD", "BG", 0, 0, 0),
    "TIMIS": Judet("TM", 250, 75, 19, "Banat-Cris", "YU", 0, 1, 0),
    "TULCEA": Judet("TL", 78, 0, 0, "Muntenia-OD", "URSS", 0, 0, 0),
    "VALCEA": Judet("VL", 84, 0, 0, "Muntenia-OD", "INT", 0, 0, 0),
    "VASLUI": Judet("VS", 80, 0, 0, "Moldova", "URSS", 0, 0, 0),
    "VRANCEA": Judet("VN", 69, 0, 3, "Moldova", "INT", 0, 1, 0),
}

CAPITALA = ("BUCURESTI", "ILFOV")  # neincluse în testele pe provincie


# ==============================================================================
# Fig. 18 -> fig1_harta_romania_hip016.png (harta județelor + testul efectivelor)
# ==============================================================================

# Zona hărții în imagine și marginile ei geografice
HARTA_X, HARTA_Y, HARTA_LATIME, HARTA_INALTIME = MARGINE, 20, 1130, 800
LONGITUDINE_MIN, LONGITUDINE_MAX = 20.20, 29.75
LATITUDINE_MIN, LATITUDINE_MAX = 43.60, 48.28
CONTRACTIE = math.cos(math.radians(45.9))  # un grad de longitudine față de unul de latitudine

ROSU_CAPITALA = "#4A0D13"
CLASE_MORTI = (  # cel mult, culoarea județului, culoarea textului, eticheta din legendă
    (0, "#EFECE4", "#4A505E", "0"),
    (4, "#E6C9BA", "#2A2E38", "1–4"),
    (15, "#CE8D7F", INK, "5–15"),
    (35, "#A84748", WHITE, "16–35"),
    (math.inf, "#6E151B", WHITE, "36–86"),
)

# Deplasarea etichetei față de centrul județului, unde ea ar ieși din contur
DEPLASARE_ETICHETA = {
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
ETICHETA_PE_UN_RAND = ("IALOMITA", "CALARASI", "GIURGIU")

# Panoul din dreapta hărții
CADRE_LINIE = 1186
CADRE_STANGA, CADRE_DREAPTA = CADRE_LINIE + 30, LATIME - MARGINE
NUME_CU_DIACRITICE = {
    "IASI": "Iași",
    "BACAU": "Bacău",
    "ARGES": "Argeș",
    "BRASOV": "Brașov",
    "BRAILA": "Brăila",
    "BUZAU": "Buzău",
}
CORELATII = (  # județele, r, ρ, culoarea
    ("provincie (40 de județe)", "0,313", "0,411", INK),
    ("garnizoane majore (18)", "−0,005", "−0,068", BURG),
)


def pe_harta(longitudine, latitudine):
    """Proiecție echirectangulară, calibrată la 45,9° N și centrată în zona hărții."""
    latime = (LONGITUDINE_MAX - LONGITUDINE_MIN) * CONTRACTIE
    inaltime = LATITUDINE_MAX - LATITUDINE_MIN
    pixeli_pe_grad = min(HARTA_LATIME / latime, HARTA_INALTIME / inaltime)
    stanga = HARTA_X + (HARTA_LATIME - latime * pixeli_pe_grad) / 2
    sus = HARTA_Y + (HARTA_INALTIME - inaltime * pixeli_pe_grad) / 2
    return (
        stanga + (longitudine - LONGITUDINE_MIN) * CONTRACTIE * pixeli_pe_grad,
        sus + (LATITUDINE_MAX - latitudine) * pixeli_pe_grad,
    )


def arie_si_centru(contur):
    """Aria și centrul de greutate ale unui poligon închis (arie, x, y)."""
    arie, suma_x, suma_y = 0.0, 0.0, 0.0
    for (x0, y0), (x1, y1) in zip(contur, contur[1:]):
        produs = x0 * y1 - x1 * y0
        arie += produs
        suma_x += (x0 + x1) * produs
        suma_y += (y0 + y1) * produs
    arie *= 0.5
    if abs(arie) < 1e-9:
        n = len(contur)
        return 0.0, sum(x for x, _ in contur) / n, sum(y for _, y in contur) / n
    return abs(arie), suma_x / (6.0 * arie), suma_y / (6.0 * arie)


def culori_judet(nume):
    """Culoarea județului și a textului de pe el, după numărul morților de după 22 decembrie."""
    if nume in CAPITALA:
        return ROSU_CAPITALA, WHITE
    for cel_mult, fundal, culoare_text, _ in CLASE_MORTI:
        if COUNTY_DATA[nume].morti_faza_2 <= cel_mult:
            return fundal, culoare_text


def coloreaza_judet(desen, nume, geometrie):
    """Desenează poligoanele unui județ și întoarce contururile lor, în pixeli."""
    poligoane = geometrie["coordinates"]
    if geometrie["type"] == "Polygon":
        poligoane = [poligoane]
    fundal, _ = culori_judet(nume)
    margine, width = (PAPER, 2.0) if nume == "BUCURESTI" else (WHITE, 1.3)
    contururi = []
    for poligon in poligoane:
        contur = [pe_harta(longitudine, latitudine) for longitudine, latitudine in poligon[0]]
        desen.polygon(la_scara(contur), fill=fundal, outline=margine, width=grosime(width))
        contururi.append(contur)
    return contururi


def eticheta_judet(desen, nume, x, y):
    """Sigla județului și numărul morților; asteriscul arată distribuirea de arme civililor."""
    judet = COUNTY_DATA[nume]
    _, culoare = culori_judet(nume)
    deplasare_x, deplasare_y = DEPLASARE_ETICHETA.get(nume, (0, 0))
    x, y = x + deplasare_x, y + deplasare_y
    font = sans_aldin(23)
    if nume in ETICHETA_PE_UN_RAND:
        txt(desen, x, y, f"{judet.sigla} {judet.morti_faza_2}", font, culoare, anchor="mm")
        return
    asterisc = "*" if judet.buletin else ""
    txt(desen, x, y - 12, f"{judet.sigla}{asterisc}", font, culoare, anchor="mm")
    txt(desen, x, y + 13, str(judet.morti_faza_2), font, culoare, anchor="mm")


def harta_judetelor(desen):
    """Harta: județele colorate după numărul morților, frontiera cu URSS și etichetele."""
    x, y = pe_harta(29.25, 44.22)
    txt(desen, x, y - 14, "Marea", serif_cursiv(24), OXFORD_MID, anchor="mm")
    txt(desen, x, y + 16, "Neagră", serif_cursiv(24), OXFORD_MID, anchor="mm")
    txt(desen, *pe_harta(28.55, 47.05), "URSS", sans_aldin(24), PETROL, anchor="mm")

    forme = json.loads(GEO_PATH.read_text(encoding="utf-8"))["features"]
    # Bucureștiul se desenează ultimul, peste Ilfov
    forme.sort(key=lambda forma: forma["properties"]["shapeName"] == "BUCURESTI")
    centre, contururi_urss = {}, []
    for forma in forme:
        nume = forma["properties"]["shapeName"]
        contururi = coloreaza_judet(desen, nume, forma["geometry"])
        # eticheta stă în centrul celui mai mare dintre poligoanele județului
        _, x, y = max(map(arie_si_centru, contururi))
        centre[nume] = (x, y)
        if COUNTY_DATA[nume].frontiera == "URSS":
            contururi_urss += contururi

    # Conturul celor 7 județe de la frontiera cu URSS, desenat peste vecini
    for contur in contururi_urss:
        inchis = la_scara([*contur, contur[0]])
        desen.line(inchis, fill=PETROL, width=grosime(2.6), joint="curve")

    for nume, (x, y) in centre.items():
        if nume not in CAPITALA:
            eticheta_judet(desen, nume, x, y)


def caseta_capitalei(desen):
    """București și Ilfov: un punct pe hartă, legat de o casetă cu totalul."""
    x, y = pe_harta(26.10, 44.43)
    cerc(desen, x, y, 6, fill=WHITE, outline=ROSU_CAPITALA, width=2.6)
    linie(desen, x + 2, y + 7, x + 40, 828, fill=ROSU_CAPITALA, width=2.0)
    dreptunghi(desen, 545, 828, 1110, 908, fill=WHITE, outline=RULE_STRONG, width=1.0)
    dreptunghi(desen, 545, 828, 551, 908, fill=ROSU_CAPITALA)
    total = "București (409) și Ilfov (71): 480 de morți"
    txt(desen, 568, 850, total, sans_aldin(24), ROSU_CAPITALA, anchor="lm")
    nota(desen, 568, 884, "neincluse în testele pe provincie (N = 40)", 24)


def legenda_hartii(desen):
    """Clasele de culoare ale morților, conturul județelor de frontieră și semnul armelor."""
    y = 945
    txt(desen, MARGINE, y, "Morți, 22–27 dec.", sans_aldin(24), INK, anchor="lm")
    culori = [(fundal, eticheta) for _, fundal, _, eticheta in CLASE_MORTI]
    x = MARGINE + 222
    for fundal, eticheta in [*culori, (ROSU_CAPITALA, "480")]:
        dreptunghi(desen, x, y - 13, x + 34, y + 13, fill=fundal, outline=RULE_STRONG, width=0.8)
        txt(desen, x + 43, y, eticheta, sans(24), INK, anchor="lm")
        x += 43 + latime_text(desen, eticheta, sans(24)) + 28
    dreptunghi(desen, MARGINE + 1, y + 25, MARGINE + 34, y + 49, outline=PETROL, width=2.6)
    nota(desen, MARGINE + 46, y + 38, "județ la frontiera cu URSS", 24)
    arme = "* arme distribuite civililor, potrivit surselor (4 județe din provincie)"
    nota(desen, MARGINE + 420, y + 38, arme, 24)


def bare_judet(desen, y, nume, culoare):
    """Două bare, una sub alta, la aceeași scară: cadrele și morții de după 22 decembrie."""
    judet = COUNTY_DATA[nume]
    eticheta = NUME_CU_DIACRITICE.get(nume, nume.capitalize()) + ("°" if judet.garnizoana else "")
    txt(desen, CADRE_STANGA, y + 21, eticheta, sans_aldin(24), INK, anchor="lm")

    x = CADRE_STANGA + 150
    latime = judet.cadre / 200.0 * 370
    dreptunghi(desen, x, y, x + latime, y + 19, fill=WARM_BAR)
    txt(desen, x + latime + 9, y + 9, str(judet.cadre), sans(24), MUTED, anchor="lm")
    latime = max(4, judet.morti_faza_2 / 200.0 * 370)
    dreptunghi(desen, x, y + 23, x + latime, y + 42, fill=culoare)
    morti = str(judet.morti_faza_2)
    txt(desen, x + latime + 9, y + 33, morti, sans_aldin(24), culoare, anchor="lm")


def grup_de_judete(desen, y, titlu, judete, culoare):
    """Un titlu și barele județelor de sub el; întoarce ordonata de sub ultimul județ."""
    linie(desen, CADRE_STANGA, y, CADRE_DREAPTA, y, fill=culoare, width=2.4)
    txt(desen, CADRE_STANGA, y + 24, titlu, sans_aldin(24), culoare, anchor="lm")
    y += 48
    for nume in judete:
        bare_judet(desen, y, nume, culoare)
        y += 55
    return y


def tabelul_corelatiilor(desen, y):
    """Corelațiile dintre cadre și morți: r (Pearson) și ρ (de rang)."""
    stanga, dreapta = CADRE_STANGA, CADRE_DREAPTA
    linie(desen, stanga, y, dreapta, y, fill=INK, width=1.6)
    txt(desen, stanga, y + 22, "Corelația cadre–morți", sans_aldin(24), INK, anchor="lm")
    txt(desen, dreapta - 160, y + 22, "r", serif_cursiv(25), INK, anchor="rm")
    txt(desen, dreapta, y + 22, "ρ", serif_cursiv(25), INK, anchor="rm")
    for judete, r, rho, culoare in CORELATII:
        y += 37
        linie(desen, stanga, y + 3, dreapta, y + 3)
        txt(desen, stanga, y + 22, judete, sans(24), INK, anchor="lm")
        txt(desen, dreapta - 130, y + 22, r, sans_aldin(24), culoare, anchor="rm")
        txt(desen, dreapta, y + 22, rho, sans_aldin(24), culoare, anchor="rm")


def panoul_cadrelor(desen):
    """Panoul din dreapta: cadre de Securitate și morți, pe județe."""
    x = CADRE_STANGA
    txt(desen, x, 26, "Cadre de Securitate și morți", serif_aldin(29), INK)
    dreptunghi(desen, x, 80, x + 26, 98, fill=WARM_BAR)
    nota(desen, x + 36, 89, "cadre teritoriale", 24)
    dreptunghi(desen, x + 262, 80, x + 275, 98, fill=FOREST)
    dreptunghi(desen, x + 275, 80, x + 288, 98, fill=BURG)
    nota(desen, x + 298, 89, "morți după 22 dec.", 24)

    putini_morti = ("PRAHOVA", "BIHOR", "IASI", "BACAU", "ARGES", "SUCEAVA")
    multi_morti = ("SIBIU", "BRASOV", "BRAILA", "BUZAU")
    y = grup_de_judete(desen, 122, "Efective mari, cel mult un mort", putini_morti, FOREST)
    y = grup_de_judete(desen, y + 4, "Peste 25 de morți", multi_morti, BURG)
    nota(desen, x, y + 12, "° garnizoană majoră", 24)
    tabelul_corelatiilor(desen, y + 36)


def make_fig1():
    """Morții de după 22 decembrie, pe județe, și comparația lor cu efectivele Securității."""
    inaltime = 1020
    imagine, desen = panza(inaltime)
    harta_judetelor(desen)
    caseta_capitalei(desen)
    legenda_hartii(desen)
    despartitor(desen, CADRE_LINIE, 24, CADRE_LINIE, inaltime - 24)
    panoul_cadrelor(desen)
    finish_canvas(imagine, OUT_DIR / "fig1_harta_romania_hip016.png")


# ==============================================================================
# Fig. 20 -> fig2_graf_motor_bistratificat_hip017.png (modelul pe două niveluri)
# ==============================================================================

INCIDENTE_INITIALE = (
    (
        "Turda, 22/23 dec.",
        "Militari împușcați în cap, din exteriorul unității (VII, L846–853); versiune contestată "
        "de parchetele militare.",
    ),
    (
        "Reșița",
        "Foc dintr-un autoturism ARO aflat în fruntea unei coloane de ambulanțe; un militar ucis "
        "(VII, L815).",
    ),
    (
        "Arad",
        "Foc dintr-o Dacia fără număr de circulație; un subofițer de miliție ucis (VII, L129).",
    ),
)
FACTORI_DE_AMPLIFICARE = (
    (
        "Legături neorganizate sau întrerupte",
        "Brașov: frecvența și parolele radio nu fuseseră stabilite. Rețele ale Securității, "
        "întrerupte din 22 dec. potrivit unor surse care nu concordă; legăturile guvernamentale cu "
        "județele, din 23 dec. (VII, L134).",
    ),
    (
        "Alarme neverificate",
        "Ținte radar în majoritate simulate, după rechizitorii și Raportul Senatului; origine "
        "nestabilită. Alarme transmise prin stația de amplificare (Brăila) sau prin telefon "
        "(Coșereni).",
    ),
    (
        "Deplasări neanunțate",
        "Eforie Sud: subunitate trimisă la un obiectiv deja păzit; un ofițer ucis (VII, L678–679). "
        "Sediul MApN: trei formațiuni chemate în ajutor, supuse focului apărătorilor.",
    ),
    (
        "Controlul rețelelor",
        "Rechizitoriile îl atribuie exclusiv MApN din 22 dec.; probele citate confirmă afirmația "
        "numai în parte.",
    ),
)
VIOLENTA_AMPLIFICATA = (
    ("județul Sibiu", "86 de morți"),
    ("județul Brașov", "68 de morți"),
    ("județul Brăila", "35 de morți"),
    ("Otopeni, apărători neinformați", "48 de morți"),
)
ESCALADARE_EVITATA = (
    ("județul Prahova, parțial", "niciun mort"),
    ("Cluj-Napoca, parțial", "niciun mort"),
    ("județul Galați, parțial", "2 morți"),
    ("Boteni, recunoaștere directă", "niciun mort"),
)

# Cele trei coloane ale modelului: marginile din stânga și din dreapta; sus și jos sunt comune
NIVELUL_1 = (MARGINE, 510)
NIVELUL_2 = (566, 1234)
REZULTATE = (1290, LATIME - MARGINE)
MODEL_SUS, MODEL_JOS = 24, 736


def caseta_modelului(desen, coloana, sus, jos, fundal, culoare, supratitlu, titlu):
    stanga, dreapta = coloana
    caseta(desen, stanga, sus, dreapta, jos, fundal, culoare, banda=6)
    txt(desen, stanga + 20, sus + 32, supratitlu, sans_aldin(22), culoare, anchor="lm")
    txt(desen, stanga + 20, sus + 66, titlu, serif_aldin(29), INK, anchor="lm")


def sectiunile_nivelului(
    desen, coloana, sectiuni, culoare, *, font_titlu, font_text, sub_titlu, interlinie, spatiu
):
    """Secțiunile unui nivel: o linie, un titlu colorat și un paragraf."""
    stanga, dreapta = coloana[0] + 20, coloana[1] - 20
    y = MODEL_SUS + 142
    for titlu, text in sectiuni:
        linie(desen, stanga, y - 14, dreapta, y - 14, fill=RULE_STRONG)
        txt(desen, stanga, y, titlu, font_titlu, culoare)
        y = paragraf(desen, stanga, y + sub_titlu, text, font_text, dreapta - stanga, interlinie)
        y += spatiu


def sageata_modelului(desen, de_la, pana_la, y, culoare):
    """Săgeata dintre două coloane ale modelului."""
    x0, x1 = de_la[1] + 8, pana_la[0] - 6
    sageata(desen, x0, y, x1, y, fill=culoare, width=4.0, lungime_varf=18, latime_varf=11)


def rezultatul_modelului(desen, sus, jos, fundal, culoare, supratitlu, titlu, cazuri):
    """Una dintre cele două urmări ale modelului, cu localitățile și numărul morților."""
    caseta_modelului(desen, REZULTATE, sus, jos, fundal, culoare, supratitlu, titlu)
    stanga, dreapta = REZULTATE[0] + 20, REZULTATE[1] - 20
    y = sus + 104
    for loc, morti in cazuri:
        linie(desen, stanga, y, dreapta, y, fill=RULE_STRONG)
        txt(desen, stanga, y + 29, loc, sans_aldin(24), INK, anchor="lm")
        txt(desen, dreapta, y + 29, morti, sans_aldin(24), culoare, anchor="rm")
        y += 58
    sageata_modelului(desen, NIVELUL_2, REZULTATE, (sus + jos) / 2, culoare)


def nivelurile_modelului(desen):
    """Nivelul 1, incidentele inițiale, și nivelul 2, amplificarea."""
    sus, jos = MODEL_SUS, MODEL_JOS
    caseta_modelului(
        desen, NIVELUL_1, sus, jos, OCHRE_SOFT, OCHRE, "NIVELUL 1", "Incidentul inițial"
    )
    subtitlu = "Focuri cu autori neidentificați"
    txt(desen, NIVELUL_1[0] + 20, sus + 94, subtitlu, sans_cursiv(24), INK2)
    sectiunile_nivelului(
        desen,
        NIVELUL_1,
        INCIDENTE_INITIALE,
        OCHRE,
        font_titlu=serif_aldin(25),
        font_text=sans(25),
        sub_titlu=40,
        interlinie=33,
        spatiu=40,
    )

    caseta_modelului(desen, NIVELUL_2, sus, jos, WHITE, OXFORD, "NIVELUL 2", "Amplificarea")
    subtitlu = "Unitățile nu își pot verifica reciproc identitatea"
    txt(desen, NIVELUL_2[0] + 20, sus + 94, subtitlu, sans_cursiv(24), INK2)
    sectiunile_nivelului(
        desen,
        NIVELUL_2,
        FACTORI_DE_AMPLIFICARE,
        OXFORD,
        font_titlu=serif_aldin(24),
        font_text=sans(22),
        sub_titlu=35,
        interlinie=28,
        spatiu=24,
    )
    sageata_modelului(desen, NIVELUL_1, NIVELUL_2, 380, INK)


def make_fig2():
    """Modelul pe două niveluri: incidentul inițial, amplificarea și cele două urmări."""
    inaltime = 840
    imagine, desen = panza(inaltime)
    nivelurile_modelului(desen)
    mijloc = 388
    rezultatul_modelului(
        desen,
        MODEL_SUS,
        mijloc - 10,
        BURG_SOFT,
        BURG,
        "VERIFICARE ABSENTĂ SAU EȘUATĂ (C4)",
        "Violență amplificată",
        VIOLENTA_AMPLIFICATA,
    )
    rezultatul_modelului(
        desen,
        mijloc + 10,
        MODEL_JOS,
        FOREST_SOFT,
        FOREST,
        "VERIFICARE CONSEMNATĂ (C4)",
        "Escaladare evitată",
        ESCALADARE_EVITATA,
    )
    nota(
        desen,
        MARGINE,
        768,
        "Trecerea de la semnalul radar la lupta terestră este etapa cel mai puțin documentată; "
        "ponderea mecanismului în ansamblul deceselor nu este cunoscută.",
        22,
    )
    linia_surselor(
        desen,
        inaltime,
        "Raportul Senatului, 1994 (Partea VII, VIII) · rechizitoriile din 2019 și 2022 · "
        "ORD-2010, ep. 67 · CAAT-1991 · SRI, Vol. 2 și 7. Pentru județe: totalul morților după "
        "22 decembrie.",
    )
    finish_canvas(imagine, OUT_DIR / "fig2_graf_motor_bistratificat_hip017.png")


# ==============================================================================
# Fig. 40 -> fig3_doua_revolutii_decuplate_hip018.png (cele două faze)
# ==============================================================================

FAZE_LINIE = 940  # linia dintre panourile A și B
FAZE_JOS = 900  # axa orizontală a ambelor grafice

# Panoul A: zona graficului
DISPERSIE_STANGA, DISPERSIE_DREAPTA = MARGINE + 62, FAZE_LINIE - 36
DISPERSIE_SUS = 122
ROSU_SIBIU = "#580F14"
ETICHETE_DISPERSIE = (  # Faza 1, Faza 2, numele, deplasarea pe x și pe y, ancora, culoarea
    (6, 86, "Sibiu", 20, 0, "lm", ROSU_SIBIU),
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
)

# Panoul B: marginile panoului și ale axei
TRECERE_STANGA, TRECERE_DREAPTA = FAZE_LINIE + 32, LATIME - MARGINE
AXA_STANGA, AXA_DREAPTA = TRECERE_STANGA + 178, TRECERE_DREAPTA - 150
TRECERI = (  # titlul grupului, culoarea, (locul, Faza 1, Faza 2, variația)
    (
        "Scădere după 22 decembrie",
        FOREST,
        (("Timiș", 75, 19, "−74,7%"), ("Cluj-Napoca", 26, 0, "−100,0%")),
    ),
    (
        "Creștere după 22 decembrie",
        BURG,
        (
            ("Sibiu", 6, 86, "+1.333%"),
            ("Brașov", 0, 68, "de la 0"),
            ("Brăila", 0, 35, "de la 0"),
            ("Buzău", 0, 26, "de la 0"),
            ("Dolj", 0, 22, "de la 0"),
            ("Constanța", 0, 18, "de la 0"),
            ("Alba", 2, 11, "+450,0%"),
        ),
    ),
)


def dispersie_x(morti):
    return DISPERSIE_STANGA + (morti / 82.0) * (DISPERSIE_DREAPTA - DISPERSIE_STANGA)


def dispersie_y(morti):
    return FAZE_JOS - (morti / 94.0) * (FAZE_JOS - DISPERSIE_SUS)


def trecere_x(morti):
    return AXA_STANGA + (morti / 90.0) * (AXA_DREAPTA - AXA_STANGA)


def axele_dispersiei(desen):
    """Titlul panoului A, grila și axele graficului."""
    stanga, dreapta, sus, jos = DISPERSIE_STANGA, DISPERSIE_DREAPTA, DISPERSIE_SUS, FAZE_JOS
    txt(desen, MARGINE, 26, "A. Cele 40 de județe din provincie", serif_aldin(29), INK)
    for morti in range(0, 81, 20):
        x = dispersie_x(morti)
        linie(desen, x, sus, x, jos, fill=GRID, width=1.2)
        txt(desen, x, jos + 14, str(morti), sans(24), MUTED, anchor="mt")
    for morti in range(0, 91, 10):
        y = dispersie_y(morti)
        linie(desen, stanga, y, dreapta, y, fill=GRID, width=1.2)
        if morti % 20 == 0:
            txt(desen, stanga - 14, y, str(morti), sans(24), MUTED, anchor="rm")
    linie(desen, stanga, jos, dreapta, jos, fill=INK, width=1.8)
    linie(desen, stanga, sus, stanga, jos, fill=INK, width=1.8)
    faza_1 = "Morți în Faza 1 (16–21 decembrie)"
    txt(desen, (stanga + dreapta) / 2, jos + 54, faza_1, sans_aldin(24), INK, anchor="mt")
    txt(desen, MARGINE, 78, "Morți în Faza 2 (22–27 decembrie)", sans_aldin(24), INK)


def dreapta_de_regresie(judete):
    """Panta și ordonata la origine: morții din Faza 2 după cei din Faza 1."""
    n = len(judete)
    media_1 = sum(j.morti_faza_1 for j in judete) / n
    media_2 = sum(j.morti_faza_2 for j in judete) / n
    covariatie = sum((j.morti_faza_1 - media_1) * (j.morti_faza_2 - media_2) for j in judete)
    panta = covariatie / sum((j.morti_faza_1 - media_1) ** 2 for j in judete)
    return panta, media_2 - panta * media_1


def rezultatele_dispersiei(desen):
    """Caseta cu cele două rezultate statistice, în zona liberă a graficului."""
    stanga, sus, jos = dispersie_x(33), dispersie_y(82), dispersie_y(47)
    dreptunghi(desen, stanga, sus, DISPERSIE_DREAPTA, jos, fill=WHITE, outline=RULE_STRONG)
    dreptunghi(desen, stanga, sus, stanga + 6, jos, fill=OXFORD)
    linie(desen, stanga + 24, dispersie_y(63.6), DISPERSIE_DREAPTA - 20, dispersie_y(63.6))
    garnizoane = "între 18 garnizoane: ρ = 0,194 (p = 0,44)"
    for ordonata, text, font, culoare in (
        (77.8, "Amploare: r = 0,141 (p = 0,11)", sans_aldin(24), OXFORD),
        (72.6, "Ordine: ρ = 0,443 (p = 0,0043)", sans_aldin(24), OXFORD),
        (67.6, garnizoane, sans(22), INK2),
        (59.4, "34 de județe fără morți în Faza 1:", sans(24), INK),
        (54.2, "225 din 373 de morți (60,3%)", sans_aldin(24), BURG),
        (49.8, "în Faza 2", sans(24), INK),
    ):
        txt(desen, stanga + 24, dispersie_y(ordonata), text, font, culoare, anchor="lm")


def stilul_punctului(nume, judet):
    """Culoarea și raza punctului care reprezintă județul."""
    if judet.morti_faza_1 == 0 and judet.morti_faza_2 >= 10:
        return BURG, 10.0
    if nume == "SIBIU":
        return ROSU_SIBIU, 11.5
    if nume in ("TIMIS", "CLUJ"):
        return FOREST, 10.0
    if judet.morti_faza_2 >= 15:
        return OCHRE, 9.5
    return WARM_BAR, 7.0


def panoul_dispersiei(desen):
    """Panoul A: fiecare județ din provincie, după morții din cele două faze."""
    axele_dispersiei(desen)
    provincie = {nume: judet for nume, judet in COUNTY_DATA.items() if nume not in CAPITALA}
    panta, origine = dreapta_de_regresie(list(provincie.values()))
    linie_intrerupta(
        desen,
        dispersie_x(0),
        dispersie_y(origine),
        dispersie_x(80),
        dispersie_y(origine + panta * 80),
        OXFORD,
        width=2.6,
        segment=10,
        pauza=7,
    )
    rezultatele_dispersiei(desen)

    for nume, judet in provincie.items():
        culoare, raza = stilul_punctului(nume, judet)
        x, y = dispersie_x(judet.morti_faza_1), dispersie_y(judet.morti_faza_2)
        cerc(desen, x, y, raza, fill=culoare, outline=PAPER, width=1.8)
    # municipiul Cluj-Napoca, separat de județul Cluj
    cerc(desen, dispersie_x(26), dispersie_y(0), 10, fill=PAPER, outline=FOREST, width=3.2)
    for faza_1, faza_2, nume, deplasare_x, deplasare_y, ancora, culoare in ETICHETE_DISPERSIE:
        x, y = dispersie_x(faza_1) + deplasare_x, dispersie_y(faza_2) + deplasare_y
        txt(desen, x, y, nume, sans_aldin(24), culoare, anchor=ancora)


def axa_trecerii(desen):
    """Titlul panoului B, legenda și axa numărului de morți."""
    stanga = TRECERE_STANGA
    titlu = "B. De la Faza 1 la Faza 2, număr de morți"
    txt(desen, stanga, 26, titlu, serif_aldin(29), INK)
    for x, eticheta, culoare in (
        (stanga + 10, "Faza 1", OXFORD),
        (stanga + 160, "Faza 2, creștere", BURG),
        (stanga + 420, "Faza 2, scădere", FOREST),
    ):
        cerc(desen, x, 92, 9, fill=culoare)
        txt(desen, x + 18, 92, eticheta, sans(24), culoare, anchor="lm")

    for morti in (0, 20, 40, 60, 80):
        x = trecere_x(morti)
        linie(desen, x, 124, x, FAZE_JOS, fill=GRID, width=1.2)
        txt(desen, x, FAZE_JOS + 14, str(morti), sans(24), MUTED, anchor="mt")
    linie(desen, AXA_STANGA, FAZE_JOS, AXA_DREAPTA, FAZE_JOS, fill=INK, width=1.6)
    mijloc = (AXA_STANGA + AXA_DREAPTA) / 2
    txt(desen, mijloc, FAZE_JOS + 54, "Morți", sans_aldin(24), INK, anchor="mt")


def trecerea_unui_loc(desen, y, loc, faza_1, faza_2, variatie, culoare):
    """Punctul Fazei 1, punctul Fazei 2 și săgeata dintre ele."""
    txt(desen, AXA_STANGA - 22, y, loc, serif_aldin(24), INK, anchor="rm")
    x1, x2 = trecere_x(faza_1), trecere_x(faza_2)
    if abs(x2 - x1) > 24:
        capat = x2 + (12 if x2 < x1 else -12)
        sageata(desen, x1, y, capat, y, fill=culoare, width=4.2, lungime_varf=15, latime_varf=9)
    else:
        linie(desen, x1, y, x2, y, fill=culoare, width=4.0)
    cerc(desen, x1, y, 9, fill=OXFORD, outline=PAPER, width=1.8)
    cerc(desen, x2, y, 10, fill=culoare, outline=PAPER, width=1.8)
    valoare = str(faza_2) if faza_2 > faza_1 else f"{faza_1} → {faza_2}"
    txt(desen, max(x1, x2) + 18, y, valoare, sans_aldin(24), culoare, anchor="lm")
    txt(desen, TRECERE_DREAPTA, y, variatie, sans_aldin(24), culoare, anchor="rm")


def panoul_trecerii(desen):
    """Panoul B: trecerea de la Faza 1 la Faza 2, pe locuri."""
    axa_trecerii(desen)
    stanga, dreapta = TRECERE_STANGA, TRECERE_DREAPTA
    y = 132
    for titlu, culoare, locuri in TRECERI:
        dreptunghi(desen, stanga, y, dreapta, y + 40, fill=STONE)
        dreptunghi(desen, stanga, y, stanga + 6, y + 40, fill=culoare)
        txt(desen, stanga + 20, y + 20, titlu, sans_aldin(24), culoare, anchor="lm")
        y += 52
        for loc, faza_1, faza_2, variatie in locuri:
            trecerea_unui_loc(desen, y + 32, loc, faza_1, faza_2, variatie, culoare)
            y += 71


def make_fig3():
    """Morții din cele două faze: dispersia județelor și trecerea de la o fază la alta."""
    inaltime = 1020
    imagine, desen = panza(inaltime)
    despartitor(desen, FAZE_LINIE, 24, FAZE_LINIE, inaltime - 24)
    panoul_dispersiei(desen)
    panoul_trecerii(desen)
    finish_canvas(imagine, OUT_DIR / "fig3_doua_revolutii_decuplate_hip018.png")


# ==============================================================================
# Fig. 19 -> fig4_anatomia_pacii_perechi_oglinda_hip019.png (perechile de orașe)
# ==============================================================================

DA, NU, PARTIAL, NECONSEMNAT = "Da", "Nu", "Parțial", "Neconsemnat"
CULOARE_RASPUNS = {DA: FOREST, NU: BURG, PARTIAL: OCHRE, NECONSEMNAT: INK2}

PERECHI_SUS = 20
COLOANA_CADRE = 282
COLOANA_MORTI = 372
COLOANE_CONDITII = (826, 1106, 1386, 1676)
CONDITII = (
    ("C1", "comandă unică"),
    ("C2", "civili neînarmați"),
    ("C3", "evidența cadrelor"),
    ("C4", "verificare reciprocă"),
)
PERECHI = {
    # orașul, cadrele de Securitate, morții după 22 decembrie, dacă este orașul fără escaladare al
    # perechii, apoi răspunsul și explicația pentru C1–C4
    "Perechea A · la 20 km distanță": [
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
            (PARTIAL, "conflict cu consiliul local"),
            (NECONSEMNAT, ""),
            (DA, "prezenți zilnic"),
            (PARTIAL, "informații verificate"),
        ),
    ],
    "Perechea B · ambele cu garnizoane majore": [
        (
            "Brașov",
            "194",
            68,
            False,
            (PARTIAL, "numai formal"),
            (NU, "595 înarmați de o unitate"),
            (PARTIAL, "circa 40 de absenți"),
            (NU, "fără frecvențe și parole"),
        ),
        (
            "Prahova",
            "190",
            0,
            True,
            (PARTIAL, "ordine printr-un singur canal"),
            (NECONSEMNAT, "civili înarmați semnalați"),
            (DA, "prezenți la 23 dec., ora 8:00"),
            (PARTIAL, "contact direct, în parte"),
        ),
    ],
    "Perechea C · la 30 km distanță, în același județ": [
        (
            "Turda",
            "(jud. Cluj)",
            13,
            False,
            (PARTIAL, "pichete și pază comune"),
            (NU, "arme, pe baza buletinului"),
            (PARTIAL, "12 ofițeri, sub protecție"),
            (PARTIAL, "nu, după parchetele militare"),
        ),
        (
            "Cluj-Napoca",
            "236",
            0,
            True,
            (DA, "Armata a 4-a"),
            (PARTIAL, "strânse din 24 dec."),
            (PARTIAL, "da din 23 dec."),
            (PARTIAL, "telefon, patrule"),
        ),
    ],
    "Termen de control": [
        (
            "Sibiu",
            "143",
            86,
            False,
            (NU, "fără coordonare"),
            (PARTIAL, "arme la întreprinderi"),
            (NU, "ieșiți din sedii"),
            (NU, "dispozitiv neavertizat"),
        ),
    ],
}
INALTIME_RAND = 74


def simbolul_raspunsului(desen, x, y, raspuns):
    """Cerc verde bifat (Da), cerc cu cruce roșie (Nu), cerc pe jumătate ocru (Parțial) sau cerc
    gri cu o linie orizontală (Neconsemnat)."""
    raza, semn = 10.5, 2.3
    if raspuns == DA:
        cerc(desen, x, y, raza, fill=FOREST)
        linie(desen, x - 4.5, y + 0.5, x - 1.2, y + 4.0, fill=WHITE, width=semn)
        linie(desen, x - 1.5, y + 3.8, x + 4.8, y - 3.6, fill=WHITE, width=semn)
    elif raspuns == NU:
        cerc(desen, x, y, raza, fill=BURG_SOFT, outline=BURG, width=2.0)
        linie(desen, x - 4.2, y - 4.2, x + 4.2, y + 4.2, fill=BURG, width=semn)
        linie(desen, x + 4.2, y - 4.2, x - 4.2, y + 4.2, fill=BURG, width=semn)
    elif raspuns == NECONSEMNAT:
        cerc(desen, x, y, raza, fill=WHITE, outline=INK2, width=2.0)
        linie(desen, x - 4.5, y, x + 4.5, y, fill=INK2, width=semn)
    else:
        cerc(desen, x, y, raza, fill=OCHRE_SOFT, outline=OCHRE, width=2.0)
        interior = raza - 1.5
        jumatate = la_scara([(x - interior, y - interior), (x + interior, y + interior)])
        desen.pieslice(jumatate, start=90, end=270, fill=OCHRE)


def antetul_perechilor(desen):
    """Capul de tabel: orașul, cadrele, morții și cele patru condiții."""
    y = PERECHI_SUS
    linie(desen, MARGINE, y, LATIME - MARGINE, y, fill=INK, width=2.0)
    txt(desen, MARGINE + 14, y + 34, "Oraș / județ", sans_aldin(22), INK, anchor="lm")
    txt(desen, COLOANA_CADRE, y + 21, "Cadre de", sans_aldin(21), INK, anchor="mm")
    txt(desen, COLOANA_CADRE, y + 47, "Securitate", sans_aldin(21), INK, anchor="mm")
    txt(desen, COLOANA_MORTI, y + 21, "Morți după", sans_aldin(21), INK, anchor="lm")
    txt(desen, COLOANA_MORTI, y + 47, "22 decembrie", sans_aldin(21), INK, anchor="lm")
    for x, (conditie, explicatie) in zip(COLOANE_CONDITII, CONDITII):
        txt(desen, x, y + 21, conditie, sans_aldin(22), INK, anchor="mm")
        txt(desen, x, y + 47, explicatie, sans(21), INK2, anchor="mm")
    linie(desen, MARGINE, y + 68, LATIME - MARGINE, y + 68, fill=INK, width=1.2)


def celula_conditiei(desen, x, y, raspuns, explicatie):
    """Simbolul și răspunsul, centrate în coloană, cu explicația dedesubt, dacă există."""
    if explicatie:
        txt(desen, x, y + 18, explicatie, sans(21), INK2, anchor="mm")
        y -= 15
    font = sans_aldin(23)
    stanga = x - (latime_text(desen, raspuns, font) + 34) / 2
    simbolul_raspunsului(desen, stanga + 12, y, raspuns)
    txt(desen, stanga + 34, y, raspuns, font, CULOARE_RASPUNS[raspuns], anchor="lm")


def randul_orasului(desen, y, oras, cadre, morti, fara_escaladare, *conditii):
    """Un rând al tabelului; orașele fără escaladare au fond verde."""
    stanga, dreapta = MARGINE, LATIME - MARGINE
    mijloc, jos = y + INALTIME_RAND / 2, y + INALTIME_RAND
    if fara_escaladare:
        dreptunghi(desen, stanga, y, dreapta, jos, fill=FOREST_SOFT)
    linie(desen, stanga, jos, dreapta, jos)
    culoare_nume = FOREST if fara_escaladare else INK
    txt(desen, stanga + 14, mijloc, oras, serif_aldin(24), culoare_nume, anchor="lm")
    txt(desen, COLOANA_CADRE, mijloc, cadre, sans(23), INK2, anchor="mm")

    culoare = FOREST if fara_escaladare else BURG
    capat = COLOANA_MORTI + max(4, morti / 90.0 * 210)
    dreptunghi(desen, COLOANA_MORTI, mijloc - 13, capat, mijloc + 13, fill=culoare)
    text_morti = "12–13" if oras == "Turda" else str(morti)
    txt(desen, capat + 10, mijloc, text_morti, sans_aldin(24), culoare, anchor="lm")
    for x, (raspuns, explicatie) in zip(COLOANE_CONDITII, conditii):
        celula_conditiei(desen, x, mijloc, raspuns, explicatie)


def make_fig4():
    """Tabelul perechilor de orașe, cu răspunsul la condițiile C1–C4."""
    imagine, desen = panza(838)
    antetul_perechilor(desen)
    y = PERECHI_SUS + 72
    for titlu, orase in PERECHI.items():
        dreptunghi(desen, MARGINE, y, LATIME - MARGINE, y + 32, fill=STONE)
        txt(desen, MARGINE + 14, y + 16, titlu, sans_aldin(21), OXFORD, anchor="lm")
        y += 33
        for oras in orase:
            randul_orasului(desen, y, *oras)
            y += INALTIME_RAND + 1
    nota(
        desen,
        MARGINE,
        y + 22,
        "Cluj-Napoca: 236 de cadre în întregul județ Cluj, care include Turda. Codificare "
        "realizată de autor, după cunoașterea bilanțurilor.",
        21,
    )
    nota(
        desen,
        MARGINE,
        y + 52,
        "„Neconsemnat”: sursele nu descriu condiția; nu înseamnă că ea a lipsit. Temeiul fiecărei "
        "codificări: Anexa A.2.",
        21,
    )
    finish_canvas(imagine, OUT_DIR / "fig4_anatomia_pacii_perechi_oglinda_hip019.png")


# ==============================================================================
# Fig. 3 -> fig5_metodologie_pipeline.png (etapele de lucru)
# ==============================================================================


def caseta_etapei(desen, x0, y0, latime, inaltime, etapa):
    """O etapă: numărul, titlul, rezultatul, explicațiile și cine a realizat-o."""
    numar, titlu, culoare, rezultat, explicatii, realizare = etapa
    x1, y1 = x0 + latime, y0 + inaltime
    caseta(desen, x0, y0, x1, y1, WHITE, culoare, banda=7)
    txt(desen, x0 + 20, y0 + 50, numar, display(44), culoare, anchor="lm")
    txt(desen, x0 + 62, y0 + 52, titlu, serif_aldin(30), INK, anchor="lm")
    txt(desen, x0 + 20, y0 + 102, rezultat, sans_aldin(26), culoare, anchor="lm")
    linie(desen, x0 + 20, y0 + 128, x1 - 20, y0 + 128, fill=RULE_STRONG)

    y = y0 + 146
    for explicatie in explicatii:
        cerc(desen, x0 + 25, y + 11, 4, fill=culoare)
        y = paragraf(desen, x0 + 40, y, explicatie, sans(24), latime - 56, interlinie=30) + 12
    assert y <= y1 - 48, (titlu, y, y1)

    dreptunghi(desen, x0 + 1, y1 - 46, x1 - 1, y1 - 1, fill=STONE)
    font = sans_aldin(21)
    assert desen.textlength(realizare, font=font) / SCARA <= latime - 40, realizare
    txt(desen, x0 + 20, y1 - 23, realizare, font, culoare, anchor="lm")


def make_fig5():
    """Cele șase etape de lucru, pe două rânduri.

    Textele rămân în această funcție: teste/ruleaza.py le citește de aici și le compară cu lucrarea.
    """
    etape = [  # numărul, titlul, culoarea, rezultatul, explicațiile, cine a realizat-o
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
    inaltime = 836  # 836 px = 78 mm, înălțimea maximă din PDF
    imagine, desen = panza(inaltime)
    spatiu, spatiu_randuri = 30, 26
    latime_caseta = (LATIME - 2 * MARGINE - 2 * spatiu) / 3.0
    inaltime_caseta = (inaltime - 2 * MARGINE - spatiu_randuri) / 2.0
    for i, etapa in enumerate(etape):
        rand, coloana = divmod(i, 3)
        x = MARGINE + coloana * (latime_caseta + spatiu)
        y = MARGINE + rand * (inaltime_caseta + spatiu_randuri)
        caseta_etapei(desen, x, y, latime_caseta, inaltime_caseta, etapa)
        if coloana < 2:
            x0, x1 = x + latime_caseta + 2, x + latime_caseta + spatiu - 1
            sageata(desen, x0, y + 52, x1, y + 52, width=3.4, lungime_varf=14, latime_varf=9)
    finish_canvas(imagine, OUT_DIR / "fig5_metodologie_pipeline.png")


# ==============================================================================
# Fig. 26 -> fig6_audit_pista_sovietica_v2.png (patru verificări în documente)
# ==============================================================================

MENTIUNI_MALTA = (  # termenul, numărul mențiunilor, explicația, culoarea
    ("Ceaușescu", "0", "", BURG),
    ("București", "0", "", BURG),
    ("România", "1", "într-o enumerare a lui George Bush", OXFORD),
)
INTRARI_SI_ESTIMARI = (  # ce se numără, sursa, minimul, maximul, textul, culoarea
    ("Intrări, decembrie 1988", "Senat, Partea I, L288", 30879, 30879, "30.879", PETROL),
    ("Intrări, decembrie 1989", "Senat, Partea I, L288", 67530, 67530, "67.530", PETROL),
    (
        "„Posibili combatanți”",
        "estimare, Senat, Partea III, L37",
        10000,
        20000,
        "10.000–20.000",
        OCHRE,
    ),
    ("„Agenți”", "estimare, Opinii separate, L1391", 40000, 40000, "circa 40.000", OCHRE),
)
PONDERI_FRONTIERA = (  # eticheta, partea, întregul
    ("7 din cele 40 de județe din provincie", 7, 40),
    ("3 din cei 373 de morți din provincie, după 22 dec.", 3, 373),
)
CRONOLOGIA_AJUTORULUI = (
    (
        "20 dec.",
        "Moscova",
        OXFORD,
        "Șevardnadze: evenimentele se pot judeca numai după știrile agențiilor de presă, mai ales "
        "occidentale.",
    ),
    (
        "22 dec., 18:40",
        "Moscova",
        OXFORD,
        "La frontieră „nu se concentrează nici un fel de trupe”; „sprijin în orice domeniu” "
        "(cronologia MApN).",
    ),
    (
        "23 dec., 10:30",
        "București",
        BURG,
        "Televiziunea: „s-a luat legătura cu Ambasada Sovietică, care ne-a promis ajutor militar "
        "imediat”.",
    ),
    (
        "23 dec., prânz",
        "București",
        BURG,
        "Întrebare către gen. Moiseev; răspuns: „numai între cele două guverne” (cronologia MApN; "
        "martor, 2017).",
    ),
    (
        "24 dec.",
        "Moscova",
        OXFORD,
        "Aboimov: intervenția nu este avută în vedere nici teoretic. Gorbaciov: Frontul consideră "
        "necesar, pentru completarea stocului de muniții, „un ajutor din afara ţării”.",
    ),
)


def mentiunile_de_la_malta(desen, stanga, dreapta):
    """Câte un rând pentru fiecare termen căutat; numărul mențiunilor este scris în cerc."""
    titlu = "1. Malta: mențiuni în stenograma publicată"
    txt(desen, stanga, 22, titlu, serif_aldin(26), INK)
    y = 84
    for termen, mentiuni, explicatie, culoare in MENTIUNI_MALTA:
        linie(desen, stanga, y, dreapta, y)
        fundal, culoare_cifra = (WHITE, culoare) if mentiuni == "0" else (culoare, WHITE)
        cerc(desen, stanga + 32, y + 43, 27, fill=fundal, outline=culoare, width=2.8)
        txt(desen, stanga + 32, y + 43, mentiuni, sans_aldin(27), culoare_cifra, anchor="mm")
        txt(desen, stanga + 80, y + 43, termen, serif_aldin(25), INK, anchor="lm")
        if explicatie:
            nota(desen, stanga + 236, y + 43, explicatie, 22)
        y += 86
    nota(desen, stanga, y + 20, "Concluzia depinde de caracterul complet al stenogramei.", 21)


def intrari_si_estimari(desen, stanga, dreapta):
    """Barele intrărilor și ale estimărilor; partea dintre minim și maxim are fond deschis."""
    titlu = "2. Cetățeni sovietici: intrări înregistrate și estimări"
    txt(desen, stanga, 22, titlu, serif_aldin(26), INK)
    x = stanga + 430
    y = 78
    for eticheta, sursa, minim, maxim, valoare, culoare in INTRARI_SI_ESTIMARI:
        linie(desen, stanga, y, dreapta, y)
        txt(desen, stanga, y + 22, eticheta, sans_aldin(23), INK, anchor="lm")
        txt(desen, stanga, y + 49, sursa, sans(21), MUTED, anchor="lm")
        x_minim, x_maxim = x + minim / 67530.0 * 460, x + maxim / 67530.0 * 460
        sus, jos = y + 18, y + 52
        dreptunghi(desen, x, sus, x_minim, jos, fill=culoare)
        if maxim > minim:
            dreptunghi(desen, x_minim, sus, x_maxim, jos, fill=OCHRE_SOFT, outline=OCHRE, width=2.0)
        txt(desen, x_maxim + 12, y + 35, valoare, sans_aldin(24), culoare, anchor="lm")
        y += 68
    nota(desen, stanga, y + 21, "Estimările nu indică o sursă primară.", 21)


def judetele_de_la_frontiera(desen, stanga, dreapta, y):
    """Ponderea celor șapte județe în numărul județelor și în numărul morților."""
    txt(desen, stanga, y, "3. Județele de la frontiera cu URSS", serif_aldin(26), INK)
    latime = dreapta - stanga
    y += 60
    for eticheta, parte, intreg in PONDERI_FRONTIERA:
        txt(desen, stanga, y + 12, eticheta, sans_aldin(23), INK, anchor="lm")
        dreptunghi(desen, stanga, y + 34, dreapta, y + 66, fill=STONE_DEEP)
        dreptunghi(desen, stanga, y + 34, stanga + latime * parte / intreg, y + 66, fill=PETROL)
        y += 96
    concluzie = (
        "p = 0,0285; după corecție 0,0856, nesemnificativ. Șase dintre cele șapte județe nu au "
        "garnizoană majoră; cei doi factori nu pot fi separați."
    )
    paragraf(desen, stanga, y + 6, concluzie, sans(22), latime, interlinie=30)


def cronologia_ajutorului(desen, stanga, dreapta, y):
    """Axă verticală: data și locul în stânga ei, conținutul documentului în dreapta."""
    titlu = "4. Ajutorul militar în documentele consultate"
    txt(desen, stanga, y, titlu, serif_aldin(26), INK)
    x = stanga + 172
    y += 54
    pas = 67
    ultimul = y + 14 + (len(CRONOLOGIA_AJUTORULUI) - 1) * pas
    linie(desen, x, y + 14, x, ultimul, fill=RULE_STRONG, width=2.4)
    for data, loc, culoare, text in CRONOLOGIA_AJUTORULUI:
        txt(desen, x - 20, y + 14, data, sans_aldin(21), culoare, anchor="rm")
        txt(desen, x - 20, y + 42, loc, sans(21), culoare, anchor="rm")
        cerc(desen, x, y + 14, 9, fill=culoare, outline=PAPER, width=2.0)
        paragraf(desen, x + 24, y + 4, text, sans(22), dreapta - x - 24, interlinie=29)
        y += pas


def make_fig6():
    """Ipoteza VIII: patru verificări, câte una în fiecare sfert al figurii."""
    inaltime = 840
    imagine, desen = panza(inaltime)
    mijloc_x, mijloc_y = 780, 392
    despartitor(desen, mijloc_x, 20, mijloc_x, inaltime - 50)
    despartitor(desen, MARGINE, mijloc_y, LATIME - MARGINE, mijloc_y)
    in_stanga = (MARGINE, mijloc_x - 32)
    in_dreapta = (mijloc_x + 32, LATIME - MARGINE)

    mentiunile_de_la_malta(desen, *in_stanga)
    intrari_si_estimari(desen, *in_dreapta)
    judetele_de_la_frontiera(desen, *in_stanga, mijloc_y + 20)
    cronologia_ajutorului(desen, *in_dreapta, mijloc_y + 20)
    linia_surselor(
        desen,
        inaltime,
        "ARH-1989-nsarchive, L1589–1592 · Raportul Senatului și Opinii separate (L1047–1049, "
        "L1107–1108), 1994 · ARH-1998, L532–541, L948–968 · rechizitoriile din 2019 (L4230–4234) "
        "și 2022 (p. 270).",
    )
    finish_canvas(imagine, OUT_DIR / "fig6_audit_pista_sovietica_v2.png")


# ==============================================================================
# Fig. 25 -> fig7_audit_matematic_si_cedo_v2.png (bilanțuri, erori, soluții)
# ==============================================================================

BILANTURI = (  # documentul, valoarea, textul, culoarea
    ("Târgoviște, 25 dec. 1989, în sală", 64000, "64.000", BURG),
    ("Târgoviște, 25 dec. 1989, la TVR", 60000, ">60.000", BURG),
    ("Scrisoarea Parchetului, 2008", 1200, ">1.200", OCHRE),
    ("Opinii separate, 1994", 1104, "1.104", OXFORD),
    ("Rechizitoriul din 2019", 1006, "1.006", FOREST),
    ("Rechizitoriul din 2022", 1010, "1.010", FOREST),
)
NECONCORDANTE = (  # locul, cifrele, explicația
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
)
ANCHETE = (  # orașul, (închiderea, infirmarea sau redeschiderea) în ani cu zecimale, nota
    ("Cluj-Napoca", [(1992.79, 1997.73)], "infirmată în 1997"),
    ("Brașov", [(1994.99, 1999.66)], "infirmată în 1999, ca incompletă"),
    (
        "București",
        # ultimele două: 18.10.2010, 15.04.2011; 14.10.2015, 5.04.2016
        [(1995.72, 2004.93), (2010.80, 2011.29), (2015.79, 2016.26)],
        "redeschis în 2004, 2011 și 2016",
    ),
    ("Timișoara", [(1996.24, 1997.82)], "infirmată în 1997"),
    ("Târgu Secuiesc", [], "niciun document, 1992–1997"),
)
AXA_ANILOR_STANGA, AXA_ANILOR_DREAPTA = MARGINE + 250, LATIME - MARGINE - 330
PAS_ANCHETE = 51


def bilanturile(desen, stanga, dreapta):
    """Numărul morților sau al „victimelor” din fiecare document, pe scară logaritmică."""
    titlu = "1. Morți și „victime” în documentele oficiale"
    txt(desen, stanga, 22, titlu, serif_aldin(26), INK)
    txt(desen, dreapta, 38, "scară logaritmică", sans(21), MUTED, anchor="rm")
    minim, maxim = math.log10(200), math.log10(64000)
    x = stanga + 392
    y = 74
    for document, valoare, text, culoare in BILANTURI:
        linie(desen, stanga, y, dreapta, y)
        txt(desen, stanga, y + 26, document, sans(23), INK, anchor="lm")
        capat = x + (math.log10(valoare) - minim) / (maxim - minim) * 310
        dreptunghi(desen, x, y + 11, capat, y + 42, fill=culoare)
        txt(desen, capat + 12, y + 26, text, sans_aldin(24), culoare, anchor="lm")
        y += 52


def neconcordantele(desen, stanga, dreapta):
    txt(desen, stanga, 22, "2. Neconcordanțe în textele oficiale", serif_aldin(26), INK)
    y = 74
    for loc, cifre, explicatie in NECONCORDANTE:
        linie(desen, stanga, y, dreapta, y)
        txt(desen, stanga, y + 19, loc, sans_aldin(23), INK, anchor="lm")
        txt(desen, dreapta, y + 19, cifre, sans_aldin(24), BURG, anchor="rm")
        nota(desen, stanga, y + 46, explicatie, 22)
        y += 63


def axa_anilor(an):
    """Abscisa unui an (cu zecimale) în cronologia anchetelor."""
    return AXA_ANILOR_STANGA + (an - 1990.0) / 26.5 * (AXA_ANILOR_DREAPTA - AXA_ANILOR_STANGA)


def punctul_inchiderii(desen, x, y):
    cerc(desen, x, y, 10, fill=BURG, outline=WHITE, width=2.0)


def punctul_infirmarii(desen, x, y, raza=10):
    cerc(desen, x, y, raza, fill=WHITE, outline=FOREST, width=4.0)


def linia_inactivitatii(desen, x0, x1, y):
    linie_intrerupta(desen, x0, y, x1, y, OCHRE, width=6.0, segment=12, pauza=7)


def grila_anilor(desen, sus, jos):
    """Axa timpului și, pe fond colorat, perioada procurorilor militari (1990–2004)."""
    inceput, sfarsit = axa_anilor(1990), axa_anilor(2004)
    dreptunghi(desen, inceput, sus - 32, sfarsit, jos, fill=BURG_SOFT)
    procurori = "procurori militari, subordonați ierarhic (CEDO)"
    txt(desen, (inceput + sfarsit) / 2, sus - 17, procurori, sans(21), BURG, anchor="mm")
    linie(desen, AXA_ANILOR_STANGA, jos, AXA_ANILOR_DREAPTA, jos, fill=INK, width=1.8)
    for an in (1990, 1995, 2000, 2004, 2010, 2015):
        x = axa_anilor(an)
        culoare_linie, font, culoare_an = RULE_STRONG, sans(21), INK2
        if an == 2004:
            culoare_linie, font, culoare_an = BURG, sans_aldin(21), BURG
        linie(desen, x, sus, x, jos + 7, fill=culoare_linie, width=1.2)
        txt(desen, x, jos + 12, str(an), font, culoare_an, anchor="mt")


def randul_anchetei(desen, y, oras, solutii, explicatie):
    """Soluțiile unei anchete pe axa timpului; fără soluții, perioada de inactivitate."""
    jos = y + PAS_ANCHETE / 2
    linie(desen, MARGINE, jos, LATIME - MARGINE, jos)
    txt(desen, MARGINE, y, oras, serif_aldin(23), INK, anchor="lm")
    if solutii:
        inchidere, infirmare = solutii[0]
        linie(desen, axa_anilor(inchidere), y, axa_anilor(infirmare), y, fill=BURG, width=6.0)
    else:
        linia_inactivitatii(desen, axa_anilor(1992.85), axa_anilor(1997.85), y)
    for inchidere, infirmare in solutii:
        punctul_inchiderii(desen, axa_anilor(inchidere), y)
        punctul_infirmarii(desen, axa_anilor(infirmare), y)
    txt(desen, LATIME - MARGINE, y, explicatie, sans(21), INK2, anchor="rm")


def legenda_anchetelor(desen, y):
    """Semnele folosite pe axa timpului și, în dreapta, sursele figurii."""
    cerc(desen, MARGINE + 10, y, 10, fill=BURG)
    nota(desen, MARGINE + 28, y, "soluție de închidere", 21)
    punctul_infirmarii(desen, MARGINE + 270, y, raza=9)
    nota(desen, MARGINE + 288, y, "infirmare sau redeschidere", 21)
    linia_inactivitatii(desen, MARGINE + 580, MARGINE + 630, y)
    nota(desen, MARGINE + 642, y, "inactivitate, la procurorii civili", 21)
    surse = "Surse: hotărârile CEDO, 2009–2016 · rechizitoriul din 2022, p. 325–331."
    txt(desen, LATIME - MARGINE, y, surse, sans(20), MUTED, anchor="rm")


def make_fig7():
    """Ipoteza VII: bilanțurile, neconcordanțele și anchetele examinate de CEDO."""
    inaltime = 840
    imagine, desen = panza(inaltime)
    mijloc_x, mijloc_y = 900, 392
    despartitor(desen, mijloc_x, 20, mijloc_x, mijloc_y)
    despartitor(desen, MARGINE, mijloc_y, LATIME - MARGINE, mijloc_y)
    bilanturile(desen, MARGINE, mijloc_x - 32)
    neconcordantele(desen, mijloc_x + 32, LATIME - MARGINE)

    titlu = "3. Cinci anchete examinate de CEDO: soluțiile de închidere și infirmarea lor"
    txt(desen, MARGINE, mijloc_y + 18, titlu, serif_aldin(26), INK)
    sus = mijloc_y + 94
    primul_rand = sus + 8
    grila_anilor(desen, sus, primul_rand + len(ANCHETE) * PAS_ANCHETE)
    for i, ancheta in enumerate(ANCHETE):
        randul_anchetei(desen, primul_rand + i * PAS_ANCHETE + PAS_ANCHETE / 2, *ancheta)
    legenda_anchetelor(desen, inaltime - 24)
    finish_canvas(imagine, OUT_DIR / "fig7_audit_matematic_si_cedo_v2.png")


# ==============================================================================
# Fig. 24 -> fig8_audit_nlp_terorist_20dec_v2.png (termenul „terorist”)
# ==============================================================================

FRECVENTE = (  # termenul, mențiunile din teleconferință și din cuvântare, culoarea
    ("Gorbaciov", 6, 0, OXFORD),
    ("Bush", 3, 0, OXFORD),
    ("Malta", 3, 0, OXFORD),
    ("SUA", 3, 0, OXFORD),
    ("Panama", 2, 0, OXFORD),
    ("huligan*", 1, 1, INK2),
    ("fascist*", 0, 3, BURG),
    ("terorist*", 0, 6, BURG),
)
JUMATATE_COLOANA = 82  # jumătate din lățimea coloanei cu termenii
ATESTARI = (  # data, precizarea ei, culoarea, sursa, textul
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
)


def bara_frecventei(desen, x, y, mentiuni, sens, culoare):
    """Bara unui text, spre stânga (sens = -1) sau spre dreapta (sens = 1), cu numărul la capăt."""
    capat = x + sens * (mentiuni / 6.0 * (262 - 26))
    font = sans(24)
    if mentiuni:
        dreptunghi(desen, min(x, capat), y - 17, max(x, capat), y + 17, fill=culoare)
        font = sans_aldin(24)
    culoare_cifra = culoare if mentiuni else MUTED
    ancora = "lm" if sens > 0 else "rm"
    txt(desen, capat + sens * 10, y, str(mentiuni), font, culoare_cifra, anchor=ancora)


def frecventa_termenilor(desen, stanga, dreapta):
    """Panoul A: termenii la mijloc, teleconferința în stânga și cuvântarea în dreapta."""
    titlu = "A. Frecvența termenilor, 20 decembrie"
    txt(desen, stanga, 22, titlu, serif_aldin(26), INK)
    mijloc = (stanga + dreapta) / 2
    baza_stanga, baza_dreapta = mijloc - JUMATATE_COLOANA, mijloc + JUMATATE_COLOANA
    y = 78
    linie(desen, stanga, y, baza_stanga, y, fill=OXFORD, width=3.0)
    linie(desen, baza_dreapta, y, dreapta, y, fill=BURG, width=3.0)
    font = sans_aldin(22)
    txt(desen, baza_stanga, y + 24, "Teleconferința, după-amiaza", font, OXFORD, anchor="rm")
    txt(desen, baza_dreapta, y + 24, "Cuvântarea TV, 19:00", font, BURG, anchor="lm")

    y += 52
    for termen, teleconferinta, cuvantare, culoare in FRECVENTE:
        if termen == "huligan*":  # o linie desparte numele proprii de termenii următori
            linie(desen, stanga, y + 4, dreapta, y + 4, fill=RULE_STRONG)
            y += 14
        txt(desen, mijloc, y + 32, termen, serif_aldin(23), culoare, anchor="mm")
        bara_frecventei(desen, baza_stanga, y + 32, teleconferinta, -1, OXFORD)
        bara_frecventei(desen, baza_dreapta, y + 32, cuvantare, 1, BURG)
        y += 64
    nota(desen, stanga, y + 30, "Primele cinci nume însumează 17 mențiuni, respectiv 0.", 22)
    nota(desen, stanga, y + 60, "* orice formă a cuvântului", 22)


def atestarile_termenului(desen, stanga, dreapta):
    """Panoul B: atestările în ordinea datei; ultima, cuvântarea, are fond colorat."""
    titlu = "B. Atestările termenului înaintea cuvântării"
    txt(desen, stanga, 22, titlu, serif_aldin(26), INK)
    x = stanga + 204
    prima, pas = 98, 90
    ultima = prima + (len(ATESTARI) - 1) * pas
    linie(desen, x, prima, x, ultima, fill=RULE_STRONG, width=2.4)
    for i, (data, precizare, culoare, sursa, text) in enumerate(ATESTARI):
        y = prima + i * pas
        if y == ultima:
            dreptunghi(desen, stanga, y - 30, dreapta, y + 52, fill=BURG_SOFT)
            linie(desen, x, y - 30, x, y, fill=RULE_STRONG, width=2.4)
        txt(desen, x - 22, y, data, sans_aldin(22), culoare, anchor="rm")
        if precizare:
            txt(desen, x - 22, y + 28, precizare, sans(21), MUTED, anchor="rm")
        cerc(desen, x, y, 10, fill=culoare, outline=PAPER, width=2.4)
        txt(desen, x + 26, y, sursa, serif_aldin(23), INK, anchor="lm")
        nota(desen, x + 26, y + 31, text, 22)


def make_fig8():
    """Ipoteza VI: frecvența termenilor din 20 decembrie și atestările anterioare."""
    inaltime = 840
    imagine, desen = panza(inaltime)
    mijloc = 850
    despartitor(desen, mijloc, 20, mijloc, inaltime - 50)
    frecventa_termenilor(desen, MARGINE, mijloc - 32)
    atestarile_termenului(desen, mijloc + 32, LATIME - MARGINE)
    linia_surselor(
        desen,
        inaltime,
        "PRM-1989-wikisource, L90–148 · OFF-2022, p. 258 · Partea III, L121 · Opinii separate, "
        "L533, L605 · SRI, Vol. 3, f. 347, 352; Vol. 9, f. 123; Vol. 12, f. 45 · Sentința CSJ "
        "nr. 9/1999, L535–542.",
    )
    finish_canvas(imagine, OUT_DIR / "fig8_audit_nlp_terorist_20dec_v2.png")


# ==============================================================================
# Fig. 21 -> fig9_anatomia_bucurestiului_480_hip020.png (București și Ilfov)
# ==============================================================================

MILITARI_PE_OBIECTIVE = (
    ("Sediul MApN", 2173, BURG),
    ("Aeroporturile Otopeni și Băneasa", 1610, BURG),
    ("Televiziunea", 1591, BURG),
    ("Școala Băneasa, Radio, CAAT", 1381, OXFORD_MID),
    ("CC, Piața Palatului, Telefoane", 1229, OXFORD_MID),
    ("Alte 20 de obiective, alte locuri", 3048, WARM_BAR),
)
RANITI_PE_ZILE = (
    ("22–23 dec.", 231, BURG),
    ("24 dec.", 25, BURG),
    ("25 dec.", 6, OXFORD),
    ("26 dec.", 5, OXFORD),
)
INCIDENTE = (  # data, locul, morții, trupele, culoarea; ultimul este termenul de comparație
    ("22 dec., 23:30", "Sediul MApN", "7", "subunitate a Regimentului de Gardă", BURG),
    ("22 dec., circa 23:45", "Sediul MApN", "4", "parașutiști din Buzău", BURG),
    ("23 dec., circa 01:00", "Sediul MApN", "5", "studenți ai Academiei Tehnice Militare", BURG),
    ("23 dec., circa 04:00", "Televiziune", "3", "companie neanunțată, UM 02658", BURG),
    ("23 dec., 06:30", "Otopeni", "48", "trupe de Securitate; recunoaștere necomunicată", BURG),
    ("23/24 dec.", "Sediul MApN", "7", "echipaje USLA", BURG),
    ("23 dec., seara", "Boteni", "0", "trupe primite de comandantul bazei", FOREST),
)


def dispunerea_trupelor(desen, stanga, dreapta):
    """Barele militarilor pe obiective, la scara celei mai mari valori."""
    titlu = "1. Cei 11.032 de militari, pe obiective"
    txt(desen, stanga, 22, titlu, serif_aldin(26), INK)
    x = stanga + 420
    y = 76
    for obiectiv, militari, culoare in MILITARI_PE_OBIECTIVE:
        linie(desen, stanga, y, dreapta, y)
        txt(desen, stanga, y + 28, obiectiv, sans(23), INK, anchor="lm")
        capat = x + militari / 3048.0 * 440
        dreptunghi(desen, x, y + 11, capat, y + 45, fill=culoare)
        numar = f"{militari:,}".replace(",", ".")
        culoare_numar = INK2 if culoare == WARM_BAR else culoare
        txt(desen, capat + 12, y + 28, numar, sans_aldin(24), culoare_numar, anchor="lm")
        y += 57


def ranitii_de_la_televiziune(desen, stanga, dreapta):
    """Răniții pe zile, cu o linie întreruptă la momentul execuției."""
    txt(desen, stanga, 22, "2. Răniții de la Televiziune, pe zile", serif_aldin(26), INK)
    sus, jos = 100, 360
    linie(desen, stanga, jos, dreapta, jos, fill=INK, width=1.8)
    latime_zi = (dreapta - stanga) / 4.0
    for i, (zi, raniti, culoare) in enumerate(RANITI_PE_ZILE):
        x = stanga + (i + 0.5) * latime_zi
        varf = jos - raniti / 231.0 * (jos - sus)
        dreptunghi(desen, x - 52, varf, x + 52, jos, fill=culoare)
        txt(desen, x, varf - 10, str(raniti), sans_aldin(26), culoare, anchor="mb")
        txt(desen, x, jos + 12, zi, sans(23), INK, anchor="mt")
    executia = stanga + 2 * latime_zi
    linie_intrerupta(desen, executia, 170, executia, jos, INK2, width=2.2, segment=8, pauza=6)
    nota(desen, executia + 14, 184, "25 dec.: execuția", 22)
    nota(desen, executia + 14, 212, "soților Ceaușescu", 22)


def incidentele_intre_unitati(desen, y):
    """Incidentele pe o axă, câte o coloană fiecare; Boteni, pe fond verde, în afara axei."""
    titlu = (
        "3. Șase incidente între unități proprii: cel puțin 74 din cei 480 de morți (15,4%). "
        "Termen de comparație: Boteni"
    )
    txt(desen, MARGINE, y + 18, titlu, serif_aldin(26), INK)
    latime = (LATIME - 2 * MARGINE) / 7.0
    ultima = len(INCIDENTE) - 1
    y += 76
    capatul_axei = MARGINE + ultima * latime - 16
    linie(desen, MARGINE, y + 46, capatul_axei, y + 46, fill=RULE_STRONG, width=2.4)
    for i, (data, loc, morti, trupe, culoare) in enumerate(INCIDENTE):
        x = MARGINE + i * latime
        if i == ultima:
            dreptunghi(desen, x - 10, y - 6, LATIME - MARGINE, y + 262, fill=FOREST_SOFT)
        txt(desen, x + 4, y + 16, data, sans_aldin(22), culoare, anchor="lm")
        cerc(desen, x + 14, y + 46, 9, fill=culoare, outline=PAPER, width=2.2)
        txt(desen, x + 4, y + 82, loc, serif_aldin(23), INK, anchor="lm")
        txt(desen, x + 4, y + 134, morti, display(50), culoare, anchor="lm")
        dupa_cifra = x + latime_text(desen, morti, display(50)) + 16
        txt(desen, dupa_cifra, y + 142, "morți", sans(22), culoare, anchor="lm")
        paragraf(desen, x + 4, y + 180, trupe, sans(22), latime - 24, interlinie=27)


def make_fig9():
    """București și Ilfov: trupele, răniții de la Televiziune, incidentele între unități proprii."""
    inaltime = 840
    imagine, desen = panza(inaltime)
    mijloc_x, mijloc_y = 1010, 432
    despartitor(desen, mijloc_x, 20, mijloc_x, mijloc_y)
    despartitor(desen, MARGINE, mijloc_y, LATIME - MARGINE, mijloc_y)
    dispunerea_trupelor(desen, MARGINE, mijloc_x - 32)
    ranitii_de_la_televiziune(desen, mijloc_x + 32, LATIME - MARGINE)
    incidentele_intre_unitati(desen, mijloc_y)
    linia_surselor(
        desen,
        inaltime,
        "OFF-2019, L2766–2840 · Raportul Senatului, Partea IV, L660–680, L692–698, L769–784, L809, "
        "L858–861 · OFF-2022, p. 113, 117–118, 154–155.",
    )
    finish_canvas(imagine, OUT_DIR / "fig9_anatomia_bucurestiului_480_hip020.png")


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
