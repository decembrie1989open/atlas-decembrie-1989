#!/usr/bin/env python3
"""Repetarea testului Ipotezei I pe statistica deceselor publicată de Marin (2010).

Regulile sunt cele din date/protocol_repetare_ipoteza1.md: aceleași 40 de județe, aceleași
garnizoane și aceleași teste ca în analyze_macro_hypotheses.py; se schimbă numai numărătoarea
deceselor. Garnizoanele și efectivele Securității se citesc din date/dataset_42_judete_1989.csv.

Folosire:
  python3 -B scripturi/repetare_ipoteza1.py
      calculează, din date/decese_marin_2010.csv
  python3 -B scripturi/repetare_ipoteza1.py --extrage F.pdf
      scrie tabelul din PDF-ul public (cere pdftotext)
  python3 -B scripturi/repetare_ipoteza1.py --proba
      verifică funcțiile pe date inventate
"""

import csv
import html
import re
import subprocess
import sys
import unicodedata
from collections import namedtuple
from pathlib import Path

from analyze_macro_hypotheses import media, p_corelatie, p_medii, p_ranguri, spearman

RADACINA = Path(__file__).resolve().parent.parent
TABEL = RADACINA / "date/decese_marin_2010.csv"
DATE_JUDETE = RADACINA / "date/dataset_42_judete_1989.csv"

PRAG = 0.05


def zile(prima, ultima):
    """Coloanele zilelor din decembrie, de la prima la ultima, inclusiv."""
    return [str(zi) for zi in range(prima, ultima + 1)]


# Coloanele tabelului lui Marin

ZILE = zile(17, 31)
COLOANE_FINALE = ["data_necunoscuta", "total_dec", "dupa_1_ian", "total"]
COLOANE_CIFRE = [*ZILE, *COLOANE_FINALE]
CAMPURI = ["judet", *COLOANE_CIFRE, "tabelul"]

# Variantele din protocol: numele, coloanele însumate, județele excluse
VARIANTE = [
    ("23–31 decembrie (principală)", zile(23, 31), ()),
    ("22–31 decembrie", zile(22, 31), ()),
    ("23–25 decembrie", zile(23, 25), ()),
    ("23–31 decembrie, fără Sibiu și Brașov", zile(23, 31), ("sibiu", "brasov")),
    (
        "toate, în afară de 17–21 decembrie",
        [*zile(22, 31), "data_necunoscuta", "dupa_1_ian"],
        (),
    ),
]

# Un cuvânt din PDF: marginile lui, după rotirea paginii, și textul
Cuvant = namedtuple("Cuvant", "stanga sus dreapta jos text")

# Rezultatul unei variante: decesele din județele cu și fără garnizoană majoră, valorile p ale celor
# două teste și corelația cu efectivele Securității, {are garnizoană: (rho, p)}
Rezultat = namedtuple("Rezultat", "varianta cu fara p_medii p_ranguri corelatii")


def simplu(text):
    """Numai literele, mici și fără diacritice: forma în care se compară numele."""
    descompus = unicodedata.normalize("NFD", text)
    fara_diacritice = "".join(c for c in descompus if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z]", "", fara_diacritice.lower())


def intreg(celula):
    """O celulă goală înseamnă că sursa nu indică niciun deces."""
    return int(celula or 0)


def suma(rand, coloane):
    return sum(intreg(rand[coloana]) for coloana in coloane)


def judete():
    """Cele 40 de județe din provincie, cu garnizoanele și efectivele lor."""
    with open(DATE_JUDETE, encoding="utf8") as fisier:
        toate = list(csv.DictReader(fisier))
    return [r for r in toate if simplu(r["judet"]) not in ("bucuresti", "ilfov")]


# Extragerea tabelului din PDF. Distanțele sunt în unitățile paginii, cele date de pdftotext.


def cuvinte(pagina):
    """Cuvintele unei pagini, cu poziția lor.

    Tabelul este tipărit de jos în sus, deci coordonatele se rotesc.
    """
    inaltime = float(re.search(r'height="([\d.]+)"', pagina)[1])
    gasite = re.findall(
        r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',
        pagina,
    )
    rotite = []
    for x_min, y_min, x_max, y_max, text in gasite:
        rotite.append(
            Cuvant(
                stanga=inaltime - float(y_max),
                sus=float(x_min),
                dreapta=inaltime - float(y_min),
                jos=float(x_max),
                text=html.unescape(text),
            )
        )
    return rotite


def mijloc_orizontal(cuvant):
    return (cuvant.stanga + cuvant.dreapta) / 2


def mijloc_vertical(cuvant):
    return (cuvant.sus + cuvant.jos) / 2


def antet(pagina):
    """Antetul: rândul cu toate zilele."""

    def zile_pe_rand(reper):
        return [c for c in pagina if abs(c.sus - reper.sus) < 3 and c.text in ZILE]

    linie = max((zile_pe_rand(c) for c in pagina if c.text == "17"), key=len)
    if len(linie) != 15:
        raise ValueError(f"antet cu {len(linie)} zile")
    return linie


def grupeaza_pe_randuri(cifre):
    """Împarte cifrele pe rândurile tabelului, după poziția lor pe verticală."""
    grupe = []
    for cifra in sorted(cifre, key=lambda c: c.sus):
        if grupe and abs(grupe[-1][0].sus - cifra.sus) < 4:
            grupe[-1].append(cifra)
        else:
            grupe.append([cifra])
    return grupe


def nume_rand(cuvinte_nume, cifre):
    """Numele tipărit în dreptul unui rând de cifre; poate ocupa mai multe linii."""
    mijloc = sum(mijloc_vertical(c) for c in cifre) / len(cifre)
    apropiate = [c for c in cuvinte_nume if abs(mijloc_vertical(c) - mijloc) < 9]
    apropiate.sort(key=lambda c: (round(c.sus / 5), c.stanga))
    return " ".join(c.text for c in apropiate)


def coloana(pozitie, centre, latime):
    """Coloana al cărei centru este cel mai apropiat de poziția unei cifre."""
    if pozitie < centre["31"] + 7:
        return min(centre, key=lambda zi: abs(centre[zi] - pozitie))
    loc = round((pozitie - centre["31"]) / latime) - 1
    return COLOANE_FINALE[min(3, max(0, loc))]


def randuri(pagina):
    """Rândurile tabelului de pe o pagină; coloanele se iau din antetul ei."""
    linie = antet(pagina)
    centre = {c.text: mijloc_orizontal(c) for c in linie}
    sfarsit_antet = max(c.jos for c in linie)
    sub_antet = [c for c in pagina if c.sus > sfarsit_antet - 1]
    cifre = sorted(
        c for c in sub_antet if re.fullmatch(r"\d+\*?|-", c.text) and c.stanga > centre["17"] - 8
    )
    cuvinte_nume = [c for c in sub_antet if c.dreapta < centre["17"] - 4 and not c.text.isdigit()]
    # ultimele patru coloane, aproximativ egale
    latime = (max(mijloc_orizontal(c) for c in cifre) - centre["31"]) / 4

    rezultat = []
    for grupa in grupeaza_pe_randuri(cifre):
        nume = nume_rand(cuvinte_nume, grupa)
        if not nume:
            continue
        rand = dict.fromkeys(CAMPURI, "")
        rand["judet"] = nume
        for cifra in sorted(grupa):
            rand[coloana(mijloc_orizontal(cifra), centre, latime)] = cifra.text.strip("*-")
        rezultat.append(rand)
    return rezultat


def extrage(pdf, pagini=(12, 13, 14)):
    """Rândurile tabelului de pe paginile date.

    Fiecare cifră merge la coloana cu centrul cel mai apropiat.
    """
    comanda = ["pdftotext", "-bbox", "-f", str(pagini[0]), "-l", str(pagini[-1]), str(pdf), "-"]
    iesire = subprocess.run(comanda, capture_output=True, text=True, check=True).stdout
    rezultat = []
    for pagina in iesire.split("<page ")[1:]:
        rezultat += randuri(cuvinte(pagina))
    return rezultat


def pozitia(tabel, conditie):
    """Locul primului rând al cărui nume, în forma simplă, îndeplinește condiția."""
    return next(i for i, r in enumerate(tabel) if conditie(simplu(r["judet"])))


def nume_oficiale(tabel):
    """Înlocuiește numele tipărite cu cele din setul județean; adaugă tabelul de origine."""
    din_set = {simplu(r["judet"]): r["judet"] for r in judete()}
    alte_randuri = {
        "bucuresti": "Bucuresti si Ilfov",
        "decedatifara": "Fara judet stabilit",
        "cetatenistraini": "Cetateni straini",
        "totalgeneral": "Total general",
    }
    for rand in tabel:
        tiparit = simplu(rand["judet"])
        rand["tabelul"] = "A"
        rand["judet"] = din_set.get(tiparit) or next(
            nume for inceput, nume in alte_randuri.items() if tiparit.startswith(inceput)
        )


def completeaza(pdf):
    """Tabelul A, până la totalul general.

    Clujul și Oltul, absente din el, se iau din tabelele A1 (civili) și A2 (militari).
    """
    tabel = extrage(pdf)
    ultimul = pozitia(tabel, lambda nume: nume.startswith("totalgeneral"))
    tabel = tabel[: ultimul + 1]
    nume_oficiale(tabel)
    for lipsa, urmatorul, pagini in (
        ("Cluj", "constanta", (16, 19)),
        ("Olt", "prahova", (17, 20)),
    ):
        if any(simplu(r["judet"]) == simplu(lipsa) for r in tabel):
            continue
        surse = []
        for pagina in pagini:
            extras = extrage(pdf, (pagina,))
            surse.append(extras[pozitia(extras, lambda nume: nume == simplu(lipsa))])
        rand = {"judet": lipsa}
        for camp in COLOANE_CIFRE:
            rand[camp] = str(sum(intreg(sursa[camp]) for sursa in surse) or "")
        rand["tabelul"] = "A1 + A2"
        tabel.insert(pozitia(tabel, lambda nume: nume == urmatorul), rand)
    return tabel


def scrie_tabelul(pdf):
    """Extrage tabelul, îl scrie în date/ și afișează nepotrivirile cu totalurile tipărite."""
    tabel = completeaza(pdf)
    with open(TABEL, "w", encoding="utf8", newline="") as fisier:
        iesire = csv.DictWriter(fisier, CAMPURI, lineterminator="\n")
        iesire.writeheader()
        iesire.writerows(tabel)
    print(f"Scris: {TABEL.relative_to(RADACINA)}, {len(tabel)} rânduri")
    for nepotrivire in verificari(tabel):
        print("  ", nepotrivire)


# Verificarea totalurilor


def verificari(tabel):
    """Nepotrivirile dintre sume și totalurile tipărite."""
    nepotriviri = []
    for rand in tabel:
        in_decembrie = suma(rand, [*ZILE, "data_necunoscuta"])
        if in_decembrie != intreg(rand["total_dec"]):
            nepotriviri.append(
                f"{rand['judet']}: zilele însumează {in_decembrie}, "
                f"total tipărit {rand['total_dec'] or 0}"
            )
        toate = suma(rand, ["total_dec", "dupa_1_ian"])
        if toate != intreg(rand["total"]):
            nepotriviri.append(
                f"{rand['judet']}: {toate} decese, total tipărit {rand['total'] or 0}"
            )

    total_general = next((r for r in tabel if simplu(r["judet"]).startswith("totalgeneral")), None)
    if total_general is None:
        return nepotriviri
    celelalte = [r for r in tabel if r is not total_general]
    for camp in COLOANE_CIFRE:
        pe_coloana = sum(intreg(r[camp]) for r in celelalte)
        if pe_coloana != intreg(total_general[camp]):
            nepotriviri.append(
                f"coloana {camp}: suma {pe_coloana}, total tipărit {total_general[camp] or 0}"
            )
    return nepotriviri


# Testele


def compara(date_judete, tabel):
    """Aplică testele inițiale fiecărei variante de numărare a deceselor."""
    decese = {simplu(r["judet"]): r for r in tabel}
    rezultate = []
    for varianta, coloane, excluse in VARIANTE:
        morti = {True: [], False: []}
        cadre = {True: [], False: []}
        for judet in date_judete:
            nume = simplu(judet["judet"])
            if nume in excluse:
                continue
            are_garnizoana = judet["nod_militar_major"] == "1"
            morti[are_garnizoana].append(suma(decese[nume], coloane))
            cadre[are_garnizoana].append(int(judet["efective_dss_22dec"]))
        corelatii = {}
        for grupa in (True, False):
            x, y = cadre[grupa], morti[grupa]
            corelatii[grupa] = (spearman(x, y), p_corelatie(x, y, spearman))
        rezultate.append(
            Rezultat(
                varianta,
                morti[True],
                morti[False],
                p_medii(morti[True], morti[False]),
                p_ranguri(morti[True], morti[False]),
                corelatii,
            )
        )
    return rezultate


def se_mentine(rezultat):
    """Condiția din protocol pentru o variantă: media mai mare și ambele valori p sub 0,05."""
    return (
        media(rezultat.cu) > media(rezultat.fara)
        and rezultat.p_medii < PRAG
        and rezultat.p_ranguri < PRAG
    )


def concluzie(rezultate):
    """Concluzia, după regula din protocol; prima variantă este cea principală."""
    if all(se_mentine(r) for r in rezultate):
        return "asocierea se menține"
    if se_mentine(rezultate[0]):
        return "asocierea se menține parțial"
    return "asocierea nu se menține"


# Afișarea


def zecimale(valoare, cifre):
    """Numărul scris cu virgulă zecimală."""
    return f"{valoare:.{cifre}f}".replace(".", ",")


def text_p(p):
    """Valoarea p, ca la testul inițial: patru zecimale."""
    return zecimale(p, 4) if round(p, 4) else "<0,0001"


def text_corelatie(corelatie):
    rho, p = corelatie
    return f"ρ = {zecimale(rho, 3)} (p = {zecimale(p, 4)})"


def scrie(rezultate, tabel):
    """Afișează verificarea totalurilor, rezultatul fiecărei variante și concluzia."""
    print("REPETAREA TESTULUI IPOTEZEI I PE STATISTICA PUBLICATĂ DE MARIN (2010)")
    nepotriviri = verificari(tabel)
    print("Totalurile tipărite:", "" if nepotriviri else "corespund sumelor")
    for nepotrivire in nepotriviri:
        print("  ", nepotrivire)
    for r in rezultate:
        total = sum(r.cu) + sum(r.fara)
        print(
            f"{r.varianta}: {sum(r.cu)} din {total} de decese "
            f"în cele {len(r.cu)} județe cu garnizoane ({zecimale(100 * sum(r.cu) / total, 1)}%); "
            f"medii {zecimale(media(r.cu), 2)} și {zecimale(media(r.fara), 2)}; "
            f"p_mean = {text_p(r.p_medii)}, p_rank = {text_p(r.p_ranguri)}"
        )
        print(
            "   efectivele Securității: "
            f"{text_corelatie(r.corelatii[True])} între județele cu garnizoane; "
            f"{text_corelatie(r.corelatii[False])} între celelalte"
        )
    print("Concluzia, după regula din protocol:", concluzie(rezultate))


# Proba funcțiilor


def tabel_inventat(date_judete, decese):
    """Un tabel de forma celui extras, cu toate decesele la 23 decembrie și totaluri corecte."""
    tabel = []
    for judet, numar in zip(date_judete, decese):
        rand = dict.fromkeys(CAMPURI, "")
        rand["judet"] = judet["judet"].upper()
        rand["23"] = rand["total_dec"] = rand["total"] = str(numar)
        tabel.append(rand)
    return tabel


def proba():
    """Verifică programul pe județe și cifre inventate; întoarce codul de ieșire.

    O asociere puternică, apoi una absentă; un total greșit trebuie semnalat.
    """
    date_judete = []
    for i in range(20):
        date_judete.append(
            {
                "judet": f"Inventat{chr(97 + i)}",
                "nod_militar_major": str(int(i < 9)),
                "efective_dss_22dec": str(50 + i),
            }
        )

    decese_asociate = [20 + i if i < 9 else i % 2 for i in range(20)]
    decese_neasociate = [[3, 4, 5][i % 3] for i in range(20)]
    asociere = compara(date_judete, tabel_inventat(date_judete, decese_asociate))
    fara_asociere = compara(date_judete, tabel_inventat(date_judete, decese_neasociate))

    corect = tabel_inventat(date_judete, [2] * 20)
    cu_total_gresit = tabel_inventat(date_judete, [2] * 20)
    cu_total_gresit[3]["total"] = "5"
    total_general = tabel_inventat([{"judet": "Total general"}], [9])
    cu_total_general_gresit = [*corect[:3], *total_general]

    verificate = [
        concluzie(asociere) == "asocierea se menține",
        concluzie(fara_asociere) == "asocierea nu se menține",
        len(verificari(cu_total_gresit)) == 1,
        not verificari(corect),
        len(verificari(cu_total_general_gresit)) == 3,
        sum(asociere[0].cu) == sum(20 + i for i in range(9)),
    ]
    reusita = all(verificate)
    print("Proba pe date inventate:", "corectă" if reusita else f"GREȘITĂ {verificate}")
    return 0 if reusita else 1


def main():
    """Alege operația după opțiuni; întoarce codul de ieșire."""
    if "--proba" in sys.argv:
        return proba()
    if "--extrage" in sys.argv:
        scrie_tabelul(sys.argv[sys.argv.index("--extrage") + 1])
        return 0
    if not TABEL.exists():
        print("date/decese_marin_2010.csv nu există încă; vezi protocolul")
        return 0
    with open(TABEL, encoding="utf8") as fisier:
        tabel = list(csv.DictReader(fisier))
    scrie(compara(judete(), tabel), tabel)
    return 0


if __name__ == "__main__":
    sys.exit(main())
