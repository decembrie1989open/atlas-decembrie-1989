"""
Exemplele de calcul din secțiunea „Procedeele de calcul și scripturile” (capitolul 4).
Decembrie 1989 · Open Data (Licență MIT).

Fiecare procedeu statistic este aplicat pe un exemplu redus, care poate fi refăcut cu creionul pe hârtie.
Exemplele servesc explicației și nu constituie probe; rezultatele lucrării sunt calculate de celelalte scripturi.

Rulare:
    python3 scripturi/exemple_metodologie.py
"""

import csv
import itertools
import math
import pathlib
import re

from analyze_macro_hypotheses import (
    holm,
    mann_whitney_p,
    pearson,
    perm_corr_p,
    perm_test_diff,
    rank_arr,
    spearman,
)
from analyze_pillar2_pillar3 import tokenize

RADACINA = pathlib.Path(__file__).resolve().parent.parent
CINCI = ["Braila", "Buzau", "Ialomita", "Galati", "Tulcea"]


def citeste():
    with open(RADACINA / "date/populatie_urbana_1992.csv", encoding="utf-8") as f:
        pop = {r["iso_code"]: int(r["populatie_urbana_1992"]) for r in csv.DictReader(f)}
    with open(RADACINA / "date/dataset_42_judete_1989.csv", encoding="utf-8") as f:
        return {
            r["judet"]: {
                "garnizoana": int(r["nod_militar_major"]),
                "faza1": int(r["morti_pre22_dec"]),
                "morti": int(r["morti_post22_dec"]),
                "cadre": int(r["efective_dss_22dec"]),
                "arme": int(r["inarmare_civili_buletin"]),
                "arhive": int(r["ardere_arhive_ordin_22dec"]),
                "urss": int(r["frontiera_1989"] == "URSS"),
                "pop": pop[r["iso_code"]],
            }
            for r in csv.DictReader(f)
            if r["judet"] not in ("Bucuresti", "Ilfov")
        }


def media(v):
    return sum(v) / len(v)


def nr(x, zecimale=2):
    return f"{x:,.{zecimale}f}".replace(",", " ").replace(".", ",").replace(" ", ".")


def locuri(valori):
    """Locul în ordine descrescătoare; valorile egale primesc media locurilor."""
    return rank_arr([-v for v in valori])


def permutare(d):
    print("\n[1] TESTUL PRIN PERMUTARE")
    m = {j: d[j]["morti"] for j in CINCI}
    reala = {j for j in CINCI if d[j]["garnizoana"]}
    randuri = []
    for pereche in itertools.combinations(CINCI, len(reala)):
        a, b = media([m[j] for j in pereche]), media([m[j] for j in CINCI if j not in pereche])
        randuri.append((abs(a - b), a, b, pereche))
    obs = next(r[0] for r in randuri if set(r[3]) == reala)
    for dif, a, b, pereche in sorted(randuri, reverse=True):
        print(
            f"  {' + '.join(pereche):22s} {nr(a):>6s} {nr(b):>6s}  diferența {nr(dif):>6s}{'  <- împărțirea reală' if set(pereche) == reala else ''}"
        )
    k = sum(r[0] >= obs - 1e-12 for r in randuri)
    print(f"  p = {k} / {len(randuri)} = {nr(k / len(randuri))}")
    g, f = ([x["morti"] for x in d.values() if x["garnizoana"] == v] for v in (1, 0))
    p = perm_test_diff(g, f)
    print(
        f"  Toate județele: {len(g)} din {len(d)}, {math.comb(len(d), len(g)):,} de împărțiri; medii {nr(media(g))} și {nr(media(f))}, "
        f"diferența {nr(media(g) - media(f))}; p = ({round(p * 20001) - 1} + 1) / 20.001 = {nr(p, 4)}"
    )


def ranguri(d):
    print("\n[2] RANGURILE")
    for j, r in zip(CINCI, locuri([d[j]["morti"] for j in CINCI])):
        print(f"  {j:9s} {d[j]['morti']:3d} morți  locul {r:g}")
    r = dict(zip(CINCI, locuri([d[j]["morti"] for j in CINCI])))
    print(
        f"  Locul mediu: {nr(media([r[j] for j in CINCI if d[j]['garnizoana']]))} cu garnizoană, {nr(media([r[j] for j in CINCI if not d[j]['garnizoana']]))} fără"
    )
    print(
        f"  Brăila cu 350 de morți: media grupului {nr((350 + d['Buzau']['morti']) / 2)}, locurile neschimbate"
    )
    t = dict(zip(d, locuri([x["morti"] for x in d.values()])))
    print(
        f"  Provincia: Arad {t['Arad']:g}, Timiș {t['Timis']:g}; locul mediu {nr(media([t[j] for j in d if d[j]['garnizoana']]), 1)} și {nr(media([t[j] for j in d if not d[j]['garnizoana']]), 1)}"
    )


def corelatie(d):
    print("\n[3] CORELAȚIA")
    c, m = [d[j]["cadre"] for j in CINCI], [d[j]["morti"] for j in CINCI]
    suma = 0
    for j, a, b in sorted(zip(CINCI, locuri(c), locuri(m)), key=lambda x: x[1]):
        suma += (a - b) ** 2
        print(
            f"  {j:9s} cadre {d[j]['cadre']:3d} (locul {a:g})  morți {d[j]['morti']:2d} (locul {b:g})  diferența {abs(a - b):g}, pătratul {(a - b) ** 2:g}"
        )
    n = len(CINCI)
    print(
        f"  ρ = 1 - 6 × {suma:g} / ({n} × ({n}² - 1)) = {nr(1 - 6 * suma / (n * (n * n - 1)))}  (scriptul: {nr(spearman(c, m))})"
    )
    fara = [j for j in CINCI if j != "Galati"]
    print(
        f"  r = {nr(pearson(c, m))}; fără Galați, r = {nr(pearson([d[j]['cadre'] for j in fara], [d[j]['morti'] for j in fara]))}, "
        f"ρ = {nr(spearman([d[j]['cadre'] for j in fara], [d[j]['morti'] for j in fara]))}"
    )
    for et, v in (
        ("provincie", list(d.values())),
        ("garnizoane majore", [x for x in d.values() if x["garnizoana"]]),
    ):
        x, y = [i["cadre"] for i in v], [i["morti"] for i in v]
        print(
            f"  {et}, N = {len(v)}: r = {nr(pearson(x, y), 3)}, ρ = {nr(spearman(x, y), 3)}, p = {nr(perm_corr_p(x, y, spearman), 4)}"
        )


def teste_multiple(d):
    print("\n[4] CORECȚIA HOLM-BONFERRONI")
    print(f"  0,95^7 = {nr(0.95**7, 3)}; 1 - 0,95^7 = {nr(1 - 0.95**7, 3)}")
    v = list(d.values())

    def rang(camp, randuri):
        return mann_whitney_p(
            [x["morti"] for x in randuri if x[camp]], [x["morti"] for x in randuri if not x[camp]]
        )

    p = {
        "Garnizoane majore": rang("garnizoana", v),
        "Arme la civili": rang("arme", v),
        "Arme la civili, între garnizoane": rang("arme", [x for x in v if x["garnizoana"]]),
        "Fazele 1 și 2": perm_corr_p([x["faza1"] for x in v], [x["morti"] for x in v], spearman),
        "Cadre de Securitate": perm_corr_p(
            [x["cadre"] for x in v], [x["morti"] for x in v], spearman
        ),
        "Frontiera cu URSS": rang("urss", v),
        "Distrugerea arhivelor": rang("arhive", v),
    }
    corectat = holm(p)
    for i, (k, x) in enumerate(sorted(p.items(), key=lambda t: t[1])):
        print(
            f"  {k:34s} {nr(x, 4)} × {len(p) - i} = {nr(x * (len(p) - i), 4)}  corectat {nr(corectat[k], 4)}  {'sub' if corectat[k] < 0.05 else 'peste'} 0,05"
        )


def populatie(d):
    print("\n[5] CONTROLUL PRIN POPULAȚIA URBANĂ")
    o = sorted(d.values(), key=lambda x: x["pop"])
    for q in range(4):
        g = o[q * 10 : q * 10 + 10]
        parti = [[x["morti"] for x in g if x["garnizoana"] == v] for v in (1, 0)]
        print(
            f"  Grupul {q + 1} ({g[0]['pop']:,}-{g[-1]['pop']:,}): "
            + "; ".join(
                f"{e} {len(a)} județe, {sum(a)} morți, media {nr(media(a))}"
                for e, a in zip(("cu garnizoană", "fără"), parti)
            )
        )
    for v, e in ((1, "cu garnizoană"), (0, "fără")):
        m, u = (sum(x[c] for x in o if x["garnizoana"] == v) for c in ("morti", "pop"))
        print(f"  {e}: {m} / {u:,} × 100.000 = {nr(1e5 * m / u)}")
    g, rm, rp = (
        [x["garnizoana"] for x in o],
        rank_arr([x["morti"] for x in o]),
        rank_arr([x["pop"] for x in o]),
    )
    gm, pm, gp = pearson(g, rm), pearson(rp, rm), pearson(g, rp)
    print(
        f"  Corelația parțială: ({nr(gm, 3)} - {nr(pm, 3)} × {nr(gp, 3)}) / √[(1 - {nr(pm, 3)}²) × (1 - {nr(gp, 3)}²)] = {nr((gm - pm * gp) / math.sqrt((1 - pm**2) * (1 - gp**2)), 3)}"
    )


def variante(d):
    print("\n[6] VARIANTELE DE CODIFICARE")
    g, t = (
        sum(x["morti"] for x in d.values() if x["garnizoana"]),
        sum(x["morti"] for x in d.values()),
    )
    s, b, gl = d["Sibiu"]["morti"], d["Brasov"]["morti"], d["Galati"]["morti"]
    for e, a, c in (
        ("Codificarea de bază", g, t),
        ("Cu Galațiul inclus", g + gl, t),
        ("Fără Sibiu", g - s, t - s),
        ("Fără Sibiu și Brașov", g - s - b, t - s - b),
    ):
        print(f"  {e:22s} {a} / {c} = {nr(100 * a / c, 1)}%")
    print(f"  Sibiu + Brașov: {s + b} / {t} = {nr(100 * (s + b) / t, 1)}%")


def neconcludent(d):
    print("\n[7] REZULTATUL NECONCLUDENT")
    for n in (3, 6):
        print(f"  {n} aruncări cu același rezultat: 2 / {2**n} = {nr(2 / 2**n, 3)}")
    a, b = ([x["morti"] for x in d.values() if x["arhive"] == v] for v in (1, 0))
    print(
        f"  Arhive: {sum(a)} / {len(a)} = {nr(media(a))}; {sum(b)} / {len(b)} = {nr(media(b))}; diferența {nr(media(b) - media(a))}; "
        f"p_mean = {nr(perm_test_diff(a, b), 4)}, p_rank = {nr(mann_whitney_p(a, b), 4)}"
    )


def texte():
    print("\n[8] COMPARAREA TEXTELOR")

    def linii(fisier, a, b):
        return tokenize(
            " ".join(
                (RADACINA / "texte" / fisier).read_text(encoding="utf-8").split("\n")[a - 1 : b]
            )
        )

    x = linii("OFF-2019-parchet-militar-rechizitoriu.txt", 754, 755)
    y = linii("OFF-1994-comisia-senatoriala-part4-bucuresti.txt", 189, 189)
    lung = max(
        (
            x[i : i + n]
            for n in range(1, len(x) + 1)
            for i in range(len(x) - n + 1)
            if re.search(r"\b" + " ".join(x[i : i + n]) + r"\b", " ".join(y))
        ),
        key=len,
    )
    print(
        f"  Pasaj comun: {' '.join(lung)} ({len(lung)} cuvinte, {len(lung)} - 7 + 1 = {len(lung) - 6} secvențe)"
    )
    for i in range(len(lung) - 6):
        print(f"    {i + 1}-{i + 7}: {' '.join(lung[i : i + 7])}")
    print(
        "  Ordinile a trei orașe: "
        + "; ".join(
            ", ".join(o) for o in itertools.permutations(("Turda", "Târgu-Mureș", "Târgoviște"))
        )
    )
    print(f"  3! × 3! × 2! × 3! = {6 * 6 * 2 * 6}; 1 / 432 = {nr(1 / 432, 4)}")


def acord():
    print("\n[9] ACORDUL ÎNTRE CODIFICATORI ȘI TESTUL EXACT FISHER")
    with open(RADACINA / "date" / "teste_v4" / "t3_coduri.csv", encoding="utf-8") as f:
        r = [l.strip().split(",") for l in f][1:]
    a, b, n = [x[1] for x in r], [x[2] for x in r], len(r)
    po, pe = sum(x == y for x, y in zip(a, b)) / n, 0
    for c in sorted(set(a) | set(b), key=lambda c: (-a.count(c), c)):
        q = a.count(c) * b.count(c) / n**2
        pe += q
        print(f"  {c:32s} {a.count(c):3d} {b.count(c):3d}   {nr(q, 3)}")
    print(
        f"  Acord observat {nr(po, 3)}; așteptat {nr(pe, 3)}; kappa = {nr((po - pe) / (1 - pe), 3)}"
    )
    m = len(list(itertools.combinations(range(6), 3)))
    print(f"  Fisher, șase întâlniri: 2 / {m} = {nr(2 / m)}")


if __name__ == "__main__":
    d = citeste()
    print("EXEMPLELE DE CALCUL DIN CAPITOLUL 4")
    for f in (permutare, ranguri, corelatie, teste_multiple, populatie, variante, neconcludent):
        f(d)
    texte()
    acord()
