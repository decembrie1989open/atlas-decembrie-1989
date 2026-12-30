#!/usr/bin/env python3
"""Repetarea testului Ipotezei I pe statistica deceselor publicată de Marin (2010), după date/protocol_repetare_ipoteza1.md.

python3 -B scripturi/repetare_ipoteza1.py                    calculează, din date/decese_marin_2010.csv
python3 -B scripturi/repetare_ipoteza1.py --extrage F.pdf    scrie tabelul din PDF-ul public (cere pdftotext)
python3 -B scripturi/repetare_ipoteza1.py --proba            verifică funcțiile pe date inventate"""

import csv, html, re, subprocess, sys, unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyze_macro_hypotheses as M

R = Path(__file__).resolve().parent.parent
TABEL = R / "date/decese_marin_2010.csv"
ZILE = [str(z) for z in range(17, 32)]
CAMPURI = ["judet", *ZILE, "data_necunoscuta", "total_dec", "dupa_1_ian", "total", "tabelul"]
simplu = lambda s: re.sub(
    r"[^a-z]",
    "",
    "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower(),
)
nr = lambda x, z: f"{x:.{z}f}".replace(".", ",")
VARIANTE = [
    ("23–31 decembrie (principală)", lambda r: suma(r, ZILE[6:]), ()),
    ("22–31 decembrie", lambda r: suma(r, ZILE[5:]), ()),
    ("23–25 decembrie", lambda r: suma(r, ZILE[6:9]), ()),
    ("23–31 decembrie, fără Sibiu și Brașov", lambda r: suma(r, ZILE[6:]), ("sibiu", "brasov")),
    (
        "toate, în afară de 17–21 decembrie",
        lambda r: suma(r, ZILE[5:] + ["data_necunoscuta", "dupa_1_ian"]),
        (),
    ),
]


def suma(r, k):
    return sum(int(r[x] or 0) for x in k)


def cuvinte(pagina):
    """Cuvintele unei pagini, cu poziția lor; tabelul este tipărit de jos în sus, deci coordonatele se rotesc."""
    L = float(re.search(r'height="([\d.]+)"', pagina)[1])
    return [(L - d, a, L - b, c, t) for a, b, c, d, t in W_(pagina)]


def W_(pagina):
    return [
        (float(a), float(b), float(c), float(d), html.unescape(t))
        for a, b, c, d, t in re.findall(
            r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',
            pagina,
        )
    ]


def extrage(pdf, pagini=(12, 13, 14)):
    """Fiecare cifră merge la coloana cu centrul cel mai apropiat; coloanele se iau din antetul fiecărei pagini."""
    X = subprocess.run(
        ["pdftotext", "-bbox", "-f", str(pagini[0]), "-l", str(pagini[-1]), str(pdf), "-"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    return [r for p in X.split("<page ")[1:] for r in randuri(cuvinte(p))]


def completeaza(pdf):
    """Tabelul A, până la totalul general; Clujul și Oltul, absente din el, se iau din tabelele A1 (civili) și A2 (militari)."""
    T = extrage(pdf)
    T = T[: next(i for i, r in enumerate(T) if simplu(r["judet"]).startswith("totalgeneral")) + 1]
    N = {simplu(r["judet"]): r["judet"] for r in judete()}
    S = {
        "bucuresti": "Bucuresti si Ilfov",
        "decedatifara": "Fara judet stabilit",
        "cetatenistraini": "Cetateni straini",
        "totalgeneral": "Total general",
    }
    for r in T:
        r["tabelul"] = "A"
        k = simplu(r["judet"])
        r["judet"] = N.get(k) or next(v for s, v in S.items() if k.startswith(s))
    for lipsa, inainte, pagini in (("Cluj", "constanta", (16, 19)), ("Olt", "prahova", (17, 20))):
        if any(simplu(r["judet"]) == simplu(lipsa) for r in T):
            continue
        S = [
            next(r for r in extrage(pdf, (p,)) if simplu(r["judet"]) == simplu(lipsa))
            for p in pagini
        ]
        i = next(i for i, r in enumerate(T) if simplu(r["judet"]) == inainte)
        T.insert(
            i,
            {
                "judet": lipsa,
                **{k: str(sum(int(r[k] or 0) for r in S) or "") for k in CAMPURI[1:-1]},
                "tabelul": "A1 + A2",
            },
        )
    return T


def randuri(W):
    linie = max(
        ([w for w in W if abs(w[1] - s[1]) < 3 and w[4] in ZILE] for s in W if s[4] == "17"),
        key=len,
    )  # antetul: rândul cu toate zilele
    if len(linie) != 15:
        raise ValueError(f"antet cu {len(linie)} zile")
    C = {w[4]: (w[0] + w[2]) / 2 for w in linie}
    jos = max(w[3] for w in linie)
    N = sorted(
        w for w in W if w[1] > jos - 1 and re.fullmatch(r"\d+\*?|-", w[4]) and w[0] > C["17"] - 8
    )
    dreapta = max((w[0] + w[2]) / 2 for w in N)
    pas = (dreapta - C["31"]) / 4  # ultimele patru coloane, aproximativ egale
    G = []
    for w in sorted(N, key=lambda w: w[1]):
        if G and abs(G[-1][0][1] - w[1]) < 4:
            G[-1].append(w)
        else:
            G.append([w])
    o = []
    for g in G:
        y = sum((w[1] + w[3]) / 2 for w in g) / len(g)
        nume = " ".join(
            w[4]
            for w in sorted(
                (
                    w
                    for w in W
                    if w[2] < C["17"] - 4
                    and not w[4].isdigit()
                    and abs((w[1] + w[3]) / 2 - y) < 9
                    and w[1] > jos - 1
                ),
                key=lambda w: (round(w[1] / 5), w[0]),
            )
        )
        if not nume:
            continue
        d = dict.fromkeys(CAMPURI, "")
        d["judet"] = nume
        rest = []
        for w in sorted(g):
            x = (w[0] + w[2]) / 2
            if x < C["31"] + 7:
                d[min(C, key=lambda k: abs(C[k] - x))] = w[4].strip("*-")
            else:
                rest.append((x, w[4].strip("*-")))
        for x, v in rest:
            k = min(3, max(0, round((x - C["31"]) / pas) - 1))
            d[CAMPURI[16 + k]] = v
        o.append(d)
    return o


def verificari(T):
    """Nepotrivirile dintre sume și totalurile tipărite."""
    e = []
    G = next((r for r in T if simplu(r["judet"]).startswith("totalgeneral")), None)
    J = [r for r in T if r is not G]
    for r in T:
        if suma(r, ZILE + ["data_necunoscuta"]) != int(r["total_dec"] or 0):
            e.append(
                f"{r['judet']}: zilele însumează {suma(r, ZILE + ['data_necunoscuta'])}, total tipărit {r['total_dec'] or 0}"
            )
        if suma(r, ["total_dec", "dupa_1_ian"]) != int(r["total"] or 0):
            e.append(
                f"{r['judet']}: {suma(r, ['total_dec', 'dupa_1_ian'])} decese, total tipărit {r['total'] or 0}"
            )
    for k in CAMPURI[1:-1] if G else []:
        if sum(int(r[k] or 0) for r in J) != int(G[k] or 0):
            e.append(
                f"coloana {k}: suma {sum(int(r[k] or 0) for r in J)}, total tipărit {G[k] or 0}"
            )
    return e


def compara(D, T):
    """Pentru fiecare variantă: ponderea, mediile, cele două valori p și corelațiile cu efectivele."""
    V = {simplu(r["judet"]): r for r in T}
    o = []
    for nume, f, fara in VARIANTE:
        A = [
            (int(d["nod_militar_major"]), int(d["efective_dss_22dec"]), f(V[simplu(d["judet"])]))
            for d in D
            if simplu(d["judet"]) not in fara
        ]
        a = [x[2] for x in A if x[0]]
        b = [x[2] for x in A if not x[0]]
        c = {
            g: (lambda s, m: (M.spearman(s, m), M.perm_corr_p(s, m, M.spearman)))(
                [x[1] for x in A if x[0] == g], [x[2] for x in A if x[0] == g]
            )
            for g in (1, 0)
        }
        o.append(
            (
                nume,
                len(a),
                len(b),
                sum(a),
                sum(b),
                p1(M.perm_test_diff(a, b)),
                p1(M.mann_whitney_p(a, b)),
                c,
            )
        )
    return o


def p4(x):
    return nr(x, 4) if round(x, 4) else "<0,0001"  # ca la testul inițial: patru zecimale


def p1(x):
    return x if isinstance(x, float) else x[-1]


def concluzie(O):
    bun = [a / n > b / m and p < 0.05 and q < 0.05 for _, n, m, a, b, p, q, _ in O]
    return (
        "asocierea se menține"
        if all(bun)
        else "asocierea se menține parțial"
        if bun[0]
        else "asocierea nu se menține"
    )


def judete():
    return [
        r
        for r in csv.DictReader(open(R / "date/dataset_42_judete_1989.csv", encoding="utf8"))
        if simplu(r["judet"]) not in ("bucuresti", "ilfov")
    ]


def scrie(O, T):
    print("REPETAREA TESTULUI IPOTEZEI I PE STATISTICA PUBLICATĂ DE MARIN (2010)")
    e = verificari(T)
    print("Totalurile tipărite:", "corespund sumelor" if not e else "")
    [print("  ", x) for x in e]
    for nume, n, m, a, b, p, q, c in O:
        print(
            f"{nume}: {a} din {a + b} de decese în cele {n} județe cu garnizoane ({nr(100 * a / (a + b), 1)}%); medii {nr(a / n, 2)} și {nr(b / m, 2)}; p_mean = {p4(p)}, p_rank = {p4(q)}"
        )
        print(
            f"   efectivele Securității: ρ = {nr(c[1][0], 3)} (p = {nr(p1(c[1][1]), 4)}) între județele cu garnizoane; ρ = {nr(c[0][0], 3)} (p = {nr(p1(c[0][1]), 4)}) între celelalte"
        )
    print("Concluzia, după regula din protocol:", concluzie(O))


def proba():
    """Județe și cifre inventate: o asociere puternică, apoi una absentă; un total greșit trebuie semnalat."""
    D = [
        {
            "judet": f"Inventat{chr(97 + i)}",
            "nod_militar_major": str(int(i < 9)),
            "efective_dss_22dec": str(50 + i),
        }
        for i in range(20)
    ]

    def tabel(f):
        T = []
        for i, d in enumerate(D):
            r = dict.fromkeys(CAMPURI, "")
            r.update(
                {
                    "judet": d["judet"].upper(),
                    "23": str(f(i)),
                    "total_dec": str(f(i)),
                    "total": str(f(i)),
                }
            )
            T.append(r)
        return T

    global VARIANTE
    v, VARIANTE = VARIANTE, [x[:2] + ((),) for x in VARIANTE]
    try:
        x, y = (
            compara(D, tabel(lambda i: 20 + i if i < 9 else i % 2)),
            compara(D, tabel(lambda i: [3, 4, 5][i % 3])),
        )
    finally:
        VARIANTE = v
    t = tabel(lambda i: 2)
    t[3]["total"] = "5"
    g = [
        *tabel(lambda i: 2)[:3],
        {
            **dict.fromkeys(CAMPURI, ""),
            "judet": "Total general",
            "23": "9",
            "total_dec": "9",
            "total": "9",
        },
    ]
    ok = [
        concluzie(x) == "asocierea se menține",
        concluzie(y) == "asocierea nu se menține",
        len(verificari(t)) == 1,
        not verificari(tabel(lambda i: 2)),
        len(verificari(g)) == 3,
        x[0][3] == sum(20 + i for i in range(9)),
    ]
    print("Proba pe date inventate:", "corectă" if all(ok) else f"GREȘITĂ {ok}")
    return 0 if all(ok) else 1


def main():
    if "--proba" in sys.argv:
        return proba()
    if "--extrage" in sys.argv:
        T = completeaza(sys.argv[sys.argv.index("--extrage") + 1])
        with open(TABEL, "w", encoding="utf8", newline="") as h:
            w = csv.DictWriter(h, CAMPURI, lineterminator="\n")
            w.writeheader()
            w.writerows(T)
        print(f"Scris: {TABEL.relative_to(R)}, {len(T)} rânduri")
        [print("  ", x) for x in verificari(T)]
        return 0
    if not TABEL.exists():
        print("date/decese_marin_2010.csv nu există încă; vezi protocolul")
        return 0
    T = list(csv.DictReader(open(TABEL, encoding="utf8")))
    scrie(compara(judete(), T), T)
    return 0


if __name__ == "__main__":
    sys.exit(main())
