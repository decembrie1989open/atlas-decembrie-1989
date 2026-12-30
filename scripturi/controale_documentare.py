#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controalele capitolelor 16 și 18, după date/protocol_controale_documentare.md.

  python3 scripturi/controale_documentare.py           refă calculele și le compară cu date/controale_documentare.csv
  python3 scripturi/controale_documentare.py --scrie   scrie date/controale_documentare.csv
  python3 scripturi/controale_documentare.py --proba   verifică funcțiile pe texte și cifre inventate

Fără texte_externe/, D1 nu se poate reface; valorile lui sunt citite din tabel."""

import csv, re, statistics as st, sys, unicodedata
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from controale_text import distanta

R = Path(__file__).resolve().parent.parent
TABEL = R / "date/controale_documentare.csv"
MALTA = R / "texte_externe/ARH-1989-nsarchive-malta-summit.txt"
CAMPURI = ("control", "varianta", "valoare", "minim", "maxim", "din")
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
FLUX = {"22–30 decembrie": (12589, 14081), "decembrie": (69022, 72875)}
RAMASI = (10000, 20000, 25000, 40000)
CARTUSE, ZILE, MORTI = 12600000, (6, 9), (853, 857, 862)
nr = (
    lambda x: ""
    if x is None
    else (f"{x:.4f}".replace(".", ",") if isinstance(x, float) else str(x))
)


def cuvinte(text):
    t = unicodedata.normalize("NFKD", text.lower())
    return re.findall(r"[a-z0-9]+", "".join(c for c in t if not unicodedata.combining(c)))


def mentiuni(w, radacini):
    """Câte cuvinte încep cu una dintre rădăcini; o rădăcină din mai multe cuvinte se caută ca șir de cuvinte."""
    t = " " + " ".join(w)
    return sum(len(re.findall(" " + re.escape(r), t)) for r in radacini)


def ascunse(w, radacini):
    """(mențiuni în textul fără spații, cuvinte apropiate care nu încep cu nicio rădăcină)."""
    s = "".join(w)
    a = Counter(
        x
        for x in w
        if len(x) >= 6
        and not x.startswith(tuple(radacini))
        and any(distanta(x, r) <= 2 for r in radacini)
    )
    return sum(s.count(r) for r in radacini), a


def document(text, n):
    """Partea fișierului care începe cu „DOCUMENT: Document n.pdf” și se termină la documentul următor."""
    p = re.split(r"(?m)^(?==*\n?DOCUMENT: )", text)
    p = [x for x in p if f"DOCUMENT: Document {n}.pdf" in x[:200]]
    assert len(p) == 1, len(p)
    return p[0]


def intrati_inainte(intrari, iesiri, ramasi):
    return max(0, iesiri - intrari + ramasi)


def nedovediti(d, prag=0.05):
    """Cel mai mare n pentru care (1 − d)^n >= prag."""
    n = 0
    while (1 - d) ** (n + 1) >= prag:
        n += 1
    return n


def sansa(n, prag=0.05):
    return 1 - prag ** (1 / n)


def margini(sigur, necunoscut, total):
    return 100 * sigur / total, 100 * (sigur + necunoscut) / total


# Controalele -----------------------------------------------------------------------------------------------------------------
def d1():
    if not MALTA.exists():
        return None
    w = cuvinte(document(MALTA.read_text(encoding="utf8"), 10))
    n = mentiuni(w, ROMANIA)
    s, a = ascunse(w, ROMANIA)
    A = {k: mentiuni(w, v) for k, v in ALIATE.items()}
    o = [
        ("D1", "cuvinte în stenogramă", len(w)),
        ("D1", "România: mențiuni", n),
        ("D1", "România: mențiuni în textul fără spații", s),
        ("D1", "România: cuvinte apropiate", sum(a.values())),
    ]
    o += [("D1", f"cuvânt apropiat: {k}", v) for k, v in sorted(a.items())]
    o += [
        ("D1", f"{k}: mențiuni", v)
        for k, v in {**A, **{k: mentiuni(w, v) for k, v in SUBIECTE.items()}}.items()
    ]
    return o + [("D1", "mediana celor cinci state aliate", float(st.median(A.values())))]


def d2():
    o = [("D2", f"{k}: ieșiri minus intrări", e - i, None, None, i) for k, (i, e) in FLUX.items()]
    i, e = FLUX["decembrie"]
    for x in RAMASI:
        k = intrati_inainte(i, e, x)
        o += [
            ("D2", f"{x} de persoane rămase: ieșiri ale altor persoane", k, None, None, e),
            ("D2", f"{x} de persoane rămase: procent din intrări", 100 * k / i),
        ]
    return o


def d3():
    return [
        ("D3", f"șansa de {round(100 * d)}%: cel mult atâția atacatori nedovediți", nedovediti(d))
        for d in (0.5, 0.2, 0.1, 0.05, 0.01)
    ] + [
        ("D3", f"{n} de atacatori: șansa minimă, în procente", 100 * sansa(n))
        for n in (10, 50, 100)
    ]


def d4():
    o = (
        [("D4a", f"cartușe la un deces, {m} de morți", CARTUSE / m) for m in MORTI]
        + [("D4a", f"cartușe pe zi, {z} zile", CARTUSE / z) for z in ZILE]
        + [("D4b", "cartușe care schimbă consumul cu 1%", CARTUSE // 100)]
    )
    with open(R / "date/decese_timisoara_post22.csv", encoding="utf8") as f:
        C = Counter(r["incadrare"] for r in csv.DictReader(f))
    propriu, civili, necunoscut, total = (
        C["foc_propriu_documentat"],
        C["foc_militar_asupra_civililor"],
        C["autor_neidentificat"],
        sum(C.values()),
    )
    for et, t in (
        ("toate cazurile", total),
        ("fără cele trei cazuri cu altă explicație", propriu + civili + necunoscut),
    ):
        o += [
            (
                "D4c",
                f"focul armatei, {et}",
                propriu + civili,
                *margini(propriu + civili, necunoscut, t),
                t,
            ),
            ("D4c", f"atacatori, {et}", 0, *margini(0, necunoscut, t), t),
        ]
    return o


def proba():
    w = cuvinte(
        "Ruritania and RURITANIAN people; Rurit-ania, ruritanja. East Freedonia, east freedonians; Sylvania."
    )
    assert (
        mentiuni(w, ("ruritania",)) == 2
        and mentiuni(w, ("east freedonia",)) == 2
        and mentiuni(w, ("borduria",)) == 0
    )
    s, a = ascunse(w, ("ruritania",))
    assert s == 3 and dict(a) == {"ruritanja": 1}, (s, a)
    t = "antet\nDOCUMENT: Document 1.pdf — Unu\nfoo\nDOCUMENT: Document 10.pdf — Zece\nbar\nDOCUMENT: Document 13.pdf — Alt\nbaz\n"
    assert (
        "bar" in document(t, 10)
        and "baz" not in document(t, 10)
        and "foo" in document(t, 1)
        and "bar" not in document(t, 1)
    )
    assert intrati_inainte(100, 120, 30) == 50 and intrati_inainte(100, 20, 30) == 0
    assert (
        nedovediti(0.5) == 4
        and nedovediti(0.96) == 0
        and abs((1 - sansa(10)) ** 10 - 0.05) < 1e-12
        and nedovediti(sansa(10) + 1e-6) == 9
    )
    assert margini(2, 3, 10) == (20, 50)
    print("[OK] Funcțiile dau valorile de control.")


def main():
    if "--proba" in sys.argv:
        return proba()
    vechi = list(csv.reader(open(TABEL, encoding="utf8")))[1:] if TABEL.exists() else []
    r1 = d1()
    nou = (
        [r for r in vechi if r[0] == "D1"]
        if r1 is None
        else [[nr(x) for x in r] + [""] * (len(CAMPURI) - len(r)) for r in r1]
    )
    nou += [[nr(x) for x in r] + [""] * (len(CAMPURI) - len(r)) for f in (d2, d3, d4) for r in f()]
    if "--scrie" in sys.argv:
        with open(TABEL, "w", encoding="utf8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(CAMPURI)
            w.writerows(nou)
    for r in nou:
        print(
            "  "
            + " | ".join(
                f"{c} = {v}" if i > 1 else v for i, (c, v) in enumerate(zip(CAMPURI, r)) if v
            )
        )
    if "--scrie" not in sys.argv and nou != vechi:
        print("[EROARE] Rezultatele diferă de date/controale_documentare.csv.")
        sys.exit(1)


if __name__ == "__main__":
    main()
