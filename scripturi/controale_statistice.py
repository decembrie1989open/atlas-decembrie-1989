#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controalele capitolelor 9, 10, 11, 15 și 17, după date/protocol_controale_statistice.md.

  python3 scripturi/controale_statistice.py           refă calculele și le compară cu date/controale_statistice.csv
  python3 scripturi/controale_statistice.py --scrie   scrie date/controale_statistice.csv
  python3 scripturi/controale_statistice.py --citeste arată totalurile care trebuie citite la S4
  python3 scripturi/controale_statistice.py --proba   verifică funcțiile pe date inventate

Fără texte_externe/, rechizitoriul din 2022 lipsește de la S4; valorile lui sunt citite din tabel."""

import csv, math, random, re, statistics as st, sys, unicodedata
from itertools import combinations, permutations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import teste_v4 as T

R = Path(__file__).resolve().parent.parent
TABEL = R / "date/controale_statistice.csv"
CITITE = R / "date/totaluri_citite.csv"
TV4 = str(R / "date/teste_v4")
CAMPURI = ("control", "varianta", "n", "valoare", "p", "minim", "maxim", "numar", "din")
VICTIME = "morti|mort|decedati|decedate|decedat|decese|ucisi|ucise|ucis|victime|raniti|ranite|retinuti|retinute|arestati|arestate|suspecti"
ANUNT = r"\b(?:din|dintre) care\b|\b(?:din|dintre) acestia\b|\bdin total\b|\brespectiv\b|\bastfel\b"
DOCUMENTE = [
    (
        "Raportul Senatului",
        [
            f"OFF-1994-comisia-senatoriala-part{x}"
            for x in (
                "1",
                "2-media",
                "3-timisoara",
                "4-bucuresti",
                "5-cluj",
                "6-sibiu",
                "7-national",
                "8-extern",
            )
        ],
    ),
    ("Opiniile separate", ["OFF-1994-comisia-senatoriala-opinii-separate"]),
    ("Rechizitoriul din 2019, extras", ["OFF-2019-parchet-militar-rechizitoriu"]),
    ("Rechizitoriul din 2022", ["OFF-2022-parchet-militar-rechizitoriu"]),
]
nr = (
    lambda x, z=4: ""
    if x is None
    else (f"{x:.{z}f}".replace(".", ",") if isinstance(x, float) else str(x))
)


# S1 ---------------------------------------------------------------------------------------------------------
def scor(C, oras):
    m = [
        st.median(v)
        for k in (1, 2, 3)
        if (v := [int(r[f"c{k}"]) for r in C if r["oras"] == oras and r[f"c{k}"] != "NC"])
    ]
    return st.fmean(m) if len(m) >= 2 else None


def prag(n):
    """Cea mai mică valoare |rho| cu p bilateral < 0,05 la n observații fără ranguri egale."""
    a = list(range(1, n + 1))
    den = n * (n * n - 1) / 6
    if n <= 8:
        V = [abs(1 - sum((x - y) ** 2 for x, y in zip(a, p)) / den) for p in permutations(a)]
    else:
        g = random.Random(T.SEED)
        y = a[:]
        V = []
        for _ in range(T.REPETARI):
            g.shuffle(y)
            V.append(abs(1 - sum((x - z) ** 2 for x, z in zip(a, y)) / den))
    V.sort(reverse=True)
    bun = None
    for v in sorted(set(round(x, 9) for x in V), reverse=True):
        if sum(x >= v - 1e-9 for x in V) / len(V) < 0.05:
            bun = v
        else:
            break
    return bun


def s1():
    C = T.citeste(TV4, "t1_coduri.csv")
    B = {r["oras"]: r for r in T.citeste(TV4, "t1_bilant.csv")}
    P = [o for o in B if B[o]["tip"] == "principal" and B[o]["principal"] not in ("", "NA")]
    o = []

    def perechi(coduri, orase=P):
        return [
            (s, float(B[x]["principal"]), x) for x in orase if (s := scor(coduri, x)) is not None
        ]

    for k in (1, 2):
        for g in combinations("ABC", k):
            q = perechi([r for r in C if r["codificator"] in g])
            r, p = T.permutare([x[0] for x in q], [x[1] for x in q])
            o.append(
                (
                    "S1a",
                    "codificatorul " + g[0] if k == 1 else "codificatorii " + " și ".join(g),
                    len(q),
                    r,
                    p,
                )
            )
    o += [
        ("S1b", f"cea mai mică corelație semnificativă, {n} orașe", n, prag(n))
        for n in (6, 8, 10, 12)
    ]
    toti = []  # scorul principal: cel puțin două coduri pentru fiecare condiție, ca la T1
    for x in P:
        if (s := T.scor(C, x)) is not None:
            toti.append((s, float(B[x]["principal"]), x))
    ner = perechi([r for r in C if r["recunoscut"] == "nu"])
    rn = T.spearman([x[0] for x in ner], [x[1] for x in ner])
    sase = {x[2] for x in ner}
    q = [x for x in toti if x[2] in sase]
    V = [T.spearman([x[0] for x in g], [x[1] for x in g]) for g in combinations(toti, len(ner))]
    V = [v for v in V if v is not None]
    o += [
        ("S1c", "orașele nerecunoscute, codurile celor care nu le-au recunoscut", len(ner), rn),
        (
            "S1c",
            "aceleași orașe, toate codurile",
            len(q),
            T.spearman([x[0] for x in q], [x[1] for x in q]),
        ),
        (
            "S1c",
            f"grupe de {len(ner)} orașe cu o corelație cel puțin la fel de slabă",
            len(toti),
            st.median(V),
            None,
            min(V),
            max(V),
            sum(v >= rn - 1e-9 for v in V),
            len(V),
        ),
    ]
    return o


# S2 ---------------------------------------------------------------------------------------------------------
def tabel2():
    E = T.citeste(TV4, "t2_episoade.csv")
    ac = lambda r: r["verificare_a"] if r["verificare_a"] == r["verificare_b"] else "NC"
    return [
        sum(ac(r) == v and r["foc"] == f for r in E)
        for v in ("da", "nu", "NC")
        for f in ("da", "nu")
    ]


def pana_la(f, maxim=5000):
    """Primul k pentru care p >= 0,05 și p de acolo."""
    for k in range(maxim + 1):
        t = f(k)
        if min(t) < 0:
            return None, None
        if (p := T.fisher(*t)) >= 0.05:
            return k, p
    return None, None


def sens(a, b, c, d):
    return (c * (a + b) > a * (c + d)) - (
        c * (a + b) < a * (c + d)
    )  # +1: focul este mai frecvent fără verificare


def s2(t=None):
    a, b, c, d, x, y = t or tabel2()
    o = [("S2", "tabelul de bază", a + b + c + d, None, T.fisher(a, b, c, d))]
    for nume, f in (
        ("S2a", lambda k: (a, b, c, d + k)),
        ("S2b", lambda k: (a, b, c - k, d)),
        ("S2b", lambda k: (a + k, b, c - k, d)),
    ):
        k, p = pana_la(f)
        o.append(
            (
                nume,
                {"S2a": "întâlniri fără foc nemenționate"}.get(nume)
                or (
                    "episoade scoase"
                    if len(o) == 2
                    else "episoade trecute la „verificare posibilă”"
                ),
                None,
                None,
                p,
                None,
                None,
                k,
            )
        )
    for nume, u, v in (
        ("împărțire egală", x // 2, y // 2),
        ("cea mai favorabilă ipotezei", x, 0),
        ("cea mai nefavorabilă ipotezei", 0, y),
    ):
        q = (a + x - u, b + y - v, c + u, d + v)
        o.append(("S2c", nume, sum(q), float(sens(*q)), T.fisher(*q)))
    G = [(a + x - u, b + y - v, c + u, d + v) for u in range(x + 1) for v in range(y + 1)]
    o.append(
        (
            "S2c",
            "împărțiri cu același sens și p < 0,05",
            None,
            None,
            None,
            None,
            None,
            sum(sens(*q) > 0 and T.fisher(*q) < 0.05 for q in G),
            len(G),
        )
    )
    o.append(
        (
            "S2c",
            "împărțiri cu sens opus și p < 0,05",
            None,
            None,
            None,
            None,
            None,
            sum(sens(*q) < 0 and T.fisher(*q) < 0.05 for q in G),
            len(G),
        )
    )
    return o


# S3 ---------------------------------------------------------------------------------------------------------
def margini(propriu, necunoscut, total):
    return propriu / (total - necunoscut), propriu / total, (propriu + necunoscut) / total


def s3():
    D = list(csv.DictReader(open(R / "date/decese_ordonanta_2015_agregat.csv", encoding="utf8")))
    o = []
    for z in ("București", "Ilfov", "provincie"):
        L = [r for r in D if r["zona"] == z]
        tot = sum(int(r["decese"]) for r in L)
        nec = sum(int(r["decese"]) for r in L if r["autor_sau_unitate_indicate"] == "nu")
        for nume, cat in (
            ("foc propriu", "foc_propriu_documentat"),
            ("foc asupra civililor", "foc_militar_asupra_civililor"),
        ):
            k = sum(
                int(r["decese"])
                for r in L
                if r["imprejurare"] == cat and r["autor_sau_unitate_indicate"] == "da"
            )
            v, mi, ma = margini(k, nec, tot)
            o.append(("S3", f"{z}: {nume}", tot, 100 * v, None, 100 * mi, 100 * ma, k, tot - nec))
    return o


# S4 ---------------------------------------------------------------------------------------------------------
def simplu(s):
    return "".join(
        c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn"
    ).lower()


NUMAR = re.compile(r"(?<![\w.,:/-])(\d{1,3}(?:\.\d{3})+|\d{1,6})(?![\w%]|[.,:/-]\d|\s*%)")
INAINTE = re.compile(
    r"(?:\bu\.? ?m\.?|\bnr\.?|\bart\.?|\bp\.|\bpag\.?|\bora|\borele|\borei|\bvol\.?|\bfila|\bf\.|\bdosar\w*|\bpct\.?|\blit\.?|§)\s*$"
)
LUNI = r"\s*(?:ianuarie|februarie|martie|aprilie|mai|iunie|iulie|august|septembrie|octombrie|noiembrie|decembrie)\b"


def numere(t):
    """Numerele întregi, fără ani, date, ore, unități, pagini și dosare: (poziția, cuvântul, valoarea)."""
    o = []
    w = 0
    u = 0
    for m in NUMAR.finditer(t):
        w += len(t[u : m.start()].split())
        u = m.start()
        v = int(m.group(1).replace(".", ""))
        if (
            (1900 <= v <= 2025 and "." not in m.group(1))
            or INAINTE.search(t[max(0, m.start() - 12) : m.start()])
            or re.match(LUNI, t[m.end() :])
        ):
            continue
        o.append((m.start(), w, v))
    return o


def exact(L, tinta, maxim=8):
    """Suma primelor două până la opt componente este egală cu ținta?"""
    return any(sum(L[:k]) == tinta for k in range(2, min(len(L), maxim) + 1))


def cuvinte(t, a, n):
    """Capătul (poziția) celor n cuvinte care urmează după poziția a; n negativ: începutul celor dinainte."""
    if n < 0:
        m = re.search(rf"(?:\S+\s+){{0,{-n}}}$", t[max(0, a - 200) : a])
        return a - len(m.group(0))
    m = re.match(rf"\s*(?:\S+\s+){{0,{n}}}", t[a : a + 1200])
    return a + len(m.group(0))


def totaluri(t):
    """(exacte, potriviri întâmplătoare, de citit) într-un text fără diacritice."""
    P = numere(t)
    ex = []
    citit = []
    gres = 0
    for poz, _, v in P:
        if v < 20:
            continue
        dupa = poz + len(re.match(r"[\d.]*\d", t[poz:]).group(0))
        if not re.search(
            rf"\b(?:{VICTIME})\b",
            t[cuvinte(t, poz, -8) : poz] + " | " + t[dupa : cuvinte(t, dupa, 8)],
        ):
            continue
        a = re.search(ANUNT, t[dupa : cuvinte(t, dupa, 12)])
        if not a:
            continue
        b = dupa + a.end()
        c = cuvinte(t, b, 60)
        L = [q[2] for q in P if b <= q[0] < c]
        if len(L) < 2:
            continue
        (ex if exact(L, v) else citit).append((poz, v))
        gres += sum(exact(L, v + d) for d in (-2, -1, 1, 2))
    return ex, gres / 4, citit


def text(doc):
    for d in ("texte", "texte_externe"):
        if (c := R / d / f"{doc}.txt").exists():
            return c.read_text(encoding="utf8", errors="replace")


def s4(arata=False):
    H = (
        {
            (r["document"], r["linia"], r["total"]): r["incadrare"]
            for r in csv.DictReader(open(CITITE, encoding="utf8"))
        }
        if CITITE.exists()
        else {}
    )
    o = []
    for nume, docs in DOCUMENTE:
        if any(text(d) is None for d in docs):
            o.append(None)
            continue
        ex = gr = 0
        C = []
        for d in docs:
            brut = text(d)
            t = simplu(brut)
            e, g, c = totaluri(t)
            ex += len(e)
            gr += g
            for poz, v in c:
                C.append((d, str(t.count("\n", 0, poz) + 1), str(v)))
                if arata:
                    print(
                        f"\n## {d} | L{C[-1][1]} | {v}\n   "
                        + " ".join(t[max(0, poz - 60) : poz + 420].split())
                    )
        k = [H.get(x) for x in C]
        o += [
            ("S4", f"{nume}: totaluri exacte", None, None, None, None, None, ex),
            ("S4", f"{nume}: potriviri întâmplătoare, în medie", None, float(gr)),
            ("S4", f"{nume}: citite", None, None, None, None, None, len(C)),
        ] + [
            ("S4", f"{nume}: {i}", None, None, None, None, None, k.count(i), len(C))
            for i in ("neconcordanță", "exact la lectură", "listă parțială", "citire greșită")
        ]
        if None in k and not arata:
            print("  [!] totaluri necitite:", [x for x, y in zip(C, k) if y is None][:5])
    return o


# S5 ---------------------------------------------------------------------------------------------------------
def binom(k, n, q, r=0.0):
    """p bilateral exact; r = corelația dintre orașe (r = 0: binomial; altfel beta-binomial)."""
    if r == 0:
        P = [math.comb(n, i) * q**i * (1 - q) ** (n - i) for i in range(n + 1)]
    else:
        a, b = q * (1 - r) / r, (1 - q) * (1 - r) / r
        B = lambda x, y: math.lgamma(x) + math.lgamma(y) - math.lgamma(x + y)
        P = [math.comb(n, i) * math.exp(B(i + a, n - i + b) - B(a, b)) for i in range(n + 1)]
    return sum(x for x in P if x <= P[k] * (1 + 1e-9))


def intuneric(capat, start=12 + 8 / 60, apus=16.75, rasarit=7 + 50 / 60):
    """Ponderea orelor de întuneric între start și capat (ore de la miezul nopții de 21 spre 22 decembrie)."""
    n = sum(
        max(0, min(capat, 24 * z + 24 + rasarit) - max(start, 24 * z + apus)) for z in range(-1, 5)
    )
    return n / (capat - start)


def s5():
    O = (
        ("14 orașe, Buzăul seara", 13, 14),
        ("14 orașe, Buzăul la prânz", 12, 14),
        ("13 orașe datate", 12, 13),
        ("11 orașe cu oră consemnată", 10, 11),
    )
    Q = (
        ("o zi întreagă", 15.08 / 24),
        ("până la Brăila", intuneric(41)),
        ("până la miezul nopții următoare", intuneric(48)),
        ("până la Caransebeș", intuneric(70)),
    )
    o = [("S5a", f"{a}; {b}", n, q, binom(k, n, q)) for a, k, n in O for b, q in Q]
    V = [x[4] for x in o]
    o.append(
        (
            "S5a",
            "combinații cu p < 0,05",
            None,
            None,
            None,
            min(V),
            max(V),
            sum(v < 0.05 for v in V),
            len(V),
        )
    )
    r = next(i / 100 for i in range(100) if binom(13, 14, 15.08 / 24, i / 100) >= 0.05)
    return o + [
        ("S5b", "corelația dintre orașe de la care p ≥ 0,05", 14, r, binom(13, 14, 15.08 / 24, r))
    ]


# -------------------------------------------------------------------------------------------------------------
def rand(x):
    x = tuple(x) + (None,) * (len(CAMPURI) - len(x))
    return [x[0], x[1]] + [nr(v) for v in x[2:]]


def proba():
    assert abs(prag(6) - 0.885714286) < 1e-6  # tabelele Spearman: n = 6, 0,886
    assert s2((0, 10, 10, 0, 0, 0))[0][4] < 0.001 and pana_la(lambda k: (0, 10, 10, k))[0] > 10
    assert (
        pana_la(lambda k: (5, 5, 5, 5 + k))[0] == 0
        and sens(1, 9, 9, 1) == 1
        and sens(9, 1, 1, 9) == -1
    )
    assert tuple(round(x, 2) for x in margini(2, 90, 100)) == (0.2, 0.02, 0.92)
    t = simplu(
        "Au fost 30 de răniți, dintre care 10 militari și 20 de civili. În 1989, la U.M. 01234, la 22 decembrie, 45% nu.\n\nTotal: 50 de morți, dintre care 20 de militari și 25 de civili. Alte 90 de mașini, dintre care 40 roșii și 50 albe."
    )
    e, g, c = totaluri(t)
    assert (
        [v for _, v in e] == [30]
        and [v for _, v in c][:1] == [50]
        and 90 not in [v for _, v in c]
        and g == 0
    ), (e, g, c)
    assert exact([10, 5, 5], 20) and not exact([10, 5, 5], 10) and not exact([20], 20)
    assert [
        p[2]
        for p in numere(
            simplu(
                "1.104 morți, 3.352 de răniți; p. 12 persoane; ora 14 militari; 5 decembrie, 7 militari"
            )
        )
    ] == [1104, 3352, 7]
    assert (
        abs(binom(13, 14, 15.08 / 24) - 0.0237) < 5e-5
        and abs(binom(5, 10, 0.5) - 1) < 1e-9
        and binom(10, 10, 0.5, 0.9) > binom(10, 10, 0.5)
    )
    assert (
        abs(intuneric(24 + 12 + 8 / 60) - (24 - 16.75 + 7 + 50 / 60) / 24) < 1e-9
        and intuneric(16) == 0
    )
    print("[OK] Funcțiile dau valorile de control.")


def main():
    if "--proba" in sys.argv:
        return proba()
    if "--citeste" in sys.argv:
        return s4(True)
    vechi = list(csv.reader(open(TABEL, encoding="utf8")))[1:] if TABEL.exists() else []
    D = s4()
    nou = [rand(x) for f in (s1, s2, s3) for x in f()] + [rand(x) for x in D if x]
    if None in D:
        nou += [r for r in vechi if r[0] == "S4" and r[1].startswith(DOCUMENTE[-1][0])]
    nou += [rand(x) for x in s5()]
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
        print("[EROARE] Rezultatele diferă de date/controale_statistice.csv.")
        sys.exit(1)


if __name__ == "__main__":
    main()
