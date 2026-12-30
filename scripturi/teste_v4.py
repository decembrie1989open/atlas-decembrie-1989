#!/usr/bin/env python3
"""Testele T1-T3 din date/protocol_teste_v4.md. Numai biblioteca standard; seed = 42.
Folosire: python3 -B scripturi/teste_v4.py DIR   (DIR conține fișierele CSV de mai jos)
  t1_coduri.csv : codificator,oras,c1,c2,c3,c4,ant1,ant2,ant3,ant4,recunoscut,stia_bilantul   (coduri 0/1/2/NC; ant = da/nu/neclar)
  t1_bilant.csv : oras,tip,minim,maxim,principal,populatie                      (tip = principal/secundar)
  t2_episoade.csv : id,oras,verificare_a,verificare_b,alarma,foc,discutabil,scurt,indiciu   (da/nu/NC)
  t3_coduri.csv : caz,cod_1,cod_2
  python3 -B scripturi/teste_v4.py --proba   verifică funcțiile pe valori cunoscute"""

import csv, re, sys, random, math, statistics as st
from itertools import combinations

N, SEED = 20000, 42


def rang(x):
    s = sorted(range(len(x)), key=lambda i: x[i])
    r = [0] * len(x)
    i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and x[s[j + 1]] == x[s[i]]:
            j += 1
        for k in range(i, j + 1):
            r[s[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def pearson(a, b):
    ma, mb = st.fmean(a), st.fmean(b)
    sa = sum((x - ma) ** 2 for x in a)
    sb = sum((y - mb) ** 2 for y in b)
    return (
        None
        if sa == 0 or sb == 0
        else sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(sa * sb)
    )


def spearman(a, b):
    return pearson(rang(a), rang(b))


def perm(a, b, f=spearman):
    o = f(a, b)
    if o is None:
        return None, None
    g = random.Random(SEED)
    y = list(b)
    c = 0
    for _ in range(N):
        g.shuffle(y)
        c += abs(f(a, y)) >= abs(o) - 1e-12
    return o, (c + 1) / (N + 1)


def partial(a, b, z):
    r, s, t = spearman(a, b), spearman(a, z), spearman(b, z)
    return (
        None
        if None in (r, s, t) or abs(s) == 1 or abs(t) == 1
        else (r - s * t) / math.sqrt((1 - s * s) * (1 - t * t))
    )


def alfa(unit):
    """Krippendorff, distanță ordinală; unit = liste de coduri numerice, fără NC."""
    unit = [u for u in unit if len(u) > 1]
    v = sorted({x for u in unit for x in u})
    if len(v) < 2:
        return None
    o = {(a, b): 0.0 for a in v for b in v}
    for u in unit:
        for i, a in enumerate(u):
            for j, b in enumerate(u):
                if i != j:
                    o[a, b] += 1 / (len(u) - 1)
    n = {a: sum(o[a, b] for b in v) for a in v}
    T = sum(n.values())
    d = lambda a, b: (sum(n[g] for g in v if min(a, b) <= g <= max(a, b)) - (n[a] + n[b]) / 2) ** 2
    De = sum(n[a] * n[b] * d(a, b) for a in v for b in v) / (T - 1)
    return None if De == 0 else 1 - sum(o[a, b] * d(a, b) for a in v for b in v) / De


def fisher(a, b, c, d):
    r, k, n = a + b, a + c, a + b + c + d
    p = lambda x: math.comb(k, x) * math.comb(n - k, r - x) / math.comb(n, r)
    q = p(a)
    return sum(p(x) for x in range(max(0, r + k - n), min(r, k) + 1) if p(x) <= q * (1 + 1e-9))


def kappa(x, y):
    n = len(x)
    po = sum(a == b for a, b in zip(x, y)) / n
    pe = sum((x.count(c) / n) * (y.count(c) / n) for c in set(x) | set(y))
    return None if pe == 1 else (po - pe) / (1 - pe)


def holm(p):
    o = sorted(p, key=p.get)
    m = 0
    r = {}
    for i, k in enumerate(o):
        m = max(m, min(1, (len(o) - i) * p[k]))
        r[k] = m
    return r


f3 = lambda x: "—" if x is None else f"{x:.3f}".replace(".", ",")
f4 = lambda x: "—" if x is None else f"{x:.4f}".replace(".", ",")


def citeste(d, n):
    return list(csv.DictReader(open(f"{d}/{n}", encoding="utf8")))


def scor(C, o, ant=False, conds=(1, 2, 3)):
    m = []
    for k in conds:
        v = [
            int(r[f"c{k}"])
            for r in C
            if r["oras"] == o
            and r[f"c{k}"] in ("0", "1", "2")
            and (not ant or r[f"ant{k}"] == "da")
        ]
        if len(v) >= 2:
            m.append(st.median(v))
    return st.fmean(m) if len(m) >= 2 else None


def t1(d):
    C = citeste(d, "t1_coduri.csv")
    B = {r["oras"]: r for r in citeste(d, "t1_bilant.csv")}
    P = [o for o in B if B[o]["tip"] == "principal"]
    print(
        "T1. Condițiile locale și numărul morților\n  Fiabilitate (alfa Krippendorff ordinal; prag 0,667)"
    )
    for k in range(1, 5):
        U = [
            [int(r[f"c{k}"]) for r in C if r["oras"] == o and r[f"c{k}"] in ("0", "1", "2")]
            for o in P
        ]
        print(
            f"    C{k}: {f3(alfa(U))}; coduri NC: {sum(r[f'c{k}'] == 'NC' for r in C if r['oras'] in P)} din {sum(r['oras'] in P for r in C)}"
        )

    def run(nume, S, col="principal", ant=False, fn=spearman):
        q = [(scor(C, o, ant), float(B[o][col]), o) for o in S if B[o][col] not in ("", "NA")]
        q = [x for x in q if x[0] is not None]
        r, p = perm([x[0] for x in q], [x[1] for x in q]) if len(q) >= 6 else (None, None)
        print(f"    {nume}: N = {len(q)}; rho = {f3(r)}; p = {f4(p)}")
        return r, p, q

    r, p, q = run("PRINCIPAL", P)
    print("  Sensibilitate")
    run("fără Sibiu și Brașov", [o for o in P if o not in ("Sibiu", "Brașov")])
    run("bilanț minim", P, "minim")
    run("bilanț maxim", P, "maxim")
    run("numai coduri anterioare primului foc", P, ant=True)
    rec = {r["oras"] for r in C if r["recunoscut"] == "da"}
    run(f"fără orașele recunoscute ({len(rec & set(P))})", [o for o in P if o not in rec])
    run("cu Galați și Prahova", list(B))
    L = [spearman([x[0] for x in q if x[2] != o], [x[1] for x in q if x[2] != o]) for _, _, o in q]
    L = [x for x in L if x is not None]
    if L:
        print(f"    eliminarea pe rând a câte unui oraș: rho între {f3(min(L))} și {f3(max(L))}")
    z = [
        (a, b, float(B[o]["populatie"]))
        for a, b, o in q
        if B[o].get("populatie") not in (None, "", "NA")
    ]
    if len(z) >= 6:
        print(
            f"    corelație parțială, control pentru populație: N = {len(z)}; rho = {f3(partial(*map(list, zip(*z))))}"
        )
    c4 = [
        (st.median(v), float(B[o]["principal"]))
        for o in P
        if B[o]["principal"] not in ("", "NA")
        and len(v := [int(r["c4"]) for r in C if r["oras"] == o and r["c4"] in ("0", "1", "2")])
        >= 2
    ]
    if len(c4) >= 6:
        print(
            f"    C4, separat (dependentă în parte de rezultat): N = {len(c4)}; rho = {f3(spearman(*map(list, zip(*c4))))}"
        )
    return p


def localitate(r):
    return re.sub(r" \((la dus|la întors)\)$", "", r["oras"])  # două episoade din același loc


def t2(d):
    E = citeste(d, "t2_episoade.csv")
    a = [r["verificare_a"] for r in E]
    b = [r["verificare_b"] for r in E]
    print(
        f"\nT2. Posibilitatea verificării și deschiderea focului\n  Episoade: {len(E)}; kappa între codificatori: {f3(kappa(a, b))}"
    )

    def run(nume, R, g):
        t = [
            [sum(g(r) == x and r["foc"] == y for r in R) for y in ("da", "nu")]
            for x in ("da", "nu")
        ]
        (p1, q1), (p2, q2) = t
        n = p1 + q1 + p2 + q2
        m = min(p1 + q1, p2 + q2, p1 + p2, q1 + q2)
        OR = ((p1 + 0.5) * (q2 + 0.5)) / ((q1 + 0.5) * (p2 + 0.5))
        ok = n >= 10 and m >= 3
        p = fisher(p1, q1, p2, q2) if ok else None
        print(
            f"    {nume}: da → foc {p1}, fără foc {q1}; nu → foc {p2}, fără foc {q2}; raportul cotelor (corecție 0,5) = {f3(OR)}; p = {f4(p) if ok else 'necalculat (prag din protocol)'}"
        )
        return p

    ac = lambda r: r["verificare_a"] if r["verificare_a"] == r["verificare_b"] else "NC"
    p = run("PRINCIPAL, verificare", E, ac)
    run("secundar, alarmă anterioară", E, lambda r: r["alarma"])
    run("fără episoadele discutabile", [r for r in E if r.get("discutabil") != "da"], ac)
    run("fără textele scurte", [r for r in E if r.get("scurt") != "da"], ac)
    run(
        "fără textele care par să trădeze deznodământul",
        [r for r in E if r.get("indiciu") != "da"],
        ac,
    )
    v = {}
    [v.setdefault(localitate(r), r) for r in sorted(E, key=lambda r: r["id"]) if ac(r) != "NC"]
    run("un episod pe oraș", list(v.values()), ac)
    return p


def t3(d):
    R = citeste(d, "t3_coduri.csv")
    x = [r["cod_1"] for r in R]
    y = [r["cod_2"] for r in R]
    g = random.Random(SEED)
    B = []
    for _ in range(N):
        i = [g.randrange(len(R)) for _ in R]
        k = kappa([x[j] for j in i], [y[j] for j in i])
        k is not None and B.append(k)
    B.sort()
    print(
        f"\nT3. Fiabilitatea codificării deceselor\n  N = {len(R)}; acord {sum(a == b for a, b in zip(x, y))}; kappa = {f3(kappa(x, y))}; interval 95% (bootstrap): {f3(B[int(0.025 * len(B))])}–{f3(B[int(0.975 * len(B))])}; prag 0,60"
    )
    for c in sorted(set(x) | set(y)):
        print(f"    {c}: {x.count(c)} față de {y.count(c)}")


def dupa(d):
    """Controale adăugate după aflarea rezultatului; nu fac parte din protocol."""
    print("\nCONTROALE ADĂUGATE DUPĂ REZULTAT")
    C = citeste(d, "t1_coduri.csv")
    B = {r["oras"]: r for r in citeste(d, "t1_bilant.csv")}
    P = [o for o in B if B[o]["tip"] == "principal" and B[o]["principal"] != "NA"]

    def run(n, f):
        z = [(f(o), float(B[o]["principal"])) for o in P]
        z = [x for x in z if x[0] is not None]
        r, p = perm(*map(list, zip(*z)))
        print(f"    T1, {n}: N = {len(z)}; rho = {f3(r)}; p = {f4(p)}")

    print(
        f"    T1, orașe din Raport recunoscute: {sum(r['recunoscut'] == 'da' for r in C if B[r['oras']]['tip'] == 'principal')} din {sum(B[r['oras']]['tip'] == 'principal' for r in C)} codificări; bilanț știut sau bănuit: {sum(r['stia_bilantul'] == 'da' for r in C)} din {len(C)}"
    )
    D = [r for r in C if r["recunoscut"] == "nu"]

    def neres(o):
        m = [
            st.median(v)
            for k in (1, 2, 3)
            if (v := [int(r[f"c{k}"]) for r in D if r["oras"] == o and r[f"c{k}"] != "NC"])
        ]
        return st.fmean(m) if len(m) >= 2 else None

    run("numai codurile celor care nu au recunoscut orașul", neres)
    run("numai C1 și C2", lambda o: scor(C, o, conds=(1, 2)))
    ac = lambda r: r["verificare_a"] if r["verificare_a"] == r["verificare_b"] else "NC"
    E = citeste(d, "t2_episoade.csv")
    q = [r for r in E if ac(r) != "NC"]
    I = {}
    [I.setdefault(localitate(r), []).append(i) for i, r in enumerate(q)]
    g = random.Random(SEED)
    S = []
    o = sum(ac(r) == "da" and r["foc"] == "da" for r in q)
    for _ in range(N):
        f = [r["foc"] for r in q]
        for L in I.values():
            v = [f[i] for i in L]
            g.shuffle(v)
            for i, x in zip(L, v):
                f[i] = x
        S.append(sum(ac(r) == "da" and y == "da" for r, y in zip(q, f)))
    m = st.fmean(S)
    print(
        f"    T2, permutare numai în interiorul orașului: foc deși verificarea era posibilă {o}, așteptat {f3(m)}; p = {f4((sum(abs(x - m) >= abs(o - m) - 1e-9 for x in S) + 1) / (N + 1))}"
    )
    n = [r for r in E if ac(r) == "NC"]
    print(
        f"    T2, episoade fără concluzie: {len(n)}, dintre care {sum(r['foc'] == 'da' for r in n)} cu foc"
    )


def proba():
    assert abs(spearman([1, 2, 3, 4, 5], [5, 6, 7, 8, 7]) - 0.8207826816681233) < 1e-9
    assert (
        abs(fisher(8, 2, 1, 5) - 0.03496503496503495) < 1e-9
        and abs(fisher(3, 1, 1, 3) - 0.4857142857142857) < 1e-9
    )
    assert (
        abs(kappa(["a"] * 25 + ["b"] * 25, ["a"] * 20 + ["b"] * 5 + ["a"] * 10 + ["b"] * 15) - 0.4)
        < 1e-9
    )
    assert abs(alfa([[1, 1], [2, 2], [3, 3]]) - 1) < 1e-9 and alfa([[1, 3], [3, 1], [1, 3]]) < 0
    assert holm({"a": 0.01, "b": 0.04}) == {"a": 0.02, "b": 0.04}
    g = random.Random(1)
    s = [
        perm([g.random() for _ in range(12)], [g.random() for _ in range(12)])[1] for _ in range(6)
    ]
    assert all(0 < v <= 1 for v in s)
    print("[OK] Funcțiile dau valorile de control.")


if __name__ == "__main__":
    if sys.argv[1:] == ["--proba"]:
        proba()
    else:
        d = sys.argv[1]
        p = {k: v for k, v in (("T1", t1(d)), ("T2", t2(d))) if v is not None}
        t3(d)
        print("\nCorecția Holm:", dict(sorted((k, f4(v)) for k, v in holm(p).items())))
        dupa(d)
