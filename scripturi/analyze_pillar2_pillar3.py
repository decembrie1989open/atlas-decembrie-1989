#!/usr/bin/env python3
"""
Audit determinist și calcule reproductibile pentru Ipotezele III–X și Anexele A și E
— Atlasul Decembrie 1989.

Fără dependențe externe (doar biblioteca standard Python 3).
Rulează pe fișierele publice din texte/ și date/; textele cu redistribuire restrânsă sunt citite din
texte_externe/ dacă au fost descărcate local (vezi texte/README.md).

Folosire:
  python3 scripturi/analyze_pillar2_pillar3.py

Afișează rezultatele și le compară cu fișierele CSV din date/; se oprește la prima diferență. Scrie
numai pozitii_text_comun.csv și pozitii_text_comun_2019_integral.csv, dacă ele lipsesc din date/.

Reproduce:
  [AUDITUL SURSELOR]
    1. HIP-003: Inversiunea lexicală din 20 dec. 1989 (Teleconferință vs. Cuvântare).
    2. HIP-010: Martorii T0 sovietici (Aboimov, Moiseev) în Rechizitoriul 2019.
    3. HIP-011 / 007 / 020 / 029: Verificarea aritmetică a erorilor din actele oficiale.
  [ANALIZE TRANSVERSALE]
    4. HIP-027: 7-gram text-reuse inter-instituțional + probabilitatea condiționată p_cond = 1/432.
    5. HIP-022: vezi punctul 14.
    6. HIP-028: Cronologia debutului focului (descriptiv, fără test de semnificație).
    7. HIP-029: Consumul de muniție raportat la victime (descriptiv).
    8. HIP-024: Control negativ arderea arhivelor DSS (N=40 & N=41) + mențiuni naționale SRI
       Vol. 10.
    9. HIP-027: Extrasul anonimizat din 2019 (control): pasajele comune, pe categorii
       (date/clasificare_pasaje_senat_rechizitoriu.csv).
   10. HIP-027: Volumul I integral din 2019: Senat–2019, *Sinteza* citată, 2019–2022
       (date/clasificare_pasaje_senat_rechizitoriu_2019_integral.csv).
   11. HIP-027: Textul din 2022: relațiile cu extrasul din 2019 și cu Senatul
       (date/clasificare_pasaje_senat_rechizitoriu_2022.csv).
   12. HIP-027: Trimiterile Raportului Senatului la materialele Parchetului.
   13. HIP-027: Sursele complementare: sinteza militară din 1991, sinteza Parchetelor din 1992,
       ordonanța din 2010.
   14. HIP-022: O singură numărătoare a celor 26 de actori pentru Senat, 2019 (extras și integral)
       și 2022 (date/mentiuni_actori_rapoarte.csv).

Punctele 10, 11 și 13 cer texte care nu sunt redistribuite, fiindcă numesc persoane private:
  texte_externe/OFF-2019-parchet-militar-rechizitoriu-integral.txt
  texte_externe/OFF-2022-parchet-militar-rechizitoriu.txt
  texte_externe/complementare/{CAAT-1991,SINT-1992,ORD-2010,ORD-2015}.txt
Când un text lipsește, relațiile lui nu se recalculează, iar totalurile sunt citite din CSV-urile
din date/ (vezi texte/README.md).
"""

import csv
import functools
import hashlib
import itertools
import math
import pathlib
import random
import re
import unicodedata
from collections import Counter, defaultdict
from typing import NamedTuple

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXTE = ROOT / "texte"
# Texte cu redistribuire restrânsă (Raportul Tismăneanu, 3 traduceri CEDO CSM/IER, transcrierea
# M. Mioc): nu sunt incluse în repository; se descarcă local din sursa oficială (vezi
# texte/README.md) în texte_externe/.
TEXTE_EXT = ROOT / "texte_externe"
DATE = ROOT / "date"
OFF2019 = "OFF-2019-parchet-militar-rechizitoriu"
OFF2019I = "OFF-2019-parchet-militar-rechizitoriu-integral"
OFF2022 = "OFF-2022-parchet-militar-rechizitoriu"
COMPLEMENTARE = TEXTE_EXT / "complementare"
SEMN_OMISIUNE = r"[(](?:[.]{2,4}|…)[)]"  # „(...)”, în extrasul anonimizat

CLASIFICARE_EXTRAS = "clasificare_pasaje_senat_rechizitoriu.csv"
CLASIFICARE_2019I = "clasificare_pasaje_senat_rechizitoriu_2019_integral.csv"
CLASIFICARE_2022 = "clasificare_pasaje_senat_rechizitoriu_2022.csv"
# Categoriile fragmentelor comune, atribuite manual. „proza_neatribuita” = nici citat, nici document
# reprodus, fără sursă indicată.
CATEGORII = ("citat_senat", "document_tert", "sinteza_parchet", "proza_neatribuita")

REPETARI = 20000
SEED = 42

# Compararea textelor (vezi text_reuse)
LUNGIME_SIR = 7  # cuvinte identice și consecutive
MAXIM_APARITII = 15  # un șir mai frecvent este o formulă administrativă și nu se compară
PAS_MAXIM = LUNGIME_SIR + 4  # între două șiruri legate rămân cel mult patru cuvinte diferite
DECALAJ_MAXIM = 3  # între distanțele măsurate în cele două documente
LANTURI_RECENTE = 12  # la câte dintre ultimele lanțuri se încearcă legarea unui șir
PERECHI_POZITII = {
    ("T2_SENAT", "T3_PARCHET19"),
    ("T2_SENAT", "T3_PARCHET22"),
    ("T3_PARCHET19", "T3_PARCHET22"),
}


# Prelucrarea textelor


@functools.lru_cache(maxsize=None)  # aceleași cuvinte revin de milioane de ori
def nr(valoare, zecimale, semn=""):
    """Numărul cu virgulă zecimală; cu semn="+", semnul se scrie și la valorile pozitive."""
    return f"{valoare:{semn}.{zecimale}f}".replace(".", ",")


def cu_mii(valoare):
    """Numărul întreg, cu punct la mii."""
    return f"{valoare:,.0f}".replace(",", ".")


def norm_ascii(s: str) -> str:
    """Textul cu litere mici și fără diacritice."""
    s = s.replace("ş", "ș").replace("Ş", "Ș").replace("ţ", "ț").replace("Ţ", "Ț")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.lower()


def tokenize(text: str):
    """Unitățile lexicale ale textului (cuvinte și numere), normalizate, în ordinea lor."""
    gasite = re.findall(r"[A-Za-zĂÂÎȘȚăâîșțşţ0-9]+", text)
    return [norm_ascii(cuvant) for cuvant in gasite if norm_ascii(cuvant)]


def aparitii(sablon, text):
    """De câte ori se găsește expresia regulată în text."""
    return len(re.findall(sablon, text))


def inst_group(doc_id: str) -> str:
    """Grupul instituțional al unui document, după începutul numelui de fișier."""
    if doc_id.startswith("PRM-1989-sri-"):
        return "T1_SRI"
    if doc_id.startswith("PRM-"):
        return "T0_PRM"
    if doc_id.startswith("OFF-1994-"):
        return "T2_SENAT"
    if doc_id.startswith("OFF-2006-"):
        return "T3_TISM"
    if doc_id.startswith("OFF-2019-"):
        return "T3_PARCHET19"
    if doc_id.startswith("OFF-2022-"):
        return "T3_PARCHET22"
    if doc_id.startswith("DOS-1999-"):
        return "T2_CSJ99"
    if doc_id.startswith("DOS-"):
        return "T3_CEDO"
    return "OTHER"


def titlu(text):
    print("=" * 78)
    print(text)
    print("=" * 78)


# Funcțiile statistice


def ranguri(valori):
    """Rangurile valorilor, de la 1; valorile egale primesc media rangurilor lor."""
    ordine = sorted(range(len(valori)), key=lambda i: valori[i])
    rezultat = [0.0] * len(valori)
    inceput = 0
    while inceput < len(ordine):
        sfarsit = inceput
        while sfarsit + 1 < len(ordine) and valori[ordine[sfarsit + 1]] == valori[ordine[inceput]]:
            sfarsit += 1
        for k in range(inceput, sfarsit + 1):
            rezultat[ordine[k]] = (inceput + sfarsit) / 2.0 + 1.0
        inceput = sfarsit + 1
    return rezultat


def spearman(x, y):
    """Corelația de rang; 0, dacă una dintre serii este constantă."""
    ranguri_x, ranguri_y = ranguri(x), ranguri(y)
    media_x = sum(ranguri_x) / len(ranguri_x)
    media_y = sum(ranguri_y) / len(ranguri_y)
    covariatie = sum((a - media_x) * (b - media_y) for a, b in zip(ranguri_x, ranguri_y))
    variatie_x = sum((a - media_x) ** 2 for a in ranguri_x)
    variatie_y = sum((b - media_y) ** 2 for b in ranguri_y)
    numitor = math.sqrt(variatie_x * variatie_y)
    return covariatie / numitor if numitor else 0.0


def alese(valori, filtru):
    """Valorile pentru care filtrul este adevărat."""
    return [valoare for valoare, ales in zip(valori, filtru) if ales]


def desparte(valori, filtru):
    """Valorile grupului marcat și valorile celorlalți."""
    return alese(valori, filtru), alese(valori, [not ales for ales in filtru])


def mann_whitney_u(valori, filtru):
    """Statistica U a grupului marcat și valoarea ei maximă; egalitățile contează pe jumătate."""
    grup, rest = desparte(valori, filtru)
    u = 0.0
    for x, y in itertools.product(grup, rest):
        if x > y:
            u += 1.0
        elif x == y:
            u += 0.5
    return u, len(grup) * len(rest)


def permutare_bilaterala(valori, filtru):
    """Valoarea p bilaterală a diferenței dintre medii, prin amestecarea valorilor între grupuri."""
    grup, rest = desparte(valori, filtru)
    observat = abs(sum(grup) / len(grup) - sum(rest) / len(rest))
    generator = random.Random(SEED)
    amestecat = list(valori)
    n = len(grup)
    cel_putin_la_fel = 0
    for _ in range(REPETARI):
        generator.shuffle(amestecat)
        diferenta = abs(sum(amestecat[:n]) / n - sum(amestecat[n:]) / (len(amestecat) - n))
        if diferenta >= observat - 1e-12:
            cel_putin_la_fel += 1
    return (cel_putin_la_fel + 1) / (REPETARI + 1)


# 1–3. Auditul surselor

TERMENI_20_DECEMBRIE = {
    "gorbaciov": r"\bgorbaciov\w*",
    "bush": r"\bbush\b",
    "malta": r"\bmalta\b",
    "sua": r"\bsua\b|statele unite",
    "panama": r"\bpanama\b",
    "terorist*": r"\bterorist\w*",
    "fascist*": r"\bfascist\w*",
    "huligan*": r"\bhuligan\w*",
}
MARI_PUTERI = ("gorbaciov", "bush", "malta", "sua", "panama")


def audit_lexical_20_decembrie():
    """1. HIP-003: aceiași termeni în teleconferință (L90-106) și în cuvântare (L107-148)."""
    linii = (TEXTE / "PRM-1989-wikisource-10-20dec.txt").read_text(encoding="utf-8").split("\n")
    teleconferinta = norm_ascii("\n".join(linii[89:106]))
    cuvantare = norm_ascii("\n".join(linii[106:148]))
    print(
        "\n[HIP-003] Audit lexical 20 decembrie 1989 "
        "(L90-106 Teleconferință vs. L107-148 Cuvântare):"
    )
    total_teleconferinta = total_cuvantare = 0
    for termen, sablon in TERMENI_20_DECEMBRIE.items():
        in_teleconferinta = aparitii(sablon, teleconferinta)
        in_cuvantare = aparitii(sablon, cuvantare)
        if termen in MARI_PUTERI:
            total_teleconferinta += in_teleconferinta
            total_cuvantare += in_cuvantare
        print(
            f"  {termen:12s}: Teleconferință = {in_teleconferinta:2d}"
            f" | Cuvântare TV = {in_cuvantare:2d}"
        )
    print(
        "  TOTAL mari puteri (Gorbaciov/Bush/Malta/SUA/Panama): "
        f"{total_teleconferinta} -> {total_cuvantare}"
    )


def martori_sovietici():
    """2. HIP-010: Aboimov și Moiseev în extrasul rechizitoriului din 2019."""
    text = norm_ascii((TEXTE / f"{OFF2019}.txt").read_text(encoding="utf-8"))
    print("\n[HIP-010] Verificare martori T0 sovietici în Rechizitoriul 2019:")
    print(
        f"  Aboimov = {aparitii(r'aboimov', text)}"
        f" | Moiseev (în clar) = {aparitii(r'moiseev', text)}"
        " (notă: convorbirea Moiseev–Gușă apare la L4261, cu numele anonimizat"
        " „generalul (…) – Şeful Marelui Stat Major al Armatei URSS”)"
    )


def verificari_aritmetice():
    """3. HIP-011 / 007 / 020 / 029: totalurile declarate, comparate cu suma termenilor lor."""
    print("\n[HIP-011 / 007 / 020 / 029] Verificări aritmetice exacte:")
    print(
        "  Senat P. IV L657 (național lipit drept București): "
        f"107 + 997 = {107 + 997}; 312 + 3040 = {312 + 3040}"
    )
    suspecti = 1146 + 727
    print(
        "  Senat Opinii sep. L902 (suspecți, repartiție teritorială): "
        f"1146 + 727 = {suspecti} vs. 1425 declarat (delta = {suspecti - 1425:+d})"
    )
    print(
        f"    Totalul se verifică pe statut (820 + 580 + 25 = {820 + 580 + 25}) și pe apartenență,"
        " cu cei 20 de militari MApN din OFF-2022, p. 248"
        f" (253 + 547 + 20 + 605 = {253 + 547 + 20 + 605})"
    )
    print(
        f"  OFF-2019 L2553 (răniți total): 831 + 2157 = {831 + 2157} = total declarat;"
        " „890” este numărul celor reținuți (L827–828), trecut în locul răniților"
        f" (delta = {890 - 831:+d})"
    )
    victime_turda = 13 + 31
    print(
        f"  Senat P. VII L866 (Turda): 13 morți + 31 răniți = {victime_turda}"
        f" vs. 34 declarat (delta = {victime_turda - 34:+d})"
    )
    print(
        "  Senat P. VIII L124 (altitudini CAAT, 5 benzi): "
        f"70 + 12 + 47 + 5 + 8 = {70 + 12 + 47 + 5 + 8}% (vs. 100%)"
    )
    obiective = citeste_csv("dataset_bucuresti_dispozitiv_1989.csv")
    transportoare = suma(obiective, "tab_uri")
    print(
        f"  OFF-2019 București (31 obiective): mil={suma(obiective, 'militari')} (decl. 11032),"
        f" tanc={suma(obiective, 'tancuri')} (decl. 166),"
        f" TAB={transportoare} (decl. 108, delta={transportoare - 108:+d})"
    )


def auditul_surselor():
    titlu("AUDITUL SURSELOR — VERIFICARE LEXICAL ȘI ARITMETIC (SURSE NON-SRI)")
    audit_lexical_20_decembrie()
    martori_sovietici()
    verificari_aritmetice()


# Compararea textelor: pasajele comune a două documente


class Pasaj(NamedTuple):
    """Un pasaj comun, cu pozițiile cuvintelor lui în cele două documente.

    Documentul 1 este cel al cărui nume este primul în ordine alfabetică: Raportul Senatului, când
    celălalt este un rechizitoriu sau un volum SRI.
    """

    inceput_2: int
    sfarsit_2: int
    document_1: str
    inceput_1: int
    sfarsit_1: int
    cuvinte: int


def siruri_comune(documente):
    """Șirurile de șapte cuvinte pe care le au în comun două grupuri instituționale.

    Întoarce pozițiile lor, pentru fiecare pereche de documente, și șirurile distincte, pentru
    fiecare pereche de grupuri.
    """
    locurile_sirului = defaultdict(list)
    for nume, document in documente.items():
        cuvinte = document["toks"]
        for i in range(len(cuvinte) - LUNGIME_SIR + 1):
            locurile_sirului[tuple(cuvinte[i : i + LUNGIME_SIR])].append((nume, i))

    pozitii = defaultdict(list)
    siruri = defaultdict(set)
    for sir, locuri in locurile_sirului.items():
        if len(locuri) > MAXIM_APARITII:
            continue
        for (nume_a, i), (nume_b, j) in itertools.combinations(locuri, 2):
            grup_a, grup_b = documente[nume_a]["grp"], documente[nume_b]["grp"]
            if grup_a == grup_b:
                continue
            if nume_a < nume_b:
                pozitii[nume_a, nume_b].append((i, j))
            else:
                pozitii[nume_b, nume_a].append((j, i))
            siruri[min(grup_a, grup_b), max(grup_a, grup_b)].add(sir)
    return pozitii, siruri


def inlantuie(pozitii):
    """Leagă în lanțuri șirurile identice aflate la distanțe apropiate în ambele documente."""
    lanturi = []
    for i, j in sorted(pozitii):
        for lant in reversed(lanturi[-LANTURI_RECENTE:]):
            pas_1, pas_2 = i - lant[-1][0], j - lant[-1][1]
            apropiate = 0 < pas_1 <= PAS_MAXIM and 0 < pas_2 <= PAS_MAXIM
            if apropiate and abs(pas_1 - pas_2) <= DECALAJ_MAXIM:
                lant.append((i, j))
                break
        else:
            lanturi.append([(i, j)])
    return lanturi


def text_reuse(documente, perechi=None, minim=12):
    """Secvențe comune de 7 cuvinte între grupuri instituționale, înlănțuite în pasaje de cel puțin
    `minim` cuvinte.

    `documente` este un dicționar {nume: {"grp": grupul, "toks": unitățile lexicale}}. Întoarce:
      - toate pasajele, ca (cuvinte, grupul documentului 1, grupul documentului 2);
      - șirurile comune distincte, pe perechi de grupuri;
      - pasajele cu poziții (Pasaj), numai pentru grupurile din `perechi`.
    """
    perechi = perechi or PERECHI_POZITII
    pozitii, siruri = siruri_comune(documente)
    toate = []
    cu_pozitii = []
    for (nume_1, nume_2), pozitii_comune in pozitii.items():
        grup_1, grup_2 = documente[nume_1]["grp"], documente[nume_2]["grp"]
        for lant in inlantuie(pozitii_comune):
            inceput_1, sfarsit_1 = lant[0][0], lant[-1][0] + LUNGIME_SIR
            inceput_2, sfarsit_2 = lant[0][1], lant[-1][1] + LUNGIME_SIR
            cuvinte = min(sfarsit_1 - inceput_1, sfarsit_2 - inceput_2)
            if cuvinte < minim:
                continue
            toate.append((cuvinte, grup_1, grup_2))
            if (grup_1, grup_2) in perechi:
                cu_pozitii.append(
                    Pasaj(inceput_2, sfarsit_2, nume_1, inceput_1, sfarsit_1, cuvinte)
                )
    return toate, siruri, cu_pozitii


def relatia(toate, siruri, grup_a, grup_b):
    """Numărul șirurilor comune a două grupuri și lungimile pasajelor lor comune."""
    lungimi = [cuvinte for cuvinte, *grupuri in toate if set(grupuri) == {grup_a, grup_b}]
    return len(siruri[min(grup_a, grup_b), max(grup_a, grup_b)]), lungimi


def comune(cuvinte_1, cuvinte_2):
    """Pasajele comune a două texte date ca liste de unități lexicale."""
    documente = {"a": {"grp": "A", "toks": cuvinte_1}, "b": {"grp": "B", "toks": cuvinte_2}}
    _, _, pasaje = text_reuse(documente, {("A", "B")})
    return pasaje


def acoperite_1(pasaje):
    """Pozițiile cuvintelor din documentul 1 aflate în cel puțin un pasaj."""
    return {i for p in pasaje for i in range(p.inceput_1, p.sfarsit_1)}


def acoperite_2(pasaje):
    """Pozițiile cuvintelor din documentul 2 aflate în cel puțin un pasaj."""
    return {i for p in pasaje for i in range(p.inceput_2, p.sfarsit_2)}


def reuneste(intervale):
    """Intervale (început, sfârșit, etichetă) care se suprapun -> fragmente distincte (început,
    sfârșit, etichete), fără dublă numărare."""
    fragmente = []
    for inceput, sfarsit, eticheta in sorted(intervale):
        if fragmente and inceput < fragmente[-1][1]:
            fragmente[-1][1] = max(fragmente[-1][1], sfarsit)
            fragmente[-1][2].append(eticheta)
        else:
            fragmente.append([inceput, sfarsit, [eticheta]])
    return fragmente


def fragmente_1(pasaje):
    """Fragmentele distincte din documentul 1."""
    return reuneste([(p.inceput_1, p.sfarsit_1, None) for p in pasaje])


def fragmente_2(pasaje):
    """Fragmentele distincte din documentul 2, cu locurile corespunzătoare din documentele 1."""
    return reuneste(
        [(p.inceput_2, p.sfarsit_2, (p.document_1, p.inceput_1, p.sfarsit_1)) for p in pasaje]
    )


def lungimea(fragmente):
    """Numărul total de cuvinte al unor fragmente distincte."""
    return sum(sfarsit - inceput for inceput, sfarsit, _ in fragmente)


def cate_in(inceput, sfarsit, pozitii):
    """Câte cuvinte dintre început și sfârșit se află în mulțimea de poziții."""
    return sum(i in pozitii for i in range(inceput, sfarsit))


# 4. HIP-027: pasajele comune ale textelor din corpus (Testul A)


def corpus():
    """Documentele comparate la Testul A, cu grupul instituțional și unitățile lexicale."""
    publice = sorted(TEXTE.glob("*.txt"))
    # OFF-2022 și volumul integral din 2019 sunt tratate separat (secțiunile 10 și 11): ca texte de
    # sine stătătoare, ar dubla extrasul din 2019, iar totalurile de mai jos nu ar mai fi
    # comparabile cu versiunile anterioare.
    externe = []
    if TEXTE_EXT.exists():
        gasite = sorted(TEXTE_EXT.glob("*.txt"))
        externe = [cale for cale in gasite if cale.stem not in (OFF2022, OFF2019I)]
    print(
        f"\n[HIP-027 · Test A] 7-gram text-reuse fingerprinting ({len(publice)} texte publice"
        f" + {len(externe)} texte externe descărcate local):"
    )
    if not any(cale.stem.startswith("OFF-2006-") for cale in externe):
        print(
            "  ATENȚIE: Raportul Tismăneanu (OFF-2006) lipsește din texte_externe/"
            " -> rândul T3_TISM nu poate fi reprodus."
        )
    documente = {}
    for cale in publice + externe:
        documente[cale.stem] = {
            "grp": inst_group(cale.stem),
            "toks": tokenize(cale.read_text(encoding="utf-8", errors="replace")),
        }
    total = sum(len(document["toks"]) for document in documente.values())
    print(f"  Total token-uri normalizate ({len(documente)} texte): {cu_mii(total)}")
    return documente


def test_a(documente):
    """Relațiile dintre grupurile instituționale; întoarce pasajele comune cu extrasul din 2019."""
    toate, siruri, pasaje = text_reuse(documente)
    for grup_a, grup_b in (
        ("T2_SENAT", "T3_PARCHET19"),
        ("T1_SRI", "T2_SENAT"),
        ("T1_SRI", "T3_PARCHET19"),
    ):
        numar_siruri, lungimi = relatia(toate, siruri, grup_a, grup_b)
        print(
            f"  {grup_a:13s} <-> {grup_b:13s}: 7-grame unice={numar_siruri:4d}"
            f" | pasaje>=12w={len(lungimi):3d} | cuvinte={sum(lungimi):4d}"
        )

    # Raportul Tismăneanu, față de toate celelalte grupuri
    lungimi = [cuvinte for cuvinte, *grupuri in toate if "T3_TISM" in grupuri]
    siruri_distincte = set()
    for grupuri, siruri_grupuri in siruri.items():
        if "T3_TISM" in grupuri:
            siruri_distincte |= siruri_grupuri
    print(
        "  T3_TISM       <-> restul       : "
        f"7-grame unice (deduplicate)={len(siruri_distincte):4d}"
        f" | pasaje>=12w={len(lungimi):3d} | cuvinte={sum(lungimi):4d}"
    )
    return pasaje


def ordinea_oraselor():
    """Probabilitatea ca două liste cvasi-alfabetice să așeze la fel cele 14 orașe din provincie.

    Pe litere: A (Alba, Arad), B (Brăila, Buzău, Brașov: 3! = 6), C (Constanța, Caransebeș, Craiova:
    3! = 6), H/L (Lugoj, Hunedoara: 2! = 2), R (Reșița: 1), T (Turda, Tg-Mureș, Târgoviște: 3! = 6).
    """
    p_cond = 1.0 / (math.factorial(3) * math.factorial(3) * math.factorial(2) * math.factorial(3))
    p_uniform = f"{1 / math.factorial(14):.2e}".replace(".", ",")
    print(
        "  Probabilitate condiționată pe blocuri alfabetice"
        f" (4 inversiuni identice: B, C, H/L, T): 1 / 432 = {nr(p_cond, 5)}"
    )
    print(
        f"  (Notă metodologică: modelul nul uniform 1/14! = {p_uniform}"
        " este RESPINS deoarece lista e cvasi-alfabetică.)"
    )


# 6. HIP-028: debutul focului în cele 14 orașe (Testul B)


class Debut(NamedTuple):
    """Debutul focului într-un oraș.

    Ora se numără de la miezul nopții de 21 spre 22 decembrie (24,25 = 23 decembrie, 00:15).
    """

    oras: str
    ora: float | None
    km_bucuresti: int
    km_timisoara: int
    dupa_apus: bool | None
    ora_din_sursa: bool


DEBUTURI = [
    # „aproximativ la orele 1200” (Senat, Partea VI, L49, L96)
    Debut("Sibiu", 12.00, 215, 224, False, True),
    Debut("București", 18.50, 0, 409, True, True),
    # „După orele 19,00” (Bălan 2011, p. 89); „odată cu lăsarea întunericului” (Senat, Partea III,
    # L351)
    Debut("Timișoara", 19.00, 409, 0, True, True),
    # 20:40 (Senat, Partea VII, L771–772); 18:00 de la L781 privește 23 dec.
    Debut("Hunedoara", 20.67, 293, 126, True, True),
    # surse divergente: OFF-2019 L1408 „în seara” 22 dec. (fără oră) vs. Senat P7 L205 23 dec.
    # ~12:00
    Debut("Buzău", None, 98, 444, None, False),
    Debut("Reșița", 22.00, 343, 72, True, True),
    Debut("Arad", 23.00, 421, 48, True, True),
    # oră convențională; sursa indică numai noaptea de 22/23 dec.
    Debut("Constanța", 23.50, 203, 608, True, False),
    Debut("Târgoviște", 24.25, 75, 349, True, True),
    Debut("Turda", 26.00, 299, 210, True, True),
    Debut("Brașov", 26.50, 141, 326, True, True),
    # limită superioară: „în jurul orelor 0530” (Senat, Partea VII, L730)
    Debut("Craiova", 29.50, 183, 255, True, True),
    Debut("Brăila", 41.00, 173, 521, True, True),
    # oră convențională; sursa nu o consemnează
    Debut("Caransebeș", 70.00, 324, 88, True, False),
]


def debutul_focului():
    """Cronologia debutului focului și corelația ei cu distanțele; fără test de semnificație."""
    print(
        "\n[HIP-028 · Test B] Asincronia debutului focului F2 (N=14 orașe; descriptiv, fără test):"
    )
    datate = [d for d in DEBUTURI if d.ora is not None]
    print(
        f"  Orașe cu debut datat: {len(datate)} din {len(DEBUTURI)}"
        " (Buzău: surse divergente, nedatat)"
    )
    print(
        f"  Dispersie: circa {nr(41.00 - 12.00, 0)} de ore"
        " (Sibiu 22 dec., circa 12:00 -> Brăila 23 dec. 17:00)"
        f" | București–Brăila: {nr(41.00 - 18.50, 1)} ore"
        " | peste două zile până la Caransebeș (oră neconsemnată)"
    )
    ore = [d.ora for d in datate if d.oras != "Constanța"]
    print(
        "  Față de alarmele TVR (20:30–21:00): "
        f"înainte {sum(ora < 20.5 for ora in ore)}, "
        f"în același interval {sum(20.5 <= ora <= 21 for ora in ore)}, "
        f"după {sum(ora > 21 for ora in ore)}, "
        f"fără oră {len(datate) - len(ore)}"
    )
    print(
        f"  Debut după apus: {sum(d.dupa_apus for d in datate)}/{len(datate)} orașe datate"
        " (DESCRIPTIV; fără test binomial — orașele nu sunt independente,"
    )
    print(
        "    expuse simultan acelorași emisiuni TVR, iar intervalul 12:06–16:45 de după fugă e prea"
        " scurt pentru un model uniform pe 24h)"
    )

    cu_ora = [d for d in DEBUTURI if d.ora_din_sursa]
    provincie = [d for d in cu_ora if d.oras != "București"]
    bucuresti = spearman([d.ora for d in cu_ora], [d.km_bucuresti for d in cu_ora])
    din_provincie = spearman([d.ora for d in provincie], [d.km_bucuresti for d in provincie])
    timisoara = spearman([d.ora for d in cu_ora], [d.km_timisoara for d in cu_ora])
    print(
        f"  Spearman ore vs. distanță București (N={len(cu_ora)}) = {nr(bucuresti, 4, '+')}"
        f" | provincie (N={len(provincie)}) = {nr(din_provincie, 4, '+')}"
        f" | vs. distanță Timișoara = {nr(timisoara, 4, '+')}"
    )


# 7. HIP-029: consumul de muniție raportat la victime (Testul C)


def consumul_de_munitie():
    """Cartușe la un mort, pe țară și în locurile pentru care sursele dau ambii termeni."""
    print(
        "\n[HIP-029 · Test C] Semnătura balistică"
        " (descriptiv; fără etalon extern pentru lupte urbane):"
    )
    print(
        "  România, 22–30 dec.: ~12.600.000 (MApN; în OFF-2019 L2535–2541:"
        " „forţele armate ale României”, 6 zile) / 857 (OFF-2022, p. 123)"
        f" = {cu_mii(12600000 / 857)} cartușe/mort"
        "  [numărătorul privește numai MApN, numitorul toți morții]"
    )
    otopeni = (358228 + 14944 + 79653 + 3493 + 4110 + 3788) + (8225 + 2554 + 3146)
    print(
        f"  Otopeni:    {cu_mii(otopeni)} (Regimentul 321 Mecanizat, fără 867 de cartușe de iluminare;"
        f" OFF-2022, p. 205) / 48 (p. 113) = {cu_mii(otopeni / 48)} cartușe/mort"
    )
    print(
        "  Brașov, noaptea 22/23 dec., centru (CEDO §48): 270.000 MApN + 39.480 GP/civili"
        f" + 1.079 trupe MI = {cu_mii(270000 + 39480 + 1079)} cartușe"
        f" / 39 morți = {cu_mii(310559 / 39)} | MI = {nr(100 * 1079 / 310559, 2)}%"
    )
    print(
        f"  Cluj-Napoca GP: 6 / 40.940 cartușe = {nr(100 * 6 / 40940, 3)}% (Senat P. V L291–295)"
        " -> 0 morți post-22"
    )


# 8. HIP-024: controalele negative

NATIONALITATI = {
    "german (RFG/RDG)": r"\bgerman\w*|\brfg\b|\brdg\b",
    "francez": r"\bfrancez\w*",
    "american/SUA": r"\bamerican\w*|\bsua\b",
    "turc": r"\bturc\w*",
    "sovietic/URSS": r"\bsovietic\w*|\burss\b",
}


def arderea_arhivelor():
    """Numărul morților în județele în care arhivele au fost arse și în celelalte."""
    capitala = ("Bucuresti", "Ilfov")
    judete = citeste_csv("dataset_42_judete_1989.csv")
    provincie = [r for r in judete if r["judet"] not in capitala]
    morti = [int(r["morti_post22_dec"]) for r in provincie]
    ardere = [int(r["ardere_arhive_ordin_22dec"]) == 1 for r in provincie]
    u, u_maxim = mann_whitney_u(morti, ardere)
    cu_ardere, fara_ardere = desparte(morti, ardere)
    # Aceeași ordine a eșantionului ca în analyze_macro_hypotheses.py (grupul A + grupul B), pentru
    # valori p identice
    ordonate = cu_ardere + fara_ardere
    filtru = [True] * len(cu_ardere) + [False] * len(fara_ardere)
    p_medii = permutare_bilaterala(ordonate, filtru)
    p_ranguri = permutare_bilaterala(ranguri(ordonate), filtru)
    print(
        "  Arderea arhivelor (raportată în SRI Vol. 2–3, 12–13) N=40 (8 vs 32),"
        " putere statistică redusă -> rezultat neconcludent: "
        f"medie {nr(sum(cu_ardere) / len(cu_ardere), 2)} vs {nr(sum(fara_ardere) / len(fara_ardere), 2)}"
        f" | U={nr(u, 1)}/{u_maxim} | p_mean={nr(p_medii, 4)}"
        f" | p_rank={nr(p_ranguri, 4)}"
    )

    # Controlul cu N=41: Bucureștiul și Ilfovul, o singură unitate, fără arderea arhivelor
    morti_capitala = sum(int(r["morti_post22_dec"]) for r in judete if r["judet"] in capitala)
    p_rang = permutare_bilaterala(ranguri(morti + [morti_capitala]), ardere + [False])
    print(f"  Control N=41 (+ București+Ilfov): p_rank={nr(p_rang, 4)}")


def nationalitati_vol10():
    """Mențiunile cetățenilor și ale statelor străine în volumul de contraspionaj."""
    cale = TEXTE / "PRM-1989-sri-fond-11408-vol10.txt"
    text = norm_ascii(cale.read_text(encoding="utf-8"))
    print("  SRI Vol. 10 (Direcția a III-a Contraspionaj, 1–17 dec. 1989) mențiuni:")
    for nationalitate, sablon in NATIONALITATI.items():
        print(f"    {nationalitate:15s}: {aparitii(sablon, text):2d}")


def analize_transversale():
    """Punctele 4–8; întoarce pasajele comune cu extrasul din 2019 și documentele comparate."""
    print()
    titlu("ANALIZE TRANSVERSALE: TEXTE COMUNE, ACTORI, CRONOLOGIE, MUNIȚIE, ARHIVE")
    documente = corpus()
    pasaje = test_a(documente)
    ordinea_oraselor()
    debutul_focului()
    consumul_de_munitie()
    print("\n[HIP-024] Dublu control negativ (arderea arhivelor DSS & Contraspionaj Vol. 10):")
    arderea_arhivelor()
    nationalitati_vol10()
    return pasaje, documente


# Tabelele din date/ și trimiterile la linii


def citeste_csv(nume):
    with open(DATE / nume, encoding="utf-8", newline="") as fisier:
        return list(csv.DictReader(fisier))


def suma(randuri, coloana="cuvinte"):
    return sum(int(r[coloana]) for r in randuri)


def verifica_csv(nume, randuri):
    """Compară rândurile calculate (inclusiv antetul) cu date/<nume>; dacă fișierul lipsește, îl
    scrie."""
    cale = DATE / nume
    if not cale.exists():
        with open(cale, "w", encoding="utf-8", newline="") as fisier:
            csv.writer(fisier, lineterminator="\n").writerows(randuri)
    calculate = [list(map(str, rand)) for rand in randuri]
    with open(cale, encoding="utf-8", newline="") as fisier:
        if list(csv.reader(fisier)) != calculate:
            raise SystemExit(f"EROARE: {nume} nu coincide cu textele.")
    print(f"  Verificare: {nume} = text ({len(randuri) - 1} rânduri).")


def verifica_clasificare(nume, calculate):
    """Coloanele calculate din texte trebuie să coincidă cu CSV-ul; categoria și justificarea sunt
    atribuite manual."""
    randuri = citeste_csv(nume)
    coloane = list(calculate[0])
    din_tabel = [{coloana: r[coloana] for coloana in coloane} for r in randuri]
    if din_tabel != calculate:
        raise SystemExit(f"EROARE: fragmentele din {nume} nu coincid cu cele calculate din texte.")
    if {r["categorie"] for r in randuri} - set(CATEGORII):
        raise SystemExit(f"EROARE: categorie necunoscută în {nume}.")
    print(
        f"  Verificare: {nume} = text ({len(randuri)} fragmente)."
        " Categoriile sunt atribuite manual."
    )
    return randuri


def tipareste_categorii(randuri, coloana_2022=None):
    """Fragmentele și cuvintele fiecărei categorii; opțional, și partea regăsită în 2022."""
    for categorie in CATEGORII:
        alese_categorie = [r for r in randuri if r["categorie"] == categorie]
        in_2022 = ""
        if coloana_2022:
            regasite = sum(int(r[coloana_2022]) > 0 for r in alese_categorie)
            in_2022 = (
                f" | în 2022: {regasite:3d} fragmente,"
                f" {suma(alese_categorie, coloana_2022):4d} cuvinte"
            )
        print(
            f"    {categorie:17s}: {len(alese_categorie):3d} fragmente,"
            f" {suma(alese_categorie):4d} cuvinte{in_2022}"
        )
    print(f"    {'total':17s}: {len(randuri):3d} fragmente, {suma(randuri):4d} cuvinte")


def token_lines(doc_id: str):
    """Numărul liniei din fișierul sursă pentru fiecare unitate lexicală (aceeași ordine ca în
    tokenize)."""
    text = (TEXTE / f"{doc_id}.txt").read_text(encoding="utf-8", errors="replace")
    return [i for i, linie in enumerate(text.split("\n"), 1) for _ in tokenize(linie)]


def liniile_senatului(pasaje):
    """Pentru fiecare parte a Raportului Senatului: linia fiecărei unități lexicale."""
    return {parte: token_lines(parte) for parte in {p.document_1 for p in pasaje}}


def refs_senat(locuri, linii):
    """Locurile unui fragment în Raportul Senatului, ca „parte:Ln-Lm”."""
    trimiteri = []
    for parte, inceput, sfarsit in locuri:
        nume = parte.removeprefix("OFF-1994-comisia-senatoriala-")
        trimiteri.append(f"{nume}:L{linii[parte][inceput]}-L{linii[parte][sfarsit - 1]}")
    return " | ".join(trimiteri)


# 9. HIP-027: extrasul anonimizat din 2019 (control)


def extrasul_din_2019(pasaje):
    """Fragmente distincte din extras și clasificarea lor manuală."""
    print()
    titlu("CAPITOLUL 12: RECHIZITORIUL DIN 2019, EXTRASUL ANONIMIZAT (CONTROL)")
    fragmente = fragmente_2(pasaje)
    acoperire = len(acoperite_2(pasaje))
    print("\n[HIP-027 · extras 2019] Pasaje comune cu Raportul Senatului, fără dublă numărare:")
    print(
        f"  Sumă pe perechi de documente: {len(pasaje)} pasaje,"
        f" {sum(p.cuvinte for p in pasaje)} cuvinte"
    )
    print(f"  În textul extrasului: {len(fragmente)} fragmente distincte, {acoperire} cuvinte")

    linii_senat = liniile_senatului(pasaje)
    linii_extras = token_lines(OFF2019)
    calculate = [
        {
            "off2019_linii": f"L{linii_extras[inceput]}-L{linii_extras[sfarsit - 1]}",
            "senat_parte_linii": refs_senat(locuri, linii_senat),
            "cuvinte": str(sfarsit - inceput),
        }
        for inceput, sfarsit, locuri in fragmente
    ]
    randuri = verifica_clasificare(CLASIFICARE_EXTRAS, calculate)
    if suma(randuri) != acoperire:
        raise SystemExit("EROARE: suma categoriilor din CSV diferă de acoperirea calculată.")
    tipareste_categorii(randuri)


# Rechizitoriile din 5 aprilie 2019 (volumul I integral) și din 29 iulie 2022


def citeste_paginat(doc_id):
    """Text cu separatoare „=== PAGINA PDF N ===”, fără ele și fără numerele de pagină tipărite:
    [(linie, pagină, text)]; None dacă lipsește."""
    cale = TEXTE_EXT / f"{doc_id}.txt"
    if not cale.exists():
        return None
    linii = []
    pagina = 0
    for i, linie in enumerate(cale.read_text(encoding="utf-8").split("\n"), 1):
        separator = re.fullmatch(r"=== PAGINA PDF (\d+) ===", linie.strip())
        if separator:
            pagina = int(separator.group(1))
        elif linie.strip() != str(pagina):
            linii.append((i, pagina, linie))
    return linii


def unitati(linii):
    """Unitățile lexicale ale unui text paginat, cu linia și pagina fiecăreia."""
    cuvinte, linia, pagina = [], [], []
    for numar, pagina_liniei, text in linii:
        for cuvant in tokenize(text):
            cuvinte.append(cuvant)
            linia.append(numar)
            pagina.append(pagina_liniei)
    return cuvinte, linia, pagina


# Capitolele textelor, după prima linie a titlului.
CAP_2019 = [
    ("I-II", 99),
    ("III Timișoara", 603),
    ("IV 21 dec.", 675),
    ("V 22 dec. dimineața", 937),
    ("VI 12:06-16:00", 1038),
    ("VII orașe", 1282),
    ("VIII preluarea puterii", 1917),
    ("IX inducerea în eroare", 1951),
    ("X URSS", 4230),
    ("XI filosovietism", 4312),
    ("XII rețineri", 4338),
    ("XIII teroriști", 4452),
    ("probe, drept, dispozitiv", 4539),
]
CAP_2022 = [
    ("I introducere", 29),
    ("II grupul Iliescu", 1009),
    ("III Timișoara", 1236),
    ("IV 21 dec.", 1569),
    ("V 22 dec. dimineața", 2008),
    ("VI 12:06-16:00", 2273),
    ("VII orașe", 2554),
    ("VIII preluarea puterii", 3156),
    ("IX inducerea în eroare", 3586),
    ("X faptele inculpaților", 3692),
    ("XI consecințe", 5633),
    ("XII cauzalitate", 11552),
    ("XIII mobil", 11758),
    ("XIV alte elemente", 11993),
    ("XV teroriști", 13832),
    ("XVI-XXI probe, drept, dispozitiv", 14600),
]

# Capitolele volumului integral, după linia titlului în textul paginat (pagina PDF în paranteză).
CAP_2019I = [
    ("obiectul cauzei (p. 1)", 1),
    ("I context (p. 5)", 99),
    ("II grupul Iliescu (p. 19)", 480),
    ("III Timișoara (p. 38)", 1024),
    ("IV 21 dec. (p. 52)", 1386),
    ("V 22 dec. dimineața (p. 78)", 2106),
    ("VI 12:06-16:00 (p. 97)", 2648),
    ("VII orașe (p. 109)", 2969),
    ("VIII preluarea puterii (p. 135)", 3646),
    ("IX inducerea în eroare (p. 154)", 4179),
    ("X URSS (p. 413)", 11352),
    ("XI filosovietism (p. 429)", 11808),
    ("XII rețineri (p. 437)", 12016),
    ("XIII teroriști (p. 443)", 12182),
    ("probe, drept, dispozitiv (p. 452)", 12418),
]

# Extrasele din Sinteza Parchetelor Militare (1990–1994), puse între ghilimele în 2019: primele
# cuvinte normalizate și ultimele cuvinte ori, dacă acestea descriu o persoană, lungimea extrasului.
EXTRASE_SINTEZA = [
    (
        "Sibiu",
        "este de mentionat imprejurarea ca desi asupra cladirilor",
        "in randul militarilor aflati in acele cladiri",
    ),
    (
        "București",
        "incidentele ce au urmat in zilele de 22 25",
        "ce executau foc din padurea baneasa",
    ),
    (
        "orașele",
        "situatia din municipiul brasov a fost marcata de multe incidente",
        "populatiei civile si a fortelor militare",
    ),
    (
        "civilul reținut la Brașov",
        "la 24 decembrie 1989 parchetul militar brasov",
        "in apropierea postei din brasov",
    ),
    ("persoane reținute", "in urma apelurilor de la tvr s a prezentat", 548),
    (
        "concluzia despre rețineri",
        "exemplele mentionate nenumarate de altfel",
        "vedeau in ceilalti potential adversari",
    ),
]


def pe_capitole(capitole, linii, comune_cu_altul):
    """Partea comună cu alt text, pentru fiecare capitol; `linii` dă linia fiecărui cuvânt."""
    inceputuri = [linie for _, linie in capitole]
    sfarsituri = inceputuri[1:] + [10**9]
    for (capitol, inceput), sfarsit in zip(capitole, sfarsituri):
        pozitii = [i for i, linie in enumerate(linii) if inceput <= linie < sfarsit]
        numar = sum(i in comune_cu_altul for i in pozitii)
        print(
            f"      {capitol:34s}: {len(pozitii):6d} cuvinte,"
            f" comune {numar:6d} ({nr(100 * numar / len(pozitii), 1):>5s}%)"
        )


def pozitii_1_7(capitole, linii):
    """Pozițiile cuvintelor din capitolele I–VII."""
    inceput = next(
        linie for capitol, linie in capitole if capitol.startswith("I ") or capitol == "I-II"
    )
    sfarsit = next(linie for capitol, linie in capitole if capitol.startswith("VIII"))
    return {i for i, linie in enumerate(linii) if inceput <= linie < sfarsit}


def capitole_1_7(capitole, linii, comune_cu_altul):
    """Textul comun din capitolele I–VII și din restul actului."""
    pozitii = pozitii_1_7(capitole, linii)
    comune_1_7 = len(pozitii & comune_cu_altul)
    comune_rest = len(comune_cu_altul) - comune_1_7
    rest = len(linii) - len(pozitii)
    print(
        f"      I–VII: {comune_1_7} din {len(pozitii)} ({nr(100 * comune_1_7 / len(pozitii), 1)}%),"
        f" adică {nr(100 * comune_1_7 / len(comune_cu_altul), 1)}% din textul comun"
        f" | restul actului: {comune_rest} din {rest} ({nr(100 * comune_rest / rest, 1)}%)"
    )


def regasit(numar, total):
    """Dacă un fragment se regăsește în alt text: în întregime, deloc sau în parte."""
    if numar == total:
        return "da"
    return "nu" if numar == 0 else "partial"


# Tabelul pozițiilor pentru Figura 22

ANTET_POZITII = ("document", "cuvinte_document", "comun_cu", "inceput", "sfarsit", "categorie")


def randuri_pozitii(document, lungime, comun_cu, fragmente, categorii=None):
    """Câte un rând pentru fiecare fragment; categoria rămâne goală, dacă nu este dată."""
    categorii = categorii or [""] * len(fragmente)
    return [
        (document, lungime, comun_cu, inceput, sfarsit, categorie)
        for (inceput, sfarsit, _), categorie in zip(fragmente, categorii)
    ]


def pozitii_in_senat(pasaje, documente, eticheta):
    """Pozițiile pasajelor în Raportul Senatului, cu părțile așezate în ordinea lor și Opiniile
    separate la sfârșit."""
    parti = {
        nume: len(document["toks"])
        for nume, document in documente.items()
        if document["grp"] == "T2_SENAT"
    }
    total = sum(parti.values())
    randuri = []
    comune_senat = 0
    baza = 0  # poziția primului cuvânt al părții în întregul Raport
    for parte in sorted(parti, key=lambda nume: ("opinii" in nume, nume)):
        fragmente = fragmente_1([p for p in pasaje if p.document_1 == parte])
        comune_senat += lungimea(fragmente)
        randuri += [
            ("Senat 1994", total, eticheta, baza + inceput, baza + sfarsit, "")
            for inceput, sfarsit, _ in fragmente
        ]
        baza += parti[parte]
    print(
        f"  În Raportul Senatului, pasajele comune cu {eticheta} ocupă {comune_senat} din {total}"
        f" de cuvinte ({nr(100 * comune_senat / total, 2)}%)"
    )
    return randuri


def trimiteri_la_parchet(eticheta, pasaje, pagini, randuri):
    """12. Fragmentele comune aflate în paragrafe în care Raportul Senatului trimite la materialele
    Parchetului.

    `pagini` dă pagina fiecărui cuvânt din rechizitoriu, iar `randuri`, clasificarea fragmentelor.
    """
    sablon = re.compile(r"sintez\w* procuraturii|raport(?:ul)? procuratur\w*,?[ –-]*pag", re.I)
    linia = liniile_senatului(pasaje)
    text = {
        parte: (TEXTE / f"{parte}.txt").read_text(encoding="utf-8", errors="replace").split("\n")
        for parte in linia
    }

    def paragraf(loc):
        parte, inceput, _ = loc
        return text[parte][linia[parte][inceput] - 1]

    gasite = []
    for (inceput, sfarsit, locuri), rand in zip(fragmente_2(pasaje), randuri):
        if any(sablon.search(paragraf(loc)) for loc in locuri):
            gasite.append((f"p. {pagini[inceput]}", sfarsit - inceput, rand))
    print(
        f"  Fragmente comune Senat–{eticheta} din paragrafe în care Senatul trimite la Parchet:"
        f" {len(gasite)}, {sum(cuvinte for _, cuvinte, _ in gasite)} cuvinte"
        f" ({', '.join(pagina for pagina, _, _ in gasite)})"
    )
    neatribuite = [
        f"{pagina}, {rand['senat_parte_linii']}"
        for pagina, _, rand in gasite
        if rand["categorie"] == "proza_neatribuita"
    ]
    print(f"    din care proză neatribuită: {len(neatribuite)} ({', '.join(neatribuite)})")


# 10. Volumul I integral din 2019


def cauta_fraza(cuvinte, fraza, de_la=0):
    """Prima poziție, începând cu `de_la`, la care se găsește fraza."""
    cautate = fraza.split()
    return next(i for i in range(de_la, len(cuvinte)) if cuvinte[i : i + len(cautate)] == cautate)


def extrase_sinteza(cuvinte):
    """Intervalele extraselor din Sinteza 1990–1994 în textul integral din 2019."""
    extrase = []
    for nume, primele_cuvinte, final in EXTRASE_SINTEZA:
        inceput = cauta_fraza(cuvinte, primele_cuvinte)
        if isinstance(final, int):
            sfarsit = inceput + final
        else:
            sfarsit = cauta_fraza(cuvinte, final, inceput) + len(final.split())
        extrase.append((nume, inceput, sfarsit))
    return extrase


def senat_2019_integral(documente, cuvinte, linia):
    """10a. Senat–2019, cu textele și pragurile Testului A, volumul integral în locul extrasului.

    Întoarce pasajele comune și pozițiile lor în Raportul Senatului."""
    comparate = {nume: document for nume, document in documente.items() if nume != OFF2019}
    comparate[OFF2019I] = {"grp": "T3_PARCHET19", "toks": cuvinte}
    toate, siruri, pasaje = text_reuse(comparate, {("T2_SENAT", "T3_PARCHET19")})
    comune_senat = acoperite_2(pasaje)
    numar_siruri, _ = relatia(toate, siruri, "T2_SENAT", "T3_PARCHET19")
    print("\n[HIP-027 · Senat–2019 integral]")
    print(
        f"  7-grame unice: {numar_siruri} | pasaje: {len(pasaje)}"
        f" | cuvinte (sumă pe perechi): {sum(p.cuvinte for p in pasaje)}"
    )
    print(
        f"  În textul din 2019: {len(fragmente_2(pasaje))} fragmente distincte,"
        f" {len(comune_senat)} din {len(cuvinte)} cuvinte"
        f" ({nr(100 * len(comune_senat) / len(cuvinte), 2)}%)"
    )
    pozitii = pozitii_in_senat(pasaje, documente, "Rechizitoriu 2019 integral")
    for grup in ("T1_SRI", "T3_TISM", "T2_CSJ99", "T3_CEDO"):
        numar_siruri, lungimi = relatia(toate, siruri, grup, "T3_PARCHET19")
        print(
            f"  {grup:9s}–2019 (integral): {numar_siruri} 7-grame unice,"
            f" {len(lungimi)} pasaje, {sum(lungimi)} cuvinte"
        )
    print("    Capitolele din 2019, partea comună cu Raportul Senatului:")
    pe_capitole(CAP_2019I, linia, comune_senat)
    capitole_1_7(CAP_2019I, linia, comune_senat)
    return pasaje, pozitii


def pagini_care_citeaza_raportul(linii):
    """Paginile din 2019 în care sunt numite Raportul sau concluziile membrilor Comisiei."""
    sablon = re.compile(
        r"raportul(?:ui)? comisiei senatoriale"
        r"|(?:presedintele|seful|membru al) comisiei senatoriale"
    )
    pe_pagini = defaultdict(list)
    for _, pagina, text in linii:
        pe_pagini[pagina].append(text)
    pagini = []
    for pagina, texte in pe_pagini.items():
        text = " ".join(norm_ascii(" ".join(texte)).split())
        if sablon.search(text):
            pagini.append(str(pagina))
    print("  Pagini care citează Raportul sau concluziile membrilor Comisiei: " + ", ".join(pagini))


def sinteza_citata(extrase, pagini, comune_senat):
    """10b. Extrasele din Sinteza 1990–1994 și partea lor comună cu Raportul Senatului."""
    print("\n[HIP-027 · Sinteza Parchetelor Militare (1990–1994), citată între ghilimele în 2019]")
    total = total_comune = 0
    for nume, inceput, sfarsit in extrase:
        comune_extras = cate_in(inceput, sfarsit, comune_senat)
        total += sfarsit - inceput
        total_comune += comune_extras
        print(
            f"  {nume:26s}: p. {pagini[inceput]}–{pagini[sfarsit - 1]},"
            f" {sfarsit - inceput:4d} cuvinte,"
            f" din care comune cu Raportul Senatului {comune_extras}"
        )
    print(
        f"  {'total':26s}: {total} cuvinte ({nr(100 * total / len(pagini), 1)}% din volum),"
        f" din care comune cu Raportul Senatului {total_comune}"
    )


def siruri_distincte(cuvinte):
    """Șirurile distincte de șapte cuvinte ale unui text."""
    pozitii = range(len(cuvinte) - LUNGIME_SIR + 1)
    return {tuple(cuvinte[i : i + LUNGIME_SIR]) for i in pozitii}


def integral_2022(cuvinte, linia, extrase, cuvinte_2022, pagini_2022):
    """10c. Volumul integral din 2019, comparat cu textul din 2022; întoarce pasajele comune."""
    pasaje = comune(cuvinte, cuvinte_2022)
    reluate, in_2022 = acoperite_1(pasaje), acoperite_2(pasaje)
    siruri = siruri_distincte(cuvinte) & siruri_distincte(cuvinte_2022)
    print("\n[HIP-027 · 2019 integral–2022]")
    print(
        f"  7-grame unice: {len(siruri)} | pasaje: {len(pasaje)}"
        f" | din 2019 reapar {len(reluate)} din {len(cuvinte)} cuvinte"
        f" ({nr(100 * len(reluate) / len(cuvinte), 1)}%)"
        f" | în 2022 ocupă {len(in_2022)} din {len(cuvinte_2022)}"
        f" ({nr(100 * len(in_2022) / len(cuvinte_2022), 1)}%)"
    )
    print("    Capitolele din 2019, partea regăsită în 2022:")
    pe_capitole(CAP_2019I, linia, reluate)
    for nume, inceput, sfarsit in extrase:
        atinse = [p for p in pasaje if p.inceput_1 < sfarsit and p.sfarsit_1 > inceput]
        pe_pagini = Counter(pagini_2022[i] for i in acoperite_2(atinse))
        lista = ", ".join(f"{pagina}: {numar}" for pagina, numar in sorted(pe_pagini.items()))
        print(
            f"    Sinteza, {nume:26s}: {cate_in(inceput, sfarsit, reluate)}"
            f" din {sfarsit - inceput} cuvinte reluate" + (f" (p. {lista})" if lista else "")
        )
    return pasaje


def clasificare_2019_integral(pasaje, pagini, in_extras, reluate):
    """10d. Clasificarea manuală a fragmentelor comune Senat–2019; întoarce rândurile ei.

    `in_extras` și `reluate` sunt pozițiile din volumul integral regăsite în extrasul din 2019 și în
    textul din 2022; `reluate` este None, dacă textul din 2022 lipsește."""
    linii_senat = liniile_senatului(pasaje)
    calculate = []
    for inceput, sfarsit, locuri in fragmente_2(pasaje):
        lungime = sfarsit - inceput
        rand = {
            "pagina_pdf": str(pagini[inceput]),
            "senat_parte_linii": refs_senat(locuri, linii_senat),
            "cuvinte": str(lungime),
            "in_extrasul_2019": regasit(cate_in(inceput, sfarsit, in_extras), lungime),
        }
        if reluate is not None:
            rand["cuvinte_in_2022"] = str(cate_in(inceput, sfarsit, reluate))
        calculate.append(rand)
    print("\n[HIP-027 · Senat–2019 integral, pe categorii]")
    randuri = verifica_clasificare(CLASIFICARE_2019I, calculate)
    tipareste_categorii(randuri, "cuvinte_in_2022")
    return randuri


def proza_neatribuita(randuri, total):
    """Fragmentele fără sursă indicată: paginile lor și părțile Raportului din care provin."""
    neatribuite = [r for r in randuri if r["categorie"] == "proza_neatribuita"]
    pagini = [int(r["pagina_pdf"]) for r in neatribuite]
    pe_parti = defaultdict(list)
    for r in neatribuite:
        parte = r["senat_parte_linii"].split(":")[0]
        pe_parti[parte].append(int(r["cuvinte"]))
    print(
        f"    Proza neatribuită ({nr(100 * suma(neatribuite) / total, 1)}% din volum):"
        f" p. {min(pagini)}–{max(pagini)}; pe părți ale Raportului: "
        + "; ".join(
            f"{parte} {len(lungimi)} fragmente, {sum(lungimi)} cuvinte"
            for parte, lungimi in sorted(pe_parti.items())
        )
    )


def volumul_integral_din_2019(documente):
    """Punctul 10; întoarce liniile volumului sau None, dacă textul lipsește."""
    print()
    titlu("CAPITOLUL 12: RECHIZITORIUL DIN 5 APRILIE 2019, VOLUMUL I INTEGRAL (OFF-2019-I)")
    linii = citeste_paginat(OFF2019I)
    if linii is None:
        print(
            f"\n  texte_externe/{OFF2019I}.txt lipsește: relațiile textuale nu se recalculează;"
            f" categoriile sunt citite din {CLASIFICARE_2019I}."
        )
        tipareste_categorii(citeste_csv(CLASIFICARE_2019I), "cuvinte_in_2022")
        return None
    cuvinte, linia, pagini = unitati(linii)

    pasaje, pozitii = senat_2019_integral(documente, cuvinte, linia)
    pagini_care_citeaza_raportul(linii)
    extrase = extrase_sinteza(cuvinte)
    sinteza_citata(extrase, pagini, acoperite_2(pasaje))

    linii_2022 = citeste_paginat(OFF2022)
    reluate = None
    if linii_2022 is None:
        print(
            f"\n  texte_externe/{OFF2022}.txt lipsește:"
            " relația cu textul din 2022 nu se recalculează."
        )
    else:
        cuvinte_2022, _, pagini_2022 = unitati(linii_2022)
        pasaje_2022 = integral_2022(cuvinte, linia, extrase, cuvinte_2022, pagini_2022)
        reluate = acoperite_1(pasaje_2022)

    in_extras = acoperite_2(comune(documente[OFF2019]["toks"], cuvinte))
    randuri = clasificare_2019_integral(pasaje, pagini, in_extras, reluate)
    proza_neatribuita(randuri, len(cuvinte))
    trimiteri_la_parchet("2019 (integral)", pasaje, pagini, randuri)

    if linii_2022 is not None:
        act = ("Rechizitoriu 2019 integral", len(cuvinte))
        act_2022 = ("Rechizitoriu 2022", len(cuvinte_2022))
        categorii = [r["categorie"] for r in randuri]
        citate = [(inceput, sfarsit, nume) for nume, inceput, sfarsit in extrase]
        pozitii += randuri_pozitii(*act, "Senat 1994", fragmente_2(pasaje), categorii)
        pozitii += randuri_pozitii(*act, "Sinteza 1990-1994", citate, ["citat"] * len(citate))
        pozitii += randuri_pozitii(*act, "Rechizitoriu 2022", fragmente_1(pasaje_2022))
        pozitii += randuri_pozitii(*act_2022, act[0], fragmente_2(pasaje_2022))
        verifica_csv("pozitii_text_comun_2019_integral.csv", [ANTET_POZITII, *pozitii])
    return linii


# 11. Textul din 2022


def extras_2022(cuvinte_extras, linia_extras, cuvinte_2022):
    """11a. Extrasul din 2019 (control), comparat cu textul din 2022; întoarce pasajele comune."""
    pasaje = comune(cuvinte_extras, cuvinte_2022)
    reluate, in_2022 = acoperite_1(pasaje), acoperite_2(pasaje)
    print("\n[HIP-027 · extras 2019–2022] Pasaje comune (≥12 cuvinte, fără dublă numărare):")
    print(
        f"  Pasaje: {len(pasaje)} | din extras reapar {len(reluate)} din {len(cuvinte_extras)}"
        f" cuvinte ({nr(100 * len(reluate) / len(cuvinte_extras), 1)}%)"
        f" | în 2022 ocupă {len(in_2022)} din {len(cuvinte_2022)}"
        f" ({nr(100 * len(in_2022) / len(cuvinte_2022), 1)}%)"
    )
    text = (TEXTE / f"{OFF2019}.txt").read_text(encoding="utf-8")
    print(f"  Semne de omisiune (...) în extras: {aparitii(SEMN_OMISIUNE, text)}")
    print("    Capitolele din extras, partea regăsită în 2022:")
    pe_capitole(CAP_2019, linia_extras, reluate)
    return pasaje


def ponderi_text_comun(documente, pasaje_extras, linia_extras):
    """Cât din fiecare text-țintă ocupă pasajele comune: cuvinte distincte / lungimea textului
    (Figura 22). Întoarce pozițiile pasajelor SRI în Raportul Senatului."""
    print("  Ponderea textului comun în textul-țintă (cuvinte distincte, fără dublă numărare):")
    comune_senat = acoperite_2(pasaje_extras)
    print(
        f"    Senat -> extrasul din 2019: {len(comune_senat)} din {len(linia_extras)}"
        f" ({nr(100 * len(comune_senat) / len(linia_extras), 2)}%)"
    )
    pe_capitole(CAP_2019, linia_extras, comune_senat)
    capitole_1_7(CAP_2019, linia_extras, comune_senat)

    _, _, pasaje_sri = text_reuse(documente, {("T2_SENAT", "T1_SRI")})
    pozitii = pozitii_in_senat(pasaje_sri, documente, "SRI")
    for parte in sorted({p.document_1 for p in pasaje_sri}):
        numar = lungimea(fragmente_1([p for p in pasaje_sri if p.document_1 == parte]))
        total = len(documente[parte]["toks"])
        print(
            f"      {parte.removeprefix('OFF-1994-comisia-senatoriala-'):34s}: {total:6d} cuvinte,"
            f" comune {numar:6d} ({nr(100 * numar / total, 1):>5s}%)"
        )
    return pozitii


def senat_extras_in_2022(fragmente, categorii, reluate):
    """Câte dintre pasajele comune Senat–extras se regăsesc în 2022, pe categorii."""
    print("  Pasajele comune Senat–extras, regăsite în 2022:")
    for categorie in CATEGORII:
        ale_categoriei = [f for f, c in zip(fragmente, categorii) if c == categorie]
        ramase = [cate_in(inceput, sfarsit, reluate) for inceput, sfarsit, _ in ale_categoriei]
        print(
            f"    {categorie:17s}: {sum(numar > 0 for numar in ramase):2d}"
            f" din {len(ale_categoriei):2d} fragmente,"
            f" {sum(ramase):4d} din {lungimea(ale_categoriei):4d} cuvinte"
        )


def senat_2022(documente, cuvinte, linia):
    """11b. Senat–2022: aceleași texte și praguri ca în Testul A, cu OFF-2022 în locul extrasului.

    Întoarce pasajele comune."""
    comparate = {nume: document for nume, document in documente.items() if nume != OFF2019}
    comparate[OFF2022] = {"grp": "T3_PARCHET22", "toks": cuvinte}
    toate, siruri, pasaje = text_reuse(comparate)
    comune_senat = acoperite_2(pasaje)
    numar_siruri, _ = relatia(toate, siruri, "T2_SENAT", "T3_PARCHET22")
    print("\n[HIP-027 · Senat–2022] Aceleași praguri:")
    print(
        f"  7-grame unice: {numar_siruri} | pasaje: {len(pasaje)}"
        f" | cuvinte (sumă pe perechi): {sum(p.cuvinte for p in pasaje)}"
    )
    print(
        f"  În textul din 2022: {len(fragmente_2(pasaje))} fragmente distincte,"
        f" {len(comune_senat)} din {len(cuvinte)} cuvinte"
        f" ({nr(100 * len(comune_senat) / len(cuvinte), 2)}%)"
    )
    pozitii_in_senat(pasaje, documente, "Rechizitoriu 2022")
    print("    Capitolele din 2022, partea comună cu Raportul Senatului:")
    pe_capitole(CAP_2022, linia, comune_senat)
    capitole_1_7(CAP_2022, linia, comune_senat)
    numar_siruri, lungimi = relatia(toate, siruri, "T1_SRI", "T3_PARCHET22")
    print(
        f"  SRI–2022: 7-grame unice {numar_siruri} | pasaje {len(lungimi)} | cuvinte {sum(lungimi)}"
    )
    return pasaje


def clasificare_2022(pasaje, linia, pagini, surse):
    """Clasificarea manuală a fragmentelor comune Senat–2022; întoarce rândurile ei.

    `surse` dă, pentru fiecare coloană, pozițiile din 2022 regăsite în textul comparat."""
    linii_senat = liniile_senatului(pasaje)
    calculate = []
    for inceput, sfarsit, locuri in fragmente_2(pasaje):
        rand = {
            "pagina_pdf": str(pagini[inceput]),
            "off2022_linii": f"L{linia[inceput]}-L{linia[sfarsit - 1]}",
            "senat_parte_linii": refs_senat(locuri, linii_senat),
            "cuvinte": str(sfarsit - inceput),
        }
        for coloana, pozitii in surse.items():
            rand[coloana] = regasit(cate_in(inceput, sfarsit, pozitii), sfarsit - inceput)
        calculate.append(rand)
    randuri = verifica_clasificare(CLASIFICARE_2022, calculate)
    tipareste_categorii(randuri)
    noi = [r for r in randuri if r["in_2019_integral"] == "nu"]
    print(
        f"    Absente din volumul integral din 2019: {len(noi)} fragmente, {suma(noi)} cuvinte;"
        " proză neatribuită: "
        f"{sum(r['categorie'] == 'proza_neatribuita' for r in noi)}"
    )
    return randuri


def textul_din_2022(pasaje_extras, documente, linii_integral):
    """Punctul 11; `pasaje_extras` sunt pasajele comune Senat–extras."""
    print()
    titlu("CAPITOLUL 12: RECHIZITORIUL DIN 29 IULIE 2022 (OFF-2022)")
    linii = citeste_paginat(OFF2022)
    if linii is None:
        print(
            f"\n  texte_externe/{OFF2022}.txt lipsește: relațiile textuale nu se recalculează;"
            f" categoriile sunt citite din {CLASIFICARE_2022}."
        )
        tipareste_categorii(citeste_csv(CLASIFICARE_2022))
        return
    cuvinte, linia, pagini = unitati(linii)
    cuvinte_extras, linia_extras = documente[OFF2019]["toks"], token_lines(OFF2019)

    pasaje_extras_2022 = extras_2022(cuvinte_extras, linia_extras, cuvinte)
    pozitii = ponderi_text_comun(documente, pasaje_extras, linia_extras)
    fragmente_extras = fragmente_2(pasaje_extras)
    categorii = [r["categorie"] for r in citeste_csv(CLASIFICARE_EXTRAS)]
    senat_extras_in_2022(fragmente_extras, categorii, acoperite_1(pasaje_extras_2022))
    pasaje = senat_2022(documente, cuvinte, linia)

    act = ("Rechizitoriu 2022", len(cuvinte))
    act_extras = ("Rechizitoriu 2019 extras", len(cuvinte_extras))
    pozitii += randuri_pozitii(*act_extras, "Senat 1994", fragmente_extras, categorii)
    pozitii += randuri_pozitii(*act, act_extras[0], fragmente_2(pasaje_extras_2022))
    pozitii += randuri_pozitii(*act, "Senat 1994", fragmente_2(pasaje))
    verifica_csv("pozitii_text_comun.csv", [ANTET_POZITII, *pozitii])

    surse = {"in_extrasul_2019": acoperite_2(pasaje_extras_2022)}
    if linii_integral is not None:
        cuvinte_integral, _, _ = unitati(linii_integral)
        surse["in_2019_integral"] = acoperite_2(comune(cuvinte_integral, cuvinte))
    randuri = clasificare_2022(pasaje, linia, pagini, surse)
    trimiteri_la_parchet("2022", pasaje, pagini, randuri)
    text = norm_ascii(" ".join(re.sub(r"\s+", " ", linie) for _, _, linie in linii))
    print(
        "  OFF-2022: „Comisia/Comisiei Senatoriale” = "
        f"{aparitii(r'comisi(?:a|ei|ilor) senatorial', text)};"
        f" „Sinteza aspectelor” = {aparitii(r'sinteza aspectelor', text)}"
    )


# 12. Izvorul comun: trimiterile Raportului Senatului la materialele Parchetului


def aparitii_in_linii(sablon, linii):
    """De câte ori se găsește expresia regulată, linie cu linie."""
    return sum(aparitii(sablon, linie) for linie in linii)


def pagini_din_sinteza(linii):
    """Paginile „Sintezei” indicate în Partea VII, fiecare cu orașul secțiunii în care apare."""
    pagini = []
    oras = ""
    for linie in linii:
        titlul_sectiunii = re.match(
            r"\s*7\.\d+\. .*(?:municipiul|municipiile|județul) (?:şi judeţul )?(.+)", linie
        )
        if titlul_sectiunii:
            oras = titlul_sectiunii.group(1).strip()
        for pagina in re.findall(r"sinteza procuraturii,? pag\.? ?([\d\- şi]+)", linie, flags=re.I):
            pagini.append(f"{oras} {pagina.strip()}")
    return pagini


def izvorul_comun():
    """Punctul 12, pentru întregul Raport al Senatului."""
    parti = {
        cale.stem: cale.read_text(encoding="utf-8", errors="replace").split("\n")
        for cale in sorted(TEXTE.glob("OFF-1994-*.txt"))
    }
    partea_7 = parti["OFF-1994-comisia-senatoriala-part7-national"]
    toate_liniile = list(itertools.chain.from_iterable(parti.values()))
    sinteza = re.compile(r"sintez\w* procuraturii", re.I)
    raportul = re.compile(r"raport(?:ul)? procuratur\w*,?[ –-]*pag", re.I)
    print(
        "\n[HIP-027 · izvor comun] Trimiteri ale Raportului Senatului la materialele Parchetului:"
    )
    print(
        f"  „Sinteza procuraturii”: {aparitii_in_linii(sinteza, toate_liniile)}"
        f" (din care {aparitii_in_linii(sinteza, partea_7)} în Partea VII)"
        f" | „Raportul Procuraturii, pag.”: {aparitii_in_linii(raportul, toate_liniile)}"
    )
    print(
        "  Paginile „Sintezei” indicate în Partea VII, în ordinea secțiunilor: "
        + "; ".join(pagini_din_sinteza(partea_7))
    )


# 13. Sursele complementare

TEXTE_COMPLEMENTARE = ("CAAT-1991", "SINT-1992", "ORD-2010", "ORD-2015")
PERECHI_COMPLEMENTARE = (
    ("CAAT-1991", "SENAT-1994"),
    ("SINT-1992", "SENAT-1994"),
    ("SINT-1992", "Sinteza"),
    ("SINT-1992", "OFF-2019-I"),
    ("SINT-1992", "OFF-2022"),
    ("SINT-1992", "CAAT-1991"),
    ("SINT-1992", "ORD-2015"),
    ("Sinteza", "SENAT-1994"),
    ("ORD-2010", "SENAT-1994"),
    ("ORD-2010", "Sinteza"),
)


def cuvinte_cu_loc(linii):
    """Unitățile lexicale ale unor linii (loc, text), cu locul lor; grafia î/â este unificată."""
    return [
        (cuvant, loc) for loc, linie in linii for cuvant in tokenize(re.sub("[îâÎÂ]", "a", linie))
    ]


def linii_complementare(cale):
    """Liniile unui text complementar, cu locul dat de separatorul „=== … ===” dinaintea lor."""
    linii = []
    loc = ""
    for linie in cale.read_text(encoding="utf-8").split("\n"):
        separator = re.fullmatch(r"=== (.+?) ===", linie.strip())
        if separator:
            loc = separator.group(1)
        else:
            linii.append((loc, linie))
    return linii


def linii_senat():
    """Liniile Raportului Senatului, cu locul „parte Ln”."""
    linii = []
    for cale in sorted(TEXTE.glob("OFF-1994-*.txt")):
        parte = cale.stem.removeprefix("OFF-1994-comisia-senatoriala-")
        text = cale.read_text(encoding="utf-8", errors="replace")
        linii += [(f"{parte} L{i}", linie) for i, linie in enumerate(text.split("\n"), 1)]
    return linii


def linii_pe_pagini(linii):
    """Liniile unui text paginat, cu locul „p. N”."""
    return [(f"p. {pagina}", linie) for _, pagina, linie in linii]


def texte_comparate(linii_integral):
    """Textele punctului 13, fiecare ca listă de perechi (unitate lexicală, loc)."""
    texte = {}
    for nume in TEXTE_COMPLEMENTARE:
        cale = COMPLEMENTARE / f"{nume}.txt"
        if cale.exists():
            texte[nume] = cuvinte_cu_loc(linii_complementare(cale))
        else:
            print(
                f"  texte_externe/complementare/{nume}.txt lipsește:"
                " comparațiile cu acest text nu se recalculează."
            )
    texte["SENAT-1994"] = cuvinte_cu_loc(linii_senat())
    if linii_integral is not None:
        integral = cuvinte_cu_loc(linii_pe_pagini(linii_integral))
        cuvinte, _, _ = unitati(linii_integral)
        texte["OFF-2019-I"] = integral
        texte["Sinteza"] = []
        for _, inceput, sfarsit in extrase_sinteza(cuvinte):
            texte["Sinteza"] += integral[inceput:sfarsit]
    linii_2022 = citeste_paginat(OFF2022)
    if linii_2022 is not None:
        texte["OFF-2022"] = cuvinte_cu_loc(linii_pe_pagini(linii_2022))
    return texte


def compara_complementare(nume_1, nume_2, texte):
    """Afișează pasajele comune a două texte, grupate după loc; întoarce pasajele, cu locurile lor.

    Fiecare pasaj este (locul din textul 1, locul din textul 2, cuvintele ocupate în textul 1)."""
    text_1, text_2 = texte[nume_1], texte[nume_2]
    pasaje = comune([cuvant for cuvant, _ in text_1], [cuvant for cuvant, _ in text_2])
    pasaje.sort(key=lambda p: (p.inceput_1, p.sfarsit_1, p.inceput_2, p.cuvinte))
    pe_locuri = defaultdict(list)
    localizate = []
    for p in pasaje:
        loc_1, loc_2 = text_1[p.inceput_1][1], text_2[p.inceput_2][1]
        # Raportul Senatului este grupat pe părți; celelalte texte, pe paginile textului 1
        grup = loc_2.rsplit(" L", 1)[0] if nume_2 == "SENAT-1994" else loc_1
        pe_locuri[grup].append(p.cuvinte)
        localizate.append((loc_1, loc_2, p.sfarsit_1 - p.inceput_1))
    distincte = len(acoperite_1(pasaje))
    print(
        f"  {nume_1}–{nume_2}: {len(pasaje)} pasaje, {sum(p.cuvinte for p in pasaje)} cuvinte;"
        f" distincte în {nume_1}: {distincte} din {len(text_1)}"
        f" ({nr(100 * distincte / len(text_1), 1)}%) | "
        + "; ".join(
            f"{grup}: {len(lungimi)}, {sum(lungimi)}" for grup, lungimi in pe_locuri.items()
        )
    )
    return localizate


def randuri_sinteza_1992(nume_2, localizate):
    """Rândurile tabelului pozițiilor pentru sinteza din 1992, comparată cu textul `nume_2`."""
    randuri = []
    for loc_1, loc_2, cuvinte in localizate:
        document = nume_2
        if nume_2 == "SENAT-1994":
            parte, loc_2 = loc_2.rsplit(" ", 1)
            document = f"{nume_2} {parte}"
        randuri.append((document, loc_1.removeprefix("p. "), loc_2, str(cuvinte)))
    return randuri


def verifica_sinteza_1992(calculate):
    """Compară pozițiile cu tabelul din date/, numai pentru documentele care au putut fi citite."""
    documente = {rand[0] for rand in calculate}
    din_tabel = [
        tuple(r.values())
        for r in citeste_csv("pozitii_text_comun_sinteza1992.csv")
        if r["document"] in documente
    ]
    if sorted(din_tabel) != sorted(calculate):
        diferente = sorted(set(din_tabel) ^ set(calculate))
        raise SystemExit(
            "EROARE: pozitii_text_comun_sinteza1992.csv nu coincide cu textele: " + str(diferente)
        )
    print(
        f"  Verificare: pozitii_text_comun_sinteza1992.csv = text ({len(din_tabel)} rânduri:"
        f" {', '.join(sorted(documente))})"
    )


def sursele_complementare(linii_integral):
    """13. Aceleași praguri, după unificarea grafiei î/â, fiindcă unele texte păstrează ortografia
    cu „î”."""
    print("\n[HIP-027 · surse complementare] Pasaje de cel puțin 12 cuvinte, grafia î/â unificată:")
    texte = texte_comparate(linii_integral)
    pozitii_1992 = []
    for nume_1, nume_2 in PERECHI_COMPLEMENTARE:
        if nume_1 not in texte or nume_2 not in texte:
            continue
        localizate = compara_complementare(nume_1, nume_2, texte)
        if nume_1 == "SINT-1992" and nume_2 != "Sinteza":
            pozitii_1992 += randuri_sinteza_1992(nume_2, localizate)
    if pozitii_1992:
        verifica_sinteza_1992(pozitii_1992)


# 14. HIP-022: mențiunile actorilor

# O singură listă de șabloane pentru toate textele. Omonimele constatate la citirea contextelor sunt
# excluse prin amprenta perechii de cuvinte „nume prenume” sau „prenume nume” (AMPRENTE_OMONIME), ca
# numele persoanelor private să nu apară în script; „lliescu” și „losif” sunt erori de recunoaștere
# optică în Raportul Senatului. Ofițerii desemnați prin funcție sunt căutați prin amprenta numelui
# („#…”).
SABLOANE_ACTORI = {
    "Ion Iliescu": r"\b[il]liescu\b(?! gr\.)",
    "Gelu Voican Voiculescu": (
        r"\b(?:voican[ -]+voiculesc?u(?: gelu)?"
        r"|voiculesc?u(?: gelu)?(?:[ -]+voican)?(?: gelu)?"
        r"|voican(?: gelu)?)\b"
    ),
    "gl. Iosif Rus": r"\brus [il]osi[fs]\b|\b[il]osif rus\b|\brus\b(?! [il]osi[fs]\b)",
    "gl. Nicolae Militaru": r"\bmilitaru\b",
    "Emil (Cico) Dumitrescu": (
        r"(?<!col\. )(?<!col\.)\bdumitrescu\b"
        r"|\bcico\b(?!\)? \(?dumitrescu)(?<!dumitrescu \(cico)(?<!dumitrescu emil \(cico)"
    ),
    "gl. Nicolae Eftimescu": r"\beftimescu\b",
    "Silviu Brucan": r"\bbrucan\b",
    "gl. Ion Hortopan": r"\bhortopan\b",
    "gl. Victor Stănculescu": r"\bstanculescu\b",
    "gl. Vasile Milea": r"(?<!doamna )(?<!d-na )(?<!d-na \()(?<!d-nei )\bmilea\b",
    "gl. Iulian Vlad": r"\bvlad\b",
    "Tudor Postelnicu": r"\bpostelnicu\b",
    "Petre Roman": (
        r"\broman petre\b"
        r"|(?<!cpt\. )(?<!lt\.col\. )(?<!ateneul )(?<!poporului )(?<!stat )\broman\b(?! petre\b)"
    ),
    "gl. Ștefan Dinu": r"\bstefan dinu\b|\bdinu stefan\b",
    "gl. Mircea Mocanu": r"\bmocanu\b",
    "gl. Ștefan Gușă": r"\bgusa\b",
    "gl. Mihai Chițac": r"\bchitac\b",
    "gl. Constantin Nuță": r"\bnuta\b",
    "Ion Coman": (
        r"\bion coman\b|\bcoman ioa?n\b|\bgl\. ?coman\b(?! io)|\b(?:care|lui) coman\b(?! io)"
    ),
    "comandantul garnizoanei Sibiu": "#4b4a399941392004",
    "Emil Bobu": r"\bbobu\b",
    "șeful de stat-major al USLA": "#49562905f32a2f17",
    "comandantul USLA": "#a65805d1412a01a4",
    "gl. Ilie Ceaușescu": r"\bilie ceausescu\b|\bceausescu ilie\b",
    "Dumitru Mazilu": r"\bmazilu\b",
    "gl. Gheorghe Voinea": r"\bvoinea\b",
}

AMPRENTE_OMONIME = {
    "0234303e23cb2866",
    "0c2c810f22fcc7a7",
    "1a9c948fb40f57c2",
    "1ca6fa5dca0cfb4c",
    "1d08edfba808412c",
    "1d5177dfeb7d80e7",
    "225ea7ec22c96f44",
    "265d770f6304d144",
    "2d129576a0c2be85",
    "316149ba6b224883",
    "33fa1e76f922ccbc",
    "346d2050fa1b8961",
    "3805db0188c1b0e9",
    "421c72f878e3ba8a",
    "47d51da34e4ad558",
    "4d977ad0d508e6c5",
    "6705145b667a36ad",
    "679718960857f24a",
    "6e6aefe3abc1f6bc",
    "71b33075c03c0c3c",
    "7379db3a7bf58795",
    "73baf8fbe73de656",
    "743a408e7a3eac61",
    "797af30a46b6d934",
    "8251ec8e41668e07",
    "87ebd3c533ab00da",
    "907ab9f911159f3a",
    "9335426571d5c554",
    "9866bceede007667",
    "9d03d7556a261f74",
    "9d4460049a9b3dec",
    "a2c19b9e25382755",
    "a2e54e195c18776e",
    "b1e1fdcf10ac6843",
    "b266c11a595a9019",
    "bbb477deb1c773e7",
    "bcd57cda5e4b7ea9",
    "bf189a27ca1db4cf",
    "c540f422a7ef4235",
    "c7736ce650c3e4d5",
    "cb0da713c88ec08f",
    "cc73d9482588cf37",
    "d284d9fee76cddfa",
    "d5c6a6834f00f539",
    "d5e7102e7fa3abe9",
    "dd1e97f00c23d0d5",
    "e21fb1b7cacf809c",
    "e25d894311c9952e",
    "e4b16d6cbe6f90ba",
    "e4f548aa13b88a55",
    "e92eac5c555738f6",
    "eabb9bbe48e78c1a",
    "f8d540f4b919047e",
    "fa67ae938cf52e2a",
    "fb6d0ce27f9c571c",
    "fd1bf76d5e54d95f",
}

# Coloanele din date/mentiuni_actori_rapoarte.csv, cu denumirile afișate
COLOANE_MENTIUNI = {
    "Senat": "senat_1994",
    "2019, extras": "rechizitoriu_2019",
    "2019, integral": "rechizitoriu_2019_integral",
    "2022": "rechizitoriu_2022",
}


def amprenta(text):
    """Primele 16 cifre hexazecimale ale rezumatului SHA-256."""
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def masca_ghilimele(text):
    """1 pentru caracterele aflate între ghilimele. Aproximare: un citat intern închide citatul care
    îl conține."""
    masca = bytearray(len(text))
    deschis = False
    for i, caracter in enumerate(text):
        if caracter in '„“”"':
            inainte = text[i - 1] if i else " "
            dupa = text[i + 1] if i + 1 < len(text) else " "
            deschis = caracter == "„" or (inainte in " (-–—:" and dupa not in " .,;:)!?”")
        masca[i] = deschis
    return masca


def este_omonim(text, i):
    """Verifică dacă numele de la poziția i, împreună cu cuvântul alăturat, desemnează un omonim
    cunoscut."""
    perechi = []
    cu_urmatorul = re.match(r"[a-z]+ [a-z]+", text[i : i + 60])
    if cu_urmatorul:
        perechi.append(cu_urmatorul.group(0))
    precedentul = re.search(r"[a-z]+ $", text[max(0, i - 30) : i])
    if precedentul:
        nume = re.match(r"[a-z]*", text[i : i + 40]).group(0)
        perechi.append(precedentul.group(0) + nume)
    return any(amprenta(pereche) in AMPRENTE_OMONIME for pereche in perechi)


def pozitiile_actorului(sablon, text):
    """Unde apare actorul în textul normalizat, după expresia regulată sau după amprenta numelui."""
    if sablon.startswith("#"):
        cuvinte = re.finditer(r"\b[a-z]+\b", text)
        gasite = [m.start() for m in cuvinte if amprenta(m.group(0)) == sablon[1:]]
    else:
        gasite = [m.start() for m in re.finditer(sablon, text)]
    return [i for i in gasite if not este_omonim(text, i)]


def numara_actori(text):
    """{actor: (mențiuni, din care între ghilimele)}; adjectivele „român” și „rus” sunt neutralizate
    înainte de normalizare."""
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"([Rr][Oo][Mm])[âîÂÎ]([Nn])", r"\1_\2", text)
    text = re.sub(r"\brus\b", "r_s", text)
    # aceeași lungime ca textul, pentru masca ghilimelelor
    normalizat = "".join((norm_ascii(caracter) or " ")[0] for caracter in text)
    masca = masca_ghilimele(text)
    mentiuni = {}
    for actor, sablon in SABLOANE_ACTORI.items():
        pozitii = pozitiile_actorului(sablon, normalizat)
        mentiuni[actor] = (len(pozitii), sum(masca[i] for i in pozitii))
    return mentiuni


def textele_actelor(extras, linii_integral):
    """Textele în care sunt numărați actorii, pe coloane; cele care lipsesc nu apar."""
    senat = [
        cale.read_text(encoding="utf-8", errors="replace")
        for cale in sorted(TEXTE.glob("OFF-1994-*.txt"))
    ]
    texte = {"senat_1994": " ".join(senat), "rechizitoriu_2019": extras}
    linii_2022 = citeste_paginat(OFF2022)
    if linii_integral is not None:
        texte["rechizitoriu_2019_integral"] = " ".join(linie for _, _, linie in linii_integral)
    if linii_2022 is not None:
        texte["rechizitoriu_2022"] = " ".join(linie for _, _, linie in linii_2022)
    return texte


def verifica_mentiuni(randuri, texte):
    """Compară coloanele din CSV cu numărătoarea din texte."""
    print()
    for coloana, text in texte.items():
        numarate = numara_actori(text)
        coloana_citate = "din_care_in_citate_" + coloana.removeprefix("rechizitoriu_")
        diferente = []
        for r in randuri:
            mentiuni, in_citate = numarate[r["actor"]]
            citate_diferite = coloana_citate in r and int(r[coloana_citate]) != in_citate
            if int(r[coloana]) != mentiuni or citate_diferite:
                diferente.append((r["actor"], r[coloana], numarate[r["actor"]]))
        if diferente:
            raise SystemExit(
                f"EROARE: coloana {coloana} din mentiuni_actori_rapoarte.csv diferă de numărătoare:"
                f" {diferente}"
            )
        print(f"  Verificare: {coloana} = numărătoarea din text")
    for coloana in ("rechizitoriu_2019_integral", "rechizitoriu_2022"):
        if coloana not in texte:
            print(f"  {coloana}: textul lipsește din texte_externe/; valorile sunt citite din CSV.")


def coloane_mentiuni(randuri):
    """Mențiunile actorilor în fiecare act; pentru rechizitorii, și cele din citate, separat."""
    mentiuni = {
        act: [int(r[coloana]) for r in randuri] for act, coloana in COLOANE_MENTIUNI.items()
    }
    for an, act in (("2019_integral", "2019, integral"), ("2022", "2022")):
        in_citate = [int(r[f"din_care_in_citate_{an}"]) for r in randuri]
        mentiuni[f"{act}, în citate"] = in_citate
        mentiuni[f"{act}, text propriu"] = [
            total - citate for total, citate in zip(mentiuni[act], in_citate)
        ]
    return mentiuni


def afiseaza_mentiuni(randuri, mentiuni):
    """Mențiunile fiecărui actor și ponderea lui în totalul fiecărui act."""
    print("\n  Mențiuni pe actor (Senat | 2019 extras | 2019 integral | 2022):")
    for k, r in enumerate(randuri):
        parti = []
        for act in COLOANE_MENTIUNI:
            numar, total = mentiuni[act][k], sum(mentiuni[act])
            parti.append(f"{numar:4d} ({nr(100 * numar / total, 1):>4s}%)")
        print(f"    {r['actor']:30s}: " + " | ".join(parti))


def afiseaza_ponderi(mentiuni, inculpati, mascati):
    """Ponderea inculpaților, cu și fără actorii mascați în 2019."""
    numar_mascati = sum(mascati)
    print("  Ponderi:")
    for act, valori in mentiuni.items():
        total = sum(valori)
        ale_inculpatilor = sum(alese(valori, inculpati))
        ale_mascatilor = sum(alese(valori, mascati))
        fara_mascati = 100 * ale_inculpatilor / (total - ale_mascatilor)
        print(
            f"    {act:28s}: total {total:4d}"
            f" | inculpați {ale_inculpatilor:3d} ({nr(100 * ale_inculpatilor / total, 1):>4s}%)"
            f" | inculpați, fără cei {numar_mascati} mascați {nr(fara_mascati, 1):>4s}%"
            f" | cei {numar_mascati}: {ale_mascatilor} ({nr(100 * ale_mascatilor / total, 1):>4s}%)"
            f" | actori fără mențiuni {valori.count(0)}"
        )

    ponderi = {act: sum(alese(v, inculpati)) / sum(v) for act, v in mentiuni.items()}
    print(
        "    Ponderea inculpaților față de Senat: "
        + " | ".join(
            f"{act} {nr(ponderi[act] / ponderi['Senat'], 2)}x"
            for act in COLOANE_MENTIUNI
            if act != "Senat"
        )
    )


def afiseaza_corelatii(mentiuni, inculpati, mascati):
    """Corelația de rang dintre mențiunile actorilor în două acte."""
    neinculpati = [not inculpat for inculpat in inculpati]
    nemascati = [not mascat for mascat in mascati]

    def corelatie(act_1, act_2, filtru):
        return spearman(alese(mentiuni[act_1], filtru), alese(mentiuni[act_2], filtru))

    print("  Corelația de rang (Spearman):")
    for act_1, act_2 in (
        ("Senat", "2019, extras"),
        ("Senat", "2019, integral"),
        ("Senat", "2022"),
        ("2019, integral", "2022"),
        ("2019, extras", "2019, integral"),
        ("Senat", "2019, integral, text propriu"),
        ("Senat", "2022, text propriu"),
    ):
        print(
            f"    {act_1} – {act_2}: N=26 {nr(spearman(mentiuni[act_1], mentiuni[act_2]), 3, '+')}"
            f" | fără inculpați (N=23) {nr(corelatie(act_1, act_2, neinculpati), 3, '+')}"
            f" | fără cei 7 (N=19) {nr(corelatie(act_1, act_2, nemascati), 3, '+')}"
        )
    print(
        "  (Nu se aplică un test de semnificație: mențiunile aceluiași text nu sunt independente.)"
    )


def mentiunile_actorilor(linii_integral):
    """14. Aceleași șabloane pentru Raportul Senatului, 2019 (extras și integral) și 2022."""
    print()
    titlu("CAPITOLUL 13: MENȚIUNILE CELOR 26 DE ACTORI (HIP-022)")
    randuri = citeste_csv("mentiuni_actori_rapoarte.csv")
    if [r["actor"] for r in randuri] != list(SABLOANE_ACTORI):
        raise SystemExit("EROARE: lista actorilor din CSV diferă de cea din script.")
    extras = (TEXTE / f"{OFF2019}.txt").read_text(encoding="utf-8")
    verifica_mentiuni(randuri, textele_actelor(extras, linii_integral))
    grad = (
        r"(?:[Gg]l\.|[Gg]eneral(?:ul|ului)?)"
        r"(?:\s*(?:lt|mr|col|bg)\.?|-?\s*(?:locotenent|maior|colonel))?\s*"
    )
    print(
        "  Grad de general urmat de semnul mascării, în extras: "
        f"{aparitii(grad + SEMN_OMISIUNE, extras)} ocurențe"
    )

    mentiuni = coloane_mentiuni(randuri)
    inculpati = [r["inculpat"] == "da" for r in randuri]
    mascati = [r["mascat_in_2019"] == "da" for r in randuri]
    absenti_2006 = [r["absent_din_tismaneanu"] == "da" for r in randuri]
    afiseaza_mentiuni(randuri, mentiuni)
    afiseaza_ponderi(mentiuni, inculpati, mascati)
    afiseaza_corelatii(mentiuni, inculpati, mascati)
    print(
        f"  Cei {sum(absenti_2006)} actori absenți din OFF-2006: "
        + " | ".join(f"{act} {sum(alese(mentiuni[act], absenti_2006))}" for act in COLOANE_MENTIUNI)
    )


def main():
    """Punctele 1–14, în ordinea din explicația modulului."""
    auditul_surselor()
    pasaje_extras, documente = analize_transversale()
    extrasul_din_2019(pasaje_extras)
    linii_integral = volumul_integral_din_2019(documente)
    textul_din_2022(pasaje_extras, documente, linii_integral)
    izvorul_comun()
    sursele_complementare(linii_integral)
    mentiunile_actorilor(linii_integral)


if __name__ == "__main__":
    main()
