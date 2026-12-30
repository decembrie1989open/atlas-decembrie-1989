#!/usr/bin/env python3
"""Controalele procedeelor de text din capitolele 12–14, după date/protocol_controale_text.md.

  C1  pragul de lungime al pasajelor comune
  C2  toleranța comparației
  C3  lista de persoane pentru care se numără mențiunile
  C4  căutarea termenului „terorist” în teleconferința din 20 decembrie 1989

Folosire:
  python3 scripturi/controale_text.py           refă calculele și le compară cu tabelul
  python3 scripturi/controale_text.py --scrie   scrie tabelul
  python3 scripturi/controale_text.py --proba   verifică funcțiile pe texte inventate

Tabelul este date/controale_text.csv. C1 și C2 folosesc textele din texte/ și texte_externe/, C3,
date/mentiuni_actori_rapoarte.csv, iar C4, texte/PRM-1989-wikisource-10-20dec.txt. Fără
texte_externe/, C1 și C2 nu se pot reface; valorile lor sunt citite din tabel.
"""

import csv
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

from analyze_pillar2_pillar3 import (
    CAP_2019I,
    OFF2019,
    OFF2019I,
    OFF2022,
    citeste_paginat,
    inst_group,
    pozitii_1_7,
    text_reuse,
    tokenize,
    unitati,
)

RADACINA = Path(__file__).resolve().parent.parent
TABEL = RADACINA / "date/controale_text.csv"
CAMPURI = [
    "control",
    "varianta",
    "cuvinte",
    "pondere",
    "pondere_I_VII",
    "pondere_rest",
    "senat",
    "rechizitoriu_2019",
    "rechizitoriu_2022",
    "gasite",
    "fara_spatii",
    "apropiate",
]

# C1: perechea studiată și cele două perechi de comparație, cu grupurile lor instituționale
COMPARATE = {"Senat": "T2_SENAT", "SRI": "T1_SRI", "Tismăneanu": "T3_TISM"}
PRAGURI = (8, 10, 12, 15, 20, 30)
# C2: argumentele funcției `pasaje` pentru fiecare variantă și diferența admisă între distanțele
# măsurate în cele două texte, aceeași ca în programul principal
VARIANTE = {
    "strictă": {"n": 7, "strict": True},
    "folosită": {"n": 7},
    "largă": {"n": 5, "gol": 6, "identice": 0.75},
}
DECALAJ_MAXIM = 3
# C3: actele comparate și listele extrase la întâmplare
ACTE = ("senat_1994", "rechizitoriu_2019_integral", "rechizitoriu_2022")
REPETARI = 20000
SEED = 42
PERSOANE_EXTRASE = 12  # câte persoane neinculpate are fiecare listă extrasă
# C4: formele termenului și liniile celor două discursuri din 20 decembrie
FORME = ("terorist", "teroristi", "teroriste", "terorism", "teroare")
DISCURSURI = {"teleconferința": (90, 106), "cuvântarea televizată": (107, 148)}


def procente(valoare, zecimale=1):
    """Proporția scrisă în procente, cu virgulă zecimală."""
    return f"{100 * valoare:.{zecimale}f}".replace(".", ",")


# Pasajele comune a două texte


def se_leaga(pas_a, pas_b, n, gol, strict):
    """Dacă două șiruri aflate la aceste distanțe, în cele două texte, țin de același pasaj."""
    if strict:
        return pas_a == pas_b == 1
    apropiate = 0 < pas_a <= n + gol and 0 < pas_b <= n + gol
    return apropiate and abs(pas_a - pas_b) <= DECALAJ_MAXIM


def lanturi(a, b, n, gol, strict, frecvente):
    """Leagă șirurile identice de n cuvinte în lanțuri de poziții (în A, în B)."""
    pozitii_in_b = defaultdict(list)
    for j in range(len(b) - n + 1):
        pozitii_in_b[tuple(b[j : j + n])].append(j)

    toate = []
    deschise = []  # lanțurile destul de apropiate pentru a mai fi continuate
    for i in range(len(a) - n + 1):
        sir = tuple(a[i : i + n])
        pozitii = () if hash(sir) in frecvente else pozitii_in_b.get(sir, ())
        deschise = [lant for lant in deschise if i - lant[-1][0] <= n + gol]
        for j in pozitii:
            for lant in reversed(deschise):
                if se_leaga(i - lant[-1][0], j - lant[-1][1], n, gol, strict):
                    lant.append((i, j))
                    break
            else:
                nou = [(i, j)]
                deschise.append(nou)
                toate.append(nou)
    return toate


def pasaje(a, b, n=7, gol=4, minim=12, identice=0.0, strict=False, frecvente=frozenset()):
    """Pasajele comune a două liste de cuvinte.

    Fiecare pasaj este (început în A, sfârșit în A, început în B, sfârșit în B, cuvinte din A aflate
    în șiruri identice). Șirurile identice de n cuvinte sunt legate dacă între ele diferă cel mult
    `gol` cuvinte (strict: niciunul). Se păstrează pasajele de cel puțin `minim` cuvinte, din care
    cel puțin partea `identice` se află în șiruri identice; șirurile din `frecvente` se ignoră.
    """
    gasite = []
    for lant in lanturi(a, b, n, gol, strict, frecvente):
        inceput_a, sfarsit_a = lant[0][0], lant[-1][0] + n
        inceput_b, sfarsit_b = lant[0][1], lant[-1][1] + n
        lungime = sfarsit_a - inceput_a
        in_siruri = len({i + k for i, _ in lant for k in range(n)})
        if min(lungime, sfarsit_b - inceput_b) >= minim and in_siruri >= identice * lungime:
            gasite.append((inceput_a, sfarsit_a, inceput_b, sfarsit_b, in_siruri))
    return gasite


def formule(texte, n, maxim=15):
    """Șirurile de n cuvinte care apar de peste `maxim` ori în corpus, ca valori hash.

    Sunt formule administrative, excluse ca în programul principal.
    """
    numar = Counter()
    for text in texte:
        numar.update(hash(tuple(text[i : i + n])) for i in range(len(text) - n + 1))
    return frozenset(sir for sir, aparitii in numar.items() if aparitii > maxim)


def acoperire(intervale):
    """Pozițiile aflate în cel puțin un interval (început, sfârșit, …)."""
    return {i for inceput, sfarsit, *_ in intervale for i in range(inceput, sfarsit)}


# C1 și C2. Pragul de lungime și toleranța comparației


def documente_comparate(cuvinte_2019):
    """Corpusul programului principal, cu volumul integral din 2019 în locul extrasului.

    Textul din 2022 nu intră în comparație, ca în programul principal.
    """
    externe = [
        cale
        for cale in sorted((RADACINA / "texte_externe").glob("*.txt"))
        if cale.stem not in (OFF2022, OFF2019I)
    ]
    documente = {}
    for cale in sorted((RADACINA / "texte").glob("*.txt")) + externe:
        if cale.stem != OFF2019:
            text = cale.read_text(encoding="utf8", errors="replace")
            documente[cale.stem] = {"grp": inst_group(cale.stem), "toks": tokenize(text)}
    documente[OFF2019I] = {"grp": "T3_PARCHET19", "toks": cuvinte_2019}
    return documente


def rand_acoperire(control, varianta, comune, capitole_1_7, total):
    """Rândul din tabel: câte cuvinte din rechizitoriu sunt comune, în întregul act și pe părți.

    `comune` și `capitole_1_7` sunt mulțimi de poziții, iar `total`, numărul cuvintelor actului.
    """
    in_1_7 = len(comune & capitole_1_7)
    in_rest = len(comune) - in_1_7
    return {
        "control": control,
        "varianta": varianta,
        "cuvinte": len(comune),
        "pondere": procente(len(comune) / total, 2),
        "pondere_I_VII": procente(in_1_7 / len(capitole_1_7), 2),
        "pondere_rest": procente(in_rest / (total - len(capitole_1_7)), 2),
    }


def pozitii_in_2019(pasaj):
    """Începutul și sfârșitul unui pasaj în volumul integral din 2019.

    Documentele unui pasaj sunt așezate în ordinea alfabetică a numelor, deci rechizitoriul poate fi
    oricare dintre ele.
    """
    if pasaj.document_1 == OFF2019I:
        return pasaj.inceput_1, pasaj.sfarsit_1
    return pasaj.inceput_2, pasaj.sfarsit_2


def control_c1(documente, capitole_1_7):
    """C1: cuvintele comune la fiecare prag, cu funcția programului principal."""
    total = len(documente[OFF2019I]["toks"])
    randuri = []
    for nume, grup in COMPARATE.items():
        perechi = {(grup, "T3_PARCHET19"), ("T3_PARCHET19", grup)}
        _, _, gasite = text_reuse(documente, perechi, minim=min(PRAGURI))
        for prag in PRAGURI:
            comune = acoperire([pozitii_in_2019(p) for p in gasite if p.cuvinte >= prag])
            varianta = f"{nume}, {prag} cuvinte"
            randuri.append(rand_acoperire("C1", varianta, comune, capitole_1_7, total))
    return randuri


def control_c2(documente, capitole_1_7):
    """C2: cuvintele comune cu Raportul Senatului, cu trei toleranțe ale comparației."""
    act = documente[OFF2019I]["toks"]
    toate = [document["toks"] for document in documente.values()]
    senat = [document["toks"] for document in documente.values() if document["grp"] == "T2_SENAT"]
    frecvente = {n: formule(toate, n) for n in (5, 7)}
    randuri = []
    for varianta, optiuni in VARIANTE.items():
        comune = set()
        for parte in senat:
            comune |= acoperire(pasaje(act, parte, frecvente=frecvente[optiuni["n"]], **optiuni))
        randuri.append(rand_acoperire("C2", varianta, comune, capitole_1_7, len(act)))
    return randuri


def controale_cu_texte_externe():
    """Rândurile C1 și C2; None dacă lipsesc textele nepublicate."""
    linii = citeste_paginat(OFF2019I)
    tismaneanu = RADACINA / "texte_externe/OFF-2006-comisia-tismaneanu-raport.txt"
    if linii is None or not tismaneanu.exists():
        return None
    cuvinte, linia_cuvantului, _ = unitati(linii)
    capitole_1_7 = pozitii_1_7(CAP_2019I, linia_cuvantului)
    documente = documente_comparate(cuvinte)
    randuri = control_c1(documente, capitole_1_7) + control_c2(documente, capitole_1_7)

    # Aceeași variantă, calculată de programul principal (C1) și de funcția `pasaje` (C2)
    numar = {(r["control"], r["varianta"]): r["cuvinte"] for r in randuri}
    if numar["C1", "Senat, 12 cuvinte"] != numar["C2", "folosită"]:
        sys.exit(f"Cele două programe nu dau același rezultat: {numar}")
    return randuri


# C3. Lista de persoane


def totaluri(mentiuni):
    """Mențiunile mai multor persoane, însumate pentru fiecare act."""
    return [sum(persoana[act] for persoana in mentiuni) for act in range(len(ACTE))]


def parti(mentiuni, total):
    """Cât reprezintă mențiunile din total, în fiecare act."""
    return [numar / din for numar, din in zip(mentiuni, total)]


def pondere(inculpati, altii):
    """Ponderea inculpaților în mențiunile unei liste, în fiecare act."""
    return parti(totaluri(inculpati), totaluri(inculpati + altii))


def liste(randuri):
    """Ponderea inculpaților, cu liste de persoane diferite.

    Un rând este (inculpat, [mențiuni în Raportul Senatului, în 2019, în 2022]). Întoarce ponderea
    din lista întreagă, ponderile obținute prin eliminarea, pe rând, a fiecărei persoane
    neinculpate, ponderile din listele extrase la întâmplare și ponderea fiecărui inculpat, separat.
    """
    inculpati = [mentiuni for inculpat, mentiuni in randuri if inculpat]
    altii = [mentiuni for inculpat, mentiuni in randuri if not inculpat]
    eliminari = [pondere(inculpati, altii[:k] + altii[k + 1 :]) for k in range(len(altii))]

    generator = random.Random(SEED)
    marime = min(PERSOANE_EXTRASE, len(altii))
    extrase = [pondere(inculpati, generator.sample(altii, marime)) for _ in range(REPETARI)]

    total = totaluri(inculpati + altii)
    separat = [parti(mentiuni, total) for mentiuni in inculpati]
    return pondere(inculpati, altii), eliminari, extrase, separat


def interval(valori):
    """Limita de jos, mediana și limita de sus a intervalului care cuprinde 95% din valori."""
    valori = sorted(valori)
    n = len(valori)
    return valori[int(0.025 * n)], valori[n // 2], valori[int(0.975 * n) - 1]


def crestere_in_ambele(ponderi):
    """Procentul listelor cu ponderi mai mari în ambele rechizitorii decât în Raportul Senatului."""
    cu_crestere = sum(
        act_2019 > senat and act_2022 > senat for senat, act_2019, act_2022 in ponderi
    )
    return procente(cu_crestere / len(ponderi))


def rand_c3(varianta, valori):
    """Rândul din tabel; valorile sunt ponderile din Raportul Senatului, din 2019 și din 2022."""
    senat, act_2019, act_2022 = valori
    return {
        "control": "C3",
        "varianta": varianta,
        "senat": procente(senat),
        "rechizitoriu_2019": procente(act_2019),
        "rechizitoriu_2022": procente(act_2022),
    }


def control_c3():
    """C3: dacă ponderea mai mare a inculpaților în rechizitorii depinde de lista de persoane."""
    with open(RADACINA / "date/mentiuni_actori_rapoarte.csv", encoding="utf8") as fisier:
        actori = list(csv.DictReader(fisier))
    inculpati = [r["actor"] for r in actori if r["inculpat"] == "da"]
    baza, eliminari, extrase, separat = liste(
        [(r["inculpat"] == "da", [int(r[act]) for act in ACTE]) for r in actori]
    )

    # zip(*ponderi) dă, pentru fiecare act, șirul ponderilor din toate listele
    randuri = [
        rand_c3("lista autorului", baza),
        rand_c3(
            "minim, după eliminarea unei persoane", [min(valori) for valori in zip(*eliminari)]
        ),
        rand_c3(
            "maxim, după eliminarea unei persoane", [max(valori) for valori in zip(*eliminari)]
        ),
    ]
    intervale = [interval(valori) for valori in zip(*extrase)]
    for k, varianta in enumerate(("2,5% din liste", "mediana listelor", "97,5% din liste")):
        randuri.append(rand_c3(varianta, [limite[k] for limite in intervale]))
    randuri += [rand_c3(actor, valori) for actor, valori in zip(inculpati, separat)]
    for varianta, ponderi in (
        ("liste cu ponderea mai mare în ambele rechizitorii", extrase),
        ("eliminări cu ponderea mai mare în ambele rechizitorii", eliminari),
    ):
        randuri.append(
            {
                "control": "C3",
                "varianta": varianta,
                "rechizitoriu_2022": crestere_in_ambele(ponderi),
            }
        )
    return randuri


# C4. Căutarea termenului


def distanta(a, b, prag=2):
    """Numărul minim de litere înlocuite, adăugate sau șterse între două cuvinte (Levenshtein).

    Dacă lungimile diferă prin mai mult de `prag` litere, întoarce prag + 1, fără alt calcul.
    """
    if abs(len(a) - len(b)) > prag:
        return prag + 1
    precedent = list(range(len(b) + 1))
    for i, litera_a in enumerate(a, 1):
        curent = [i]
        for j, litera_b in enumerate(b, 1):
            inlocuire = precedent[j - 1] + (litera_a != litera_b)
            curent.append(min(precedent[j] + 1, curent[-1] + 1, inlocuire))
        precedent = curent
    return precedent[-1]


def este_apropiat(cuvant, forme):
    """Dacă un cuvânt diferă prin cel mult două litere de una dintre forme."""
    return any(distanta(cuvant, forma) <= 2 for forma in forme)


def cautare(text):
    """Căutarea rădăcinii „teror”: în cuvinte, în textul fără spații și printre cuvintele
    apropiate."""
    cuvinte = tokenize(text)
    altele = {cuvant for cuvant in cuvinte if not cuvant.startswith("teror")}
    return {
        "cuvinte": len(cuvinte),
        "gasite": sum(cuvant.startswith("teror") for cuvant in cuvinte),
        "fara_spatii": "".join(cuvinte).count("teror"),
        "apropiate": sorted(cuvant for cuvant in altele if este_apropiat(cuvant, FORME)),
    }


def control_c4():
    """C4: căutarea în teleconferință și, drept control pozitiv, în cuvântarea televizată."""
    cale = RADACINA / "texte/PRM-1989-wikisource-10-20dec.txt"
    linii = cale.read_text(encoding="utf8").split("\n")
    randuri = []
    for discurs, (prima, ultima) in DISCURSURI.items():
        rezultat = cautare("\n".join(linii[prima - 1 : ultima]))
        rezultat["apropiate"] = " ".join(rezultat["apropiate"])
        randuri.append({"control": "C4", "varianta": discurs, **rezultat})
    return randuri


# Proba funcțiilor


def proba_pasajelor():
    """Verificări (nume, valoarea calculată, valoarea așteptată), pe texte fără sens."""
    generator = random.Random(1)
    vocabular = [f"c{k}" for k in range(5000)]

    def text(lungime):
        return [generator.choice(vocabular) for _ in range(lungime)]

    text_a, text_b, comun = text(400), text(400), text(20)

    def in_b(pasaj):
        return text_b[:200] + pasaj + text_b[200:]

    a, b = text_a[:100] + comun + text_a[100:], in_b(comun)
    doua_schimbate = in_b(comun[:9] + ["alt", "cuvant"] + comun[11:])
    cinci_schimbate = in_b(comun[:7] + text(5) + comun[12:])
    sub_prag = text_a[:100] + comun[:11] + text_a[100:]
    larg = {"n": 5, "gol": 6}
    frecvente = formule([(comun + ["x"]) * 16], 7)
    asteptat = [(100, 120, 200, 220)]
    return [
        ("texte fără legătură", pasaje(text_a, text_b, minim=8), []),
        ("pasaj identic", [p[:4] for p in pasaje(a, b)], asteptat),
        ("identic, strict", len(pasaje(a, b, strict=True)), 1),
        ("două cuvinte schimbate", [p[:4] for p in pasaje(a, doua_schimbate)], asteptat),
        ("schimbate, strict", pasaje(a, doua_schimbate, strict=True), []),
        ("cinci schimbate", pasaje(a, cinci_schimbate), []),
        ("cinci schimbate, larg", len(pasaje(a, cinci_schimbate, identice=0.6, **larg)), 1),
        ("larg, sub trei sferturi", pasaje(a, cinci_schimbate, identice=0.8, **larg), []),
        ("sub prag", pasaje(sub_prag, b), []),
        ("formule găsite", len(formule([comun * 16], 7)) > 0, True),
        ("formule", pasaje(a, b, frecvente=frecvente), []),
        ("acoperire", len(acoperire([(0, 10, 0, 0, 0), (5, 12, 0, 0, 0)])), 12),
    ]


def proba_cautarii():
    """Verificări ale distanței dintre cuvinte și ale căutării."""
    rezultat = cautare("Acești tero riști și un Terorist, un tororist.")
    return [
        ("distanța, același cuvânt", distanta("terorist", "terorist"), 0),
        ("distanța, o literă", distanta("tororist", "terorist"), 1),
        ("distanța, alt cuvânt", distanta("turist", "terorist") > 1, True),
        ("căutarea, găsite", rezultat["gasite"], 1),
        ("căutarea, fără spații", rezultat["fara_spatii"], 2),
        ("căutarea, apropiate", rezultat["apropiate"], ["tororist"]),
    ]


def proba_listelor():
    """Verificări ale ponderilor, pe cifre inventate."""
    baza, eliminari, _, separat = liste(
        [(True, [1, 5, 5]), (True, [1, 5, 5]), (False, [8, 10, 10]), (False, [10, 10, 10])]
    )
    fara_o_persoana = sorted(round(valori[0], 4) for valori in eliminari)
    return [
        ("lista", [round(valoare, 4) for valoare in baza], [0.1, 0.3333, 0.3333]),
        ("fără o persoană", fara_o_persoana, [0.1667, 0.2]),
        ("un inculpat", round(separat[0][0], 4), 0.05),
        ("intervalul", interval(range(1000)), (25, 500, 974)),
    ]


def proba():
    """Verifică funcțiile pe texte și cifre inventate; întoarce True dacă una greșește."""
    erori = [
        f"{nume}: {calculat} în loc de {asteptat}"
        for nume, calculat, asteptat in proba_pasajelor() + proba_cautarii() + proba_listelor()
        if calculat != asteptat
    ]
    print("controale_text.py --proba:", "\n".join(erori) if erori else "în regulă")
    return bool(erori)


# Tabelul


def citeste_tabelul():
    with open(TABEL, encoding="utf8") as fisier:
        return list(csv.DictReader(fisier))


def scrie_tabelul(randuri):
    with open(TABEL, "w", encoding="utf8", newline="") as fisier:
        tabel = csv.DictWriter(fisier, CAMPURI, restval="", lineterminator="\n")
        tabel.writeheader()
        tabel.writerows(randuri)


def verifica_tabelul(tabel, publice, externe):
    """Oprește programul dacă tabelul diferă de rândurile calculate.

    Fără texte_externe/ (`externe` este None), se compară numai C3 și C4.
    """
    if externe is None:
        tabel = [r for r in tabel if r["control"] in ("C3", "C4")]
    calculate = []
    for r in (externe or []) + publice:
        calculate.append({camp: str(r.get(camp, "")) for camp in CAMPURI})
    diferente = [(vechi, nou) for vechi, nou in zip(tabel, calculate) if vechi != nou]
    if len(tabel) != len(calculate) or diferente:
        sys.exit(
            "date/controale_text.csv nu corespunde calculului:"
            f" {len(tabel)} și {len(calculate)} rânduri; {diferente[:2]}"
        )


def afiseaza(tabel):
    """Câte o linie pentru fiecare rând, numai cu câmpurile completate."""
    print("CONTROALELE PROCEDEELOR DE TEXT (capitolele 12–14)")
    for r in tabel:
        valori = [f"{camp}={r[camp]}" for camp in CAMPURI[2:] if r[camp]]
        print("  " + " | ".join([r["control"], r["varianta"], *valori]))


def main():
    """Calculează rândurile, scrie tabelul la cerere, apoi îl verifică și îl afișează."""
    publice = control_c3() + control_c4()
    externe = controale_cu_texte_externe()
    if "--scrie" in sys.argv:
        if externe is None:
            sys.exit("Lipsesc textele din texte_externe/.")
        scrie_tabelul(externe + publice)
    tabel = citeste_tabelul() if TABEL.exists() else []
    verifica_tabelul(tabel, publice, externe)
    afiseaza(tabel)


if __name__ == "__main__":
    if "--proba" in sys.argv:
        sys.exit(proba())
    main()
