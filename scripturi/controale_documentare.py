#!/usr/bin/env python3
"""Controalele capitolelor 16 și 18, după date/protocol_controale_documentare.md.

  D1  căutarea României în stenograma de la Malta
  D2  câte treceri ale frontierei ar trebui să lipsească din evidențe
  D3  ce dovedește lipsa oricărui atacator dovedit
  D4  ce poate arăta raportul dintre cartușe și morți

Folosire:
  python3 scripturi/controale_documentare.py           refă calculele și le compară cu tabelul
  python3 scripturi/controale_documentare.py --scrie   scrie tabelul
  python3 scripturi/controale_documentare.py --proba   verifică funcțiile pe exemple inventate

Tabelul este date/controale_documentare.csv. D1 folosește stenograma din texte_externe/, iar D4,
date/decese_timisoara_post22.csv; cifrele de la D2, D3 și D4 (a, b) sunt cele din protocol. Fără
texte_externe/, D1 nu se poate reface; valorile lui sunt citite din tabel. Dacă nici tabelul nu le
cuprinde, programul se oprește, fără să scrie nimic.
"""

import csv
import re
import statistics
import sys
import unicodedata
from collections import Counter
from pathlib import Path

from controale_text import este_apropiat

RADACINA = Path(__file__).resolve().parent.parent
TABEL = RADACINA / "date/controale_documentare.csv"
CAMPURI = ("control", "varianta", "valoare", "minim", "maxim", "din")

# D1: rădăcinile căutate
MALTA = RADACINA / "texte_externe/ARH-1989-nsarchive-malta-summit.txt"
ROMANIA = ("romania", "rumania", "roumania", "bucharest", "ceausescu", "ceaucescu")
ALIATE = {
    "Polonia": ("poland", "polish"),
    "Ungaria": ("hungar",),
    "Republica Democrată Germană": ("gdr", "east german", "german democratic"),
    "Cehoslovacia": ("czech",),
    "Bulgaria": ("bulgaria",),
}
SUBIECTE = {
    "Nicaragua": ("nicaragua",),
    "Cuba": ("cuba",),
    "Panama": ("panama",),
    "Filipine": ("philippin",),
    "Afganistan": ("afghan",),
}
# D2: cetățenii sovietici, (intrări, ieșiri), și cifrele vehiculate pentru cei rămași în țară
FLUX = {"22–30 decembrie": (12589, 14081), "decembrie": (69022, 72875)}
RAMASI = (10000, 20000, 25000, 40000)
# D3
PRAG = 0.05  # probabilitatea minimă ca niciun atacator să nu fie dovedit
SANSE = (0.5, 0.2, 0.1, 0.05, 0.01)
ATACATORI = (10, 50, 100)
# D4
CARTUSE = 12600000
ZILE = (6, 9)
MORTI = (853, 857, 862)


# D1. Căutarea României în stenograma de la Malta


def cuvinte(text):
    """Cuvintele și numerele textului, cu litere mici și fără semne diacritice."""
    descompus = unicodedata.normalize("NFKD", text.lower())
    fara_semne = "".join(c for c in descompus if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", fara_semne)


def mentiuni(lista, radacini):
    """Câte cuvinte încep cu una dintre rădăcini; o rădăcină din mai multe cuvinte se caută ca șir
    de cuvinte."""
    text = " " + " ".join(lista)
    return sum(len(re.findall(" " + re.escape(radacina), text)) for radacina in radacini)


def mentiuni_fara_spatii(lista, radacini):
    """Mențiunile din textul fără spații, pentru cuvintele despărțite greșit."""
    text = "".join(lista)
    return sum(text.count(radacina) for radacina in radacini)


def cuvinte_apropiate(lista, radacini):
    """Cuvintele de cel puțin șase litere asemănătoare cu o rădăcină, dar care nu încep cu ea."""
    altele = [c for c in lista if len(c) >= 6 and not c.startswith(tuple(radacini))]
    return Counter(c for c in altele if este_apropiat(c, radacini))


def document(text, numar):
    """Partea fișierului care începe cu „DOCUMENT: Document n.pdf” și se termină la documentul
    următor."""
    parti = re.split(r"(?m)^(?==*\n?DOCUMENT: )", text)
    gasite = [parte for parte in parti if f"DOCUMENT: Document {numar}.pdf" in parte[:200]]
    assert len(gasite) == 1, len(gasite)
    return gasite[0]


def d1():
    """Mențiunile României, ale statelor aliate și ale altor subiecte; None dacă textul lipsește."""
    if not MALTA.exists():
        return None
    stenograma = cuvinte(document(MALTA.read_text(encoding="utf8"), 10))
    apropiate = cuvinte_apropiate(stenograma, ROMANIA)
    aliate = {stat: mentiuni(stenograma, radacini) for stat, radacini in ALIATE.items()}
    subiecte = {nume: mentiuni(stenograma, radacini) for nume, radacini in SUBIECTE.items()}

    randuri = [
        ("D1", "cuvinte în stenogramă", len(stenograma)),
        ("D1", "România: mențiuni", mentiuni(stenograma, ROMANIA)),
        (
            "D1",
            "România: mențiuni în textul fără spații",
            mentiuni_fara_spatii(stenograma, ROMANIA),
        ),
        ("D1", "România: cuvinte apropiate", sum(apropiate.values())),
    ]
    for cuvant, numar in sorted(apropiate.items()):
        randuri.append(("D1", f"cuvânt apropiat: {cuvant}", numar))
    for nume, numar in (aliate | subiecte).items():
        randuri.append(("D1", f"{nume}: mențiuni", numar))
    mediana = float(statistics.median(aliate.values()))
    randuri.append(("D1", "mediana celor cinci state aliate", mediana))
    return randuri


# D2. Câte treceri ar trebui să lipsească


def iesiri_ale_altora(intrari, iesiri, ramasi):
    """Câte ieșiri aparțin, cel puțin, unor persoane care nu apar între intrările intervalului, dacă
    `ramasi` dintre cei intrați au rămas în țară."""
    return max(0, iesiri - intrari + ramasi)


def d2():
    """Soldul trecerilor și urmările fiecărei estimări a celor rămași în țară."""
    randuri = []
    for interval, (intrari, iesiri) in FLUX.items():
        sold = iesiri - intrari
        randuri.append(("D2", f"{interval}: ieșiri minus intrări", sold, None, None, intrari))
    intrari, iesiri = FLUX["decembrie"]
    for ramasi in RAMASI:
        ale_altora = iesiri_ale_altora(intrari, iesiri, ramasi)
        estimare = f"{ramasi} de persoane rămase"
        randuri += [
            ("D2", f"{estimare}: ieșiri ale altor persoane", ale_altora, None, None, iesiri),
            ("D2", f"{estimare}: procent din intrări", 100 * ale_altora / intrari),
        ]
    return randuri


# D3. Ce dovedește lipsa oricărui caz probat


def nedovediti(sansa):
    """Cel mai mare n pentru care (1 − șansa)^n >= PRAG: câți atacatori puteau rămâne nedovediți,
    dacă fiecare avea aceeași șansă de a fi dovedit."""
    n = 0
    while (1 - sansa) ** (n + 1) >= PRAG:
        n += 1
    return n


def sansa_minima(n):
    """Șansa de la care n atacatori ar fi lăsat, cu probabilitatea 1 − PRAG, cel puțin un caz
    dovedit."""
    return 1 - PRAG ** (1 / n)


def d3():
    """Numărul atacatorilor nedovediți pentru fiecare șansă și șansa pentru fiecare număr."""
    randuri = []
    for sansa in SANSE:
        varianta = f"șansa de {round(100 * sansa)}%: cel mult atâția atacatori nedovediți"
        randuri.append(("D3", varianta, nedovediti(sansa)))
    for n in ATACATORI:
        varianta = f"{n} de atacatori: șansa minimă, în procente"
        randuri.append(("D3", varianta, 100 * sansa_minima(n)))
    return randuri


# D4. Ce poate arăta raportul dintre cartușe și morți


def margini(sigur, necunoscut, total):
    """Procentul minim și cel maxim, după cum cazurile necunoscute sunt excluse sau incluse."""
    return 100 * sigur / total, 100 * (sigur + necunoscut) / total


def termenii_raportului():
    """D4a și D4b: cartușele la un deces, pe zi, și cele care schimbă consumul cu 1%."""
    randuri = []
    for morti in MORTI:
        randuri.append(("D4a", f"cartușe la un deces, {morti} de morți", CARTUSE / morti))
    for zile in ZILE:
        randuri.append(("D4a", f"cartușe pe zi, {zile} zile", CARTUSE / zile))
    randuri.append(("D4b", "cartușe care schimbă consumul cu 1%", CARTUSE // 100))
    return randuri


def decesele_de_la_timisoara():
    """D4c: ce parte din decese poate fi atribuită armatei și ce parte, cel mult, unor atacatori."""
    with open(RADACINA / "date/decese_timisoara_post22.csv", encoding="utf8") as fisier:
        incadrari = Counter(r["incadrare"] for r in csv.DictReader(fisier))
    armata = incadrari["foc_propriu_documentat"] + incadrari["foc_militar_asupra_civililor"]
    necunoscut = incadrari["autor_neidentificat"]
    randuri = []
    for cazuri, total in (
        ("toate cazurile", sum(incadrari.values())),
        ("fără cele trei cazuri cu altă explicație", armata + necunoscut),
    ):
        ale_armatei = margini(armata, necunoscut, total)
        ale_atacatorilor = margini(0, necunoscut, total)
        randuri += [
            ("D4c", f"focul armatei, {cazuri}", armata, *ale_armatei, total),
            ("D4c", f"atacatori, {cazuri}", 0, *ale_atacatorilor, total),
        ]
    return randuri


def d4():
    return termenii_raportului() + decesele_de_la_timisoara()


# Proba funcțiilor


def proba():
    """Verifică funcțiile pe texte și cifre inventate."""
    lista = cuvinte(
        "Ruritania and RURITANIAN people; Rurit-ania, ruritanja. "
        "East Freedonia, east freedonians; Sylvania."
    )
    assert mentiuni(lista, ("ruritania",)) == 2
    assert mentiuni(lista, ("east freedonia",)) == 2
    assert mentiuni(lista, ("borduria",)) == 0
    assert mentiuni_fara_spatii(lista, ("ruritania",)) == 3
    assert dict(cuvinte_apropiate(lista, ("ruritania",))) == {"ruritanja": 1}

    text = (
        "antet\n"
        "DOCUMENT: Document 1.pdf — Unu\nfoo\n"
        "DOCUMENT: Document 10.pdf — Zece\nbar\n"
        "DOCUMENT: Document 13.pdf — Alt\nbaz\n"
    )
    assert "bar" in document(text, 10) and "baz" not in document(text, 10)
    assert "foo" in document(text, 1) and "bar" not in document(text, 1)

    assert iesiri_ale_altora(100, 120, 30) == 50
    assert iesiri_ale_altora(100, 20, 30) == 0
    assert nedovediti(0.5) == 4
    assert nedovediti(0.96) == 0
    assert abs((1 - sansa_minima(10)) ** 10 - 0.05) < 1e-12
    assert nedovediti(sansa_minima(10) + 1e-6) == 9
    assert margini(2, 3, 10) == (20, 50)
    print("[OK] Funcțiile dau valorile de control.")


# Tabelul


def scris(valoare):
    """Valoarea ca text: patru zecimale, cu virgulă, pentru numerele neîntregi; gol pentru None."""
    if valoare is None:
        return ""
    if isinstance(valoare, float):
        return f"{valoare:.4f}".replace(".", ",")
    return str(valoare)


def randuri_scrise(randuri):
    """Rândurile ca texte, completate până la numărul coloanelor."""
    scrise = []
    for rand in randuri:
        texte = [scris(valoare) for valoare in rand]
        scrise.append(texte + [""] * (len(CAMPURI) - len(texte)))
    return scrise


def citeste_tabelul():
    """Rândurile tabelului, fără antet; niciunul, dacă tabelul lipsește."""
    if not TABEL.exists():
        return []
    with open(TABEL, encoding="utf8") as fisier:
        return list(csv.reader(fisier))[1:]


def scrie_tabelul(randuri):
    with open(TABEL, "w", encoding="utf8", newline="") as fisier:
        tabel = csv.writer(fisier, lineterminator="\n")
        tabel.writerow(CAMPURI)
        tabel.writerows(randuri)


def afiseaza(randuri):
    """Câte o linie pentru fiecare rând, numai cu coloanele completate."""
    for control, varianta, *valori in randuri:
        completate = [f"{camp} = {v}" for camp, v in zip(CAMPURI[2:], valori) if v]
        print("  " + " | ".join([control, varianta, *completate]))


def main():
    """Calculează rândurile și le afișează; apoi scrie tabelul sau îl compară cu ele."""
    if "--proba" in sys.argv:
        proba()
        return
    vechi = citeste_tabelul()
    din_stenograma = d1()
    if din_stenograma is None:
        randuri = [r for r in vechi if r[0] == "D1"]
        if not randuri:
            sys.exit(
                "[EROARE] D1: stenograma lipsește din texte_externe/, iar valorile ei nu se află în "
                "date/controale_documentare.csv."
            )
    else:
        randuri = randuri_scrise(din_stenograma)
    randuri += randuri_scrise(d2() + d3() + d4())

    if "--scrie" in sys.argv:
        scrie_tabelul(randuri)
    afiseaza(randuri)
    if "--scrie" not in sys.argv and randuri != vechi:
        print("[EROARE] Rezultatele diferă de date/controale_documentare.csv.")
        sys.exit(1)


if __name__ == "__main__":
    main()
