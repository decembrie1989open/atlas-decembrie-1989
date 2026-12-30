#!/usr/bin/env python3
"""Controalele capitolelor 9, 10, 11, 15 și 17, după date/protocol_controale_statistice.md.

Arată cât de ușor s-ar schimba fiecare rezultat dacă s-ar schimba alegerile autorului sau dacă
sursele ar tăcea. Nu sunt teste noi și nu primesc verdicte.

Folosire:
  python3 scripturi/controale_statistice.py             refă calculele și le compară cu tabelul
  python3 scripturi/controale_statistice.py --scrie     scrie tabelul
  python3 scripturi/controale_statistice.py --citeste   arată totalurile care trebuie citite la S4
  python3 scripturi/controale_statistice.py --proba     verifică funcțiile pe date inventate

Fișierele citite:
  date/teste_v4/                              codurile și bilanțurile testelor T1 și T2 (S1, S2)
  date/decese_ordonanta_2015_agregat.csv      decesele, pe zone și împrejurări (S3)
  texte/, texte_externe/                      documentele în care se caută totaluri (S4)
  date/totaluri_citite.csv                    încadrarea după lectură a totalurilor (S4)
Tabelul rezultatelor: date/controale_statistice.csv.

Fără texte_externe/, rechizitoriul din 2022 lipsește de la S4; valorile lui sunt citite din tabel.
Dacă tabelul nu le cuprinde sau dacă lipsește alt document, programul se oprește și îl numește.
"""

import csv
import math
import random
import re
import statistics
import sys
import unicodedata
from itertools import combinations, permutations
from pathlib import Path

from teste_v4 import FARA_VALOARE, REPETARI, SEED, f4, fisher, permutare, spearman
from teste_v4 import scor as scor_t1
from teste_v4 import verificare_comuna

RADACINA = Path(__file__).resolve().parent.parent
TABEL = RADACINA / "date/controale_statistice.csv"
CITITE = RADACINA / "date/totaluri_citite.csv"
DECESE = RADACINA / "date/decese_ordonanta_2015_agregat.csv"
TESTE_V4 = RADACINA / "date/teste_v4"

CAMPURI = ("control", "varianta", "n", "valoare", "p", "minim", "maxim", "numar", "din")
PRAG_P = 0.05

# S4: documentele, termenii care numesc victimele și formulele care anunță o enumerare
PARTI_RAPORT = (
    "1",
    "2-media",
    "3-timisoara",
    "4-bucuresti",
    "5-cluj",
    "6-sibiu",
    "7-national",
    "8-extern",
)
DOCUMENTE = [
    (
        "Raportul Senatului",
        [f"OFF-1994-comisia-senatoriala-part{parte}" for parte in PARTI_RAPORT],
    ),
    ("Opiniile separate", ["OFF-1994-comisia-senatoriala-opinii-separate"]),
    ("Rechizitoriul din 2019, extras", ["OFF-2019-parchet-militar-rechizitoriu"]),
    ("Rechizitoriul din 2022", ["OFF-2022-parchet-militar-rechizitoriu"]),
]
DOCUMENT_EXTERN = DOCUMENTE[-1][0]  # singurul care nu este publicat în repository
INCADRARI = ("neconcordanță", "exact la lectură", "listă parțială", "citire greșită")
VICTIME = (
    "morti|mort|decedati|decedate|decedat|decese|ucisi|ucise|ucis|victime|raniti|ranite"
    "|retinuti|retinute|arestati|arestate|suspecti"
)
ANUNT = (
    r"\b(?:din|dintre) care\b|\b(?:din|dintre) acestia\b|\bdin total\b"
    r"|\brespectiv\b|\bastfel\b"
)
TOTAL_MINIM = 20
CUVINTE_PANA_LA_VICTIME = 8
CUVINTE_PANA_LA_ANUNT = 12
CUVINTE_CU_COMPONENTE = 60

# S4: numerele întregi și ce le exclude (unități, articole, pagini, ore, dosare, date)
NUMAR = re.compile(r"(?<![\w.,:/-])(\d{1,3}(?:\.\d{3})+|\d{1,6})(?![\w%]|[.,:/-]\d|\s*%)")
INAINTE = re.compile(
    r"(?:\bu\.? ?m\.?|\bnr\.?|\bart\.?|\bp\.|\bpag\.?|\bora|\borele|\borei|\bvol\.?|\bfila|\bf\."
    r"|\bdosar\w*|\bpct\.?|\blit\.?|§)\s*$"
)
LUNI = (
    r"\s*(?:ianuarie|februarie|martie|aprilie|mai|iunie|iulie|august|septembrie|octombrie"
    r"|noiembrie|decembrie)\b"
)

# S5: ponderea întunericului într-o zi întreagă, folosită de testul retras
INTUNERIC_PE_ZI = 15.08 / 24


def citeste(cale):
    with open(cale, encoding="utf8") as fisier:
        return list(csv.DictReader(fisier))


# S1. Condițiile locale: codificatorul, mărimea eșantionului, recunoașterea


def scor_disponibil(coduri, oras):
    """Scorul unui oraș din codurile disponibile, chiar dacă o condiție are un singur cod."""
    mediane = []
    for conditie in (1, 2, 3):
        camp = f"c{conditie}"
        valori = [int(r[camp]) for r in coduri if r["oras"] == oras and r[camp] != "NC"]
        if valori:
            mediane.append(statistics.median(valori))
    return statistics.fmean(mediane) if len(mediane) >= 2 else None


def cazuri_t1(coduri, bilant, calcul_scor):
    """Orașele principale care au scor și bilanț: (scorul, numărul morților, orașul)."""
    cazuri = []
    for oras, r in bilant.items():
        if r["tip"] != "principal" or r["principal"] in FARA_VALOARE:
            continue
        scor = calcul_scor(coduri, oras)
        if scor is not None:
            cazuri.append((scor, float(r["principal"]), oras))
    return cazuri


def corelatie(cazuri, masura=spearman):
    """Aplică măsura pe scorurile și pe numărul morților din orașele date."""
    return masura([caz[0] for caz in cazuri], [caz[1] for caz in cazuri])


def dependenta_de_codificator(coduri, bilant):
    """S1a: corelația T1 numai cu codurile fiecărui codificator și ale fiecărei perechi."""
    rezultate = []
    for marime in (1, 2):
        for grup in combinations("ABC", marime):
            ale_grupului = [r for r in coduri if r["codificator"] in grup]
            cazuri = cazuri_t1(ale_grupului, bilant, scor_disponibil)
            rho, p = corelatie(cazuri, permutare)
            if marime == 1:
                nume = "codificatorul " + grup[0]
            else:
                nume = "codificatorii " + " și ".join(grup)
            rezultate.append(dict(control="S1a", varianta=nume, n=len(cazuri), valoare=rho, p=p))
    return rezultate


def corelatii_intamplatoare(n):
    """Valorile |rho| ale ordinilor întâmplătoare a n observații fără ranguri egale.

    Până la opt observații se parcurg toate permutările; peste, se extrag la întâmplare.
    """
    ranguri = list(range(1, n + 1))
    numitor = n * (n * n - 1) / 6

    def rho_absolut(ordine):
        return abs(1 - sum((x - y) ** 2 for x, y in zip(ranguri, ordine)) / numitor)

    if n <= 8:
        return [rho_absolut(ordine) for ordine in permutations(ranguri)]
    generator = random.Random(SEED)
    amestecat = ranguri[:]
    corelatii = []
    for _ in range(REPETARI):
        generator.shuffle(amestecat)
        corelatii.append(rho_absolut(amestecat))
    return corelatii


def prag_corelatie(n):
    """Cea mai mică valoare |rho| cu p bilateral < 0,05 la n observații fără ranguri egale."""
    corelatii = corelatii_intamplatoare(n)
    prag = None
    for candidat in sorted({round(rho, 9) for rho in corelatii}, reverse=True):
        cel_putin_la_fel = sum(rho >= candidat - 1e-9 for rho in corelatii)
        if cel_putin_la_fel / len(corelatii) >= PRAG_P:
            break
        prag = candidat
    return prag


def pierderea_relatiei(coduri, bilant):
    """S1c: dacă relația dispare din cauza numărului mic de orașe sau a recunoașterii.

    Corelația orașelor nerecunoscute se compară cu cea a tuturor grupelor de aceeași mărime.
    """
    # scorul principal: cel puțin două coduri pentru fiecare condiție, ca la T1
    toate = cazuri_t1(coduri, bilant, scor_t1)
    fara_recunoastere = [r for r in coduri if r["recunoscut"] == "nu"]
    nerecunoscute = cazuri_t1(fara_recunoastere, bilant, scor_disponibil)
    rho_nerecunoscute = corelatie(nerecunoscute)
    orase = {oras for _, _, oras in nerecunoscute}
    aceleasi_orase = [caz for caz in toate if caz[2] in orase]

    marime = len(nerecunoscute)
    corelatii = [corelatie(grupa) for grupa in combinations(toate, marime)]
    corelatii = [rho for rho in corelatii if rho is not None]
    return [
        dict(
            control="S1c",
            varianta="orașele nerecunoscute, codurile celor care nu le-au recunoscut",
            n=marime,
            valoare=rho_nerecunoscute,
        ),
        dict(
            control="S1c",
            varianta="aceleași orașe, toate codurile",
            n=len(aceleasi_orase),
            valoare=corelatie(aceleasi_orase),
        ),
        dict(
            control="S1c",
            varianta=f"grupe de {marime} orașe cu o corelație cel puțin la fel de slabă",
            n=len(toate),
            valoare=statistics.median(corelatii),
            minim=min(corelatii),
            maxim=max(corelatii),
            numar=sum(rho >= rho_nerecunoscute - 1e-9 for rho in corelatii),
            din=len(corelatii),
        ),
    ]


def s1():
    """Controlul S1 al testului T1."""
    coduri = citeste(TESTE_V4 / "t1_coduri.csv")
    bilant = {r["oras"]: r for r in citeste(TESTE_V4 / "t1_bilant.csv")}
    praguri = [
        dict(
            control="S1b",
            varianta=f"cea mai mică corelație semnificativă, {n} orașe",
            n=n,
            valoare=prag_corelatie(n),
        )
        for n in (6, 8, 10, 12)
    ]
    return dependenta_de_codificator(coduri, bilant) + praguri + pierderea_relatiei(coduri, bilant)


# S2. Verificarea și deschiderea focului: ce ar schimba tăcerea surselor


def tabel_t2():
    """Episoadele T2: cu foc și fără foc, când verificarea era posibilă, imposibilă, neclară."""
    episoade = citeste(TESTE_V4 / "t2_episoade.csv")

    def numar(verificare, foc):
        return sum(verificare_comuna(r) == verificare and r["foc"] == foc for r in episoade)

    return [numar(verificare, foc) for verificare in ("da", "nu", "NC") for foc in ("da", "nu")]


def pana_la(tabel_modificat, maxim=5000):
    """Primul k pentru care p >= 0,05 și p de acolo; `tabel_modificat(k)` dă tabelul."""
    for k in range(maxim + 1):
        tabel = tabel_modificat(k)
        if min(tabel) < 0:
            return None, None
        p = fisher(*tabel)
        if p >= PRAG_P:
            return k, p
    return None, None


def sens(a, b, c, d):
    """Sensul diferenței dintre episoadele cu verificare [a, b] și cele fără [c, d].

    Prima cifră a fiecărei perechi numără episoadele cu foc. Rezultatul este +1 dacă focul este mai
    frecvent fără verificare, −1 dacă este mai rar și 0 dacă ponderile sunt egale.
    """
    cu_verificare = a * (c + d)
    fara_verificare = c * (a + b)
    return (fara_verificare > cu_verificare) - (fara_verificare < cu_verificare)


def modificari_minime(foc_da, fara_foc_da, foc_nu, fara_foc_nu):
    """S2a și S2b: câte episoade trebuie adăugate, scoase sau mutate până la p >= 0,05."""

    def dupa_adaugare(k):
        return foc_da, fara_foc_da, foc_nu, fara_foc_nu + k

    def dupa_scoatere(k):
        return foc_da, fara_foc_da, foc_nu - k, fara_foc_nu

    def dupa_mutare(k):
        return foc_da + k, fara_foc_da, foc_nu - k, fara_foc_nu

    rezultate = []
    for control, nume, tabel_modificat in (
        ("S2a", "întâlniri fără foc nemenționate", dupa_adaugare),
        ("S2b", "episoade scoase", dupa_scoatere),
        ("S2b", "episoade trecute la „verificare posibilă”", dupa_mutare),
    ):
        k, p = pana_la(tabel_modificat)
        rezultate.append(dict(control=control, varianta=nume, p=p, numar=k))
    return rezultate


def impartirea_neconcludentelor(foc_da, fara_foc_da, foc_nu, fara_foc_nu, foc_nc, fara_foc_nc):
    """S2c: rezultatul, dacă episoadele fără concluzie s-ar împărți între cele două stări."""

    def impartire(foc, fara_foc):
        """Tabelul în care atâtea episoade trec la verificare imposibilă, iar restul la posibilă."""
        return (
            foc_da + foc_nc - foc,
            fara_foc_da + fara_foc_nc - fara_foc,
            foc_nu + foc,
            fara_foc_nu + fara_foc,
        )

    rezultate = []
    for nume, tabel in (
        ("împărțire egală", impartire(foc_nc // 2, fara_foc_nc // 2)),
        ("cea mai favorabilă ipotezei", impartire(foc_nc, 0)),
        ("cea mai nefavorabilă ipotezei", impartire(0, fara_foc_nc)),
    ):
        rezultate.append(
            dict(
                control="S2c",
                varianta=nume,
                n=sum(tabel),
                valoare=float(sens(*tabel)),
                p=fisher(*tabel),
            )
        )

    posibile = [impartire(i, j) for i in range(foc_nc + 1) for j in range(fara_foc_nc + 1)]
    semnificative = [tabel for tabel in posibile if fisher(*tabel) < PRAG_P]
    rezultate.append(
        dict(
            control="S2c",
            varianta="împărțiri cu același sens și p < 0,05",
            numar=sum(sens(*tabel) > 0 for tabel in semnificative),
            din=len(posibile),
        )
    )
    rezultate.append(
        dict(
            control="S2c",
            varianta="împărțiri cu sens opus și p < 0,05",
            numar=sum(sens(*tabel) < 0 for tabel in semnificative),
            din=len(posibile),
        )
    )
    return rezultate


def s2(tabel=None):
    """Controlul S2 al testului T2, pe tabelul studiului sau pe unul dat, în ordinea tabel_t2."""
    tabel = tabel or tabel_t2()
    cu_concluzie = tabel[:4]
    de_baza = dict(
        control="S2",
        varianta="tabelul de bază",
        n=sum(cu_concluzie),
        p=fisher(*cu_concluzie),
    )
    return [de_baza, *modificari_minime(*cu_concluzie), *impartirea_neconcludentelor(*tabel)]


# S3. Decesele cu autor necunoscut


def margini(propriu, necunoscut, total):
    """Ponderea unei cauze: între decesele cu autor indicat, minimul și maximul posibil."""
    return propriu / (total - necunoscut), propriu / total, (propriu + necunoscut) / total


def s3():
    """Controlul S3: ponderea focului propriu și a focului asupra civililor, pe zone."""
    decese = citeste(DECESE)
    rezultate = []
    for zona in ("București", "Ilfov", "provincie"):
        din_zona = [r for r in decese if r["zona"] == zona]
        cu_autor = [r for r in din_zona if r["autor_sau_unitate_indicate"] == "da"]
        fara_autor = [r for r in din_zona if r["autor_sau_unitate_indicate"] == "nu"]
        total = sum(int(r["decese"]) for r in din_zona)
        necunoscut = sum(int(r["decese"]) for r in fara_autor)
        for nume, imprejurare in (
            ("foc propriu", "foc_propriu_documentat"),
            ("foc asupra civililor", "foc_militar_asupra_civililor"),
        ):
            numar = sum(int(r["decese"]) for r in cu_autor if r["imprejurare"] == imprejurare)
            pondere, minim, maxim = margini(numar, necunoscut, total)
            rezultate.append(
                dict(
                    control="S3",
                    varianta=f"{zona}: {nume}",
                    n=total,
                    valoare=100 * pondere,
                    minim=100 * minim,
                    maxim=100 * maxim,
                    numar=numar,
                    din=total - necunoscut,
                )
            )
    return rezultate


# S4. Totalurile corecte din documentele oficiale


def simplu(text):
    """Textul fără diacritice, cu litere mici."""
    descompus = unicodedata.normalize("NFD", text)
    return "".join(c for c in descompus if unicodedata.category(c) != "Mn").lower()


def numere(text):
    """Numerele întregi, fără ani, date, ore, unități, pagini și dosare: (poziția, valoarea)."""
    gasite = []
    for potrivire in NUMAR.finditer(text):
        inceput = potrivire.start()
        scris = potrivire.group(1)
        valoare = int(scris.replace(".", ""))
        este_an = 1900 <= valoare <= 2025 and "." not in scris
        are_alt_rol = INAINTE.search(text[max(0, inceput - 12) : inceput])
        este_data = re.match(LUNI, text[potrivire.end() :])
        if not (este_an or are_alt_rol or este_data):
            gasite.append((inceput, valoare))
    return gasite


def exact(componente, tinta, maxim=8):
    """Dacă suma primelor două, trei, … opt componente este egală cu ținta."""
    lungimi = range(2, min(len(componente), maxim) + 1)
    return any(sum(componente[:k]) == tinta for k in lungimi)


def inceputul_cuvintelor(text, pozitie, numar):
    """Poziția de la care încep cele cel mult `numar` cuvinte dinaintea poziției date."""
    inainte = text[max(0, pozitie - 200) : pozitie]
    return pozitie - len(re.search(rf"(?:\S+\s+){{0,{numar}}}$", inainte).group(0))


def capatul_cuvintelor(text, pozitie, numar):
    """Poziția la care se termină cele cel mult `numar` cuvinte de după poziția dată."""
    dupa = text[pozitie : pozitie + 1200]
    return pozitie + len(re.match(rf"\s*(?:\S+\s+){{0,{numar}}}", dupa).group(0))


def langa_victime(text, inceput, sfarsit):
    """Dacă numărul aflat între cele două poziții are în apropiere un termen din VICTIME."""
    inainte = text[inceputul_cuvintelor(text, inceput, CUVINTE_PANA_LA_VICTIME) : inceput]
    dupa = text[sfarsit : capatul_cuvintelor(text, sfarsit, CUVINTE_PANA_LA_VICTIME)]
    return re.search(rf"\b(?:{VICTIME})\b", inainte + " | " + dupa) is not None


def componente_dupa(text, numere_text, pozitie):
    """Numerele enumerate după formula care le anunță („dintre care”); fără formulă, niciunul."""
    capat_anunt = capatul_cuvintelor(text, pozitie, CUVINTE_PANA_LA_ANUNT)
    anunt = re.search(ANUNT, text[pozitie:capat_anunt])
    if not anunt:
        return []
    inceput = pozitie + anunt.end()
    capat = capatul_cuvintelor(text, inceput, CUVINTE_CU_COMPONENTE)
    return [valoare for poz, valoare in numere_text if inceput <= poz < capat]


def totaluri(text):
    """Totalurile unui text fără diacritice: (exacte, potriviri întâmplătoare, de citit).

    Potrivirile întâmplătoare sunt media sumelor găsite pentru patru ținte greșite, apropiate de
    fiecare total: ele arată câte totaluri ar părea exacte din întâmplare.
    """
    numere_text = numere(text)
    exacte, de_citit = [], []
    potriviri_gresite = 0
    for pozitie, valoare in numere_text:
        if valoare < TOTAL_MINIM:
            continue
        sfarsit = pozitie + len(re.match(r"[\d.]*\d", text[pozitie:]).group(0))
        if not langa_victime(text, pozitie, sfarsit):
            continue
        componente = componente_dupa(text, numere_text, sfarsit)
        if len(componente) < 2:
            continue
        if exact(componente, valoare):
            exacte.append((pozitie, valoare))
        else:
            de_citit.append((pozitie, valoare))
        potriviri_gresite += sum(exact(componente, valoare + d) for d in (-2, -1, 1, 2))
    return exacte, potriviri_gresite / 4, de_citit


def text_document(document):
    """Textul unui document din corpus; None dacă fișierul nu se află pe acest calculator."""
    for director in ("texte", "texte_externe"):
        cale = RADACINA / director / f"{document}.txt"
        if cale.exists():
            return cale.read_text(encoding="utf8", errors="replace")
    return None


def incadrari_citite():
    """Încadrarea după lectură a fiecărui total: {(documentul, linia, totalul): încadrarea}."""
    if not CITITE.exists():
        return {}
    return {(r["document"], r["linia"], r["total"]): r["incadrare"] for r in citeste(CITITE)}


def arata_total(document, linia, valoare, text, pozitie):
    """Afișează fragmentul în care se află un total, pentru lectură."""
    fragment = " ".join(text[max(0, pozitie - 60) : pozitie + 420].split())
    print(f"\n## {document} | L{linia} | {valoare}\n   {fragment}")


def rezultate_s4(nume, exacte, intamplatoare, incadrari):
    """Rândurile din tabel pentru un document; `incadrari` are câte un element pe total citit."""
    citite = len(incadrari)
    return [
        dict(control="S4", varianta=f"{nume}: totaluri exacte", numar=exacte),
        dict(
            control="S4",
            varianta=f"{nume}: potriviri întâmplătoare, în medie",
            valoare=float(intamplatoare),
        ),
        dict(control="S4", varianta=f"{nume}: citite", numar=citite),
    ] + [
        dict(
            control="S4",
            varianta=f"{nume}: {incadrare}",
            numar=incadrari.count(incadrare),
            din=citite,
        )
        for incadrare in INCADRARI
    ]


def s4(arata=False):
    """Controlul S4; documentul nepublicat, dacă lipsește de pe calculator, lasă în listă un None.

    Lipsa altui document oprește programul. Cu `arata`, se afișează și fragmentele totalurilor care
    trebuie citite.
    """
    citite = incadrari_citite()
    rezultate = []
    for nume, documente in DOCUMENTE:
        texte = [text_document(document) for document in documente]
        if None in texte:
            if nume != DOCUMENT_EXTERN:
                lipsa = [f"{d}.txt" for d, text in zip(documente, texte) if text is None]
                sys.exit(f"[EROARE] {nume}: lipsește din texte/ {', '.join(lipsa)}.")
            rezultate.append(None)
            continue
        exacte = intamplatoare = 0
        de_citit = []
        for document, brut in zip(documente, texte):
            text = simplu(brut)
            exacte_document, intamplatoare_document, de_citit_document = totaluri(text)
            exacte += len(exacte_document)
            intamplatoare += intamplatoare_document
            for pozitie, valoare in de_citit_document:
                linia = text.count("\n", 0, pozitie) + 1
                de_citit.append((document, str(linia), str(valoare)))
                if arata:
                    arata_total(document, linia, valoare, text, pozitie)
        incadrari = [citite.get(total) for total in de_citit]
        rezultate += rezultate_s4(nume, exacte, intamplatoare, incadrari)
        necitite = [total for total in de_citit if citite.get(total) is None]
        if necitite and not arata:
            print("  [!] totaluri necitite:", necitite[:5])
    return rezultate


# S5. Testul retras: alegerile și independența orașelor


def binomial(k, n, pondere, r=0.0):
    """Valoarea p bilaterală, exactă, pentru k reușite din n.

    r este corelația dintre orașe: la r = 0 modelul este binomial, altfel beta-binomial.
    """

    def ln_beta(x, y):
        return math.lgamma(x) + math.lgamma(y) - math.lgamma(x + y)

    if r == 0:
        probabilitati = [
            math.comb(n, i) * pondere**i * (1 - pondere) ** (n - i) for i in range(n + 1)
        ]
    else:
        a = pondere * (1 - r) / r
        b = (1 - pondere) * (1 - r) / r
        probabilitati = [
            math.comb(n, i) * math.exp(ln_beta(i + a, n - i + b) - ln_beta(a, b))
            for i in range(n + 1)
        ]
    prag = probabilitati[k] * (1 + 1e-9)
    return sum(p for p in probabilitati if p <= prag)


def intuneric(capat, start=12 + 8 / 60, apus=16.75, rasarit=7 + 50 / 60):
    """Ponderea orelor de întuneric între start și capăt.

    Orele se numără de la miezul nopții de 21 spre 22 decembrie.
    """
    ore = []
    for zi in range(-1, 5):
        inceputul_noptii = max(start, 24 * zi + apus)
        sfarsitul_noptii = min(capat, 24 * zi + 24 + rasarit)
        ore.append(max(0, sfarsitul_noptii - inceputul_noptii))
    return sum(ore) / (capat - start)


def s5():
    """Controlul S5: valoarea p pentru toate combinațiile de alegeri și sub orașe corelate."""
    moduri = (
        ("14 orașe, Buzăul seara", 13, 14),
        ("14 orașe, Buzăul la prânz", 12, 14),
        ("13 orașe datate", 12, 13),
        ("11 orașe cu oră consemnată", 10, 11),
    )
    ponderi = (
        ("o zi întreagă", INTUNERIC_PE_ZI),
        ("până la Brăila", intuneric(41)),
        ("până la miezul nopții următoare", intuneric(48)),
        ("până la Caransebeș", intuneric(70)),
    )
    rezultate = []
    for mod, k, n in moduri:
        for interval, pondere in ponderi:
            rezultate.append(
                dict(
                    control="S5a",
                    varianta=f"{mod}; {interval}",
                    n=n,
                    valoare=pondere,
                    p=binomial(k, n, pondere),
                )
            )
    valori_p = [r["p"] for r in rezultate]
    rezultate.append(
        dict(
            control="S5a",
            varianta="combinații cu p < 0,05",
            minim=min(valori_p),
            maxim=max(valori_p),
            numar=sum(p < PRAG_P for p in valori_p),
            din=len(valori_p),
        )
    )

    corelatii = (sutimi / 100 for sutimi in range(100))
    r = next(r for r in corelatii if binomial(13, 14, INTUNERIC_PE_ZI, r) >= PRAG_P)
    rezultate.append(
        dict(
            control="S5b",
            varianta="corelația dintre orașe de la care p ≥ 0,05",
            n=14,
            valoare=r,
            p=binomial(13, 14, INTUNERIC_PE_ZI, r),
        )
    )
    return rezultate


# Proba funcțiilor


def proba_s4():
    """Verifică extragerea totalurilor pe un text inventat."""
    text = simplu(
        "Au fost 30 de răniți, dintre care 10 militari și 20 de civili. În 1989, la U.M. 01234, "
        "la 22 decembrie, 45% nu.\n\nTotal: 50 de morți, dintre care 20 de militari și 25 de "
        "civili. Alte 90 de mașini, dintre care 40 roșii și 50 albe."
    )
    exacte, intamplatoare, de_citit = totaluri(text)
    gasite = (exacte, intamplatoare, de_citit)
    valori_de_citit = [valoare for _, valoare in de_citit]
    assert [valoare for _, valoare in exacte] == [30], gasite
    assert valori_de_citit[:1] == [50], gasite
    assert 90 not in valori_de_citit, gasite
    assert intamplatoare == 0, gasite

    assert exact([10, 5, 5], 20)
    assert not exact([10, 5, 5], 10)
    assert not exact([20], 20)

    text = simplu(
        "1.104 morți, 3.352 de răniți; p. 12 persoane; ora 14 militari; 5 decembrie, 7 militari"
    )
    assert [valoare for _, valoare in numere(text)] == [1104, 3352, 7]


def proba():
    """Verifică funcțiile pe exemple cu rezultat cunoscut."""
    # tabelele Spearman: n = 6, 0,886
    assert abs(prag_corelatie(6) - 0.885714286) < 1e-6

    assert s2((0, 10, 10, 0, 0, 0))[0]["p"] < 0.001
    assert pana_la(lambda k: (0, 10, 10, k))[0] > 10
    assert pana_la(lambda k: (5, 5, 5, 5 + k))[0] == 0
    assert sens(1, 9, 9, 1) == 1
    assert sens(9, 1, 1, 9) == -1

    assert tuple(round(x, 2) for x in margini(2, 90, 100)) == (0.2, 0.02, 0.92)

    proba_s4()

    assert abs(binomial(13, 14, INTUNERIC_PE_ZI) - 0.0237) < 5e-5
    assert abs(binomial(5, 10, 0.5) - 1) < 1e-9
    assert binomial(10, 10, 0.5, 0.9) > binomial(10, 10, 0.5)

    pe_o_zi = (24 - 16.75 + 7 + 50 / 60) / 24
    assert abs(intuneric(24 + 12 + 8 / 60) - pe_o_zi) < 1e-9
    assert intuneric(16) == 0
    print("[OK] Funcțiile dau valorile de control.")


# Tabelul rezultatelor


def in_text(valoare):
    """Valoarea, așa cum apare în tabel: numerele reale au patru zecimale; ce lipsește este gol."""
    if valoare is None:
        return ""
    return f4(valoare) if isinstance(valoare, float) else str(valoare)


def rand_din(rezultat):
    """Rândul din tabel al unui rezultat, cu toate coloanele."""
    return [in_text(rezultat.get(camp)) for camp in CAMPURI]


def citeste_tabelul():
    """Rândurile tabelului publicat, fără antet."""
    if not TABEL.exists():
        return []
    with open(TABEL, encoding="utf8") as fisier:
        return list(csv.reader(fisier))[1:]


def scrie_tabelul(tabel):
    with open(TABEL, "w", encoding="utf8", newline="") as fisier:
        scriitor = csv.writer(fisier, lineterminator="\n")
        scriitor.writerow(CAMPURI)
        scriitor.writerows(tabel)


def afiseaza(rand):
    """Afișează un rând: controlul și varianta, apoi numai coloanele completate, cu numele lor."""
    control, varianta, *valori = rand
    parti = [control, varianta]
    parti += [f"{camp} = {valoare}" for camp, valoare in zip(CAMPURI[2:], valori) if valoare]
    print("  " + " | ".join(parti))


def main():
    """Calculează tabelul și îl compară cu cel publicat sau, la cerere, îl scrie."""
    if "--proba" in sys.argv:
        proba()
        return
    if "--citeste" in sys.argv:
        s4(arata=True)
        return

    publicat = citeste_tabelul()
    totaluri_s4 = s4()
    tabel = [rand_din(r) for r in s1() + s2() + s3() + totaluri_s4 if r is not None]
    if None in totaluri_s4:
        din_tabel = [r for r in publicat if r[0] == "S4" and r[1].startswith(DOCUMENT_EXTERN)]
        if not din_tabel:
            sys.exit(
                f"[EROARE] {DOCUMENT_EXTERN}: textul lipsește din texte_externe/, iar valorile lui "
                "nu se află în date/controale_statistice.csv."
            )
        tabel += din_tabel
    tabel += [rand_din(r) for r in s5()]

    scrie = "--scrie" in sys.argv
    if scrie:
        scrie_tabelul(tabel)
    for rand in tabel:
        afiseaza(rand)
    if not scrie and tabel != publicat:
        print("[EROARE] Rezultatele diferă de date/controale_statistice.csv.")
        sys.exit(1)


if __name__ == "__main__":
    main()
