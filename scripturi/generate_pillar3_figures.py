#!/usr/bin/env python3
"""Generează 5 planșe ale lucrării (fundal #FAF9F6, 2160 x 975 px, supraeșantionare Lanczos):
  - Figura 22 -> fig10_arbore_copiere_hip027.png       (HIP-027, Ipoteza IV)
  - Figura 23 -> fig11_selectie_biologica_hip022.png   (HIP-022, Ipoteza V)
  - Figura 27 -> fig12_asincronie_intuneric_hip028.png (HIP-028, Ipoteza IX)
  - Figura 28 -> fig13_semnatura_balistica_hip029.png  (HIP-029, Ipoteza X)
  - Figura 41 -> fig14_orbire_cibernetica_hip023.png   (HIP-023, Anexa E.8)

Rulare: python3 -B scripturi/generate_pillar3_figures.py (cere biblioteca Pillow). Imaginile se
scriu în figuri/.

Figura 22 citește date/pozitii_text_comun.csv și date/pozitii_text_comun_2019_integral.csv, iar
Figura 23, date/mentiuni_actori_rapoarte.csv. Celelalte valori sunt scrise în program.
Toate valorile sunt cele din working-paper/atlas-decembrie-1989-working-paper-v3.md.

Numărul și legenda figurii sunt tipărite de lucrare sub imagine și nu apar în imagine.
Coordonatele sunt logice (1440 x 650); textul nu coboară sub TEXT_MINIM la această lățime.
(Celelalte 9 planșe -> scripturi/generate_macro_figures.py)
"""

import csv
import pathlib

from PIL import Image, ImageDraw, ImageFont

RADACINA = pathlib.Path(__file__).resolve().parent.parent
DIRECTOR_FIGURI = RADACINA / "figuri"

FONT_SERIF_GRAS = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
FONT_GRAS = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_NORMAL = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_CURSIV = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"
FONT_MONO_GRAS = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

HARTIE = "#FAF9F6"
PIATRA = "#F2EFE9"
PIATRA_INCHISA = "#E6E0D6"
ALB = "#FFFFFF"
LINIE = "#D8D2C7"
LINIE_INCHISA = "#B5ADA0"
CERNEALA = "#16181D"
CERNEALA_DESCHISA = "#3A3F4B"
ESTOMPAT = "#646A78"

VISINIU = "#8B1E24"
VISINIU_DESCHIS = "#F5E9EA"
BLEUMARIN = "#1D3557"
BLEUMARIN_DESCHIS = "#ECF0F5"
VERDE = "#245B43"
VERDE_DESCHIS = "#E9F1ED"
OCRU = "#9C6718"
OCRU_DESCHIS = "#F6F0E2"
PETROL = "#1B5E6E"
PETROL_DESCHIS = "#E7F1F3"
NOAPTE = "#EAECEF"
BEJ = "#B8B0A2"

SCARA = 3  # factor de desenare
EXPORT = 1.5  # factor de export: 1440 -> 2160 px
LATIME, INALTIME = 1440, 650
MARGINE = 40
DREAPTA = LATIME - MARGINE
TEXT_MINIM = 16


# Fonturile și numerele


def incarca_font(cale, marime):
    """Fontul la mărimea logică dată; un text sub mărimea minimă oprește programul."""
    if marime < TEXT_MINIM:
        raise ValueError(f"text sub {TEXT_MINIM} px: {marime}")
    return ImageFont.truetype(cale, int(round(marime * SCARA)))


def serif_gras(marime):
    return incarca_font(FONT_SERIF_GRAS, marime)


def gras(marime):
    return incarca_font(FONT_GRAS, marime)


def normal(marime):
    return incarca_font(FONT_NORMAL, marime)


def cursiv(marime):
    return incarca_font(FONT_CURSIV, marime)


def mono_gras(marime):
    return incarca_font(FONT_MONO_GRAS, marime)


def numar(valoare, zecimale=None):
    """Număr în format românesc: 12.600 sau 4,75."""
    text = f"{valoare:,}" if zecimale is None else f"{valoare:,.{zecimale}f}"
    return text.replace(",", "_").replace(".", ",").replace("_", ".")


def procentaj(parte, intreg):
    return numar(100 * parte / intreg, 1) + "%"


def culoare_text(culoare):
    """Culoarea textului care însoțește o bară; bejul, prea deschis, este înlocuit cu cerneală."""
    return CERNEALA_DESCHISA if culoare == BEJ else culoare


# Desenarea, în coordonate logice


def grosime(valoare):
    """Grosimea unei linii sau raza unui colț, în pixelii imaginii de lucru."""
    return int(round(valoare * SCARA))


def plansa_noua():
    imagine = Image.new("RGB", (LATIME * SCARA, INALTIME * SCARA), HARTIE)
    return imagine, ImageDraw.Draw(imagine)


def linie(desen, x0, y0, x1, y1, culoare=LINIE, latime=1.0):
    capete = [x0 * SCARA, y0 * SCARA, x1 * SCARA, y1 * SCARA]
    desen.line(capete, fill=culoare, width=max(1, grosime(latime)))


def directie(x0, y0, x1, y1):
    """Lungimea unui segment orizontal sau vertical și direcția lui, pe cele două axe."""
    lungime = max(abs(x1 - x0), abs(y1 - y0))
    return lungime, (x1 - x0) / lungime, (y1 - y0) / lungime


def linie_intrerupta(desen, x0, y0, x1, y1, culoare=LINIE_INCHISA, latime=1.6, plin=8, gol=5):
    """Linie întreruptă, orizontală sau verticală."""
    lungime, dx, dy = directie(x0, y0, x1, y1)
    inceput = 0
    while inceput < lungime:
        sfarsit = min(inceput + plin, lungime)
        linie(
            desen,
            x0 + dx * inceput,
            y0 + dy * inceput,
            x0 + dx * sfarsit,
            y0 + dy * sfarsit,
            culoare,
            latime,
        )
        inceput += plin + gol


def dreptunghi(desen, x0, y0, x1, y1, umplere=None, contur=None, latime=1.0, raza=0):
    """Dreptunghi plin, cu contur sau amândouă; cu `raza`, are colțurile rotunjite."""
    cadru = [x0 * SCARA, y0 * SCARA, x1 * SCARA, y1 * SCARA]
    grosime_contur = max(1, grosime(latime)) if contur else 0
    if raza > 0:
        desen.rounded_rectangle(
            cadru, radius=grosime(raza), fill=umplere, outline=contur, width=grosime_contur
        )
    else:
        desen.rectangle(cadru, fill=umplere, outline=contur, width=grosime_contur)


def latime_text(desen, text, font):
    return desen.textlength(text, font=font) / SCARA


def scrie(desen, x, y, text, font, culoare=CERNEALA, ancora="la", latime=None):
    """Scrie textul; semnalează eroare dacă depășește lățimea disponibilă."""
    if latime is not None and latime_text(desen, text, font) > latime:
        ocupat = latime_text(desen, text, font)
        raise ValueError(f"text prea lat ({ocupat:.0f} > {latime}): {text}")
    desen.text((x * SCARA, y * SCARA), text, font=font, fill=culoare, anchor=ancora)


def scrie_randuri(desen, x, y, pas, randuri, latime):
    """Scrie rânduri de text unul sub altul; un rând este (text, font, culoare)."""
    for i, (text, font, culoare) in enumerate(randuri):
        scrie(desen, x, y + i * pas, text, font, culoare, latime=latime)


def titlu_panou(desen, x, y, text, latime=None, marime=20):
    scrie(desen, x, y, text, serif_gras(marime), BLEUMARIN, latime=latime)


def semn_legenda(desen, x, eticheta, umplere, contur=None):
    """Pătratul colorat și eticheta lui, sub titlul panoului; întoarce lățimea etichetei."""
    dreptunghi(desen, x, 54, x + 18, 70, umplere, contur, latime=1.0)
    scrie(desen, x + 25, 62, eticheta, gras(17), contur or culoare_text(umplere), ancora="lm")
    return latime_text(desen, eticheta, gras(17))


def sageata(desen, x0, y0, x1, y1, culoare, latime=3.0):
    """Săgeată orizontală sau verticală."""
    _, dx, dy = directie(x0, y0, x1, y1)
    baza_x, baza_y = x1 - 12 * dx, y1 - 12 * dy
    linie(desen, x0, y0, baza_x, baza_y, culoare, latime)
    varf = [
        (x1 * SCARA, y1 * SCARA),
        ((baza_x - 7 * dy) * SCARA, (baza_y - 7 * dx) * SCARA),
        ((baza_x + 7 * dy) * SCARA, (baza_y + 7 * dx) * SCARA),
    ]
    desen.polygon(varf, fill=culoare)


def punct(desen, x, y, raza, umplere, contur=ALB, latime=1.4):
    cadru = [(x - raza) * SCARA, (y - raza) * SCARA, (x + raza) * SCARA, (y + raza) * SCARA]
    desen.ellipse(cadru, fill=umplere, outline=contur, width=grosime(latime))


def salveaza(imagine, nume):
    """Micșorează imaginea de lucru la mărimea de export și o scrie în figuri/."""
    marime = (int(LATIME * EXPORT), int(INALTIME * EXPORT))
    rezultat = imagine.resize(marime, Image.Resampling.LANCZOS)
    cale = DIRECTOR_FIGURI / nume
    rezultat.save(cale, dpi=(300, 300), optimize=True)
    print(f"Saved {nume}: {rezultat.size} ({cale.stat().st_size:,} bytes)")


def citeste_csv(nume):
    with open(RADACINA / "date" / nume, encoding="utf-8", newline="") as fisier:
        return list(csv.DictReader(fisier))


# Figura 22 (HIP-027, Ipoteza IV): textele comune dintre documentele oficiale

# Numele documentelor, ca în fișierele cu pozițiile textului comun
SENAT = "Senat 1994"
PARCHET_2019 = "Rechizitoriu 2019 integral"
PARCHET_2022 = "Rechizitoriu 2022"
SINTEZA = "Sinteza 1990-1994"
NOTE_SRI = "SRI"

# Limitele capitolelor I–VII în volumul integral din 2019, în unități lexicale (CAP_2019I din
# analyze_pillar2_pillar3.py)
INCEPUT_CAP_I, INCEPUT_CAP_VIII = 921, 42730

SINTEZA_DESCHIS = "#A9C7B8"
PETROL_MEDIU = "#8FB3BC"
CULORI_CATEGORII = {
    "proza_neatribuita": VISINIU,
    "document_tert": OCRU,
    "citat_senat": BLEUMARIN,
    "sinteza_parchet": VERDE,
}
NUME_CATEGORII = [
    ("proza_neatribuita", "proză neatribuită"),
    ("citat_senat", "citate atribuite"),
    ("document_tert", "documente terțe"),
    ("sinteza_parchet", "sintezele Parchetului"),
]

# Panoul A ocupă stânga planșei; panourile B și C, dreapta
DESPARTIRE_22 = 952
STANGA_A, DREAPTA_A = MARGINE, 924
LATIME_A = DREAPTA_A - STANGA_A
JUMATATEA_A = STANGA_A + LATIME_A / 2 + 6

# Orașul scris înaintea locului său alfabetic, orașul pe care îl precedă, numărul ordinilor posibile
ABATERI_ALFABETICE = [
    ("Buzău", "înainte de Brașov", "3!"),
    ("Constanța", "înainte de Caransebeș", "3!"),
    ("Lugoj", "înainte de Hunedoara", "2!"),
    ("Turda", "înainte de Târgu-Mureș", "3!"),
]


def pasaje(pozitii, document, sursa):
    """Pasajele unui document care se găsesc și în sursa dată."""
    return [r for r in pozitii if r["document"] == document and r["comun_cu"] == sursa]


def cuvinte(pasaje_comune, categorie=None):
    """Numărul cuvintelor din pasaje, în total sau numai dintr-o categorie."""
    return sum(
        int(r["sfarsit"]) - int(r["inceput"])
        for r in pasaje_comune
        if categorie in (None, r["categorie"])
    )


def cuvinte_document(pozitii, document):
    return next(int(r["cuvinte_document"]) for r in pozitii if r["document"] == document)


def titlu_bara(desen, y, titlu, total):
    """Titlul documentului și numărul cuvintelor lui, care reprezintă bara întreagă."""
    unitate = "cuvinte" if 0 < total % 100 < 20 else "de cuvinte"
    scrie(desen, STANGA_A, y, titlu, gras(19), CERNEALA)
    scrie(
        desen,
        DREAPTA_A,
        y + 1,
        f"{numar(total)} {unitate} = 100%",
        normal(17),
        CERNEALA_DESCHISA,
        ancora="ra",
    )


def bara_document(desen, sus, jos, total, straturi):
    """Bara este documentul întreg, cu pasajele comune la locul lor.

    Un strat este (pasaje, culoare) sau (pasaje, culorile categoriilor); stratul următor îl acoperă
    pe cel dinainte.
    """
    dreptunghi(desen, STANGA_A, sus, DREAPTA_A, jos, umplere=PIATRA_INCHISA)
    latime_cuvant = LATIME_A / total
    for pasaje_comune, culori in straturi:
        for pasaj in pasaje_comune:
            inceput = STANGA_A + int(pasaj["inceput"]) * latime_cuvant
            sfarsit = STANGA_A + int(pasaj["sfarsit"]) * latime_cuvant
            sfarsit_vizibil = max(sfarsit, inceput + 1 / SCARA)
            culoare = culori if isinstance(culori, str) else culori[pasaj["categorie"]]
            dreptunghi(desen, inceput, sus, sfarsit_vizibil, jos, umplere=culoare)


def pondere(desen, x, y, comune, total, text, culoare, latime):
    """Scrie procentul părții comune și, după el, textul, în care intră numărul de cuvinte."""
    procent = procentaj(comune, total)
    scrie(desen, x, y, procent, serif_gras(25), culoare)
    deplasare = latime_text(desen, procent, serif_gras(25)) + 10
    scrie(
        desen,
        x + deplasare,
        y + 9,
        text.format(numar(comune)),
        normal(17),
        culoare,
        latime=latime - deplasare,
    )


def bara_senat(desen, pozitii):
    """Raportul Senatului: ce provine din notele SRI și ce reapare în rechizitoriul din 2019."""
    total = cuvinte_document(pozitii, SENAT)
    din_sri = pasaje(pozitii, SENAT, NOTE_SRI)
    in_2019 = pasaje(pozitii, SENAT, PARCHET_2019)
    latime = LATIME_A / 2 - 10
    titlu_bara(desen, 52, "Raportul Comisiei Senatoriale (1994)", total)
    bara_document(desen, 78, 108, total, [(din_sri, BLEUMARIN), (in_2019, VISINIU)])
    pondere(
        desen,
        STANGA_A,
        112,
        cuvinte(din_sri),
        total,
        "provine din notele SRI: {} de cuvinte",
        BLEUMARIN,
        latime,
    )
    pondere(
        desen,
        JUMATATEA_A,
        112,
        cuvinte(in_2019),
        total,
        "se regăsește în rechizitoriul din 2019: {}",
        VISINIU,
        latime,
    )


def capitole_2019(desen, total, din_senat):
    """Partea comună cu Raportul, separat pentru capitolele I–VII și pentru restul volumului."""
    latime_cuvant = LATIME_A / total
    inceput = STANGA_A + INCEPUT_CAP_I * latime_cuvant
    sfarsit = STANGA_A + INCEPUT_CAP_VIII * latime_cuvant
    lungime = INCEPUT_CAP_VIII - INCEPUT_CAP_I
    comune = cuvinte([r for r in din_senat if int(r["inceput"]) < INCEPUT_CAP_VIII])
    comune_rest = cuvinte(din_senat) - comune
    procent = procentaj(comune, lungime)
    procent_rest = procentaj(comune_rest, total - lungime)
    text_rest = f"evenimentele de după 22 decembrie, probele, dispozitivul: {procent_rest}"
    for x0, x1, text in [
        (inceput, sfarsit, f"cap. I–VII: {procent}"),
        (sfarsit + 5, DREAPTA_A, text_rest),
    ]:
        linie(desen, x0, 242, x1, 242, CERNEALA_DESCHISA, 1.4)
        linie(desen, x0, 237, x0, 242, CERNEALA_DESCHISA, 1.4)
        linie(desen, x1, 237, x1, 242, CERNEALA_DESCHISA, 1.4)
        mijloc = (x0 + x1) / 2
        scrie(desen, mijloc, 246, text, normal(17), CERNEALA_DESCHISA, ancora="ma", latime=x1 - x0)


def categorii_2019(desen, din_senat):
    """Categoriile textului comun cu Raportul, cu numărul de cuvinte al fiecăreia."""
    x = STANGA_A
    for categorie, nume in NUME_CATEGORII:
        text = f"{nume}: {numar(cuvinte(din_senat, categorie))}"
        dreptunghi(desen, x, 313, x + 15, 328, umplere=CULORI_CATEGORII[categorie])
        scrie(desen, x + 21, 310, text, normal(17), CERNEALA_DESCHISA)
        x += 21 + latime_text(desen, text, normal(17)) + 22


def bara_2019(desen, pozitii):
    """Rechizitoriul din 2019: ce are în comun cu Raportul Senatului și cu Sinteza."""
    total = cuvinte_document(pozitii, PARCHET_2019)
    din_senat = pasaje(pozitii, PARCHET_2019, SENAT)
    din_sinteza = pasaje(pozitii, PARCHET_2019, SINTEZA)
    titlu_bara(desen, 166, "Rechizitoriul din 2019 (volumul I integral)", total)
    straturi = [(din_sinteza, SINTEZA_DESCHIS), (din_senat, CULORI_CATEGORII)]
    bara_document(desen, 192, 234, total, straturi)
    capitole_2019(desen, total, din_senat)
    pondere(
        desen,
        STANGA_A,
        270,
        cuvinte(din_senat),
        total,
        "comun cu Raportul: {} de cuvinte, din care:",
        VISINIU,
        LATIME_A / 2 + 40,
    )
    dreptunghi(desen, JUMATATEA_A + 62, 279, JUMATATEA_A + 77, 294, umplere=SINTEZA_DESCHIS)
    pondere(
        desen,
        JUMATATEA_A + 83,
        270,
        cuvinte(din_sinteza),
        total,
        "citat din Sinteza*: {} cuvinte",
        VERDE,
        LATIME_A / 2 - 90,
    )
    categorii_2019(desen, din_senat)


def bara_2022(desen, pozitii):
    """Rechizitoriul din 2022: ce are în comun cu cel din 2019 și cu Raportul Senatului."""
    total = cuvinte_document(pozitii, PARCHET_2022)
    din_2019 = pasaje(pozitii, PARCHET_2022, PARCHET_2019)
    din_senat = pasaje(pozitii, PARCHET_2022, SENAT)
    reapare = procentaj(
        cuvinte(pasaje(pozitii, PARCHET_2019, PARCHET_2022)),
        cuvinte_document(pozitii, PARCHET_2019),
    )
    titlu_bara(desen, 362, "Rechizitoriul din 2022 (volumul public)", total)
    bara_document(desen, 388, 430, total, [(din_2019, PETROL_MEDIU), (din_senat, VISINIU)])
    pondere(
        desen,
        STANGA_A,
        434,
        cuvinte(din_2019),
        total,
        "comun cu rechizitoriul din 2019: {} de cuvinte; din acesta reapar " + reapare,
        PETROL,
        LATIME_A,
    )
    pondere(
        desen,
        STANGA_A,
        468,
        cuvinte(din_senat),
        total,
        "comun cu Raportul Senatului: {} de cuvinte, niciun citat atribuit",
        VISINIU,
        LATIME_A,
    )


def nota_izvoare(desen):
    """Izvorul comun dovedit și regula după care se numără pasajele."""
    dreptunghi(desen, STANGA_A, 520, DREAPTA_A, 622, OCRU_DESCHIS, OCRU, latime=1.2, raza=5)
    izvor = (
        "Izvor comun dovedit: Sinteza, pentru 215 cuvinte. "
        "Pentru rest, direcția preluării este incertă."
    )
    sinteza = "*Sinteza Parchetelor Militare (1990–1994), folosită și de Comisia Senatorială."
    regula = (
        "Pasaje de cel puțin 12 cuvinte, fără dublă numărare. Între SRI și rechizitorii: niciunul."
    )
    randuri = [
        (izvor, gras(17), OCRU),
        (sinteza, normal(17), CERNEALA_DESCHISA),
        (regula, normal(17), CERNEALA_DESCHISA),
    ]
    scrie_randuri(desen, STANGA_A + 16, 531, 28, randuri, LATIME_A - 32)


def panou_tismaneanu(desen, stanga):
    """Panoul B: pasajul comun dintre Raportul Tismăneanu și restul corpusului."""
    titlu_panou(desen, stanga, 16, "B. Raportul Tismăneanu (2006)")
    dreptunghi(desen, stanga, 58, DREAPTA, 172, PIATRA, LINIE_INCHISA, latime=1.5, raza=6)
    scrie(desen, stanga + 40, 115, "1", serif_gras(56), VISINIU, ancora="mm")
    randuri = [
        ("pasaj comun cu restul corpusului", gras(18), VISINIU),
        ("19 cuvinte: definiția genocidului", normal(17), CERNEALA_DESCHISA),
        ("din Codul penal", normal(17), CERNEALA_DESCHISA),
    ]
    scrie_randuri(desen, stanga + 80, 80, 26, randuri, DREAPTA - stanga - 90)


def tabel_abateri(desen, stanga):
    """Cele patru abateri; ultima are două rânduri de text și o casetă mai înaltă."""
    y = 280
    for oras, precede, ordini in ABATERI_ALFABETICE:
        este_ultima = oras == "Turda"
        inaltime = 66 if este_ultima else 48
        dreptunghi(desen, stanga, y, DREAPTA, y + inaltime, ALB, LINIE_INCHISA, latime=1.0, raza=4)
        scrie(desen, stanga + 16, y + 24, oras, gras(18), VISINIU, ancora="lm")
        scrie(desen, stanga + 118, y + 24, precede, normal(18), CERNEALA, ancora="lm", latime=230)
        if este_ultima:
            scrie(desen, stanga + 118, y + 47, "și de Târgoviște", normal(18), CERNEALA, "lm")
        scrie(desen, DREAPTA - 18, y + inaltime / 2, ordini, mono_gras(19), BLEUMARIN, "rm")
        y += inaltime + 9


def panou_ordinea_oraselor(desen, stanga):
    """Panoul C: abaterile comune de la ordinea alfabetică și probabilitatea lor."""
    latime = DREAPTA - stanga
    titlu_panou(desen, stanga, 204, "C. Abateri comune de la ordinea", latime)
    titlu_panou(desen, stanga, 231, "alfabetică: Senat și rechizitorii", latime)
    tabel_abateri(desen, stanga)
    dreptunghi(desen, stanga, 540, DREAPTA, 612, BLEUMARIN_DESCHIS, BLEUMARIN, latime=1.4, raza=5)
    formula = "1 / (3! × 3! × 2! × 3!) = 1/432"
    concluzie = "probabilitate orientativă: 0,0023"
    mijloc = stanga + latime / 2
    scrie(desen, mijloc, 563, formula, mono_gras(18), BLEUMARIN, "mm", latime - 16)
    scrie(desen, mijloc, 591, concluzie, normal(17), CERNEALA_DESCHISA, "mm", latime - 16)


def figura_22():
    """Textele comune: panoul A în ambele sensuri, B Raportul Tismăneanu, C ordinea orașelor."""
    imagine, desen = plansa_noua()
    linie(desen, DESPARTIRE_22, 24, DESPARTIRE_22, INALTIME - 24, LINIE, 1.2)
    pozitii = citeste_csv("pozitii_text_comun.csv")
    pozitii += citeste_csv("pozitii_text_comun_2019_integral.csv")

    titlu_panou(desen, STANGA_A, 16, "A. Partea comună cu celelalte documente", LATIME_A)
    bara_senat(desen, pozitii)
    bara_2019(desen, pozitii)
    bara_2022(desen, pozitii)
    nota_izvoare(desen)

    panou_tismaneanu(desen, DESPARTIRE_22 + 28)
    panou_ordinea_oraselor(desen, DESPARTIRE_22 + 28)
    salveaza(imagine, "fig10_arbore_copiere_hip027.png")


# Figura 23 (HIP-022, Ipoteza V): mențiunile nominale ale actorilor

DESPARTIRE_23 = 1000
SERII = [  # coloana din tabel, eticheta, culoarea
    ("senat_1994", "Senat 1994", BLEUMARIN),
    ("rechizitoriu_2019_integral", "Parchet 2019", BEJ),
    ("rechizitoriu_2022", "Parchet 2022", VISINIU),
]
ACTORI = [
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
NUMAR_ACTORI = 26
PROCENT_MAXIM = 30.0  # procentul la care bara are lungimea întreagă
LUNGIME_MAXIMA = 530
INALTIME_ACTOR = 54
STANGA_BARE_23 = MARGINE + 222


def mentiuni_pe_document(actori):
    """Numărul mențiunilor actorilor dați, în fiecare dintre cele trei documente."""
    totaluri = {}
    for coloana, _, _ in SERII:
        totaluri[coloana] = sum(int(r[coloana]) for r in actori)
    return totaluri


def legenda_23(desen):
    """Culorile documentelor și capul coloanei despre Raportul Tismăneanu."""
    for deplasare, (_, eticheta, culoare) in zip((0, 140, 300), SERII):
        semn_legenda(desen, MARGINE + deplasare, eticheta, culoare)
    semn_legenda(desen, MARGINE + 460, "inculpat", VISINIU_DESCHIS, VISINIU)
    scrie(desen, DESPARTIRE_23 - 22, 45, "Raportul", gras(16), ESTOMPAT, ancora="ra")
    scrie(desen, DESPARTIRE_23 - 22, 63, "Tismăneanu", gras(16), ESTOMPAT, ancora="ra")


def bare_actor(desen, sus, actor, totaluri):
    """Ponderea actorului din mențiunile fiecăruia dintre cele trei documente."""
    for i, (coloana, _, culoare) in enumerate(SERII):
        procent = 100.0 * int(actor[coloana]) / totaluri[coloana]
        y = sus + 2 + i * 16
        capat = STANGA_BARE_23 + max(2, LUNGIME_MAXIMA * procent / PROCENT_MAXIM)
        dreptunghi(desen, STANGA_BARE_23, y, capat, y + 13, umplere=culoare)
        text = f"{numar(procent, 1)}%"
        scrie(desen, capat + 6, y + 6.5, text, gras(16), culoare_text(culoare), ancora="lm")


def rand_actor(desen, sus, actor, totaluri):
    """Un actor: numele, cele trei bare și prezența în Raportul Tismăneanu."""
    inculpat = actor["inculpat"] == "da"
    absent = actor["absent_din_tismaneanu"] == "da"
    nume = actor["actor"].replace("comandantul", "cmdt.")
    dreapta = DESPARTIRE_23 - 22
    if inculpat:
        jos = sus + INALTIME_ACTOR - 3
        dreptunghi(desen, MARGINE - 8, sus, DESPARTIRE_23 - 14, jos, umplere=VISINIU_DESCHIS)
    font_nume = gras(17.5) if inculpat else normal(17.5)
    culoare_nume = VISINIU if inculpat else CERNEALA
    scrie(desen, MARGINE, sus + 25, nume, font_nume, culoare_nume, ancora="lm", latime=214)
    bare_actor(desen, sus, actor, totaluri)
    if actor["actor"].startswith("comandantul"):
        nota = "ofițer de rang mediu, desemnat prin funcție"
        scrie(desen, STANGA_BARE_23 + 110, sus + 25, nota, normal(16.5), ESTOMPAT, ancora="lm")
    prezenta = "absent" if absent else "menționat"
    culoare_prezenta = ESTOMPAT if absent else VERDE
    scrie(desen, dreapta, sus + 25, prezenta, normal(16.5), culoare_prezenta, ancora="rm")
    if not inculpat:
        jos = sus + INALTIME_ACTOR - 1.5
        linie(desen, MARGINE, jos, dreapta, jos, LINIE, 0.8)


def panou_actori(desen, mentiuni, totaluri):
    """Panoul A: ponderea din mențiuni, pentru zece actori."""
    titlu = "A. Ponderea din mențiuni, pentru zece dintre cei 26 de actori"
    titlu_panou(desen, MARGINE, 16, titlu)
    legenda_23(desen)
    y = 86
    for nume in ACTORI:
        actor = next(r for r in mentiuni if r["actor"] == nume)
        rand_actor(desen, y, actor, totaluri)
        y += INALTIME_ACTOR
    linie(desen, STANGA_BARE_23, 86, STANGA_BARE_23, y - 2, LINIE_INCHISA, 1.2)


def panou_inculpati(desen, stanga, mentiuni, totaluri):
    """Panoul B: ponderea celor trei inculpați, luați împreună."""
    latime = DREAPTA - stanga
    titlu_panou(desen, stanga, 16, "B. Cei trei inculpați, împreună", latime)
    ale_inculpatilor = mentiuni_pe_document([r for r in mentiuni if r["inculpat"] == "da"])
    procente = {
        coloana: 100.0 * ale_inculpatilor[coloana] / total for coloana, total in totaluri.items()
    }
    y = 58
    for coloana, eticheta, culoare in SERII:
        procent = procente[coloana]
        culoare_eticheta = culoare_text(culoare)
        lungime = 170 * procent / max(procente.values())
        capat = stanga + 118 + lungime
        scrie(desen, stanga, y + 17, eticheta, gras(17), culoare_eticheta, ancora="lm")
        dreptunghi(desen, stanga + 118, y, capat, y + 34, umplere=culoare)
        scrie(
            desen,
            capat + 8,
            y + 17,
            f"{numar(procent, 1)}%",
            gras(20),
            culoare_eticheta,
            ancora="lm",
            latime=latime - 118 - lungime - 8,
        )
        y += 44


def panou_corelatie(desen, stanga):
    """Panoul C: corelația de rang dintre mențiunile din Senat și cele din rechizitorii."""
    latime = DREAPTA - stanga
    linie(desen, stanga, 206, DREAPTA, 206, LINIE, 1.2)
    titlu_panou(desen, stanga, 218, "C. Corelația de rang cu Senatul", latime)
    latime_caseta = (latime - 14) / 2
    for i, (an, rho, culoare, fundal) in enumerate(
        [
            ("2019", "+0,399", CERNEALA_DESCHISA, PIATRA),
            ("2022", "+0,435", VISINIU, VISINIU_DESCHIS),
        ]
    ):
        x = stanga + i * (latime_caseta + 14)
        mijloc = x + latime_caseta / 2
        dreptunghi(desen, x, 258, x + latime_caseta, 340, fundal, culoare, latime=1.3, raza=6)
        scrie(desen, mijloc, 278, f"Parchet {an}", gras(17), culoare, ancora="mm")
        scrie(desen, mijloc, 312, f"ρ = {rho}", mono_gras(20), culoare, "mm", latime_caseta - 10)
    nota = "26 de actori; în extrasul din 2019: +0,089"
    scrie(desen, stanga, 352, nota, normal(17), CERNEALA_DESCHISA, latime=latime)


def panou_absenti(desen, stanga):
    """Panoul D: câți dintre cei 26 de actori nu au mențiuni nominale; câte un pătrat de actor."""
    latime = DREAPTA - stanga
    linie(desen, stanga, 392, DREAPTA, 392, LINIE, 1.2)
    titlu_panou(desen, stanga, 404, "D. Actori mascați sau absenți", latime)
    pas = latime / NUMAR_ACTORI
    y = 444
    for lipsesc, eticheta, culoare in [
        (7, "mascați în extrasul din 2019", CERNEALA_DESCHISA),
        (16, "absenți din Raportul Tismăneanu", OCRU),
    ]:
        scrie(desen, stanga, y, f"{lipsesc} din 26", gras(20), culoare)
        scrie(
            desen, stanga + 96, y + 3, eticheta, normal(16.5), CERNEALA_DESCHISA, latime=latime - 94
        )
        for i in range(NUMAR_ACTORI):
            x = stanga + i * pas
            umplere = culoare if i < lipsesc else ALB
            dreptunghi(desen, x, y + 34, x + pas - 3, y + 54, umplere, culoare, 1.0)
        y += 86


def figura_23():
    """Mențiunile nominale: A zece actori, B inculpații, C corelația de rang, D absenții."""
    imagine, desen = plansa_noua()
    linie(desen, DESPARTIRE_23, 24, DESPARTIRE_23, INALTIME - 24, LINIE, 1.2)
    mentiuni = citeste_csv("mentiuni_actori_rapoarte.csv")
    totaluri = mentiuni_pe_document(mentiuni)

    panou_actori(desen, mentiuni, totaluri)
    stanga = DESPARTIRE_23 + 26
    panou_inculpati(desen, stanga, mentiuni, totaluri)
    panou_corelatie(desen, stanga)
    panou_absenti(desen, stanga)
    salveaza(imagine, "fig11_selectie_biologica_hip022.png")


# Figura 27 (HIP-028, Ipoteza IX): ora primului foc terestru

# Orele se numără de la 0:00, 22 decembrie: 24,25 înseamnă 00:15, la 23 decembrie
PRIMA_ORA, ULTIMA_ORA = 11.2, 45.5
APUS_22, RASARIT_23, APUS_23 = 16.75, 31.83, 40.75
PLECAREA_LUI_CEAUSESCU = 12.1
INCEPUT_ALARME, SFARSIT_ALARME = 20.5, 21.0
ORA_BRAILA_2022 = 43.83
SFARSIT_BUZAU = 36.0

STANGA_AXA, DREAPTA_AXA = 232, DREAPTA
SUS_AXA, JOS_AXA = 50, 596
PAS_ORASE = 36.4
PRIMUL_ORAS = SUS_AXA + 53
RAZA_PUNCT = 8
CULOARE_ALARME = "#EBCFD1"

# Orașul, distanța față de București, ora, nota, culoarea
ORASE = [
    ("Sibiu", "215 km", 12.00, "circa 12:00, foc asupra mulțimii", OCRU),
    ("București", "0 km", 18.50, "18:30, Piața Palatului", BLEUMARIN),
    ("Timișoara", "409 km", 19.00, "după 19:00, Piața Operei", BLEUMARIN),
    (
        "Hunedoara",
        "293 km",
        20.67,
        "20:40, ținte aeriene raportate și atacuri asupra cazărmilor (Senat)",
        PETROL,
    ),
    ("Reșița", "343 km", 22.00, "22:00, foc asupra unităților militare (Senat)", VISINIU),
    ("Arad", "421 km", 23.00, "23:00, cartuș de avertisment; există versiuni concurente", VISINIU),
    ("Constanța", "203 km", None, "oră neconsemnată; tir naval și antiaerian", ESTOMPAT),
    ("Târgoviște", "75 km", 24.25, "00:15, UM 01417", VISINIU),
    ("Turda", "299 km", 26.00, "02:00, UM 01291", VISINIU),
    ("Brașov", "141 km", 26.50, "02:30, foc asupra unei Dacii 1300", VISINIU),
    (
        "Craiova",
        "183 km",
        29.50,
        "cel târziu 05:30, foc asupra unităților militare (Senat)",
        VISINIU,
    ),
    ("Brăila", "173 km", 41.00, "17:00 (Senat) sau 19:50 (rechizitoriul din 2022)", VISINIU),
    ("Buzău", "98 km", None, "nedatat, surse divergente", ESTOMPAT),
    ("Caransebeș", "324 km", None, "noaptea 24/25 dec., la peste două zile după Sibiu", VISINIU),
]


def abscisa(ora):
    """Poziția orizontală a unei ore."""
    lungime = DREAPTA_AXA - STANGA_AXA
    return STANGA_AXA + lungime * (ora - PRIMA_ORA) / (ULTIMA_ORA - PRIMA_ORA)


NOPTI = ((abscisa(APUS_22), abscisa(RASARIT_23)), (abscisa(APUS_23), DREAPTA_AXA))


def legenda_27(desen):
    """Culorile punctelor; punctul gol este ora din rechizitoriul din 2022."""
    x = MARGINE
    for eticheta, culoare, gol in [
        ("ziua", OCRU, False),
        ("după apus, înaintea alarmelor TVR", BLEUMARIN, False),
        ("în intervalul alarmelor", PETROL, False),
        ("după alarmele TVR", VISINIU, False),
        ("ora din rechizitoriul din 2022", VISINIU, True),
    ]:
        punct(desen, x + 8, 26, 7.5, HARTIE if gol else culoare, culoare, 2.2)
        scrie(desen, x + 22, 26, eticheta, normal(17), CERNEALA_DESCHISA, ancora="lm")
        x += 22 + latime_text(desen, eticheta, normal(17)) + 34


def zile_si_nopti(desen):
    """Fundalul nopților și numele intervalelor."""
    for inceput, sfarsit in NOPTI:
        dreptunghi(desen, inceput, SUS_AXA, sfarsit, JOS_AXA, umplere=NOAPTE)
    mijloc_prima, mijloc_a_doua = [(inceput + sfarsit) / 2 for inceput, sfarsit in NOPTI]
    for x, eticheta, culoare in [
        (abscisa(14.1), "22 dec., ziua", OCRU),
        (mijloc_prima, "noaptea 22/23 dec. (apus convențional: 16:45)", BLEUMARIN),
        (abscisa(36.3), "23 dec., ziua", OCRU),
        (mijloc_a_doua, "23 dec., seara", BLEUMARIN),
    ]:
        scrie(desen, x, SUS_AXA + 15, eticheta, gras(17), culoare, ancora="mm")


def nota_opaca(desen, x, y, text, font, culoare, ancora="lm"):
    """Text pe fond opac, ca liniile de reper să nu treacă prin litere."""
    latime = latime_text(desen, text, font)
    stanga = (x if ancora == "lm" else x - latime) - 4
    dreapta = stanga + latime + 8
    dreptunghi(desen, stanga, y - 11, dreapta, y + 11, umplere=HARTIE)
    for inceput, sfarsit in NOPTI:
        x0, x1 = max(stanga, inceput), min(dreapta, sfarsit)
        if x0 < x1:
            dreptunghi(desen, x0, y - 11, x1, y + 11, umplere=NOAPTE)
    if dreapta > DREAPTA_AXA + 1:
        raise ValueError(f"notă ieșită din grafic: {text}")
    scrie(desen, x, y, text, font, culoare, ancora=ancora)


def caseta_hasurata(desen, x0, x1, y):
    """Interval nesigur: casetă cu linii oblice, tăiate la marginile ei."""
    dreptunghi(desen, x0, y - 8, x1, y + 8, umplere=PIATRA)
    x = x0 - 16
    while x < x1:
        inceput = max(0.0, (x0 - x) / 16.0)
        sfarsit = min(1.0, (x1 - x) / 16.0)
        if inceput < sfarsit:
            linie(
                desen,
                x + 16 * inceput,
                y + 8 - 16 * inceput,
                x + 16 * sfarsit,
                y + 8 - 16 * sfarsit,
                LINIE_INCHISA,
                1.2,
            )
        x += 9
    dreptunghi(desen, x0, y - 8, x1, y + 8, contur=LINIE_INCHISA, latime=1.4)


def primul_foc(desen, y, oras, ora, nota, culoare):
    """Marcajul primului foc dintr-un oraș: un punct, un interval sau o săgeată, după surse."""
    font_nota = normal(17)
    if oras == "Constanța":
        # noaptea de 22/23 dec., de la apus la răsărit; sursa nu indică ora (Senat, Partea VII,
        # L657–679)
        x0, x1 = abscisa(APUS_22), abscisa(RASARIT_23)
        dreptunghi(desen, x0, y - 7, x1, y + 7, PIATRA, LINIE_INCHISA, latime=1.4, raza=4)
        nota_opaca(desen, x1 + 10, y, nota, font_nota, CERNEALA_DESCHISA)
    elif oras == "Buzău":
        # seara de 22 dec. (OFF-2019 L1408) – 23 dec., circa 12:00 (Senat, Partea VII, L205)
        x0, x1 = abscisa(APUS_22), abscisa(SFARSIT_BUZAU)
        caseta_hasurata(desen, x0, x1, y)
        nota_opaca(desen, x1 + 10, y, nota, cursiv(17), ESTOMPAT)
    elif oras == "Caransebeș":
        nota_opaca(desen, DREAPTA_AXA - 34, y, nota, font_nota, CERNEALA_DESCHISA, ancora="rm")
        sageata(desen, DREAPTA_AXA - 28, y, DREAPTA_AXA - 2, y, culoare, 3.0)
    elif oras == "Brăila":
        nota_opaca(desen, abscisa(ora) - 14, y, nota, font_nota, CERNEALA_DESCHISA, ancora="rm")
        punct(desen, abscisa(ora), y, RAZA_PUNCT, culoare)
        punct(desen, abscisa(ORA_BRAILA_2022), y, RAZA_PUNCT, NOAPTE, culoare, 2.4)
    else:
        x = abscisa(ora) + 14
        if oras == "Hunedoara":  # nota începe după banda alarmelor
            x = max(x, abscisa(SFARSIT_ALARME) + 6)
        nota_opaca(desen, x, y, nota, font_nota, CERNEALA_DESCHISA)
        punct(desen, abscisa(ora), y, RAZA_PUNCT, culoare)


def repere_27(desen):
    """Notele celor două repere: alarmele difuzate de TVR și plecarea lui N. Ceaușescu."""
    nota_opaca(
        desen,
        abscisa(SFARSIT_ALARME) + 8,
        PRIMUL_ORAS,
        "valul de alarme TVR (circa 20:30–21:00)",
        gras(17),
        VISINIU,
    )
    nota_opaca(
        desen,
        abscisa(PLECAREA_LUI_CEAUSESCU) + 8,
        PRIMUL_ORAS + 13 * PAS_ORASE,
        "plecarea lui N. Ceaușescu (12:06)",
        cursiv(16.5),
        ESTOMPAT,
    )


def axa_orelor(desen):
    """Axa orizontală, cu câte o diviziune la patru ore."""
    linie(desen, STANGA_AXA, JOS_AXA, DREAPTA_AXA, JOS_AXA, CERNEALA, 1.6)
    for ora, eticheta in [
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
        x = abscisa(ora)
        linie(desen, x, JOS_AXA, x, JOS_AXA + 7, CERNEALA, 1.4)
        scrie(desen, x, JOS_AXA + 20, eticheta, normal(17), CERNEALA_DESCHISA, ancora="mm")


def figura_27():
    """Ora primului foc terestru în paisprezece orașe, pe o axă de la 22 la 23 decembrie."""
    imagine, desen = plansa_noua()
    legenda_27(desen)
    zile_si_nopti(desen)
    for i in range(len(ORASE)):
        y = PRIMUL_ORAS + i * PAS_ORASE
        linie(desen, STANGA_AXA, y, DREAPTA_AXA, y, LINIE, 0.8)

    inceput, sfarsit = abscisa(INCEPUT_ALARME), abscisa(SFARSIT_ALARME)
    dreptunghi(desen, inceput, SUS_AXA + 30, sfarsit, JOS_AXA, umplere=CULOARE_ALARME)
    plecarea = abscisa(PLECAREA_LUI_CEAUSESCU)
    linie_intrerupta(desen, plecarea, SUS_AXA + 30, plecarea, JOS_AXA, ESTOMPAT, 1.4)

    for i, (oras, distanta, ora, nota, culoare) in enumerate(ORASE):
        y = PRIMUL_ORAS + i * PAS_ORASE
        culoare_nume = ESTOMPAT if oras == "Buzău" else CERNEALA
        scrie(desen, MARGINE, y, oras, gras(18), culoare_nume, ancora="lm")
        scrie(desen, STANGA_AXA - 14, y, distanta, normal(16.5), ESTOMPAT, ancora="rm")
        primul_foc(desen, y, oras, ora, nota, culoare)
    repere_27(desen)
    axa_orelor(desen)
    salveaza(imagine, "fig12_asincronie_intuneric_hip028.png")


# Figura 28 (HIP-029, Ipoteza X): muniția raportată la numărul morților
# Imaginea este tipărită mai îngust decât celelalte, deci textul este mai mare.

DESPARTIRE_28 = 720
TITLU_28 = 25
STANGA_BARE_28 = 372
CEL_MAI_MARE_RAPORT = 14702
CARTUSE_LA_UN_DECES = [  # locul, precizarea, raportul, calculul, culoarea
    (
        "România",
        "22–30 decembrie; trase de MApN",
        CEL_MAI_MARE_RAPORT,
        "circa 12.600.000 de cartușe / 857 de morți",
        VISINIU,
    ),
    ("Otopeni", "cartușele unui singur regiment", 9961, "478.141 de cartușe / 48 de morți", OCRU),
    (
        "Brașov, centru",
        "noaptea 22/23 decembrie",
        7963,
        "310.559 de cartușe / 39 de morți",
        BLEUMARIN,
    ),
]
PONDERE_MAPN = 0.869
EXPERTIZE = [  # numărul, muniția, precizarea, culoarea
    (3, "muniție din dotarea armatei", "5,45 mm și 7,62 mm", BLEUMARIN),
    (2, "muniție de vânătoare", "netrasă", BEJ),
    (1, "glonț de 9 mm", "neatribuit", VISINIU),
]


def panou_cartuse(desen):
    """Panoul A: câte cartușe s-au tras pentru fiecare deces, în trei locuri."""
    titlu_panou(desen, MARGINE, 14, "A. Cartușe la un deces", marime=TITLU_28)
    y = 66
    for loc, precizare, raport, calcul, culoare in CARTUSE_LA_UN_DECES:
        capat = STANGA_BARE_28 + 560 * raport / CEL_MAI_MARE_RAPORT
        scrie(desen, MARGINE, y + 16, loc, gras(23), CERNEALA, ancora="lm")
        scrie(
            desen,
            MARGINE,
            y + 43,
            precizare,
            normal(20.5),
            CERNEALA_DESCHISA,
            ancora="lm",
            latime=STANGA_BARE_28 - MARGINE - 12,
        )
        dreptunghi(desen, STANGA_BARE_28, y, capat, y + 58, umplere=culoare, raza=3)
        scrie(desen, capat - 16, y + 29, numar(raport), gras(28), ALB, ancora="rm")
        ramas = DREAPTA - capat - 16
        scrie(desen, capat + 16, y + 29, calcul, normal(22), CERNEALA, ancora="lm", latime=ramas)
        y += 78


def panou_tragatori(desen, dreapta):
    """Panoul B: cartușele trase la Brașov, pe categorii de trăgători."""
    titlu = "B. Brașov: cartușe, pe categorii de trăgători"
    titlu_panou(desen, MARGINE, 330, titlu, marime=TITLU_28)
    latime_mapn = (dreapta - MARGINE) * PONDERE_MAPN
    capat, mijloc = MARGINE + latime_mapn, MARGINE + latime_mapn / 2
    dreptunghi(desen, MARGINE, 380, capat, 432, umplere=BLEUMARIN)
    dreptunghi(desen, capat, 380, dreapta, 432, umplere=BEJ)
    scrie(desen, mijloc, 406, "militarii MApN: 86,9%", gras(24), ALB, ancora="mm")
    scrie(desen, dreapta, 442, "celelalte categorii", normal(21), CERNEALA_DESCHISA, ancora="ra")


def panou_suspecti(desen, dreapta):
    """Panoul C: suspecții de terorism, potrivit rechizitoriilor."""
    titlu_panou(desen, MARGINE, 488, "C. Suspecții de terorism", marime=TITLU_28)
    dreptunghi(desen, MARGINE, 536, dreapta, 616, VERDE_DESCHIS, VERDE, latime=1.6, raza=6)
    scrie(desen, MARGINE + 20, 576, "1.425", gras(36), VERDE, ancora="lm")
    scrie(
        desen,
        MARGINE + 136,
        562,
        "de suspecți, niciun caz probat",
        gras(22),
        VERDE,
        ancora="lm",
        latime=dreapta - MARGINE - 146,
    )
    sursa = "potrivit rechizitoriilor"
    scrie(desen, MARGINE + 136, 591, sursa, normal(21), CERNEALA_DESCHISA, ancora="lm")


def panou_expertize(desen, stanga):
    """Panoul D: expertizele criminalistice cunoscute; câte un dreptunghi de expertiză."""
    latime = DREAPTA - stanga
    titlu = "D. Șase expertize criminalistice, 1990–1991"
    titlu_panou(desen, stanga, 330, titlu, latime, TITLU_28)
    y = 380
    for expertize, munitie, precizare, culoare in EXPERTIZE:
        for i in range(expertize):
            x = stanga + i * 50
            dreptunghi(desen, x, y + 6, x + 42, y + 48, umplere=culoare, raza=4)
        culoare_numar = culoare_text(culoare)
        x = stanga + 216
        scrie(desen, stanga + 176, y + 27, str(expertize), gras(34), culoare_numar, ancora="lm")
        scrie(desen, x, y + 14, munitie, gras(22), CERNEALA, ancora="lm", latime=latime - 216)
        scrie(desen, x, y + 42, precizare, normal(21), CERNEALA_DESCHISA, ancora="lm")
        y += 68
    nota = "Niciun obiect examinat nu este legat de o victimă."
    scrie(desen, stanga, 603, nota, normal(21), CERNEALA_DESCHISA, ancora="lm", latime=latime)


def figura_28():
    """Muniția: A cartușe la un deces, B trăgătorii, C suspecții, D expertizele."""
    imagine, desen = plansa_noua()
    panou_cartuse(desen)
    linie(desen, MARGINE, 316, DREAPTA, 316, LINIE, 1.4)
    linie(desen, DESPARTIRE_28, 334, DESPARTIRE_28, INALTIME - 24, LINIE, 1.4)
    panou_tragatori(desen, DESPARTIRE_28 - 30)
    panou_suspecti(desen, DESPARTIRE_28 - 30)
    panou_expertize(desen, DESPARTIRE_28 + 30)
    salveaza(imagine, "fig13_semnatura_balistica_hip029.png")


# Figura 41 (HIP-023, Anexa E.8): producția de energie raportată și cea reală

DESPARTIRE_41 = 850
DREAPTA_PRODUCTIE = DESPARTIRE_41 - 30
STANGA_BARE_41 = 222
CEA_MAI_MARE_PRODUCTIE = 8686
INALTIME_BARA_41, PAS_BARE_41 = 24, 27

# Pentru fiecare grup: titlul și rândurile; un rând este (eticheta, barele), iar o bară este
# (valoarea sau None, dacă nu a fost raportată; culoarea)
PRODUCTIE = [
    (
        "Valori medii",
        [
            (("Cărbune",), [(4250, BEJ), (3610, VISINIU), (2830, BLEUMARIN)]),
            (("Patru", "hidrocentrale"), [(None, VISINIU), (550, BLEUMARIN)]),
        ],
    ),
    (
        "La ora 06:30",
        [
            (("Cărbune",), [(3659, VISINIU), (3053, BLEUMARIN)]),
            (("Hidrocentrale",), [(1132, VISINIU), (1996, BLEUMARIN)]),
            (("Producție totală",), [(8489, VISINIU), (CEA_MAI_MARE_PRODUCTIE, BLEUMARIN)]),
        ],
    ),
]

# Ziua, (cărbune raportat, real), (hidrocentrale raportat, real)
DIFERENTE = [
    (4, (3659, 3053), (1132, 1996)),
    (5, (3511, 3351), (808, 1986)),
    (6, (3456, 3194), (1065, 1740)),
    (7, (3794, 3620), (1154, 1677)),
    (8, (3240, 3234), (1618, 1704)),
]
CEA_MAI_MARE_SCADERE, CEA_MAI_MARE_CRESTERE = 1178, 606


def legenda_41(desen, x, semne):
    for eticheta, culoare in semne:
        x += 25 + semn_legenda(desen, x, eticheta, culoare) + 30


def bara_productie(desen, y, valoare, culoare):
    """O bară a producției, cu valoarea scrisă după ea; fără valoare, „neraportat”."""
    if valoare is None:
        lungime, text = 3, "neraportat"
    else:
        scara = (DREAPTA_PRODUCTIE - STANGA_BARE_41 - 70) / CEA_MAI_MARE_PRODUCTIE
        lungime, text = valoare * scara, numar(valoare)
    capat = STANGA_BARE_41 + lungime
    mijloc = y + INALTIME_BARA_41 / 2
    dreptunghi(desen, STANGA_BARE_41, y, capat, y + INALTIME_BARA_41, umplere=culoare)
    scrie(desen, capat + 9, mijloc, text, gras(18), culoare_text(culoare), ancora="lm")


def eticheta_productie(desen, mijloc, randuri):
    """Eticheta unui rând de bare, pe unul sau două rânduri, centrată pe verticală."""
    latime = STANGA_BARE_41 - MARGINE - 8
    for i, text in enumerate(randuri):
        y = mijloc + (i - (len(randuri) - 1) / 2) * 21
        scrie(desen, MARGINE, y, text, normal(18), CERNEALA, ancora="lm", latime=latime)


def panou_productie(desen):
    """Panoul A: producția programată, raportată și reală, la 4 decembrie."""
    titlu_panou(desen, MARGINE, 16, "A. Producția de energie la 4 decembrie 1989 (MW)")
    semne = [
        ("programat", BEJ),
        ("raportat", VISINIU),
        ("real, potrivit unei note a Securității", BLEUMARIN),
    ]
    legenda_41(desen, MARGINE, semne)
    y = 88
    for titlu, randuri in PRODUCTIE:
        dupa_titlu = MARGINE + latime_text(desen, titlu, gras(18.5)) + 14
        scrie(desen, MARGINE, y, titlu, gras(18.5), PETROL)
        linie(desen, dupa_titlu, y + 12, DREAPTA_PRODUCTIE, y + 12, LINIE, 1.2)
        y += 33
        for eticheta, bare in randuri:
            eticheta_productie(desen, y + (len(bare) * PAS_BARE_41 - 3) / 2, eticheta)
            for valoare, culoare in bare:
                bara_productie(desen, y, valoare, culoare)
                y += PAS_BARE_41
            y += 16
        y += 10

    dreptunghi(
        desen, MARGINE, 566, DREAPTA_PRODUCTIE, 616, PETROL_DESCHIS, PETROL, latime=1.3, raza=5
    )
    scrie(
        desen,
        (MARGINE + DREAPTA_PRODUCTIE) / 2,
        591,
        "Rezerva lacurilor, estimată: circa 70 de zile, apoi 50 (12–13 decembrie)",
        gras(18),
        PETROL,
        ancora="mm",
        latime=DESPARTIRE_41 - 90,
    )


def bara_diferenta(desen, y, zero, diferenta, scara, culoare):
    """O diferență, la dreapta liniei de zero dacă s-a raportat mai mult decât s-a produs."""
    stanga, dreapta = sorted((zero, zero + diferenta * scara))
    dreptunghi(desen, stanga, y, max(dreapta, stanga + 2), y + 30, umplere=culoare)
    if diferenta > 0:
        x, semn, ancora = dreapta + 8, "+", "lm"
    else:
        x, semn, ancora = stanga - 8, "−", "rm"
    scrie(desen, x, y + 15, semn + numar(abs(diferenta)), gras(18), culoare, ancora=ancora)


def panou_diferente(desen, stanga):
    """Panoul B: diferența dintre raportat și real, 4–8 decembrie (Anexa E.8)."""
    latime = DREAPTA - stanga
    titlu_panou(desen, stanga, 16, "B. Raportat minus real, 4–8 decembrie (MW)", latime)
    legenda_41(desen, stanga, [("cărbune", VISINIU), ("hidrocentrale", PETROL)])

    latime_zi, latime_valoare = 74, 74
    latime_bare = latime - latime_zi - 2 * latime_valoare
    scara = latime_bare / (CEA_MAI_MARE_SCADERE + CEA_MAI_MARE_CRESTERE)
    zero = stanga + latime_zi + latime_valoare + CEA_MAI_MARE_SCADERE * scara
    linie(desen, zero, 92, zero, 548, CERNEALA_DESCHISA, 1.6)
    y = 100
    for zi, (carbune_raportat, carbune_real), (hidro_raportat, hidro_real) in DIFERENTE:
        scrie(desen, stanga, y + 33, f"{zi} dec.", gras(18), CERNEALA, ancora="lm")
        bara_diferenta(desen, y, zero, carbune_raportat - carbune_real, scara, VISINIU)
        bara_diferenta(desen, y + 34, zero, hidro_raportat - hidro_real, scara, PETROL)
        y += 90

    dreptunghi(desen, stanga, 566, DREAPTA, 616, PIATRA, LINIE_INCHISA, latime=1.2, raza=5)
    scrie(
        desen,
        stanga + latime / 2,
        591,
        "Cărbune: supraraportare; hidrocentrale: subraportare",
        gras(18),
        CERNEALA_DESCHISA,
        ancora="mm",
        latime=latime - 16,
    )


def figura_41():
    """Producția de energie: A la 4 decembrie, B diferența raportat minus real, 4–8 decembrie."""
    imagine, desen = plansa_noua()
    linie(desen, DESPARTIRE_41, 24, DESPARTIRE_41, INALTIME - 24, LINIE, 1.2)
    panou_productie(desen)
    panou_diferente(desen, DESPARTIRE_41 + 28)
    salveaza(imagine, "fig14_orbire_cibernetica_hip023.png")


def main():
    """Desenează cele cinci planșe."""
    DIRECTOR_FIGURI.mkdir(parents=True, exist_ok=True)
    figura_22()
    figura_23()
    figura_27()
    figura_28()
    figura_41()


if __name__ == "__main__":
    main()
