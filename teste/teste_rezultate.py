"""Testele rezultatelor: cifrele, citatele și datele."""

from collections import Counter
import csv
import difflib
import re

import cod
import suprafete
from comun import (
    OPTIUNI,
    TEXTUL,
    ERATA,
    ARE_TEXTE_EXTERNE,
    ISTORIC,
    CALE_LUCRARE,
    RADACINA,
    REFERINTA,
    LUCRAREA,
    citeste,
    git,
    numar,
    test,
)
from rulari import DE_AUDIT, CITATE_FARA_EXTERNE, REZULTATE, REZULTATE_PROBE, CU_REFERINTA


@test("Rezultatele scripturilor sunt cele de referință")
def _():
    e = []
    for s in CU_REFERINTA:
        if s == "analyze_pillar2_pillar3.py" and not ARE_TEXTE_EXTERNE:
            if "--fara-externe" not in OPTIUNI:
                e.append(
                    s
                    + ": lipsește texte_externe/ (vezi texte/README.md) sau rulați cu --fara-externe"
                )
            continue
        p = REFERINTA / (s[:-3] + ".txt")
        o = REZULTATE[s]
        if o.returncode:
            e.append(f"{s}: ieșire {o.returncode}: {o.stderr.strip()[-200:]}")
            continue
        if "--actualizeaza" in OPTIUNI:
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
        f"{s}: " + " ".join(REZULTATE[s].stdout.split("\n")[-3:])[:300]
        for s in DE_AUDIT
        if REZULTATE[s].returncode
    ]
    if not ARE_TEXTE_EXTERNE and "--fara-externe" not in OPTIUNI:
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
        f"{fp} ({numar(100 * fp / n, 1)}%) pot fi atribuite focului între unități proprii": "focul propriu",
        f"{fm} ({numar(100 * fm / n, 1)}%), focului militarilor": "focul asupra civililor",
        f"pentru {an} ({numar(100 * an / n, 1)}%)": "decesele fără autor",
        f"{numar(100 * g / m, 1)}% ({g} din {m})": "ponderea garnizoanelor",
        f"coincid în {ac} de cazuri (kappa Cohen {numar((ac / len(K) - pe) / (1 - pe), 3)}": "acordul T3",
        f"{sum(int(r['morti_post22_dec']) for r in J)} de morți": "totalul din setul de date",
    }
    o = REZULTATE["teste_v4.py"].stdout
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
        if k not in TEXTUL
    ]


@test("Afirmațiile retrase nu reapar")
def _():
    e = []
    F = {
        CALE_LUCRARE: TEXTUL,
        **{
            str(p.relative_to(RADACINA)): p.read_text(encoding="utf8")
            for p in (RADACINA / "ipoteze").glob("*.md")
        },
    }
    V = {}
    for r in citeste("teste/afirmatii_retrase.csv"):
        t = re.compile(r["tipar"])
        e += [
            f"{r['id']} în {f}: „{x[0][:80]}” ({r['motiv']})"
            for f, s in F.items()
            for x in t.finditer(s)
            if f == CALE_LUCRARE
            or not ISTORIC.search(
                s[s.rfind("\n", 0, x.start()) + 1 : (s + "\n").find("\n", x.end())]
            )
        ]
        v = r["versiune"]
        if v not in V:
            V[v] = git("show", f"{v}:{CALE_LUCRARE}").stdout
        if not V[v]:
            e.append(f"{r['id']}: versiunea {v} nu este disponibilă (git fetch --tags)")
        elif not t.search(V[v]):
            e.append(
                f"{r['id']}: tiparul nu se găsește nici în {v}, deci testul nu ar prinde eroarea"
            )
    return e


@test("Nicio trimitere la surse nu a dispărut neobservată")
def _():
    p = REFERINTA / "trimiteri.txt"
    N = Counter(
        re.findall(
            r"(?:OFF|ORD|SINT|STEN|MI|CAAT|DOS|PRM)-\d{4}[\w-]*,? (?:p|ep)\. \d+|OFF-\d{4} L\d+|Partea [IVX]+, L\d+|Vol\. \d+, L\d+",
            TEXTUL,
        )
    )
    if "--actualizeaza" in OPTIUNI:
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
        for p in REFERINTA.glob("*.txt")
        for l in p.read_text(encoding="utf8").split("\n")
    ]
    O = [l for l in O if l]
    tot = {x for l in O for x in l}

    def este(x, L):
        z = len(x.split(",")[1])
        return any(abs(abs(f(x)) - abs(y)) <= 0.5 * 10**-z + 1e-9 for y in L)

    T = re.sub(r"[`*]", "", TEXTUL)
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
        for k, x in REZULTATE_PROBE.items()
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
    q = re.search(r"avea următorul conținut:\n\n> (.+)", TEXTUL)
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
            (RADACINA / "date/DICTIONAR.md").read_text(encoding="utf8"),
            re.M | re.S,
        )
    }
    F = {str(p.relative_to(RADACINA / "date")) for p in (RADACINA / "date").rglob("*.csv")} | {
        f"../texte_mascate/{p.name}" for p in (RADACINA / "texte_mascate").glob("*.csv")
    }
    e += [f"{f}: lipsește din dicționar" for f in sorted(F - set(S))] + [
        f"{f}: este în dicționar, dar nu în date" for f in sorted(set(S) - F)
    ]
    for f in sorted(F & set(S)):
        with open(RADACINA / "date" / f, encoding="utf8") as h:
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
    s = re.search(r"(?s)### Seturile de date\n(.*?)\n### ", TEXTUL)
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
    F = {str(p.relative_to(RADACINA / "date")): p for p in (RADACINA / "date").rglob("*.csv")} | {
        f"texte_mascate/{p.name}": p for p in (RADACINA / "texte_mascate").glob("*.csv")
    }
    e += [f"{f}: nu este numit în capitolul 3" for f in sorted(set(F) - set(V))] + [
        f"{f}: este numit, dar nu există" for f in sorted(set(V) - set(F))
    ]
    for f in sorted(set(F) & set(V)):
        with open(F[f], encoding="utf8") as h:
            n = sum(1 for _ in csv.reader(h)) - 1
        if n != V[f]:
            e.append(f"{f}: {n} rânduri, capitolul 3 indică {V[f]}")
    M = (RADACINA / "metodologie.html").read_text(encoding="utf8")
    e += [
        f"metodologie.html: {f} nu are link de descărcare"
        for f in sorted(V)
        if not re.search(rf'href="(?:date/)?{re.escape(f)}" download', M)
    ]
    for t, u in ((s[1], "capitolul 3"), (TEXTUL + ERATA, "Anexa D")):
        if f"{len(F)} de tabele" not in t:
            e.append(f"{u} nu indică {len(F)} de tabele")
    return e


@test("Cifrele corpusului sunt aceleași peste tot")
def _():
    F = {
        CALE_LUCRARE: TEXTUL,
        **{
            f: (RADACINA / f).read_text(encoding="utf8")
            for f in ("README.md", ".zenodo.json", "index.html", "metodologie.html")
        },
    }
    e = []
    x = re.search(
        r"Total corpus: (\d+) surse, ([\d.]+) cuvinte", REZULTATE["audit_corpus.py"].stdout
    )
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
        [r.stdout for r in REZULTATE.values()]
        + (
            []
            if ARE_TEXTE_EXTERNE
            else [(REFERINTA / "analyze_pillar2_pillar3.txt").read_text(encoding="utf8")]
        )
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


@test("Cifrele controlului de citate din capitolul 3 sunt cele calculate", "publicare")
def _():
    o = REZULTATE["audit_citate.py"].stdout
    R3 = lambda n: [int(x) for x in re.search(rf"(?m)^{n} +([\d ]+)$", o)[1].split()]
    l, w, t = R3("lucrare"), R3("pagini HTML"), R3("total")
    s = lambda x: f"{x:,}".replace(",", ".")
    sc = re.search(r"(\d+) numai după transcrierea.*?; (\d+) sub 12 caractere", o)
    C = lambda f: (RADACINA / f).read_text(encoding="utf8")
    n, r, x = s(t[0]), s(t[1] + t[2]), s(t[3])
    de = (
        lambda k: "de " if k % 100 == 0 or k % 100 > 19 else ""
    )  # „601 citate”, dar „474 de citate”
    L = [
        (
            "capitolul 3",
            TEXTUL,
            f"{n} {de(t[0])}ocurențe ({s(l[0])} în lucrare și {s(w[0])} pe site), {r} reproduc surse",
        ),
        ("capitolul 3", TEXTUL, f"Celelalte {x} sunt titluri"),
        ("capitolul 3", TEXTUL, f"mai scurte de 12 caractere, {sc[2]} la număr"),
        ("capitolul 3", TEXTUL, f"În {sc[1]} de cazuri, comparația"),
        ("antetul lucrării", LUCRAREA, f"{r} {de(t[1] + t[2])}citate în lucrare și pe site"),
        ("anexe.html", C("anexe.html"), f"{r} {de(t[1] + t[2])}citate în lucrare și pe site"),
        (
            "README",
            C("README.md"),
            f"{n} {de(t[0])}texte între ghilimele, dintre care {r} sunt citate",
        ),
        (
            "Figura 1",
            cod.siruri(RADACINA / "scripturi/generate_macro_figures.py"),
            f"{n} {de(t[0])}texte între ghilimele",
        ),
        (
            "Figura 1",
            cod.siruri(RADACINA / "scripturi/generate_macro_figures.py"),
            f"{r} {de(t[1] + t[2])}citate din surse, regăsite la locul indicat; {x} declarate separat",
        ),
    ]
    if not ARE_TEXTE_EXTERNE:
        # celelalte cifre se pot calcula numai cu texte_externe/
        L = [x for x in L if x[2].startswith("Celelalte") or x[2].endswith("între ghilimele")]
    return [f"{a} nu conține „{f}”" for a, b, f in L if f not in b]


@test("Numărul citatelor care cer texte nepublicate este cel calculat")
def _():
    n = [int(x) for x in re.search(r"(?m)^total +([\d ]+)$", CITATE_FARA_EXTERNE)[1].split()][4]
    return (
        []
        if f"pentru {n} dintre acestea este nevoie de texte neincluse" in TEXTUL
        else [f"capitolul 3 nu indică {n} de citate care cer texte neincluse"]
    )


@test("Comparația Claude–Gemini din capitolul 5 este cea calculată")
def _():
    o = REZULTATE["experimente_v4.py"].stdout
    e = []
    L = [
        [c.strip() for c in l.strip("|").split("|")]
        for l in TEXTUL.splitlines()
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
        if f not in TEXTUL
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

    c = LUCRAREA[LUCRAREA.rindex("### Surse complementare") :]
    L = liste(c[: c.index("### Bibliografie")], "Anexa C")
    a = (RADACINA / "date/ATRIBUIRE_SI_SURSE.md").read_text(encoding="utf8")
    a = re.split(r"\n## ", a[a.index("## Surse complementare") + 3 :])[0]
    A = liste(a, "ATRIBUIRE")
    e += [
        f"{k}: Anexa C și ATRIBUIRE diferă: {sorted(set(L[k]) ^ set(A[k]))}"
        for k in L
        if sorted(L[k]) != sorted(A[k])
    ] + [f"{k}: listă goală" for k in L if not L[k]]
    s = (RADACINA / "anexe.html").read_text(encoding="utf8")
    s = re.findall(r"(?s)<table.*?</table>", s[s.index('id="surse-complementare"') :])[:2]
    S = [
        [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<tr><td>(.*?)</td>", x)] for x in s
    ]
    if S != [L[O], L[N]]:
        e.append("anexe.html: cele două tabele nu sunt cele din Anexa C")
    # capitolul 3 spune că nicio probă principală și niciun verdict nu se sprijină pe o sursă neoficială
    cap1 = LUCRAREA[LUCRAREA.index("\n## 1. ") : LUCRAREA.index("\n## 2. ")]
    casete = "\n".join(l for l in LUCRAREA.splitlines() if l.startswith(">"))
    for x in L[N]:
        n = re.sub(r", p\. N$", "", x)
        e += [
            f"{n}: citată în {u}, deși este sursă neoficială"
            for u, z in (("capitolul 1", cap1), ("caseta unui verdict", casete))
            if n in z or n.split()[0] in z
        ]
    return e
