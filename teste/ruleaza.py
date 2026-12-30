#!/usr/bin/env python3
"""Testele de regresie ale studiului: verifică dacă o modificare a stricat ceva ce era stabilit.
  python3 -B teste/ruleaza.py                 înaintea fiecărui commit
  python3 -B teste/ruleaza.py --publicare     și înaintea publicării (adaugă textul site-ului, PDF-ul și versiunile)
  python3 -B teste/ruleaza.py --actualizeaza  acceptă noile rezultate și trimiteri ca referință; numai după verificare
  --fara-externe   omite ceea ce cere textele nepublicate în repository (texte_externe/)
  --fara-lista-nume   numai pe GitHub: lista numelor protejate nu este publică
Testele constată schimbarea, nu adevărul: o cifră greșită, dar neschimbată, trece."""

import csv, difflib, json, re, subprocess, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cod, nume_protejate, suprafete

R = Path(__file__).resolve().parent.parent
REF = R / "teste/referinta"
ARG = set(sys.argv[1:])
LP = "working-paper/atlas-decembrie-1989-working-paper-v3.md"
T = (R / LP).read_text(encoding="utf8")
CORP, ERATA = T.split("\n## Anexa D", 1)
ERATA, _e = ERATA.split("\n## Anexa E", 1)
CORP += "\n## Anexa E" + _e
ERATA = (
    (R / "working-paper/erata-v3.2-v4.2.md").read_text(encoding="utf8") + "\n" + ERATA
)  # textul curent este în jurul Anexei D
EXT = (R / "texte_externe").exists()
nr = lambda x, z: f"{x:.{z}f}".replace(".", ",")


def citeste(f):
    with open(R / f, encoding="utf8") as h:
        return list(csv.DictReader(h))


def git(*a):
    return subprocess.run(["git", "-C", str(R), *a], capture_output=True, text=True)


def ruleaza(s):
    return s, subprocess.run(
        [
            sys.executable,
            "-B",
            str(R / "scripturi" / s),
            *(["date/teste_v4"] if s == "teste_v4.py" else []),
        ],
        cwd=R,
        capture_output=True,
        text=True,
    )


REZ = [
    "teste_v4.py",
    "extrage_fragmente.py",
    "experimente_v4.py",
    "analyze_macro_hypotheses.py",
    "exemple_metodologie.py",
    "controale_text.py",
    "controale_statistice.py",
    "controale_documentare.py",
    "repetare_ipoteza1.py",
    "analyze_pillar2_pillar3.py",
]
AUD = ["audit_citate.py", "audit_corpus.py"]
CONTROL = [
    p.name for p in sorted((R / "scripturi").glob("*.py")) if "--proba" in cod.siruri(p).split("\n")
]


def proba(s):
    return s, subprocess.run(
        [sys.executable, "-B", str(R / "scripturi" / s), "--proba"],
        cwd=R,
        capture_output=True,
        text=True,
    )


LENTE = ["analyze_pillar2_pillar3.py", "experimente_v4.py", "analyze_macro_hypotheses.py"]
ordine = lambda L: sorted(L, key=lambda s: LENTE.index(s) if s in LENTE else 9)
ex = ThreadPoolExecutor(6)
a = [ex.submit(ruleaza, s) for s in ordine(REZ + AUD) if s in LENTE[:1]]
b = [ex.submit(proba, s) for s in ordine(CONTROL)]
a += [
    ex.submit(ruleaza, s) for s in ordine(REZ + AUD) if s not in LENTE[:1]
]  # cele lungi pornesc primele


def nume():
    n = nume_protejate.lista()
    return nume_protejate.director(nume_protejate.Cautare(n)) if n else None


c = ex.submit(nume)
d = (
    ex.submit(
        lambda: subprocess.run(
            [sys.executable, "-B", str(R / "scripturi/audit_citate.py"), "--fara-externe"],
            cwd=R,
            capture_output=True,
            text=True,
        ).stdout
    )
    if EXT
    else None
)
IES = dict(x.result() for x in a)
PROBE = dict(x.result() for x in b)
NUME = c.result()
CITATE_REPO = d.result() if d else IES["audit_citate.py"].stdout
ex.shutdown()
TESTE = []
ISTORIC = re.compile(
    r"în loc de|publicate în v|[Vv]ersiun"
)  # rândurile din fișe care citează valoarea veche ca atare


def test(nume, grup="baza"):
    return lambda f: TESTE.append((nume, grup, f)) or f


def capitole():
    return {int(m[1]): m[0] for m in re.finditer(r"^## (\d+)\. .*?(?=^## |\Z)", CORP, re.M | re.S)}


@test("Rezultatele scripturilor sunt cele de referință")
def _():
    e = []
    for s in REZ:
        if s == "analyze_pillar2_pillar3.py" and not EXT:
            if "--fara-externe" not in ARG:
                e.append(
                    s
                    + ": lipsește texte_externe/ (vezi texte/README.md) sau rulați cu --fara-externe"
                )
            continue
        p = REF / (s[:-3] + ".txt")
        o = IES[s]
        if o.returncode:
            e.append(f"{s}: ieșire {o.returncode}: {o.stderr.strip()[-200:]}")
            continue
        if "--actualizeaza" in ARG:
            p.write_text(o.stdout, encoding="utf8")
        d = [
            l
            for l in difflib.unified_diff(
                (p.read_text(encoding="utf8") if p.exists() else "").split("\n"),
                o.stdout.split("\n"),
                lineterm="",
                n=0,
            )
            if l[:1] in "+-" and l[:3] not in ("+++", "---")
        ]
        e += [f"{s}: {l[:170]}" for l in d[:8]]
    return e


@test("Citatele se află în surse, la locul indicat")
def _():
    e = [
        f"{s}: " + " ".join(IES[s].stdout.split("\n")[-3:])[:300] for s in AUD if IES[s].returncode
    ]
    if not EXT and "--fara-externe" not in ARG:
        e.append("texte_externe/ lipsește: o parte dintre citate nu a fost verificată")
    return e


@test("Cifrele din text se regăsesc în date")
def _():
    C = Counter()
    for r in citeste("date/decese_ordonanta_2015_agregat.csv"):
        if r["zona"] == "București":
            C[r["imprejurare"]] += int(r["decese"])
    n = sum(C.values())
    fp, fm, an = (
        C[k]
        for k in ("foc_propriu_documentat", "foc_militar_asupra_civililor", "autor_neidentificat")
    )
    J = [r for r in citeste("date/dataset_42_judete_1989.csv")]
    P = [r for r in J if not r["judet"].startswith(("Bucure", "Ilfov"))]
    m = sum(int(r["morti_post22_dec"]) for r in P)
    g = sum(int(r["morti_post22_dec"]) for r in P if r["nod_militar_major"] == "1")
    K = citeste("date/teste_v4/t3_coduri.csv")
    a = [r["cod_1"] for r in K]
    b = [r["cod_2"] for r in K]
    ac = sum(x == y for x, y in zip(a, b))
    pe = sum(a.count(c) * b.count(c) for c in set(a) | set(b)) / len(K) ** 2
    A = {
        f"Dintre cele {n} de decese din București": "totalul deceselor din București",
        f"{fp} ({nr(100 * fp / n, 1)}%) pot fi atribuite focului între unități proprii": "focul propriu",
        f"{fm} ({nr(100 * fm / n, 1)}%), focului militarilor": "focul asupra civililor",
        f"pentru {an} ({nr(100 * an / n, 1)}%)": "decesele fără autor",
        f"{nr(100 * g / m, 1)}% ({g} din {m})": "ponderea garnizoanelor",
        f"coincid în {ac} de cazuri (kappa Cohen {nr((ac / len(K) - pe) / (1 - pe), 3)}": "acordul T3",
        f"{sum(int(r['morti_post22_dec']) for r in J)} de morți": "totalul din setul de date",
    }
    o = IES["teste_v4.py"].stdout
    x = re.search(r"PRINCIPAL: N = (\d+); rho = -([\d,]+); p = ([\d,]+)", o)
    y = re.search(r"verificare: da → foc (\d+), fără foc (\d+); nu → foc (\d+), fără foc (\d+)", o)
    if x and y:
        A |= {
            f"cuprinde {x[1]} orașe": "T1, orașele",
            f"(ρ = −{x[2]}; p = {x[3]})": "T1, corelația",
            f"| Verificarea era posibilă | {y[1]} | {y[2]} |": "T2, primul rând",
            f"| Verificarea nu era posibilă | {y[3]} | {y[4]} |": "T2, al doilea rând",
        }
    else:
        A["(rezultatele T1 și T2)"] = "teste_v4.py nu a dat rezultate"
    return [
        f"{v}: textul nu conține „{k}”, valoarea calculată din date"
        for k, v in A.items()
        if k not in CORP
    ]


@test("Afirmațiile retrase nu reapar")
def _():
    e = []
    F = {
        LP: CORP,
        **{
            str(p.relative_to(R)): p.read_text(encoding="utf8")
            for p in (R / "ipoteze").glob("*.md")
        },
    }
    V = {}
    for r in citeste("teste/afirmatii_retrase.csv"):
        t = re.compile(r["tipar"])
        e += [
            f"{r['id']} în {f}: „{x[0][:80]}” ({r['motiv']})"
            for f, s in F.items()
            for x in t.finditer(s)
            if f == LP
            or not ISTORIC.search(
                s[s.rfind("\n", 0, x.start()) + 1 : (s + "\n").find("\n", x.end())]
            )
        ]
        v = r["versiune"]
        if v not in V:
            V[v] = git("show", f"{v}:{LP}").stdout
        if not V[v]:
            e.append(f"{r['id']}: versiunea {v} nu este disponibilă (git fetch --tags)")
        elif not t.search(V[v]):
            e.append(
                f"{r['id']}: tiparul nu se găsește nici în {v}, deci testul nu ar prinde eroarea"
            )
    return e


@test("Fiecare ipoteză are tipul probei, verdict și criteriu de infirmare")
def _():
    e = []
    H = [
        [c.strip() for c in l.strip("|").split("|")]
        for l in CORP.split("\n")
        if re.match(r"\| \*\*[IVX]+(\.[ab])?\*\* \|", l)
    ][:10]
    C = capitole()
    if len(H) < 10:
        e.append(f"tabelul din capitolul 1 are {len(H)} ipoteze, nu 10")
    for h in H:
        if len(h) != 5:
            e.append(f"{h[0]}: {len(h)} coloane, nu 5")
            continue
        if not h[2].startswith(("Statistică", "Deterministă", "Documentară", "Descriptivă")):
            e.append(f"{h[0]}: tip de probă necunoscut „{h[2]}”")
        c = C.get(int(h[4].split(",")[0]), "")
        v = re.findall(r"> \*\*Verdict:\*\* (.+)", c)
        q = h[3].split(";")[0].split(" în ")[0].split(" ca ")[0].split(" pe ")[0].strip(". ")
        if not any(x.startswith(q) for x in v):
            e.append(f"{h[0]}: verdictul din tabel („{q}”) nu este cel din capitolul {h[4]}")
        if "poate fi infirmat" not in c and "**Criteriul de infirmare" not in c:
            e.append(f"{h[0]}: capitolul {h[4]} nu arată cum poate fi infirmată")
    return e


@test("Verdictele din fișe sunt cele din lucrare")
def _():
    V = {v.strip().rstrip(".") for v in re.findall(r"> \*\*Verdict:\*\* (.+)", CORP)}
    e = []
    for p in sorted((R / "ipoteze").glob("*.md")):
        m = re.search(r'^verdict: "(.+)"', p.read_text(encoding="utf8"), re.M)
        if m and m[1].rstrip(".") not in V:
            e.append(f"{p.name[:7]}: „{m[1][:110]}”")
    return e


@test("Trimiterile interne există")
def _():
    A = set(re.findall(r"^### ([AE]\.\d+)", CORP, re.M))
    C = capitole()
    e = [
        f"Anexa {x} nu există"
        for x in sorted(set(re.findall(r"(?<![\w.`–])[AE]\.\d+\b", CORP)) - A)
    ] + [
        f"capitolul {x} nu există"
        for x in sorted({int(x) for x in re.findall(r"\bcapitolul (\d+)", CORP)} - set(C))
    ]
    return e + [
        f"fișierul {f} nu există"
        for f in sorted(set(re.findall(r"`((?:date|scripturi|teste)/[\w./-]+\.\w+)`", CORP)))
        if not (R / f).exists()
    ]


@test("Procedeele folosite sunt descrise în metodologie")
def _():
    K = capitole()
    M = "".join(K[i] for i in range(3, 7))
    P = "".join(
        (R / f"date/protocol_{x}_v4.md").read_text(encoding="utf8")
        for x in ("teste", "experimente")
    )
    e = [
        f"testul {t} din protocol lipsește din capitolele 3–6"
        for t in re.findall(r"^## ([TE]\d\w?)\. ", P, re.M)
        if f"| {t} |" not in M
    ]
    e += [
        f"scriptul {p.name} lipsește din capitolele 3–6"
        for p in sorted((R / "scripturi").glob("*.py"))
        if p.name not in M
    ]
    return e + (
        ["codificatorii sunt modele de limbaj; nu se numesc „independenți”"]
        if re.search(r"codificator\w* independen", CORP)
        else []
    )


@test("Protocolul și bilanțul preced codurile")
def _():
    def primul(f):
        return git("log", "--diff-filter=A", "--format=%H", "--", f).stdout.split()[-1:]

    e = []
    for a, b in (
        ("date/protocol_repetare_ipoteza1.md", "date/decese_marin_2010.csv"),
        ("date/protocol_teste_v4.md", "date/teste_v4/t3_coduri.csv"),
        ("scripturi/teste_v4.py", "date/teste_v4/t3_coduri.csv"),
        ("date/teste_v4/t1_bilant.csv", "date/teste_v4/t1_coduri.csv"),
        ("date/protocol_teste_v4.md", "date/teste_v4/t2_episoade.csv"),
        *(
            (x, f"date/experimente_v4/{y}.csv")
            for x in ("date/protocol_experimente_v4.md", "scripturi/experimente_v4.py")
            for y in ("e1", "e2")
        ),
    ):
        x, y = primul(a), primul(b)
        if y and (not x or x == y or git("merge-base", "--is-ancestor", x[0], y[0]).returncode):
            e.append(f"{b} nu are înaintea lui {a}")
    return e


@test("Nicio trimitere la surse nu a dispărut neobservată")
def _():
    p = REF / "trimiteri.txt"
    N = Counter(
        re.findall(
            r"(?:OFF|ORD|SINT|STEN|MI|CAAT|DOS|PRM)-\d{4}[\w-]*,? (?:p|ep)\. \d+|OFF-\d{4} L\d+|Partea [IVX]+, L\d+|Vol\. \d+, L\d+",
            CORP,
        )
    )
    if "--actualizeaza" in ARG:
        p.write_text("\n".join(f"{k}\t{v}" for k, v in sorted(N.items())) + "\n", encoding="utf8")
    V = (
        dict(l.split("\t") for l in p.read_text(encoding="utf8").split("\n") if l)
        if p.exists()
        else {}
    )
    x = [k for k in V if k not in N]
    return (
        ([f"{len(x)} trimiteri au dispărut: " + "; ".join(x[:12])] if x else [])
        if V
        else ["lipsește referința; rulați o dată cu --actualizeaza"]
    )


@test("Fiecare valoare p și fiecare corelație din text este calculată de un script")
def _():
    # valoarea din text trebuie să fie rotunjirea uneia calculate; perechile (corelație, p) se caută pe același rând al ieșirii
    N = r"(?<![\d.,])[−-]?\d*[.,]\d+(?![\d.,]*\d)"
    f = lambda x: float(x.replace("−", "-").replace(",", "."))
    O = [
        [f(x) for x in re.findall(N, l)]
        for p in REF.glob("*.txt")
        for l in p.read_text(encoding="utf8").split("\n")
    ]
    O = [l for l in O if l]
    tot = {x for l in O for x in l}

    def este(x, L):
        z = len(x.split(",")[1])
        return any(abs(abs(f(x)) - abs(y)) <= 0.5 * 10**-z + 1e-9 for y in L)

    T = re.sub(r"[`*]", "", CORP)
    e = [
        f"„{m[0]}” nu este calculat de niciun script"
        for m in re.finditer(
            r"\bp(?:_\w+)? ?= ?(0,\d+)|(?:ρ|rho|\br|kappa|alfa) ?(?:= ?)?([−-]?0,\d{2,})", T
        )
        if not este(m[1] or m[2], tot)
    ]
    return e + [
        f"„{m[0]}”: cele două valori nu apar împreună în nicio ieșire"
        for m in re.finditer(r"(?:ρ|rho|\br) = ([−-]?0,\d+)[;,] p = (0,\d+)", T)
        if not any(este(m[1], l) and este(m[2], l) for l in O)
    ]


@test("Funcțiile statistice dau valorile de control")
def _():
    return [
        f"{k} --proba: {(x.stderr or x.stdout).strip()[-200:]}"
        for k, x in PROBE.items()
        if x.returncode
    ]


@test("Datele au forma și valorile permise")
def _():
    e = []
    D = lambda f: citeste("date/" + f)

    def camp(f, ok, *c):
        e.extend(
            f"{f}, rândul {i}: {k} = „{r[k]}”"
            for i, r in enumerate(D(f), 2)
            for k in c
            if not ok(r[k])
        )

    def unic(f, *c):
        e.extend(
            f"{f}: rând repetat {k}"
            for k, n in Counter(tuple(r[x] for x in c) for r in D(f)).items()
            if n > 1
        )

    intreg = lambda x: x.isdigit()
    din = lambda *v: lambda x: x in v
    J = "dataset_42_judete_1989.csv"
    unic(J, "judet")
    unic(J, "iso_code")
    camp(J, intreg, "morti_pre22_dec", "morti_post22_dec")
    camp(J, din("0", "1"), "nod_militar_major")
    if len(D(J)) != 42:
        e.append(f"{J}: {len(D(J))} rânduri, nu 42")
    unic("teste_v4/t1_coduri.csv", "codificator", "oras")
    camp("teste_v4/t1_coduri.csv", din("0", "1", "2", "NC"), "c1", "c2", "c3", "c4")
    camp("teste_v4/t1_coduri.csv", din("da", "nu"), "recunoscut")
    unic("teste_v4/t1_bilant.csv", "oras")
    e += [
        f"t1_bilant.csv, {r['oras']}: minim > principal > maxim nu este respectat"
        for r in D("teste_v4/t1_bilant.csv")
        if r["principal"].isdigit()
        and r["minim"].isdigit()
        and r["maxim"].isdigit()
        and not int(r["minim"]) <= int(r["principal"]) <= int(r["maxim"])
    ]
    e += [
        f"t1_coduri.csv: {o} nu are bilanț"
        for o in sorted(
            {r["oras"] for r in D("teste_v4/t1_coduri.csv")}
            - {r["oras"] for r in D("teste_v4/t1_bilant.csv")}
        )
    ]
    unic("teste_v4/t2_episoade.csv", "id")
    camp(
        "teste_v4/t2_episoade.csv", din("da", "nu", "NC"), "verificare_a", "verificare_b", "alarma"
    )
    camp("teste_v4/t2_episoade.csv", din("da", "nu"), "foc", "discutabil", "scurt", "indiciu")
    unic("teste_v4/t3_coduri.csv", "caz")
    camp("decese_ordonanta_2015_agregat.csv", intreg, "decese")
    unic("decese_timisoara_post22.csv", "id")
    return e


@test("Fragmentele publicate sunt cele codificate")
def _():
    D = {r["id"]: r for r in citeste("texte_mascate/fragmente.csv")}
    e = []
    for f in ("strat", "e1", "e2"):
        L = citeste(f"date/experimente_v4/{f}.csv")
        e += (
            [f"{f}.csv: {len(set(D) ^ {r['id'] for r in L})} coduri fără pereche în fragmente.csv"]
            if set(D) != {r["id"] for r in L}
            else []
        )
        e += [
            f"{f}.csv, {r['id']}: alt oraș sau altă condiție decât în fragmente.csv"
            for r in L
            if "oras" in r
            and r["id"] in D
            and (r["oras"], r["conditie"]) != (D[r["id"]]["oras"], D[r["id"]]["conditie"])
        ][:5]
    q = re.search(r"avea următorul conținut:\n\n> (.+)", CORP)
    n = lambda s: re.sub(r"\W+", " ", s)
    return e + (
        []
        if q and any(n(q[1]) == n(r["text"]) for r in D.values())
        else ["exemplul din capitolul 5 nu este un fragment publicat"]
    )


@test("Dicționarul explică fiecare fișier, coloană și cod din date")
def _():
    e = []
    S = {
        m[1]: m[2]
        for m in re.finditer(
            r"^### `([^`]+)`\n(.*?)(?=^##|\Z)",
            (R / "date/DICTIONAR.md").read_text(encoding="utf8"),
            re.M | re.S,
        )
    }
    F = {str(p.relative_to(R / "date")) for p in (R / "date").rglob("*.csv")} | {
        f"../texte_mascate/{p.name}" for p in (R / "texte_mascate").glob("*.csv")
    }
    e += [f"{f}: lipsește din dicționar" for f in sorted(F - set(S))] + [
        f"{f}: este în dicționar, dar nu în date" for f in sorted(set(S) - F)
    ]
    for f in sorted(F & set(S)):
        with open(R / "date" / f, encoding="utf8") as h:
            L = list(csv.reader(h))
        C = re.findall(r"^\| `([^`]+)` \| (.+?) \| (.+) \|$", S[f], re.M)
        n = re.search(r"^Rânduri: (\d+)\.", S[f], re.M)
        V = {}
        if not n or int(n[1]) != len(L) - 1:
            e.append(f"{f}: {len(L) - 1} rânduri, dicționarul indică {n and n[1]}")
        if [c for c, _, _ in C] != L[0]:
            e.append(f"{f}: coloanele {L[0]}, în dicționar {[c for c, _, _ in C]}")
            continue
        for k, (c, _, v) in enumerate(C):
            x = {r[k] for r in L[1:]}
            m = re.match(r"aceleași ca la `(\w+)`", v)
            V[c] = V.get(m[1], set()) if m else set(re.findall(r"`([^`]+)` = ", v))
            gol = "gol" in re.split(r"; | sau ", v)
            if "" in x - ({""} if gol else set()):
                e.append(f"{f}, {c}: are celule goale, neexplicate")
            if V[c]:
                e += [f"{f}, {c}: codul „{y}” nu este explicat" for y in sorted(x - V[c] - {""})]
            elif v.startswith("număr întreg"):
                e += [
                    f"{f}, {c}: „{y}” nu este număr întreg"
                    for y in sorted(x - {""})
                    if not re.fullmatch(r"-?\d+", y)
                ]
            elif not v.startswith("text"):
                e.append(f"{f}, {c}: felul valorilor nu este indicat")
    return e


@test("Capitolul 3 numește fiecare set de date, cu numărul de rânduri")
def _():
    s = re.search(r"(?s)### Seturile de date\n(.*?)\n### ", CORP)
    e = []
    V = {}
    if not s:
        return ["lipsește secțiunea"]
    for l in re.findall(r"(?m)^\| \*\*.*$", s[1]):
        c = [x.strip() for x in l.strip("|").split("|")]
        f = re.findall(r"`([^`]+)`", c[1])
        n = [int(x.replace(".", "")) for x in c[2].split(";")]
        if len(f) != len(n):
            e.append(f"{c[0]}: {len(f)} fișiere, {len(n)} numere")
        V.update(zip(f, n))
    F = {str(p.relative_to(R / "date")): p for p in (R / "date").rglob("*.csv")} | {
        f"texte_mascate/{p.name}": p for p in (R / "texte_mascate").glob("*.csv")
    }
    e += [f"{f}: nu este numit în capitolul 3" for f in sorted(set(F) - set(V))] + [
        f"{f}: este numit, dar nu există" for f in sorted(set(V) - set(F))
    ]
    for f in sorted(set(F) & set(V)):
        with open(F[f], encoding="utf8") as h:
            n = sum(1 for _ in csv.reader(h)) - 1
        if n != V[f]:
            e.append(f"{f}: {n} rânduri, capitolul 3 indică {V[f]}")
    M = (R / "metodologie.html").read_text(encoding="utf8")
    e += [
        f"metodologie.html: {f} nu are link de descărcare"
        for f in sorted(V)
        if not re.search(rf'href="(?:date/)?{re.escape(f)}" download', M)
    ]
    for t, u in ((s[1], "capitolul 3"), (CORP + ERATA, "Anexa D")):
        if f"{len(F)} de tabele" not in t:
            e.append(f"{u} nu indică {len(F)} de tabele")
    return e


@test("Figurile, linkurile interne și ancorele există")
def _():
    d = (R / LP).parent
    e = [
        f"figura {x} lipsește"
        for x in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", CORP)
        if not (d / x).exists()
    ]
    I = set(re.findall(r"!\[Figura (\d+) ", CORP))
    e += [
        f"Figura {x} este citată, dar nu există"
        for x in sorted(set(re.findall(r"\bFigura ([A-Z]?\d+[A-Z]?)\b", CORP)) - I)
    ]
    H = {p.name: p.read_text(encoding="utf8") for p in R.glob("*.html")}
    A = {f: set(re.findall(r'\bid="([^"]+)"', s)) for f, s in H.items()}
    for f, s in H.items():
        for h in re.findall(r'(?:href|src)="([^"]+)"', s):
            if re.match(r"\w+:|//", h) or "${" in h:
                continue
            g, _, x = h.partition("#")
            g = (g or f).split("?")[0]
            if not (R / g).exists():
                e.append(f"{f}: {h} nu există")
            elif x and g in A and x not in A[g]:
                e.append(f"{f}: ancora #{x} nu există în {g}")
    return e


@test("Adresele publicate în v4.0 duc în continuare la o secțiune")
def _():
    # PDF-urile și citările vechi trimit la aceste adrese; o secțiune mutată lasă în urmă <span id data-moved>
    H = {p.name: p.read_text(encoding="utf8") for p in R.glob("*.html")}
    e = []
    for a in (REF / "adrese_publicate.txt").read_text(encoding="utf8").split():
        f, x = a.split("#")
        m = re.search(rf'<[^>]*\bid="{re.escape(x)}"[^>]*>', H.get(f, ""))
        t = m and re.search(r'data-moved="([^"]+)"', m[0])
        if not m:
            e.append(f"{a}: adresa nu mai există")
            continue
        if t:
            g, _, y = t[1].partition("#")
            z = re.search(rf'<[^>]*\bid="{re.escape(y)}"[^>]*>', H.get(g or f, ""))
            if not z or "data-moved" in z[0]:
                e.append(f"{a}: trimite la {t[1]}, care nu există sau este mutată")
    return e


@test("Cifrele corpusului sunt aceleași peste tot")
def _():
    F = {
        LP: CORP,
        **{
            f: (R / f).read_text(encoding="utf8")
            for f in ("README.md", ".zenodo.json", "index.html", "metodologie.html")
        },
    }
    e = []
    x = re.search(r"Total corpus: (\d+) surse, ([\d.]+) cuvinte", IES["audit_corpus.py"].stdout)
    if not x:
        return ["audit_corpus.py nu a dat totalul corpusului"]
    for f, s in F.items():
        s = re.sub(r"<[^>]+>|[*`]", "", s)
        e += [
            f"{f}: „{v} de surse”, nu {x[1]}"
            for v in set(
                re.findall(r"(?:Lista celor|[Cc]orpus\w*[^.\n]{0,25}?|analizate) (\d+) de surse", s)
            )
            if v != x[1]
        ]
        e += [
            f"{f}: {v} cuvinte în corpus, nu {x[2]}"
            for v in {v.replace(",", ".") for v in re.findall(r"\b1[.,]4\d\d[.,]\d{3}\b", s)}
            if v != x[2]
        ]  # orice număr de ordinul totalului
    return e


@test("Lucrarea, fișele, site-ul, README, metadatele și datele spun același lucru")
def _():
    N, e = suprafete.toate(
        [r.stdout for r in IES.values()]
        + ([] if EXT else [(REF / "analyze_pillar2_pillar3.txt").read_text(encoding="utf8")])
    )  # fără texte_externe/, acest script nu poate fi rulat; se citește referința
    mic = {
        "cifre": 3000,
        "afirmații paralele": 700,
        "valori pe județe": 35,
        "județe pe hartă": 42,
        "trimiteri ipoteză–capitol": 20,
    }  # sub aceste valori, comparația nu mai citește ceea ce trebuie
    return e + [
        f"numai {N[k]} {k} comparate; se așteptau cel puțin {v}" for k, v in mic.items() if N[k] < v
    ]


@test("README și .zenodo.json redau titlul, sinteza și capitolele din lucrare")
def _():
    import html, json

    c = lambda x: re.sub(
        r"\s+", " ", re.sub(r"[*`_]|<[^>]+>|^> ?", "", html.unescape(x), flags=re.M)
    ).strip()
    r = (R / "README.md").read_text(encoding="utf8")
    z = json.loads((R / ".zenodo.json").read_text(encoding="utf8"))
    t = T.split("\n", 1)[0][2:]
    P = [
        c(p).replace("SINTEZA STUDIULUI: ", "")
        for p in re.search(r"> \*\*SINTEZA STUDIULUI:\*\*.*?(?=\n\n)", T, re.S)[0].split("\n>\n")
    ]
    cr, cz = c(r), c(z["description"])
    e = [
        f"{n}: titlul nu este cel al lucrării"
        for n, x in (("README", r.split("\n", 1)[0]), (".zenodo.json", z["title"]))
        if t not in x
    ]
    e += [f".zenodo.json: lipsește „{p[:70]}”" for p in P if p not in cz] + [
        f"README: lipsește „{p[:70]}”" for p in (P[0], P[1], P[-1]) if p not in cr
    ]

    def tab(x, k):
        d = {}
        for l in x.split("\n"):
            q = [y.strip() for y in l.split("|")[1:-1]]
            m = re.fullmatch(r"\*\*([IVX]+(?:\.[ab])?)\*\*", q[0]) if len(q) > k else None
            if m:
                d.setdefault(m[1], q[k])
        return d

    N = {"una": 1, "două": 2}
    X = {
        m[1]: sum(l.startswith("|") for l in m[2].split("\n"))
        - 2 * len(re.findall(r"^\|[-:| ]+\|$", m[2], re.M))
        for m in re.finditer(
            r"^### Corecturi introduse în v([\d.]+)\n(.*?)(?=^### |\Z)", ERATA, re.M | re.S
        )
    }
    Y = {
        v: N.get(n) or int(n)
        for n, v in re.findall(
            r"(\d+|una|două) (?:introduse )?în v([\d.]+\d)",
            r[r.index("Erata enumeră") :].split("\n")[0],
        )
    }
    e += [f"README: corecturi {Y}, în erată {X}"] if X != Y else []
    tot = sum(X.values())
    h = (R / "anexe.html").read_text(encoding="utf8")
    S = set(re.findall(r'data-count="errata">(\d+)<', h))
    D = re.findall(r"enumeră cele (\d+) (?:de )?corecturi", r)
    e += (
        [f"totalul corecturilor: README {D}, anexe.html {sorted(S)}, în erată {tot}"]
        if D != [str(tot)] or S != {str(tot)}
        else []
    )
    b = h[h.index('<tbody id="abbr-tbody"') :].split("</tbody>")[0].count("<tr>")
    A = set(re.findall(r'data-count="abbr">(\d+)<', h))
    e += [f"anexe.html anunță {sorted(A)} abrevieri; tabelul are {b}"] if A != {str(b)} else []
    e += [
        f"anexe.html: tabelul {t} nu intră în numărătoare"
        for t in re.findall(r'<tbody id="(errata\d*-tbody)"', h)
        if f"#{t} tr" not in h
    ]
    a, b = tab(T, 4), tab(r, 3)
    return e + [
        f"README, Ipoteza {k}: capitolul {b.get(k)}, în lucrare {a[k]}"
        for k in a
        if a[k] != b.get(k)
    ]


@test(
    "Fiecare fișier are o singură licență, iar citarea și regulile de contribuție corespund lucrării"
)
def _():
    from fnmatch import fnmatchcase

    l = (R / "LICENSE").read_text(encoding="utf8")
    K = {
        m[1]: re.findall(r"`([^`]+)`", m[2])
        for m in re.finditer(r"(?ms)^(\d)\. [^\n]+\n.*?^   Se aplică: (.*?)\n\n", l)
    }
    if sorted(K) != ["1", "2", "3", "4"]:
        return [f"LICENSE: categorii găsite {sorted(K)}"]
    # în cârligele git și în arhive nu există .git: directorul conține exact fișierele versiunii
    F = (
        [f for f in git("-c", "core.quotePath=false", "ls-files").stdout.split("\n") if f]
        if (R / ".git").exists()
        else [
            f
            for f in (p.relative_to(R).as_posix() for p in R.rglob("*") if p.is_file())
            if not f.startswith("texte_externe") and "__pycache__" not in f
        ]
    )
    are = (
        lambda f, p: f.startswith(p)
        if p.endswith("/")
        else fnmatchcase(f, p) and f.count("/") == p.count("/")
    )
    e = []
    for f in F:
        c = [k for k, P in K.items() if any(are(f, p) for p in P)]
        if len(c) != 1:
            e.append(
                f"LICENSE: {f} "
                + (f"apare în categoriile {c}" if c else "nu intră în nicio categorie")
            )
    e += [
        f"LICENSE: „{p}” nu corespunde niciunui fișier"
        for P in K.values()
        for p in P
        if not any(are(f, p) for f in F)
    ]
    c = (R / "CITATION.cff").read_text(encoding="utf8")
    z = json.loads((R / ".zenodo.json").read_text(encoding="utf8"))
    titlu = re.sub(r" \(Working Paper v[\d.]+\)$", "", z["title"])
    v = re.search(r"\*\*Working Paper v([\d.]+)", T)[1]
    doi = re.search(r"Concept DOI: `([^`]+)`", T)[1]
    camp = lambda k: [x.strip().strip('"') for x in re.findall(rf"(?m)^ *{k}: ([^#\n]+)", c)]
    for k, x in (("title", titlu), ("doi", doi)):
        e += [f"CITATION.cff: {k} este {camp(k)}"] if set(camp(k)) != {x} else []
    e += (
        [f"CITATION.cff: versiunea {camp('version')}, {camp('number')}; în lucrare v{v}"]
        if camp("version") != ["v" + v] or camp("number") != [f"Working Paper v{v}"]
        else []
    )
    e += (
        [f"CITATION.cff: data {camp('date-released')}, în .zenodo.json {z['publication_date']}"]
        if camp("date-released") != [z["publication_date"]]
        or [camp("year")[0], camp("month")[0].zfill(2)] != z["publication_date"].split("-")[:2]
        else []
    )
    e += [
        f"LICENSE: versiunile {x}, în lucrare v{v}"
        for x in [set(re.findall(r"Working Paper v([\d.]*\d)", l))]
        if x != {v}
    ]
    g = (R / "CONTRIBUTING.md").read_text(encoding="utf8")
    e += [
        f"CONTRIBUTING.md: {f} nu există"
        for f in set(re.findall(r"\b((?:working-paper|scripturi|teste)/[\w./-]+\.\w+)", g))
        | set(re.findall(r"\]\((?!http)([^)]+)\)", g))
        if not (R / f).exists()
    ]
    return e + [
        f"CONTRIBUTING.md: opțiunea {o} nu există"
        for o in re.findall(r"(?m)^ +python3 -B teste/ruleaza\.py(.*)$", g)[0].split()
        if o not in (__doc__ or "").split()
    ]


@test("Caruselul cuprinde toate planșele, cu numărul, legenda, imaginea și ipoteza lor")
def _():
    F = re.findall(
        r'src:"(figuri/[^"]+)", cap:"([^"]+)"', (R / "assets/site.js").read_text(encoding="utf8")
    )
    h = (R / "index.html").read_text(encoding="utf8")
    L = {
        b.split("../")[-1]: a
        for a, b in re.findall(r"!\[(Figura \d[^\]]+)\]\(([^)]+)\)", T)
        if "/scheme/" not in b
    }
    e = [f"{f}: legenda de pe site nu este cea din lucrare" for f, c in F if L.get(f) != c] + [
        f"{f} lipsește din lista planșelor" for f in L if f not in dict(F)
    ]
    TI = tinte_ipoteze()
    P = re.findall(r'(?s)<figure class="car-pag".*?</figure>', h)
    M = re.findall(
        r'class="car-mini" aria-label="Figura (\w+), ([^"]+)"><img src="figuri/mini/([^"]+)"[^>]*/><span><b>(\w+)</b> ([^<]+)</span>',
        h,
    )
    if not len(P) == len(M) == len(L):
        e.append(f"{len(L)} planșe în lucrare, {len(P)} în carusel, {len(M)} miniaturi")
    for i, (p, m) in enumerate(zip(P, M), 1):
        src = re.search(r'<img src="([^"]+)"', p)[1]
        n = re.search(r"<strong>Figura (\w+)</strong>", p)[1]
        K = {int(x) for x in re.findall(r"openLightboxByIdx\((\d+)\)", p)}
        et = re.search(r'class="car-et">([^<]+)', p)[1]
        u = re.search(r'<a href="([^"#]+)#([^"]+)">Analiza', p)
        if not L.get(src, "").startswith(f"Figura {n} —"):
            e.append(f"planșa {i}: imaginea {src} are legenda Figurii {n}")
        if not u:
            e.append(f"Figura {n}: lipsește legătura „Analiza” către capitol")
            continue
        if {F[k][0] for k in K} != {src}:
            e.append(f"Figura {n}: mărirea deschide altă planșă")
        if (m[0], m[3], m[1], "figuri/" + m[2]) != (n, n, m[4], src):
            e.append(f"Figura {n}: miniatura este {m}")
        if f'aria-label="{i} din {len(P)}"' not in p:
            e.append(f"Figura {n}: poziția din carusel este greșită")
        q = re.search(r"enunt ([IVX]+)", p)
        if q and (et != f"Ipoteza {q[1]}" or f"{u[1]}#{u[2]}" != TI.get(q[1])):
            e.append(
                f"Figura {n}: eticheta „{et}”, enunțul Ipotezei {q[1]} și linkul {u[1]}#{u[2]} nu se potrivesc"
            )
        if f'id="{u[2]}"' not in (R / u[1]).read_text(encoding="utf8"):
            e.append(f"Figura {n}: {u[1]}#{u[2]} nu există")
    return e


FARA_STIL = {
    "prev",
    "fisa-id",
    "rel-t",
    "biblio",
    "chip-n",
    "sort-ind",
    "t1",
    "r1",
    "r2",
    "r3",
}  # folosite de scripturi sau ca repere, fără înfățișare proprie


@test(
    "Prima pagină prezintă obiectul și ipotezele înaintea rezultatelor, iar titlurile nu sunt întrebări sau propoziții colocviale"
)
def _():
    import html

    h = (R / "index.html").read_text(encoding="utf8")
    O = [
        "planse",
        "metoda",
        "ipoteze",
        "sinteza",
        "intrebari-metodologice",
        "cuprins",
        "despre",
        "citare",
    ]
    P = [h.find(f'<section id="{x}"') if x != "planse" else h.find('id="planse"') for x in O]
    e = (
        [f"index.html: ordinea secțiunilor {[x for _, x in sorted(zip(P, O))]}, nu {O}"]
        if -1 in P or P != sorted(P)
        else []
    )
    curat = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>|[*`]", "", s))).strip()
    L = [
        ("lucrarea", x)
        for x in re.findall(r"(?m)^#{2,4} (.+)$", T)
        + re.findall(r"(?m)^\*\*([^*\n]{4,90}[.?])\*\*", T)
        + re.findall(r"!\[Figura \d+ — ([^\]]+)\]", T)
    ]
    for f in sorted(R.glob("*.html")):
        L += [
            (f.name, x)
            for x in re.findall(r"(?s)<h[2-4][^>]*>(.*?)</h[2-4]>", f.read_text(encoding="utf8"))
        ]
    for f, x in L:
        x = re.sub(r"^(?:\d+\.|[IVX]+\.|[A-Z]\.\d+)\s*", "", curat(x))
        if x.endswith("?") or re.match(
            r"(?:Ce|Cine|Cum|Cât|Câte|Câți|De ce|De unde|Unde|Când)\b", x
        ):
            e.append(f"{f}: „{x[:90]}”")
    return e


@test("Figura citată lângă un fișier de date este desenată din acel fișier")
def _():
    I = {n: Path(f).name for n, f in re.findall(r"!\[Figura (\d+) — [^\]]+\]\(([^)]+)\)", T)}
    S = [cod.text(s) for s in sorted((R / "scripturi").glob("*.py"))]
    e = []
    k = 0
    for f in sorted(R.glob("*.html")):
        for c, n in (
            (c, n)
            for li in re.findall(r"(?s)<li>(.*?)</li>", f.read_text(encoding="utf8"))
            for c in re.findall(r'href="date/([\w-]+\.csv)"', li)
            for n in re.findall(r"\(Figura (\d+)\)", li)
        ):
            k += 1
            if not any(c in s and I.get(n, "?") in s for s in S):
                e.append(f"{f.name}: {c} este trimis la Figura {n}, desenată din alte date")
    return e if k else ["nicio pereche fișier–figură nu a fost găsită"]


@test("Fiecare clasă folosită pe site are un stil")
def _():
    st = lambda s: set(re.findall(r"\.(-?[A-Za-z_][\w-]*)", s))
    C = st(
        "".join(
            (R / f).read_text(encoding="utf8") for f in ("assets/site.css", "assets/figuri.css")
        )
    )
    e = []
    for p in sorted(R.glob("*.html")):
        s = p.read_text(encoding="utf8")
        F = (
            {c for a in re.findall(r'class="([^"${}]*)"', s) for c in a.split()}
            - C
            - st(" ".join(re.findall(r"(?s)<style.*?</style>", s)))
            - FARA_STIL
        )
        e += [
            f"{p.name}: clasa „{c}” nu are stil"
            for c in sorted(F)
            if not re.fullmatch(r"fx-[mgc]\d+", c)
        ]
    return e


@test("Niciun element nu iese din ecran, de la 360 la 1440 px", "publicare")
def _():
    import genereaza_figuri, latime

    try:
        c = genereaza_figuri.chrome()
    except SystemExit:
        return None  # pe GitHub nu există Chromium
    return latime.depasiri(R, c)


@test("Figurile explicative corespund datelor, lucrării și imaginilor lor")
def _():
    sys.path.insert(0, str(R / "scripturi"))
    import genereaza_figuri as G

    try:
        X = {k: G.figura(k) for k in G.FIGURI}
    except ValueError as x:
        return [f"o figură nu se mai poate compune: {x}"]
    e = [t for _, t in G.probleme()]
    A = {
        m[2].upper(): m[1]
        for m in re.finditer(r"!\[Figura (\d+) — [^\]]+\]\(\.\./figuri/scheme/([mgc]\d+)\.png\)", T)
    }
    if list(A) != list(X):
        return e + [f"figurile din lucrare sunt {list(A)}"]
    P = {"M": "metodologie.html", "G": "ghid.html", "C": "concluzii.html"}
    norma = lambda t: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).replace("\xa0", " ")
    for (
        k,
        x,
    ) in X.items():  # orice cifră din figură se află în capitolul ei; sunt exceptate gradațiile axelor și fragmentele de document, citite direct din fișier
        cap = re.search(rf"(?ms)^## (\d+)\.(?:(?!^## ).)*?!\[Figura {A[k]} —", T)[1]
        C = re.search(rf"(?ms)^## {cap}\. .*?(?=^## )", T)[0]
        C = re.sub(r"!\[.*?\]\(.*?\)", "", C)
        t = re.sub(r"OFF-2019, L[\d–]+|Partea [IVX]+, L\d+", "", norma(G.fara_gradatii(x)))
        lipsa = [
            n
            for n in dict.fromkeys(re.findall(r"(?<![\w,.])\d+(?:[.,]\d+)*", t))
            if not re.search(
                rf"(?<![\d,.]){re.escape(n)}(?![\d]|[,.]\d)", C.replace("–", " ").replace("`", "")
            )
        ]
        e += [f"Figura {k}: {n} nu se află în capitolul {cap}" for n in lipsa]
        h = (R / P[k[0]]).read_text(encoding="utf8")
        m = re.findall(rf'(?s)<figure class="fx-fig" id="fig-{k.lower()}">(.*?)</figure>', h)
        if (
            len(m) != 1
            or f"<strong>Figura {A[k]}</strong>" not in m[0]
            or re.sub(r"\W", "", norma(x))
            not in re.sub(r"\W", "", norma(m[0]).replace("↗", "").replace("&#8599;", ""))
        ):
            e.append(f"{P[k[0]]}: Figura {k} lipsește sau diferă de cea calculată")
        if "assets/figuri.css" not in h:
            e.append(f"{P[k[0]]}: lipsesc stilurile figurilor")
        if re.search(r"<p[\s>]", x):
            e.append(f"Figura {k} conține <p> și ar prelua stilul paginii")
    return e


@test("Fiecare fotografie are autor, sursă, regim juridic și temeiul identificării")
def _():
    h = (R / "actori.html").read_text(encoding="utf8")
    F = {p.stem for p in (R / "img-actori").glob("*.jpg")}
    e = []
    fise = {
        m[1]: m[2]
        for m in re.finditer(
            r'<details class="actor" id="actor-([a-z-]+)"(.*?)(?=<details class="actor|</section>)',
            h,
            re.S,
        )
    }
    if len(fise) != 30:
        e.append(f"actori.html: {len(fise)} fișe, nu 30")
    folosite = set(re.findall(r"img-actori/([a-z-]+)\.jpg", h))
    e += [
        f"img-actori/{x}.jpg: " + ("nefolosită în actori.html" if x in F else "lipsește")
        for x in sorted(F ^ folosite)
    ]
    for i, f in fise.items():
        m = re.search(r"<figcaption>(.*?)</figcaption>", f, re.S)
        c = m[1] if m else ""
        if (i in F) != bool(c):
            e.append(f"{i}: fotografie fără credit sau credit fără fotografie")
            continue
        if not c:
            continue
        if f"img-actori/{i}.jpg" not in f:
            e.append(f"{i}: fișa arată altă fotografie")
        if h.count(c) < 2:
            e.append(f"{i}: creditul lipsește din lista „Creditele fotografiilor”")
        liber = "Wikimedia Commons" in c and 'rel="noopener license"' in c
        if not liber and not (
            "Identificare: " in c and "nu intră sub licența CC BY 4.0" in c and 'href="http' in c
        ):
            e.append(f"{i}: credit fără regim juridic, sursă sau temeiul identificării")
    for x in F:
        # din 27.12.2026 (hotărârea autorului) se publică și imaginile cu drepturi rezervate, dar creditul trebuie să spună cum se retrag
        if (
            x in fise
            and "Drepturile aparțin titularului" in fise[x]
            and "se retrage la cererea lui" not in fise[x]
        ):
            e.append(f"{x}: imagine cu drepturi rezervate, fără mențiunea retragerii la cerere")
        if b"Exif" in (R / f"img-actori/{x}.jpg").read_bytes()[:4000]:
            e.append(f"{x}.jpg: a păstrat metadatele fișierului original")
    rez = sum("Drepturile aparțin titularului" in f for f in fise.values())
    m = re.search(r"iar (\d+) au drepturi rezervate și se retrag la cererea titularului", h)
    if rez != (int(m[1]) if m else 0):
        e.append(
            f"actori.html: {rez} imagini cu drepturi rezervate, în text {m[1] if m else 'niciuna'}"
        )
    X = {x for x in F if "Drepturile aparțin titularului" in fise.get(x, "")}
    G = set(
        re.findall(
            r"^img-actori/([a-z-]+)\.jpg export-ignore$",
            (R / ".gitattributes").read_text(encoding="utf8"),
            re.M,
        )
    )
    e += [
        f"{x}: "
        + (
            "imagine cu drepturi rezervate, care ar intra în arhiva versiunii"
            if x in X
            else "exclusă din arhivă, deși nu are drepturi rezervate"
        )
        for x in sorted(X ^ G)
    ]  # hotărârea autorului, 27.12.2026
    if rez and "drepturi rezervate" not in (R / "LICENSE").read_text(encoding="utf8"):
        e.append("LICENSE: nu pomenește imaginile cu drepturi rezervate")
    e += [
        f"{f}: nu spune că fotografiile au alt regim juridic"
        for f in ("LICENSE", "README.md", ".zenodo.json", "index.html")
        if "img-actori/" not in (R / f).read_text(encoding="utf8")
    ]
    return e


@test("Tabelele de pe site nu stau într-o coloană îngustă")
def _():
    from html.parser import HTMLParser

    GOL = {"img", "br", "hr", "meta", "link", "input", "source", "wbr"}

    class P(HTMLParser):
        def __init__(s):
            super().__init__()
            s.st = []
            s.e = []

        def handle_starttag(s, n, at):
            c = (dict(at).get("class") or "").split()
            if "table-card" in c and any("spread" in x for x in s.st):
                s.e.append(s.getpos()[0])
            if n not in GOL:
                s.st.append(c)

        def handle_endtag(s, n):
            if n not in GOL and s.st:
                s.st.pop()

    e = []
    for f in sorted(x.name for x in R.glob("*.html")):
        p = P()
        p.feed((R / f).read_text(encoding="utf8"))
        e += [f"{f}:{n}: tabel în interiorul unei coloane; se mută după închiderea ei" for n in p.e]
    return e


def tinte_ipoteze():
    """Ipoteza → adresa ei pe site, din generatorul site-ului; numărul vine din titlul capitolului."""
    C = cod.valoare(R / "scripturi/genereaza_site.py", "TINTE")
    return {r: C[c] for c, r in re.findall(r"(?m)^## (\d+)\. Ipoteza ([IVX]+)\.", CORP)}


@test(
    "Secțiunile de la începutul părții I: fișele fiecărei ipoteze, cele 29 de fișe de lucru, tipurile de probă și cifrele exemplului"
)
def _():
    e = []
    H = lambda s: re.findall(r"HIP-\d{3}", s)
    sec = lambda a: (
        re.search(rf"(?ms)^###? {re.escape(a)}$(.*?)(?=^#{{1,3}} |\Z)", CORP) or ["", ""]
    )[1]
    S1, S2, F = (
        sec("Procedura de verificare a ipotezelor"),
        sec("Proveniența ipotezelor"),
        sec("Anexa F — Ipotezele de lucru care nu au fost reținute"),
    )
    if not (S1 and S2 and F):
        return [
            "lipsește una dintre secțiunile „Procedura de verificare a ipotezelor”, „Proveniența ipotezelor” sau Anexa F"
        ]
    # 1. tabelul ipotezelor față de titlurile capitolelor
    TIT = {
        r: H(x)
        for r, x in re.findall(
            r"(?m)^## \d+\. Ipoteza ([IVX]+)\. .*?\(((?:`HIP-\d+`(?: \+ )?)+)\)$", CORP
        )
    }
    TIT["II și III, București"] = H((re.search(r"(?m)^## \d+\. București\..*$", CORP) or [""])[0])
    TAB = {
        r: H(x) for r, x in re.findall(r"(?m)^\| ([IVX][^|]*?) \| ((?:`HIP-\d+`(?:, )?)+) \|", S2)
    }
    e += [
        f"Ipoteza {r}: tabelul din partea I dă {TAB.get(r)}, iar titlul capitolului, {TIT.get(r)}"
        for r in dict.fromkeys([*TIT, *TAB])
        if TAB.get(r) != TIT.get(r)
    ]
    # 2. cele 29 de fișe: reținute, rămase în Anexa E, abandonate
    ret = {h for x in TAB.values() for h in x}
    dosar = set(H(" ".join(re.findall(r"(?m)^### E\.\d+ .*$", CORP))))
    ab = re.findall(r"(?m)^\| `(HIP-\d{3})` \|", F)
    toate = {f"HIP-{k:03d}" for k in range(1, 30)}
    fis = {f.name[:7] for f in (R / "ipoteze").glob("HIP-*.md")}
    if (
        len(ab) != len(set(ab))
        or ret & dosar
        or ret & set(ab)
        or dosar & set(ab)
        or ret | dosar | set(ab) != toate
    ):
        e.append(
            f"cele 29 de fișe nu sunt împărțite fără rest: {len(ret)} reținute, {sorted(dosar)} în Anexa E, {len(ab)} în Anexa F; lipsesc {sorted(toate - ret - dosar - set(ab))}"
        )
    if fis != ret | dosar:
        e.append(f"directorul ipoteze/ diferă de fișele reținute: {sorted(fis ^ (ret | dosar))}")
    for tipar, val in (
        (r"Explorarea a produs (\d+) de ipoteze de lucru", 29),
        (r"Dintre cele (\d+) de fișe", 29),
        (r"fișe, (\d+) au fost grupate în cele zece ipoteze", len(ret)),
        (r"iar (\d+) au fost abandonate", len(ab)),
        (r"Cele (\d+) fișe abandonate", len(ab)),
    ):
        m = re.search(tipar, S2)
        if not m or int(m[1]) != val:
            e.append(f"partea I: „{tipar}” ar trebui să dea {val}; în text: {m and m[1]}")
    if (
        len(dosar) != 1
        or "una (`HIP-023`) este prezentată în Anexa E.8" not in S2
        or not re.search(r"(?m)^### E\.8 .*HIP-023", CORP)
    ):
        e.append("fișa rămasă în Anexa E nu mai este una singură, în E.8")
    m = re.search(
        r"Anexa enumeră cele (\d+) ipoteze de lucru care nu au fost reținute în lucrare, dintre cele (\d+)",
        F,
    )
    if not m or (int(m[1]), int(m[2])) != (len(ab), 29):
        e.append("Anexa F: numărul fișelor din introducere nu este cel din tabel")
    m = re.search(r"enumerate în Anexa F\. (.*?A unsprezecea,)", S2)
    n = (
        m
        and sum(
            {"Două": 2, "două": 2, "trei": 3, "una": 1}.get(w.strip(","), 0) for w in m[1].split()
        )
        + 1
    )
    if n != len(ab):
        e.append(f"partea I: motivele abandonării însumează {n}, iar Anexa F are {len(ab)} fișe")
    # ipoteza din afara celor 29 de fișe: un singur rând, ultimul, anunțat în introducere, în partea I și în engleză
    r = re.findall(r"(?m)^\| (`HIP-\d{3}`|—) \|(.*)$", F)
    en = (R / "working-paper/atlas-december-1989-short-en.md").read_text(encoding="utf8")
    if (
        [x for x, _ in r].count("—") != 1
        or r[-1][0] != "—"
        or not all(s in r[-1][1] for s in ("GRU sau KGB", "Nu poate fi verificată"))
    ):
        e.append("Anexa F: ipoteza examinată ulterior nu este pe ultimul rând, cu motivul ei")
    if (
        "înscrisă pe ultimul rând" not in F
        or "o ipoteză din afara celor 29 de fișe" not in S2
        or "GRU or KGB" not in en
    ):
        e.append(
            "ipoteza examinată ulterior nu este anunțată în introducerea Anexei F, în partea I și în versiunea engleză"
        )
    # 3. tabelul tipurilor de probă față de părțile lucrării
    P = {}
    k = None
    for l in CORP.split("\n"):
        if m := re.match(r"# Partea a II-a, [abc]\. Probă (\w+)", l):
            k = m[1]
            P[k] = ([], [])
        elif l.startswith("# "):
            k = None
        elif k and (m := re.match(r"## (\d+)\. (?:Ipoteza ([IVX]+)\.)?", l)):
            P[k][0].append(m[1])
            m[2] and P[k][1].append(m[2])
    for k, (c, r) in P.items():
        x = f"| {r[0]}–{r[-1]} (capitolele {c[0]}–{c[-1]}) |"
        rd = next((l for l in S1.split("\n") if l.startswith(f"| {k.capitalize()} |")), "")
        if not rd.endswith(x):
            e.append(f"tabelul tipurilor de probă, rândul „{k}”: ar trebui să se încheie cu „{x}”")
    if len(P) != 3:
        e.append(f"părțile cu probă: {list(P)}")
    # planșa etapelor (Figura 3): aceleași tipuri de probă, protocolul înaintea verificării, verdictul după ea
    F3 = cod.siruri(R / "scripturi/generate_macro_figures.py", "make_fig5")
    TF = [
        titlu
        for etapa, titlu in cod.perechi(R / "scripturi/generate_macro_figures.py", "make_fig5")
        if etapa.isdigit()
    ]
    e += [
        f"Figura 3 nu conține „{k} ({r[0]}–{r[-1]})”"
        for k, (c, r) in P.items()
        if f"{k} ({r[0]}–{r[-1]})" not in F3
    ]
    if TF != [
        "Corpusul",
        "Ipotezele",
        "Protocolul și codificarea",
        "Verificarea, după tipul probei",
        "Verdictul",
        "Controlul și evaluarea",
    ] or f"{len(toate)} de fișe de lucru, zece ipoteze" not in F3.split("\n"):
        e.append(f"Figura 3: etapele sunt {TF}")
    # 4. exemplul Ipotezei III, din date
    E = citeste("date/teste_v4/t2_episoade.csv")
    C = [
        r for r in E if r["verificare_a"] == r["verificare_b"] and r["verificare_a"] in ("da", "nu")
    ]
    f = lambda v: (
        sum(r["foc"] == "da" for r in C if r["verificare_a"] == v),
        sum(r["verificare_a"] == v for r in C),
    )
    foc = sum(r["foc"] == "da" for r in E)
    for x in (
        f"{len(E)} întâlniri: {foc} cu foc și {len(E) - foc} fără foc",
        f"La {len(C)} de întâlniri, ambele au dat același răspuns",
        "în %d din %d de întâlniri când verificarea era posibilă și în %d din %d când nu era"
        % (*f("da"), *f("nu")),
    ):
        if x not in S1:
            e.append(f"exemplul Ipotezei III: „{x}” nu se află în secțiune")
    a, b = (
        re.search(p, x)
        for p, x in (
            (r"ca sursele să fi omis (\d+) întâlniri fără foc", CORP),
            (r"Dacă sursele ar fi omis (\d+) întâlniri fără foc", S1),
        )
    )
    if not (a and b and a[1] == b[1]):
        e.append("exemplul Ipotezei III: numărul omisiunilor diferă de cel din capitolul 10")
    return e


@test(
    "Autorul este același în lucrare, în engleză, în metadate și în licență, iar paginile site-ului nu îl numesc"
)
def _():
    m = re.search(r"(?m)^\*\*Autor:\*\* (\S+) (\S+) *$", T)
    if not m:
        return ["antetul lucrării nu numește autorul"]
    p, f = m.groups()
    n = f"{p} {f}"
    i = f"{f}, {p}"
    C = lambda x: (R / x).read_text(encoding="utf8")
    e = []
    for x, s in (
        ("working-paper/atlas-december-1989-short-en.md", f"**Author:** {n}\n"),
        ("README.md", f"**Autor:** {n}  \n"),
        ("LICENSE", f"„{n}, "),
        ("LICENSE", f"Copyright (c) 2026 {n} "),
    ):
        if s not in C(x):
            e.append(f"{x} nu conține „{s.strip()}”")
    for x in sorted(
        [*R.glob("*.html"), *R.glob("en/*.html")]
    ):  # paginile, inclusiv cea engleză, poartă numele proiectului (hotărârea autorului); lucrarea și PDF-urile sunt semnate
        t = x.read_text(encoding="utf8")
        a = re.findall(r'<meta name="author" content="([^"]*)"', t)
        if re.search(rf"{p}\s+{f}|{f},\s+{p}", t):
            e.append(f"{x.relative_to(R)}: pagina conține numele autorului")
        if a != ["Decembrie 1989 · Open Data" if x.parent == R else "December 1989 · Open Data"]:
            e.append(f"{x.relative_to(R)}: autorul din metadate este {a}")
    z = [c["name"] for c in json.loads(C(".zenodo.json"))["creators"]]
    c = re.findall(r"family-names: (\S+)\n +given-names: (\S+)", C("CITATION.cff"))
    if z != [i]:
        e.append(f".zenodo.json: {z}")
    if c != [(f, p)] * 2:
        e.append(f"CITATION.cff: {c}")
    for x, s in (
        (LP, f"**Autor:** {n}  \n**Despre autor:** {n} "),
        (
            "working-paper/atlas-december-1989-short-en.md",
            f"**Author:** {n}\n\n**About the author:** {n} ",
        ),
    ):
        if s not in (T if x == LP else C(x)):
            e.append(f"{x}: prezentarea autorului nu urmează după numele lui")
    if "<p>The author has worked " not in C("en/index.html").split("</header>")[0]:
        e.append("en/index.html: prezentarea autorului nu se află în antetul paginii")
    if not re.search(
        rf'<p class="hero-autor"><!-- [^>]*-->\s*Autorul ', C("index.html").split('id="planse"')[0]
    ):
        e.append("index.html: prezentarea autorului nu se află în antetul paginii")
    return e


@test("Ofițerii desemnați prin funcție sunt anunțați lângă Figura 23, în lucrare și pe planșă")
def _():
    F = [
        ofiter
        for ofiter, amprenta in cod.valoare(
            R / "scripturi/analyze_pillar2_pillar3.py", "SABLOANE_ACTORI"
        ).items()
        if isinstance(amprenta, str) and re.fullmatch("#[0-9a-f]{16}", amprenta)
    ]
    m = re.search(r"!\[Figura 23 [^\n]+\n\n([^\n]*desemnați prin funcție[^\n]*)", CORP)
    e = [] if m else ["Figura 23: lipsește nota despre ofițerii desemnați prin funcție"]
    if m:
        e += [f"nota de la Figura 23 nu îl indică pe {x}" for x in F if x not in m[1]] + (
            []
            if len(F) == 3 and " trei ofițeri" in m[1]
            else [f"nota de la Figura 23: în script sunt {len(F)} ofițeri desemnați prin funcție"]
        )
    return e + (
        []
        if "desemnat prin funcție" in cod.siruri(R / "scripturi/generate_pillar3_figures.py")
        else ["planșa 23 nu precizează desemnarea prin funcție"]
    )


@test("Etapele verificării statistice: schema are șase etape în două faze, în lucrare și pe site")
def _():  # cifrele exemplului sunt verificate la secțiunile de la începutul părții I
    s = re.search(
        r"(?ms)^\| Etapa \| Conținutul \| Aplicarea la Ipoteza III \| Exemplu \|\n.*?\n\n", CORP
    )
    k = re.search(
        r'(?s)<div class="table-card etape">.*?</table>',
        (R / "metodologie.html").read_text(encoding="utf8"),
    )
    e = (
        []
        if s
        and re.findall(r"(?m)^\| (?:(\d)\. |\*\*(\w+))", s[0])
        == [
            ("", "Protocolul"),
            *((str(n), "") for n in range(1, 5)),
            ("", "Codificarea"),
            ("5", ""),
            ("6", ""),
        ]
        else ["etapele nu sunt 1–4 în protocol și 5–6 după el"]
    )
    return e + (
        []
        if k and len(re.findall(r'class="et-nr"', k[0])) == 6
        else ["metodologie.html: schema etapelor lipsește sau nu are șase etape"]
    )


@test("Ipotezele sunt numerotate în ordinea capitolelor, cu același cod HIP peste tot")
def _():
    e = []
    R_ = "I II III IV V VI VII VIII IX X".split()
    L = re.findall(r"(?m)^## (\d+)\. Ipoteza ([IVX]+)\. .*?\((`HIP[^)]*)\)$", CORP)
    cap = {r: c for c, r, _ in L}
    hip = {h: r for _, r, x in L for h in re.findall(r"HIP-\d+", x)}
    if [r for _, r, _ in L] != R_ or sorted(L, key=lambda x: int(x[0])) != L:
        e.append(f"ordinea din lucrare: {[(c, r) for c, r, _ in L]}")
    rm = (R / "README.md").read_text(encoding="utf8")
    for n, t in (("capitolul 1", CORP), ("README.md", rm)):
        T = re.findall(r"(?m)^\| \*\*([IVX]+)\*\* \|.*$", t)
        if T != R_:
            e.append(f"{n}: tabelul ipotezelor are ordinea {T}")
    for l in re.findall(r"(?m)^\| \*\*[IVX]+\*\* \|.*$", rm):
        r = re.match(r"\| \*\*([IVX]+)", l)[1]
        e += [
            f"README.md: {h} apare la Ipoteza {r}; în lucrare, {hip[h]}"
            for h in re.findall(r"\[(HIP-\d+)\]", l)
            if h in hip and hip[h] != r
        ]
    if re.findall(r"(?m)^### Ipoteza ([IVX]+)\.", rm) != R_:
        e.append("README.md: secțiunile ipotezelor nu sunt în ordine")
    # corespondența cu numerele vechi: capitolul 1, Anexa D și nota din protocoale spun același lucru
    v = re.search(
        r"\| Numărul actual \|(.+)\|\n.*\n\| \*\*Numărul din v3\.3–v4\.2\*\* \|(.+)\|", CORP
    )
    a = {x.strip(): y.strip() for x, y in zip(v[1].split("|"), v[2].split("|"))} if v else {}
    b = {
        r: (o, h, c)
        for r, o, h, c in re.findall(
            r"(?m)^\| ([IVX]+) \| ([IVX]+) \| [^|]+ \| ([^|]+) \| (\d+) \|$", ERATA
        )
    }
    if list(a) != R_ or sorted(a.values()) != sorted(R_):
        e.append(f"capitolul 1: corespondența este {a}")
    if a != {r: x[0] for r, x in b.items()}:
        e.append("Anexa D și capitolul 1 dau corespondențe diferite")
    e += [
        f"Anexa D: Ipoteza {r}: {h}, capitolul {c}"
        for r, (_, h, c) in b.items()
        if cap.get(r) != c or {hip.get(x) for x in re.findall(r"HIP-\d+", h)} != {r}
    ]
    for f in sorted((R / "date").glob("protocol_*.md")):
        if (
            "Protocolul folosește numerele actuale ale ipotezelor (de la versiunea 4.3)"
            in f.read_text(encoding="utf8")
            and f.name in ("protocol_repetare_ipoteza1.md",)
        ):
            continue  # scris după renumerotare
        m = re.search(
            r"Ipotezele ([IVX, și]+) din acest text sunt Ipotezele ([IVX, și]+);",
            f.read_text(encoding="utf8"),
        )
        N = lambda s: re.findall(r"[IVX]+", s)
        if not m or dict(zip(N(m[2]), N(m[1]))) != {r: o for r, o in a.items() if r != o}:
            e.append(f"{f.name}: nota despre numerele ipotezelor lipsește sau este greșită")
    # fiecare trimitere „Ipoteza N” de lângă un cod HIP, un capitol sau o adresă a site-ului
    F = {
        "lucrarea": CORP,
        "README.md": rm,
        **{
            p.name: cod.text(p) if p.suffix == ".py" else p.read_text(encoding="utf8")
            for d, g in (("ipoteze", "*.md"), ("scripturi", "*.py"), (".", "*.html"))
            for p in (R / d).glob(g)
        },
        "ATRIBUIRE": (R / "date/ATRIBUIRE_SI_SURSE.md").read_text(encoding="utf8"),
    }
    TI = tinte_ipoteze()
    n = 0
    for f, t in F.items():
        if f == "anexe.html":
            t = t[: t.index('id="anexa-d"')] + t[t.index('id="resurse"') :]
        for r, h in [
            (x[0], x[1])
            for x in re.findall(r"Ipotez(?:a|ei) ([IVX]+)\b[^\n.;()<>]{0,12}(HIP-\d+)", t)
        ] + [(y, x) for x, y in re.findall(r"(HIP-\d+)`?[,)·; ]{1,3}Ipoteza ([IVX]+)\b", t)]:
            n += 1
            e += (
                [f"{f}: Ipoteza {r}, {h}; în lucrare, {hip[h]}"] if h in hip and hip[h] != r else []
            )
        for u, r in re.findall(
            r'<a [^>]*href="([^"]+)"[^>]*>(?:Ipoteza )?([IVX]+)(?: &#8594;)?</a>', t
        ):
            n += 1
            e += (
                [f"{f}: linkul „{r}” duce la {u}; ar trebui {TI[r]}"]
                if r in TI and u != TI[r] and u != "#" + TI[r].split("#")[1]
                else []
            )
    # câmpul „Ipoteza:” al fiecărei fișe; București și fișele din Anexa A nu dau numele unui capitol
    for p in sorted((R / "ipoteze").glob("HIP-*.md")):
        h = p.name[:7]
        m = re.search(
            r"(?:Ipotez(?:a|ei)|\*\*Ipoteza:\*\*) ([IVX]+)\b", "\n".join(F[p.name].split("\n")[:12])
        )
        if h in hip:
            n += 1
            e += (
                [f"{p.name}: câmpul „Ipoteza” este {m and m[1]}; în lucrare, {hip[h]}"]
                if not m or m[1] != hip[h]
                else []
            )
    for f in ("pilon1.html", "pilon2.html", "pilon3.html"):
        for i, k, r in re.findall(
            r'(?s)<section id="(hip-\d+)" class="band[^>]*>.*?Capitolul (\d+) .*?<span class="roman">([IVX]+)\.',
            F[f],
        ):
            n += 1
            e += (
                [f"{f}: secțiunea {i} este Ipoteza {r}, capitolul {k}"]
                if TI.get(r) != f"{f}#{i}" or cap[r] != k
                else []
            )
        for i, r in re.findall(
            r'class="jump-pill" href="#(hip-\d+)"><span class="jp-num">([IVX]+)<', F[f]
        ):
            n += 1
            e += [f"{f}: butonul {r} duce la {i}"] if TI.get(r) != f"{f}#{i}" else []
    # cuprinsul primei pagini, butoanele și secțiunile fiecărei pagini urmează ordinea lucrării
    O = [
        (
            "index.html, cuprins",
            [int(x) for x in re.findall(r'class="tl-code">(?:<!--.*?-->)?(\d+)', l)],
        )
        for l in re.findall(r'(?s)<ul class="toc-list">.*?</ul>', F["index.html"])
        if re.search(r'tl-code">(?:<!--.*?-->)?\d', l)
    ]
    O += [
        (f"{f}, {d}", [R_.index(x) for x in re.findall(x_, F[f])])
        for f in ("pilon1.html", "pilon2.html", "pilon3.html")
        for d, x_ in (
            ("butoane", r'class="jp-num">([IVX]+)<'),
            ("secțiuni", r'<span class="roman">([IVX]+)\.'),
        )
    ]
    e += [f"{f}: ordinea este {x}" for f, x in O if not x or x != sorted(x)]
    # Anexa A: lista de la început corespunde titlurilor
    A = {}
    [
        A.setdefault(r, []).append(s)
        for s, x in re.findall(r"(?m)^### ([AE]\.\d+) \(Ipotez(?:a|ele) ([IVX, și]+)\)", CORP)
        for r in re.findall(r"[IVX]+", x)
    ]
    Q = {
        r: re.findall(r"[AE]\.\d+", x)
        for r, x in re.findall(r"Ipoteza ([IVX]+) – ([AE\d., și]+?)(?=[;]|\. E\.1 )", CORP)
    }
    if A != Q:
        e.append(f"Anexa A: lista este {Q}, titlurile dau {A}")
    # o adresă publicată cu numărul vechi duce la ipoteza pe care o desemna
    for r, o in a.items():
        k = R_.index(o) + 1
        f = f"pilon{1 if k < 4 else 2 if k < 7 else 3}.html"
        m = re.search(rf'id="ipoteza-{k}" data-moved="([^"]+)"', F[f])
        x = m and (m[1] if ".html" in m[1] else f + m[1])
        if x != TI.get(r):
            e.append(f"{f}#ipoteza-{k} duce la {x}; ar trebui {TI.get(r)}")
    return e + ([] if n >= 60 else [f"numai {n} trimiteri verificate"])


@test("Cuprinsul primei pagini corespunde meniului, capitolelor și figurilor")
def _():
    c = lambda s: re.sub(r"\s+", " ", re.sub(r"<!--.*?-->|<[^>]+>|&nbsp;", " ", s)).strip()
    I = (R / "index.html").read_text(encoding="utf8")
    L = (
        (R / "working-paper/atlas-decembrie-1989-working-paper-v3.md")
        .read_text(encoding="utf8")
        .split("\n")
    )
    e = []
    O = list(
        dict.fromkeys(
            re.findall(r'href="(\w+\.html)"', re.search(r"(?s)<nav\b[^>]*>.*?</nav>", I)[0])
        )
    )[1:]
    G = re.split(
        r'<div class="toc-group[ "]',
        I[
            I.index('<div class="toc-grid">') : I.index(
                "</section>", I.index('<div class="toc-grid">')
            )
        ],
    )[1:]
    P = [re.search(r'class="toc-group-cta" href="([^"]+)"', g)[1] for g in G]
    e += [f"grupurile sunt {P}, iar meniul cere {O}"] if P != O else []
    cap = None
    FIG = {}
    CAP = []
    for l in L:
        if m := re.match(r"## (?:(\d+)\.|Anexa ([A-F])\b)", l):
            cap = m[1] or m[2]
            CAP.append(cap)
        elif m := re.match(r"!\[Figura (\d+) ", l):
            FIG.setdefault(cap, set()).add(int(m[1]))
    vaz = {}
    for f, g in zip(P, G):
        t = (R / f).read_text(encoding="utf8")
        h = c(re.search(r"(?s)<h1[^>]*>(.*?)</h1>", t)[1])
        h3 = c(re.search(r"(?s)<h3>(.*?)</h3>", g)[1])
        if not h.startswith(h3):
            e.append(f"{f} este numită „{h3}”, iar titlul ei este „{h}”")
        for h_, cod, rest in re.findall(
            r'(?s)<li><a href="([^"]+)"><span class="tl-code">(.*?)</span>\s*<span>(.*?)</span></a>',
            g,
        ):
            if h_.split("#")[0] != f:
                e.append(f"{f}: rândul „{c(rest)}” duce la {h_}")
            if "#" in h_ and f'id="{h_.split("#")[1]}"' not in t:
                e.append(f"{h_} nu există")
            x = re.search(r"\(Fig\. ([\d–, și]+)\)$", c(rest))
            s = set()
            for a, b in re.findall(r"(\d+)(?:–(\d+))?", x[1] if x else ""):
                s |= set(range(int(a), int(b or a) + 1))
            for k in c(cod).split(", "):
                vaz.setdefault(k, set()).update(s)
            if s and s != set().union(*(FIG.get(k, set()) for k in c(cod).split(", "))):
                e.append(f"capitolul {c(cod)}: figurile indicate sunt {sorted(s)}")
    e += [f"capitolul sau anexa {k} lipsește din cuprins" for k in CAP if k not in vaz] + [
        f"capitolul {k}: figurile {sorted(x)} nu sunt indicate"
        for k, x in FIG.items()
        if k in vaz and not x <= vaz[k]
    ]
    return e


@test("Linkurile de la sfârșitul paginilor urmează ordinea meniului")
def _():
    c = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>|&nbsp;", " ", s)).strip()
    P = {p.name: p.read_text(encoding="utf8") for p in R.glob("*.html")}
    e = []
    MEN = {
        f: list(
            dict.fromkeys(
                re.findall(r'href="(\w+\.html)"', re.search(r"(?s)<nav\b[^>]*>.*?</nav>", t)[0])
            )
        )
        for f, t in P.items()
    }
    O = MEN["index.html"]
    e += [f"{f}: meniul are altă ordine" for f, m in MEN.items() if m != O]
    e += [f"meniul nu cuprinde {sorted(set(P) - set(O))}"] if set(P) != set(O) else []
    H1 = {f: c(re.search(r"(?s)<h1[^>]*>(.*?)</h1>", t)[1]) for f, t in P.items()}
    CAPT = {
        f: re.search(
            r"(?:Capitol(?:ul|ele)|Anexele) (\d+(?:–\d+)?(?:(?:, | și )\d+)*|[A-F]–[A-F])",
            c(t[t.index("</nav>") :][:9000]),
        )
        for f, t in P.items()
    }
    for i, f in enumerate(O):
        N = re.findall(r'(?s)<nav class="pager-band".*?</nav>', P[f])
        L = (
            re.findall(
                r'(?s)<a class="pager-link (prev|next)" href="([^"]+)">.*?class="pager-title">(.*?)</span>\s*<span class="pager-sub">(.*?)</span>',
                N[0],
            )
            if len(N) == 1
            else []
        )
        v = ([("prev", O[i - 1])] if i else []) + [("next", O[(i + 1) % len(O)])]
        if [(a, b) for a, b, _, _ in L] != v:
            e.append(f"{f}: linkurile duc la {[(a, b) for a, b, _, _ in L]}, iar meniul cere {v}")
        for _, b, t, s in L:
            if b != "index.html" and not H1.get(b, "").startswith(c(t)):
                e.append(f"{f}: {b} este numită „{t}”, iar titlul ei este „{H1.get(b)}”")
            m = re.search(
                r"(?:Capitol(?:ul|ele)|Anexele) (\d+(?:–\d+)?(?:(?:, | și )\d+)*|[A-F]–[A-F])", s
            )
            if m and (not CAPT.get(b) or m[1] != CAPT[b][1]):
                e.append(f"{f}: {b} cuprinde {CAPT.get(b) and CAPT[b][0]}, nu {m[0]}")
    return e


@test("Fiecare rând pliabil de pe site are un semn vizibil")
def _():
    css = (R / "assets/site.css").read_text(encoding="utf8")
    e = []
    n = 0
    fara = lambda s: re.sub(r"(?s)/\*.*?\*/|@media print \{(?:[^{}]*\{[^{}]*\})*\s*\}", "", s)
    reguli = lambda s: [
        (a.strip(), b)
        for a, b in re.findall(r"([^{}]+)\{([^{}]*)\}", fara(s))
        if "summary" in a and "::" not in a
    ]
    B = dict(reguli(css))
    inchis, deschis = (
        re.search(r'background-image: url\("data:image/svg[^"]+"\)', B.get(s, ""))
        for s in ("main details > summary", "main details[open] > summary")
    )
    if not inchis or not deschis or inchis[0] == deschis[0]:
        e.append(
            "assets/site.css: lipsește semnul general sau este același la rândul închis și la cel deschis"
        )

    def verifica(f, s):
        for a, b in reguli(
            s
        ):  # o regulă proprie nu are voie să șteargă semnul; relațiile dintre actori au săgeata lor
            if re.search(r"(?:^|[;\s])background\s*:|background-image\s*:\s*none", b) and not (
                a.endswith("details.rel > summary")
                and re.search(
                    r'\.rel summary::before \{ content: ""',
                    (R / "actori.html").read_text(encoding="utf8"),
                )
            ):
                e.append(f"{f}: „{a}” șterge semnul")

    verifica("assets/site.css", css)
    for p in sorted(R.glob("*.html")):
        t = p.read_text(encoding="utf8")
        D = len(re.findall(r"<details\b", t))
        n += D
        verifica(p.name, "\n".join(re.findall(r"(?s)<style[^>]*>(.*?)</style>", t)))
        m = re.search(r"(?s)<main\b.*</main>", t)
        d = len(re.findall(r"<details\b", m[0] if m else ""))
        s = len(re.findall(r"<details\b[^>]*>\s*<summary\b", t))
        if D and (d != D or "assets/site.css" not in t):
            e.append(
                f"{p.name}: {D - d} rânduri pliabile sunt în afara conținutului sau pagina nu încarcă stilul comun"
            )
        if s != D:
            e.append(f"{p.name}: {D - s} rânduri pliabile nu au titlu")
    return e + ([] if n >= 50 else [f"numai {n} rânduri pliabile"])


@test("Figurile formează o singură serie, în ordinea apariției, cu același număr peste tot")
def _():
    e = []
    L = []
    c = ""
    for l in T.split("\n"):  # numărul, legenda, fișierul și capitolul sau anexa
        if m := re.match(r"## (?:(\d+)\.|Anexa)|### ([AE]\.\d+)", l):
            c = m[1] or m[2] or ""
        if m := re.match(r"!\[(?:Figura (\w+) — )?([^\]]+)\]\((?:\.\./)?([^)]+)\)", l):
            L.append((m[1], m[2], m[3], c))
    F = {f.split("/")[-1]: n for n, _, f, _ in L}
    LOC = {n: x for n, _, _, x in L}
    LEG = {n: x for n, x, _, _ in L}
    ord_ = [str(i) for i in range(1, len(L) + 1)]
    if [x[0] for x in L] != ord_:
        e.append(f"ordinea din lucrare: {[x[0] for x in L]}")
    b = (
        re.findall(
            r"(?m)^\| (\d+) \| ([MGC]?\d+[AB]?) \| [^|]+ \| (?:Anexa )?((?:[AE]\.)?\d+) \|$",
            ERATA.split("### Corespondența figurilor")[1].split("\n### ")[0],
        )
        if "### Corespondența figurilor" in ERATA
        else []
    )
    noi = [
        str(i)
        for x in re.findall(r"(?m)Figurile ([\d, –și]+) sunt noi\.", ERATA)
        for a, z in re.findall(r"(\d+)(?:–(\d+))?", x)
        for i in range(int(a), int(z or a) + 1)
    ]  # figurile fără număr vechi sunt enumerate într-o frază
    if (
        sorted([x[0] for x in b] + noi, key=int) != ord_
        or [x[0] for x in b] != sorted((x[0] for x in b), key=int)
        or len({x[1] for x in b}) != len(b)
    ):
        e.append(f"Anexa D: corespondența figurilor este {b}, iar cele noi sunt {noi}")
    e += [
        f"Anexa D: Figura {n} este în {LOC.get(n)}, nu în {x}" for n, _, x in b if LOC.get(n) != x
    ]
    # numărul vechi rămâne numai în erată; în rest, lângă un fișier, o legendă, un capitol sau o anexă, el este cel din lucrare
    S = {
        "lucrarea": CORP,
        **{
            str(p.relative_to(R)): cod.text(p)
            if p.suffix == ".py"
            else p.read_text(encoding="utf8")
            for g in (
                "*.html",
                "README.md",
                "ipoteze/*.md",
                "scripturi/*.py",
                "assets/site.js",
                "date/ATRIBUIRE_SI_SURSE.md",
            )
            for p in R.glob(g)
        },
    }
    n = 0
    for f, t in S.items():
        if f == "anexe.html":
            t = t[: t.index('id="anexa-d"')] + t[t.index('id="resurse"') :]
        e += [
            f"{f}: numerotare veche, „{x}”"
            for x in re.findall(r"\bFig(?:ura|urile|\.) (?:[MGC]\d|\d+[AB])\b", t)
        ]
        for x in re.findall(r"\bFig(?:ura|\.) (\d+)\b", t):
            n += 1
            e += [] if x in LOC else [f"{f}: Figura {x} nu există"]
        P = (
            [(x, y) for x, y in re.findall(r"\bFig(?:ura|\.) (\d+)\s*->\s*(\w+\.png)", t)]
            + [(x, y) for x, y in re.findall(r"!\[Figura (\d+) — [^\]]+\]\([^)]*?(\w+\.png)\)", t)]
            + [
                (x, y)
                for x, y in re.findall(
                    r'aria-label="(?:Mărește )?Figura (\d+)[^"]*">\s*<img src="[^"]*?(\w+\.png)"', t
                )
            ]
            + [
                (x, y)
                for y, x in re.findall(
                    r'src:\s*"[^"]*?(\w+\.png)",(?:\s*alt: "[^"]*",)?\s*cap:\s*"(?:<strong>)?Figura (\d+)',
                    t,
                )
            ]
        )
        for x, y in P:
            n += 1
            e += (
                [f"{f}: {y} este numită Figura {x}; în lucrare, {F.get(y)}"]
                if F.get(y) != x
                else []
            )
        for x, y in re.findall(r'Figura (\d+)(?:</strong>)? — ([^<"\]\n]{12,}?)(?=\.?[<"\]\n])', t):
            n += 1
            e += (
                [f"{f}: legenda Figurii {x} este „{y[:60]}”"]
                if x in LEG
                and not LEG[x].replace("`", "").startswith(y.rstrip(".").replace("&nbsp;", " "))
                else []
            )
        for y, x in re.findall(r"(?:capitolul|Anexa) ((?:[AE]\.)?\d+), Figura (\d+)", t):
            n += 1
            e += [f"{f}: Figura {x} este în {LOC.get(x)}, nu în {y}"] if LOC.get(x) != y else []
    # „(Fig. N)” din cuprinsul primei pagini și din butoane
    TI = {
        adresa: capitol
        for capitol, adresa in cod.valoare(R / "scripturi/genereaza_site.py", "TINTE").items()
        if capitol.isdigit()
    }
    for f in ("index.html", "pilon1.html", "pilon2.html", "pilon3.html"):
        for u, x in re.findall(
            r'href="([\w.]*#[\w-]+)"><span class="(?:tl-code|jp-num)">.*?\(Fig\. ([^)]+)\)', S[f]
        ):
            c = TI.get(u if u[0] != "#" else f + u)
            N = re.findall(r"\d+", x)
            n += 1
            if u == "anexe.html#anexele-a-e":
                c = (
                    LOC.get(N[0]) if [LOC.get(k, "")[:1] for k in N] == ["A", "E"] else None
                )  # un singur rând pentru cele două anexe
            e += (
                [f"{f}: {u}, capitolul {c}: Fig. {x}"]
                if LOC.get(N[0]) != c or any(k not in LOC for k in N)
                else []
            )
    # planșele se răsfoiesc în ordinea numerelor
    for f, x in (
        ("assets/site.js", re.findall(r'cap:"Figura (\d+)', S["assets/site.js"])),
        (
            "index.html, planșe",
            re.findall(r'class="car-leg">.*?<strong>Figura (\d+)', S["index.html"]),
        ),
        (
            "index.html, miniaturi",
            re.findall(r'class="car-mini" aria-label="Figura (\d+)', S["index.html"]),
        ),
        ("README.md", re.findall(r"(?m)^!\[Figura (\d+)", S["README.md"])[:2]),
    ):
        if x != sorted(x, key=int):
            e.append(f"{f}: ordinea planșelor este {x}")
    return e + ([] if n >= 150 else [f"numai {n} trimiteri verificate"])


@test(
    "Anexele A și E: fiecare secțiune are un singur loc, în ordinea ipotezelor, iar trimiterile vechi duc la conținutul lor"
)
def _():
    O = "I II III IV V VI VII VIII IX X".split()
    H = [
        (k, re.findall(r"\b[IVX]+\b", x) if x.startswith("Ipotez") else [])
        for k, x in re.findall(r"(?m)^### ([AE]\.\d+) \(([^)]*)\)", CORP)
    ]
    S = dict(H)
    e = []
    for a in "AE":
        k = [x for x, _ in H if x[0] == a]
        v = [
            max(map(O.index, h), default=-1) for x, h in H if x[0] == a
        ]  # o secțiune comună stă la ultima dintre ipotezele ei
        e += (
            [f"Anexa {a}: secțiunile sunt {k}"]
            if k != [f"{a}.{i}" for i in range(1, len(k) + 1)]
            else []
        )
        e += [f"Anexa {a} nu urmează ordinea ipotezelor: {v}"] if v != sorted(v) else []
    # o secțiune citată într-un capitol sau într-o fișă ține de ipoteza ei; un număr vechi ar duce la altă ipoteză
    ALTE = {("X", "E.10")}  # capitolul 18 trimite la anchetele incomplete
    for r, x in re.findall(r"(?ms)^## \d+\. Ipoteza ([IVX]+)\. .*?\n(.*?)(?=^#{1,2} )", CORP):
        e += [
            f"Ipoteza {r}: trimite la {k}, care ține de {S.get(k)}"
            for k in re.findall(r"(?<![\w.`–])[AE]\.\d+\b", x)
            if r not in S.get(k, []) and (r, k) not in ALTE
        ]
    hip = {
        h: r
        for r, x in re.findall(r"(?m)^## \d+\. Ipoteza ([IVX]+)\. .*?\((`HIP[^)]*)\)$", CORP)
        for h in re.findall(r"HIP-\d+", x)
    }
    n = 0
    for p in sorted((R / "ipoteze").glob("*.md")):
        t = p.read_text(encoding="utf8")
        K = re.findall(r"(?<![\w.`–])[AE]\.\d+\b", t)
        h = p.name[:7]
        n += len(K)
        e += [f"{h}: Anexa {k} nu există" for k in set(K) - set(S)]
        if h in hip and K and hip[h] not in S.get(K[0], []):
            e.append(
                f"{h} (Ipoteza {hip[h]}): prima trimitere este la {K[0]}, care ține de {S.get(K[0])}"
            )
    # site-ul: o singură secțiune pentru fiecare titlu, cu eticheta anexei ei; adresele vechi, după tabelul din Anexa D
    P = {p.name: p.read_text(encoding="utf8") for p in R.glob("*.html")}
    L = {}
    for f, t in P.items():
        for c, d, x, k in re.findall(
            r'<details class="annex (\w+)" id="(metoda|dosar)-([ae]\d+)"[^>]*>\s*<summary>Anexa <!-- lucrare: ([AE]\.\d+) \|',
            t,
        ):
            L.setdefault(k, []).append((f, f"{d}-{x}"))
            e += (
                [f"{f}: {d}-{x} are eticheta {c} și textul {k}"]
                if c != d or (d == "metoda") != (k[0] == "A") or k.replace(".", "").lower() != x
                else []
            )
        a = re.sub(r"(?s)<!-- lucrare: (?:ER|D) \|.*?<!-- /lucrare -->", "", t)
        e += [
            f"{f}: Anexa {k} nu există"
            for k in set(re.findall(r"Anex(?:a|ei) ([AE]\.\d+)\b", a)) - set(S)
        ]  # istoricul și erata păstrează numerele vechi
    e += [f"{k}: pe site apare de {len(L.get(k, []))} ori" for k in S if len(L.get(k, [])) != 1]
    d = ERATA.split("### Corespondența anexelor")[1].split("\n### ")[0]
    V = {
        a: re.findall(r"[AE]\.\d+", b) for a, b in re.findall(r"(?m)^\| (A\.\d+) \| ([^|]+) \|", d)
    }
    if sorted(V, key=lambda x: int(x[2:])) != [f"A.{i}" for i in range(1, 15)]:
        e.append(f"Anexa D: corespondența anexelor cuprinde {list(V)}")
    e += (
        [
            f"Anexa D: secțiunile noi {sorted(set(S) - {x for y in V.values() for x in y})} nu sunt anunțate"
        ]
        if {x for x in S if x not in {z for y in V.values() for z in y}}
        != set(re.findall(r"[AE]\.\d+", re.search(r"Secțiunile (.+?) sunt noi", d)[1]))
        else []
    )
    for f, t in P.items():
        for a, g, y in re.findall(r'<span id="anexa-(a\d+)" data-moved="([^"#]*)#([^"]+)"', t):
            n += 1
            k = "A." + a[1:]
            e += (
                [f"{f}#anexa-{a} duce la {g or f}#{y}, nu la {V.get(k)}"]
                if (g or f, y) not in [z for x in V.get(k, []) for z in L.get(x, [])]
                else []
            )
    q = re.search(r"Cele (\d+) de corecturi introduse în versiunile 3\.2–4\.2", ERATA)
    X = ERATA.split("### Corecturi introduse în v4.3")[0]
    X = X[X.index("### Corecturi introduse în v3.2") :].split("\n## ")[0].split("\n### Coresp")[0]
    m = sum(l.startswith("|") for l in X.split("\n")) - 2 * len(re.findall(r"(?m)^\|[-:| ]+\|$", X))
    if not q or int(q[1]) != m:
        e.append(f"Anexa D anunță {q and q[1]} corecturi până la v4.2; fișierul cuprinde {m}")
    return e + ([] if n > 40 else [f"numai {n} trimiteri verificate"])


@test("Textul introductiv al unei pagini prezintă ipotezele ei")
def _():
    e = []
    R_ = "I II III IV V VI VII VIII IX X".split()
    for f in ("pilon2.html", "pilon3.html"):
        s = (R / f).read_text(encoding="utf8")
        a, b = re.search(r"Ipotezele ([IVX]+)–([IVX]+)</span>", s).groups()
        ale = set(R_[R_.index(a) : R_.index(b) + 1])
        lead = re.search(r'(?s)<p class="page-lead">(.*?)</p>', s)[1]
        gasite = set(re.findall(r"\(([IVX]+)[,)]", lead))
        if gasite != ale:
            e.append(f"{f}: pagina are {sorted(ale)}, textul introductiv {sorted(gasite)}")
    return e


@test("Nota unui tabel stă sub tabelul ei și apare o singură dată pe pagină")
def _():
    e = []
    for f in sorted(R.glob("*.html")):
        h = f.read_text(encoding="utf8")
        N = [
            re.sub(r"<[^>]+>", "", x).strip()
            for x in re.findall(r'<p class="table-note"[^>]*>(.*?)</p>', h, re.S)
        ]
        e += [
            f"{f.name}: nota „{x[:70]}” apare de {N.count(x)} ori"
            for x in sorted(set(N))
            if x and N.count(x) > 1
        ]
        e += [
            f"{f.name}: zona „{z}” are în text o notă fără tabelul ei"
            for z, x in re.findall(r"<!-- lucrare: ([^>]*?) -->(.*?)<!-- /lucrare -->", h, re.S)
            if re.search(r"\| (?:text|intro)\b", z)
            and "tabele" not in z
            and 'class="table-note"' in x
        ]
    return e


@test("Capitolele sunt în ordine")
def _():
    n = [int(x) for x in re.findall(r"^## (\d+)\. ", CORP, re.M)]
    return [] if n == sorted(set(n)) else [f"ordinea capitolelor: {n}"]


@test("Niciun nume al persoanelor protejate nu apare în fișierele publice")
def _():
    n = nume_protejate.lista()
    if n is None:
        return (
            None
            if "--fara-lista-nume" in ARG
            else [
                "lipsește lista locală handoff-v3.3/nume-protejate.txt; pe GitHub se folosește --fara-lista-nume"
            ]
        )
    return NUME


@test("Numerotarea capitolelor nu are goluri", "publicare")
def _():
    n = [int(x) for x in re.findall(r"^## (\d+)\. ", CORP, re.M)]
    return (
        []
        if n == list(range(1, len(n) + 1))
        else [f"lipsesc capitolele {sorted(set(range(1, max(n) + 1)) - set(n))}"]
    )


@test("Textul site-ului este cel din lucrare")
def _():
    P, D, S = suprafete.suprafete(figuri=False)
    n, e = suprafete.text_vechi(P, S, suprafete.admise()[0], D)
    return ([f"{len(e)} din {n} fraze ale site-ului diferă de lucrare:"] if e else []) + e


@test("Cifrele controlului de citate din capitolul 3 sunt cele calculate", "publicare")
def _():
    o = IES["audit_citate.py"].stdout
    R3 = lambda n: [int(x) for x in re.search(rf"(?m)^{n} +([\d ]+)$", o)[1].split()]
    l, w, t = R3("lucrare"), R3("pagini HTML"), R3("total")
    s = lambda x: f"{x:,}".replace(",", ".")
    sc = re.search(r"(\d+) numai după transcrierea.*?; (\d+) sub 12 caractere", o)
    C = lambda f: (R / f).read_text(encoding="utf8")
    n, r, x = s(t[0]), s(t[1] + t[2]), s(t[3])
    de = (
        lambda k: "de " if k % 100 == 0 or k % 100 > 19 else ""
    )  # „601 citate”, dar „474 de citate”
    L = [
        (
            "capitolul 3",
            CORP,
            f"{n} {de(t[0])}ocurențe ({s(l[0])} în lucrare și {s(w[0])} pe site), {r} reproduc surse",
        ),
        ("capitolul 3", CORP, f"Celelalte {x} sunt titluri"),
        ("capitolul 3", CORP, f"mai scurte de 12 caractere, {sc[2]} la număr"),
        ("capitolul 3", CORP, f"În {sc[1]} de cazuri, comparația"),
        ("antetul lucrării", T, f"{r} {de(t[1] + t[2])}citate în lucrare și pe site"),
        ("anexe.html", C("anexe.html"), f"{r} {de(t[1] + t[2])}citate în lucrare și pe site"),
        (
            "README",
            C("README.md"),
            f"{n} {de(t[0])}texte între ghilimele, dintre care {r} sunt citate",
        ),
        (
            "Figura 1",
            cod.siruri(R / "scripturi/generate_macro_figures.py"),
            f"{n} {de(t[0])}texte între ghilimele",
        ),
        (
            "Figura 1",
            cod.siruri(R / "scripturi/generate_macro_figures.py"),
            f"{r} {de(t[1] + t[2])}citate din surse, regăsite la locul indicat; {x} declarate separat",
        ),
    ]
    if not EXT:
        # celelalte cifre se pot calcula numai cu texte_externe/
        L = [x for x in L if x[2].startswith("Celelalte") or x[2].endswith("între ghilimele")]
    return [f"{a} nu conține „{f}”" for a, b, f in L if f not in b]


@test("Numărul citatelor care cer texte nepublicate este cel calculat")
def _():
    n = [int(x) for x in re.search(r"(?m)^total +([\d ]+)$", CITATE_REPO)[1].split()][4]
    return (
        []
        if f"pentru {n} dintre acestea este nevoie de texte neincluse" in CORP
        else [f"capitolul 3 nu indică {n} de citate care cer texte neincluse"]
    )


@test("Comparația Claude–Gemini din capitolul 5 este cea calculată")
def _():
    o = IES["experimente_v4.py"].stdout
    e = []
    L = [
        [c.strip() for c in l.strip("|").split("|")]
        for l in CORP.splitlines()
        if re.match(r"\| E[1-4], ", l)
    ]
    if len(L) != 6:
        return [f"tabelul are {len(L)} rânduri, nu 6"]
    CIF = {7: "Șapte", 8: "Opt", 9: "Nouă", 10: "Zece"}
    m2 = lambda x: x.replace("-", "−")
    for k, m in ((1, "claude"), (2, "gemini")):
        s = {
            x: o[o.index(f"{x}. ", o.index(f"E1. Cât de orb este codificatorul? ({m})")) :]
            for x in ("E1", "E2", "E4")
        }
        a = re.search(r"corect: ([\d,]+%) .*?95% \[([\d,]+)%; ([\d,]+%)\]", s["E1"])
        V = [f"{a[1]}; interval de 95%: {a[2]}–{a[3]}"]
        for u in ("TESTUL PRINCIPAL 1", "TESTUL PRINCIPAL 2", "numar_mic − numar_mare"):
            a = re.search(
                re.escape(u) + r".*?diferența = ([-\d,]+);.*?90% \[([-\d,]+); ([-\d,]+)\]", s["E2"]
            )
            V.append(m2(f"{a[1]}; interval de 90%: de la {a[2]} la {a[3]}"))
        a = re.search(m + r", fara și fara_2: .*?acord ([\d,]+%); kappa .*?= ([\d,]+)", o)
        V.append(f"Acord de {a[1]}; kappa {a[2]}")
        a = re.search(r"T1b: N = (\d+); rho = ([-\d,]+); p = ([\d,]+)", s["E4"])
        V.append(m2(f"{CIF[int(a[1])]} orașe; ρ = {a[2]}; p = {a[3]}"))
        e += [f"{r[0]}, {m}: „{r[k]}”, calculat „{v}”" for r, v in zip(L, V) if r[k] != v]
    x = re.search(
        r"COMPARAȚIA MODELELOR pe (\d+) .*?\n.*?același răspuns (\d+), dintre care NC la ambele (\d+); cod la ambele (\d+), dintre care identic (\d+) și opus (\d+); NC numai la unul (\d+)\n.*?comune: ([\d,]+%)",
        o,
    )
    e += [
        f"textul nu conține „{f}”"
        for f in (
            f"pentru {x[2]} dintre cele {x[1]} fragmente",
            f"coincidențe, {x[3]}, constau",
            f"un cod pentru {x[4]} de fragmente, iar pentru {x[5]} dintre ele",
            f"În {x[7]} de cazuri, numai unul",
            f"orașul în {x[8]} dintre răspunsuri",
        )
        if f not in CORP
    ] + (["există coduri opuse"] if x[6] != "0" else [])
    return e


@test("Sursele complementare sunt separate în oficiale și neoficiale, la fel peste tot")
def _():
    e = []
    O = "Documente oficiale"
    N = "Surse neoficiale"

    def liste(t, unde):
        """Codurile din fiecare tabel, după titlul care îl precedă."""
        o = {O: [], N: []}
        k = None
        for l in t.splitlines():
            m = re.match(r"(?:### |\*\*)(" + O + "|" + N + r")\b", l)
            k = m[1] if m else k
            if l.startswith("| ") and not l.startswith("| Formă"):
                o[k].append(re.sub(r"[`*]", "", l.split("|")[1]).strip()) if k else e.append(
                    f"{unde}: rând fără categorie: {l[:60]}"
                )
        return o

    c = T[T.rindex("### Surse complementare") :]
    L = liste(c[: c.index("### Bibliografie")], "Anexa C")
    a = (R / "date/ATRIBUIRE_SI_SURSE.md").read_text(encoding="utf8")
    a = re.split(r"\n## ", a[a.index("## Surse complementare") + 3 :])[0]
    A = liste(a, "ATRIBUIRE")
    e += [
        f"{k}: Anexa C și ATRIBUIRE diferă: {sorted(set(L[k]) ^ set(A[k]))}"
        for k in L
        if sorted(L[k]) != sorted(A[k])
    ] + [f"{k}: listă goală" for k in L if not L[k]]
    s = (R / "anexe.html").read_text(encoding="utf8")
    s = re.findall(r"(?s)<table.*?</table>", s[s.index('id="surse-complementare"') :])[:2]
    S = [
        [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<tr><td>(.*?)</td>", x)] for x in s
    ]
    if S != [L[O], L[N]]:
        e.append("anexe.html: cele două tabele nu sunt cele din Anexa C")
    # capitolul 3 spune că nicio probă principală și niciun verdict nu se sprijină pe o sursă neoficială
    cap1 = T[T.index("\n## 1. ") : T.index("\n## 2. ")]
    casete = "\n".join(l for l in T.splitlines() if l.startswith(">"))
    for x in L[N]:
        n = re.sub(r", p\. N$", "", x)
        e += [
            f"{n}: citată în {u}, deși este sursă neoficială"
            for u, z in (("capitolul 1", cap1), ("caseta unui verdict", casete))
            if n in z or n.split()[0] in z
        ]
    return e


@test("Pagina unei lucrări citate nu duce la altă sursă")
def _():
    # „Marin 2010, p. 12” și „Marin (2010, p. 12)”: numărul paginii este al lucrării numite; numai Bălan 2011 face parte din corpus
    return [
        f"{p.name}: „{a} {b}, {c}” duce la {u}"
        for p in R.glob("*.html")
        for a, b, u, c in re.findall(
            r'([A-ZĂÂÎȘȚ][\w-]*[a-zăâîșț]) \(?((?:19|20)\d\d), <a class="src-ref" href="([^"]+)"[^>]*>(p\. [^<]*)',
            p.read_text(encoding="utf8"),
        )
        if (a, b) != ("Bălan", "2011") and not u.startswith("anexe.html#")
    ]


EN = R / "working-paper/atlas-december-1989-short-en.md"
VERDICTE_EN = {
    "Asociere robustă": "Robust association",
    "Exploratorie": "Exploratory",
    "Mecanism plauzibil": "Plausible mechanism",
    "Susținută": "Supported",
    "Descriptivă": "Descriptive",
}
CONDITII_EN = {
    "nu este confirmată pe date independente": "not confirmed on independent data",
    "listă de garnizoane stabilite de autor": "list drawn up by the author",
    "nu arată cauza": "does not show the cause",
    "recunoscute de codificatori": "recognised by the coders",
    "Turda rămâne": "Turda case remains",
    "semnalelor radar": "radar signals",
    "direcția incertă": "direction uncertain",
    "stenogramă refăcută": "reconstructed transcript",
    "vol. XII": "vol. XII",
    "cel puțin cinci": "at least five",
    "în limitele corpusului": "within the limits of the corpus",
    "testul inferențial retras": "inferential test was withdrawn",
    "nu dovedește absența atacatorilor": "does not prove the absence of attackers",
}
RETRASE_EN = [
    (r"\bindependent (?:human )?coders\b(?! )", "codificatorii sunt separați, nu independenți"),
    (
        r"(?<!not )(?<!cannot )\bproves? that\b|\b(?:proved|proven) that\b",
        "un verdict nu este o dovadă",
    ),
    (
        r"(?<!not )\bblind coding\b(?!.{0,60}\bnot\b)",
        "procedeul se numește „coding of masked texts”",
    ),
    (r"\bunmasks?\b|\breveals? the truth\b|\bgroundbreaking\b", "registru academic"),
]
MODEL_EN = r"\b(?:Claude (?:Opus|Fable|Sonnet|Haiku) \d+\.\d+|Gemini \d+ [A-Z][a-z]+)"


def engleza(E=None, ro=None):
    """Problemele versiunii engleze: cifre, verdicte, condiții, citate, versiune și termeni care nu corespund lucrării."""
    E = EN.read_text(encoding="utf8") if E is None else E
    ro = ro or T
    e = []
    text = E.split("\n## Notes")[0]
    C = set(re.findall(r"\d[\d.,]*\d|\d", ro + ERATA))
    C |= {x.rstrip(".,") for x in C}
    for l in text.split("\n"):
        # numele unui model de limbaj nu este o cifră a lucrării: se cere ca modelul să fie numit și în original
        e += [
            f"modelul „{m}” nu este numit în lucrare: „{l.strip()[:90]}”"
            for m in re.findall(MODEL_EN, l)
            if m not in ro
        ]
        x = re.sub(
            MODEL_EN
            + r"|\]\([^)]*\)|`[^`]*`|^#+ [\d.]+|\((?:Figure|Section)s? [\d.]+\)|\b(?:Figure|Section|Sections) \d+(?:\.\d+)?(?: and \d+)?|\b[A-Z]\d\b|^\d+\. |\[\d\]|\b[Vv]ersion \d+\.\d+",
            "",
            l,
        )
        for n in re.findall(r"(?<![\w.])\d(?:[\d,.]*\d)?", x):
            z = n.translate(str.maketrans(",.", ".,"))
            if z not in C and not (len(n) == 1):
                e.append(f"cifra {n} nu se află în lucrare: „{l.strip()[:90]}”")
    f = lambda t: {
        m[1]: [c.strip() for c in m[0].strip("|").split("|")]
        for m in re.finditer(r"^\| \*\*([IVX]+)\*\* \|.*$", t, re.M)
    }
    a, b = f(ro[ro.index("\n## 1. ") : ro.index("\n## 2. ")]), f(text)
    if list(a) != list(b) or len(a) != 10:
        e.append(f"ipotezele: {list(a)} în lucrare, {list(b)} în engleză")
    for k in a.keys() & b.keys():
        r = next((v for q, v in VERDICTE_EN.items() if a[k][3].startswith(q)), None)
        if not r or not b[k][3].startswith(r):
            e.append(f"Ipoteza {k}: „{a[k][3][:50]}” în lucrare, „{b[k][3][:50]}” în engleză")
        e += [
            f"Ipoteza {k}: condiția „{q}” lipsește din verdictul englez"
            for q, v in CONDITII_EN.items()
            if q in a[k][3] and v not in b[k][3]
        ]
        if a[k][4] != b[k][4]:
            e.append(f"Ipoteza {k}: capitolul {b[k][4]} în engleză, {a[k][4]} în lucrare")
    v = [re.search(r"Working Paper v([\d.]+\d)", t)[1] for t in (ro, E)]
    e += [f"versiunea de bază este v{v[1]}, lucrarea este v{v[0]}"] if v[0] != v[1] else []
    n = lambda s: re.sub(r"\s+", " ", re.sub(r"[*`]", "", s))
    surse = n(ro) + " ".join(
        n(p.read_text(encoding="utf8"))
        for p in [*(R / "texte").glob("*.txt"), *(R / "texte_mascate").rglob("*")]
        if p.is_file()
    )
    for q in re.findall(r"„([^”]+)”", E.split("\n## Notes")[1].split("\n## ")[0]):
        if n(q).rstrip(".") not in surse:
            e.append(f"originalul „{q[:70]}” nu se află în lucrare sau în surse")
    e += [
        f"lucrarea {u} nu se află în bibliografia română"
        for u in re.findall(r"\]\((https?://[^)\s]+)\)", E.split("\n## References")[1])
        if u not in ro
    ]
    e += [f"{m}: „{x[0]}”" for p, m in RETRASE_EN for x in re.finditer(p, text)]
    return e


@test("Versiunea engleză are cifrele, verdictele, citatele și sursele lucrării")
def _():
    e = engleza()
    p = re.search(r"of (\d+) pages, remains the reference", EN.read_text(encoding="utf8"))
    q = re.search(r"PDF, (\d+) p", (R / "index.html").read_text(encoding="utf8"))
    e += (
        [f"versiunea română are {q and q[1]} pagini pe site, {p and p[1]} în textul englez"]
        if not (p and q and p[1] == q[1])
        else []
    )
    if 'href="en/index.html"' not in (R / "index.html").read_text(encoding="utf8"):
        e.append("index.html nu are link către versiunea engleză")
    return e


@test("Prima pagină a fiecărui PDF numește autorul", "publicare")
def _():
    n = re.search(r"(?m)^\*\*Autor:\*\* (.+?) *$", T)[1]
    return [
        f"{f}: prima pagină nu conține „{n}”"
        for f in (LP.replace(".md", ".pdf"), "working-paper/atlas-december-1989-short-en.pdf")
        if n
        not in subprocess.run(
            ["pdftotext", "-l", "1", str(R / f), "-"], capture_output=True, text=True
        ).stdout
    ]


@test("PDF-ul conține textul actual al lucrării", "publicare")
def _():
    f = [R / LP.replace(".md", ".pdf")]
    x = sorted(p.name for p in (R / "working-paper").glob("*.pdf"))
    y = sorted([f[0].name, EN.with_suffix(".pdf").name])
    if x != y:
        return [f"fișierele PDF din working-paper/ sunt {x}, nu {y}"]
    n, e = suprafete.pdf(suprafete.suprafete()[0], f[0].read_bytes())
    return ([f"{len(e)} din {n} fraze lipsesc din PDF:"] if e else []) + e


@test("PDF-ul englez conține textul actual", "publicare")
def _():
    s = lambda t: re.sub(r"[^a-z0-9]", "", re.sub(r"<[^>]+>", "", t).lower())
    P = EN.with_suffix(".pdf")
    b = s(
        re.sub(
            r"\n\s*\d+\s*\n?\f",
            "\n",
            subprocess.run(
                ["pdftotext", "-layout", str(P), "-"], capture_output=True, text=True
            ).stdout,
        )
    )
    h = (R / "en/index.html").read_text(encoding="utf8").split("<main>")[1]
    F = [
        x
        for p in re.findall(r"<(?:p|li|h[23])\b[^>]*>(.*?)</(?:p|li|h[23])>", h)
        for x in re.split(r"(?<=[.!?”]) (?=[A-Z])", re.sub(r"<[^>]+>", "", p))
        if len(x) > 30
    ]
    import html

    r = [x for x in F if s(html.unescape(x)) not in b]
    return ([f"{len(r)} din {len(F)} fraze lipsesc din PDF-ul englez:"] if r else []) + r


def linkuri_en(p, h, n):
    """Subsolul fiecărei pagini, iar pe Acasă și antetul, duc direct la PDF-ul englez, cu numărul lui de pagini."""
    x = re.findall(
        r'<a [^>]*href="working-paper/atlas-december-1989-short-en\.pdf"[^>]*>English PDF \((\d+) p\.\)</a>',
        h,
    )
    k = 2 if p == "index.html" else 1
    return ([f"{p}: {len(x)} linkuri directe la PDF-ul englez, nu {k}"] if len(x) != k else []) + [
        f"{p}: {i} pagini, PDF-ul englez are {n}" for i in x if i != n
    ]


@test("Fiecare pagină duce direct la PDF-ul englez, cu numărul lui de pagini", "publicare")
def _():
    n = re.search(
        r"Pages: +(\d+)",
        subprocess.run(
            ["pdfinfo", str(R / "working-paper/atlas-december-1989-short-en.pdf")],
            capture_output=True,
            text=True,
        ).stdout,
    )[1]
    H = {p.name: p.read_text(encoding="utf8") for p in R.glob("*.html")}
    g = H["ghid.html"]
    e = (
        []
        if linkuri_en("ghid.html", g.replace("English PDF (", "PDF ("), n)
        and linkuri_en("ghid.html", g.replace("English PDF (", "English PDF (9"), n)
        else ["controlul nu semnalează un link lipsă sau un număr greșit"]
    )
    return e + [x for p, h in H.items() for x in linkuri_en(p, h, n)]


def linkuri_pdf(xml, ro):
    """Linkurile greșite ale PDF-ului: pagina citată după „Autor AAAA” duce la altă lucrare, sau textul citat este legat de eticheta altei versiuni."""
    v = re.search(r"Working Paper v([\d.]+\d)", ro)[1]
    e = [
        f"link către eticheta {x}, lucrarea este v{v}"
        for x in sorted(set(re.findall(r"/atlas-decembrie-1989/blob/(v[\d.]+\d)/", xml)))
        if x != "v" + v
    ]
    B = {}
    for l in ro[ro.index("\n### Bibliografie") :].split("\n## ")[0].split("\n"):
        y = re.search(r"\b(?:19|20)\d\d\b", l.split("](")[0]) if l.startswith("- ") else None
        for w in re.findall(r"[A-ZĂÂÎȘȚ][\w-]*[a-zăâîșț]", l[2:].split("*")[0]) if y else ():
            for a in re.findall(r"\b(?:19|20)\d\d\b", l.split("](")[0]):
                B.setdefault((w, a), set()).update(
                    u.split("#")[0] for u in re.findall(r"\]\((https?://[^)\s]+)\)", l)
                )
    t = re.sub(r"\s*\n\s*", " ", re.sub(r"<(?!/?a\b)[^>]*>", "", xml))
    for m in re.finditer(r'<a href="(https?://[^"]+)">\s*(p\. ?\d[\d–, ]*|p\.)\s*</a>', t):
        p = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t[max(0, m.start() - 600) : m.start()]))
        q = re.search(r"\b([A-ZĂÂÎȘȚ][\w-]*[a-zăâîșț])(?: et al\.)?,? \(?((?:19|20)\d\d), $", p)
        if q and q.groups() in B and m[1].split("#")[0] not in B[q.groups()]:
            e.append(f"„{p[-45:]}{m[2]}” duce la {m[1][:80]}")
    return e


@test("Linkurile din PDF duc la lucrarea citată și la versiunea curentă", "publicare")
def _():
    x = subprocess.run(
        ["pdftohtml", "-xml", "-stdout", "-i", str(R / LP.replace(".md", ".pdf"))],
        capture_output=True,
        text=True,
    ).stdout
    ro = (R / LP).read_text(encoding="utf8")
    return linkuri_pdf(x, ro) if "<a href=" in x else ["PDF-ul nu are linkuri"]


@test("Site-ul și versiunile corespund lucrării", "publicare")
def _():
    # tabelele de erată de pe site citează legitim formele vechi
    e = []
    S = {
        p.name: re.sub(
            r"\s+",
            " ",
            re.sub(
                r"<[^>]+>",
                "",
                re.split(r"<h[1-4][^>]*>[^<]*Erat[ăa]", p.read_text(encoding="utf8"))[0],
            ),
        )
        for p in R.glob("*.html")
    }
    tot = " ".join(S.values())
    e += [
        f"{r['id']} în {f}: {r['motiv']}"
        for r in citeste("teste/afirmatii_retrase.csv")
        for f, s in S.items()
        if re.search(r["tipar"], s) and f != "metodologie.html"
    ]
    e += [
        f"verdict absent de pe site: „{v[:90]}”"
        for v in re.findall(r"> \*\*Verdict:\*\* (.+)", CORP)
        if re.sub(r"[*`]", "", v).strip()[:60] not in tot
    ]
    v = re.search(r"Working Paper v([\d.]+)", (R / "README.md").read_text(encoding="utf8"))
    z = re.search(r'"version": *"v?([\d.]+)"', (R / ".zenodo.json").read_text(encoding="utf8"))
    u = re.findall(r"(?m)^### Modificările din versiunile [\d.]+–([\d.]+)$", ERATA)[
        -1:
    ]  # titlul secțiunii, nu ultimul tabel de corecturi: o versiune poate să nu aibă corecturi
    z = z or re.search(
        r'"title": *"[^"]*Working Paper v([\d.]+)', (R / ".zenodo.json").read_text(encoding="utf8")
    )
    x = {
        "README": v and v[1],
        ".zenodo.json": z and z[1],
        "Anexa D": u and u[0],
        "lucrarea": re.search(r"\*\*Working Paper v([\d.]+)", T)[1],
    }
    x |= {
        f"{f} („{k}”)": k
        for f in S
        for k in set(
            re.findall(
                r'(?:brand-ver">|<title>[^<]*|og:title" content="[^"]*|</strong> — |cite-text"[^>]*>[^<]*)Working Paper v([\d.]*\d)|PDF v([\d.]*\d)',
                (R / f).read_text(encoding="utf8"),
            )
        )
        for k in k
        if k
    }
    P = subprocess.run(
        ["pdfinfo", str(R / LP.replace(".md", ".pdf"))], capture_output=True, text=True
    ).stdout
    P = re.search(r"Pages: +(\d+)", P)[1]
    e += [
        f"{f}: {n} pagini, PDF-ul are {P}"
        for f, t in [
            *((f, (R / f).read_text(encoding="utf8")) for f in S),
            ("README", (R / "README.md").read_text(encoding="utf8")),
        ]
        for n in set(
            re.findall(
                r"PDF v[\d.]+ \((\d+) p|[Ll]ucrarea \(PDF, (\d+) |integrală, PDF \((\d+) p", t
            )
        )
        for n in n
        if n and n != P
    ]
    return e + (
        [f"versiuni diferite: {x}"]
        if len({k.removesuffix(".0") for k in x.values() if k}) > 1
        else []
    )


if __name__ == "__main__":
    rau = 0
    for n, g, f in TESTE:
        if g == "publicare" and "--publicare" not in ARG:
            continue
        e = f()
        rau += bool(e)
        print(("[EROARE] " if e else "[OMIS]   " if e is None else "[OK]     ") + n)
        [print("           -", x) for x in (e or [])[:15]]
    print(f"\n{'Toate testele au trecut.' if not rau else str(rau) + ' teste nu au trecut.'}")
    sys.exit(rau > 0)
