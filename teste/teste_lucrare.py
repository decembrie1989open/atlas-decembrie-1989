"""Testele lucrării: ipotezele, trimiterile, figurile și anexele."""

from pathlib import Path
import re
import sys

import cod
from comun import TEXTUL, ERATA, RADACINA, LUCRAREA, capitole, citeste, git, test, tinte_ipoteze


@test("Fiecare ipoteză are tipul probei, verdict și criteriu de infirmare")
def _():
    e = []
    H = [
        [c.strip() for c in l.strip("|").split("|")]
        for l in TEXTUL.split("\n")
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
    V = {v.strip().rstrip(".") for v in re.findall(r"> \*\*Verdict:\*\* (.+)", TEXTUL)}
    e = []
    for p in sorted((RADACINA / "ipoteze").glob("*.md")):
        m = re.search(r'^verdict: "(.+)"', p.read_text(encoding="utf8"), re.M)
        if m and m[1].rstrip(".") not in V:
            e.append(f"{p.name[:7]}: „{m[1][:110]}”")
    return e


@test("Trimiterile interne există")
def _():
    A = set(re.findall(r"^### ([AE]\.\d+)", TEXTUL, re.M))
    C = capitole()
    e = [
        f"Anexa {x} nu există"
        for x in sorted(set(re.findall(r"(?<![\w.`–])[AE]\.\d+\b", TEXTUL)) - A)
    ] + [
        f"capitolul {x} nu există"
        for x in sorted({int(x) for x in re.findall(r"\bcapitolul (\d+)", TEXTUL)} - set(C))
    ]
    return e + [
        f"fișierul {f} nu există"
        for f in sorted(set(re.findall(r"`((?:date|scripturi|teste)/[\w./-]+\.\w+)`", TEXTUL)))
        if not (RADACINA / f).exists()
    ]


@test("Procedeele folosite sunt descrise în metodologie")
def _():
    K = capitole()
    M = "".join(K[i] for i in range(3, 7))
    P = "".join(
        (RADACINA / f"date/protocol_{x}_v4.md").read_text(encoding="utf8")
        for x in ("teste", "experimente")
    )
    e = [
        f"testul {t} din protocol lipsește din capitolele 3–6"
        for t in re.findall(r"^## ([TE]\d\w?)\. ", P, re.M)
        if f"| {t} |" not in M
    ]
    e += [
        f"scriptul {p.name} lipsește din capitolele 3–6"
        for p in sorted((RADACINA / "scripturi").glob("*.py"))
        if p.name not in M
    ]
    return e + (
        ["codificatorii sunt modele de limbaj; nu se numesc „independenți”"]
        if re.search(r"codificator\w* independen", TEXTUL)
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


@test("Figura citată lângă un fișier de date este desenată din acel fișier")
def _():
    I = {n: Path(f).name for n, f in re.findall(r"!\[Figura (\d+) — [^\]]+\]\(([^)]+)\)", LUCRAREA)}
    S = [cod.text(s) for s in sorted((RADACINA / "scripturi").glob("*.py"))]
    e = []
    k = 0
    for f in sorted(RADACINA.glob("*.html")):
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


@test("Figurile explicative corespund datelor, lucrării și imaginilor lor")
def _():
    sys.path.insert(0, str(RADACINA / "scripturi"))
    import genereaza_figuri as G

    try:
        X = {k: G.figura(k) for k in G.FIGURI}
    except ValueError as x:
        return [f"o figură nu se mai poate compune: {x}"]
    e = [t for _, t in G.probleme()]
    A = {
        m[2].upper(): m[1]
        for m in re.finditer(
            r"!\[Figura (\d+) — [^\]]+\]\(\.\./figuri/scheme/([mgc]\d+)\.png\)", LUCRAREA
        )
    }
    if list(A) != list(X):
        return e + [f"figurile din lucrare sunt {list(A)}"]
    P = {"M": "metodologie.html", "G": "ghid.html", "C": "concluzii.html"}
    norma = lambda t: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).replace("\xa0", " ")
    for (
        k,
        x,
    ) in X.items():  # orice cifră din figură se află în capitolul ei; sunt exceptate gradațiile axelor și fragmentele de document, citite direct din fișier
        cap = re.search(rf"(?ms)^## (\d+)\.(?:(?!^## ).)*?!\[Figura {A[k]} —", LUCRAREA)[1]
        C = re.search(rf"(?ms)^## {cap}\. .*?(?=^## )", LUCRAREA)[0]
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
        h = (RADACINA / P[k[0]]).read_text(encoding="utf8")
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


@test(
    "Secțiunile de la începutul părții I: fișele fiecărei ipoteze, cele 29 de fișe de lucru, tipurile de probă și cifrele exemplului"
)
def _():
    e = []
    H = lambda s: re.findall(r"HIP-\d{3}", s)
    sec = lambda a: (
        re.search(rf"(?ms)^###? {re.escape(a)}$(.*?)(?=^#{{1,3}} |\Z)", TEXTUL) or ["", ""]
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
            r"(?m)^## \d+\. Ipoteza ([IVX]+)\. .*?\(((?:`HIP-\d+`(?: \+ )?)+)\)$", TEXTUL
        )
    }
    TIT["II și III, București"] = H((re.search(r"(?m)^## \d+\. București\..*$", TEXTUL) or [""])[0])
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
    dosar = set(H(" ".join(re.findall(r"(?m)^### E\.\d+ .*$", TEXTUL))))
    ab = re.findall(r"(?m)^\| `(HIP-\d{3})` \|", F)
    toate = {f"HIP-{k:03d}" for k in range(1, 30)}
    fis = {f.name[:7] for f in (RADACINA / "ipoteze").glob("HIP-*.md")}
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
        or not re.search(r"(?m)^### E\.8 .*HIP-023", TEXTUL)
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
    en = (RADACINA / "working-paper/atlas-december-1989-short-en.md").read_text(encoding="utf8")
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
    for l in TEXTUL.split("\n"):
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
    F3 = cod.siruri(RADACINA / "scripturi/generate_macro_figures.py", "make_fig5")
    TF = [
        titlu
        for etapa, titlu in cod.perechi(
            RADACINA / "scripturi/generate_macro_figures.py", "make_fig5"
        )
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
            (r"ca sursele să fi omis (\d+) întâlniri fără foc", TEXTUL),
            (r"Dacă sursele ar fi omis (\d+) întâlniri fără foc", S1),
        )
    )
    if not (a and b and a[1] == b[1]):
        e.append("exemplul Ipotezei III: numărul omisiunilor diferă de cel din capitolul 10")
    return e


@test("Ofițerii desemnați prin funcție sunt anunțați lângă Figura 23, în lucrare și pe planșă")
def _():
    F = [
        ofiter
        for ofiter, amprenta in cod.valoare(
            RADACINA / "scripturi/analyze_pillar2_pillar3.py", "SABLOANE_ACTORI"
        ).items()
        if isinstance(amprenta, str) and re.fullmatch("#[0-9a-f]{16}", amprenta)
    ]
    m = re.search(r"!\[Figura 23 [^\n]+\n\n([^\n]*desemnați prin funcție[^\n]*)", TEXTUL)
    e = [] if m else ["Figura 23: lipsește nota despre ofițerii desemnați prin funcție"]
    if m:
        e += [f"nota de la Figura 23 nu îl indică pe {x}" for x in F if x not in m[1]] + (
            []
            if len(F) == 3 and " trei ofițeri" in m[1]
            else [f"nota de la Figura 23: în script sunt {len(F)} ofițeri desemnați prin funcție"]
        )
    return e + (
        []
        if "desemnat prin funcție" in cod.siruri(RADACINA / "scripturi/generate_pillar3_figures.py")
        else ["planșa 23 nu precizează desemnarea prin funcție"]
    )


@test("Etapele verificării statistice: schema are șase etape în două faze, în lucrare și pe site")
def _():  # cifrele exemplului sunt verificate la secțiunile de la începutul părții I
    s = re.search(
        r"(?ms)^\| Etapa \| Conținutul \| Aplicarea la Ipoteza III \| Exemplu \|\n.*?\n\n", TEXTUL
    )
    k = re.search(
        r'(?s)<div class="table-card etape">.*?</table>',
        (RADACINA / "metodologie.html").read_text(encoding="utf8"),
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
    L = re.findall(r"(?m)^## (\d+)\. Ipoteza ([IVX]+)\. .*?\((`HIP[^)]*)\)$", TEXTUL)
    cap = {r: c for c, r, _ in L}
    hip = {h: r for _, r, x in L for h in re.findall(r"HIP-\d+", x)}
    if [r for _, r, _ in L] != R_ or sorted(L, key=lambda x: int(x[0])) != L:
        e.append(f"ordinea din lucrare: {[(c, r) for c, r, _ in L]}")
    rm = (RADACINA / "README.md").read_text(encoding="utf8")
    for n, t in (("capitolul 1", TEXTUL), ("README.md", rm)):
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
        r"\| Numărul actual \|(.+)\|\n.*\n\| \*\*Numărul din v3\.3–v4\.2\*\* \|(.+)\|", TEXTUL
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
    for f in sorted((RADACINA / "date").glob("protocol_*.md")):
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
        "lucrarea": TEXTUL,
        "README.md": rm,
        **{
            p.name: cod.text(p) if p.suffix == ".py" else p.read_text(encoding="utf8")
            for d, g in (("ipoteze", "*.md"), ("scripturi", "*.py"), (".", "*.html"))
            for p in (RADACINA / d).glob(g)
        },
        "ATRIBUIRE": (RADACINA / "date/ATRIBUIRE_SI_SURSE.md").read_text(encoding="utf8"),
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
    for p in sorted((RADACINA / "ipoteze").glob("HIP-*.md")):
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
        for s, x in re.findall(r"(?m)^### ([AE]\.\d+) \(Ipotez(?:a|ele) ([IVX, și]+)\)", TEXTUL)
        for r in re.findall(r"[IVX]+", x)
    ]
    Q = {
        r: re.findall(r"[AE]\.\d+", x)
        for r, x in re.findall(r"Ipoteza ([IVX]+) – ([AE\d., și]+?)(?=[;]|\. E\.1 )", TEXTUL)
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


@test("Figurile formează o singură serie, în ordinea apariției, cu același număr peste tot")
def _():
    e = []
    L = []
    c = ""
    for l in LUCRAREA.split("\n"):  # numărul, legenda, fișierul și capitolul sau anexa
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
        "lucrarea": TEXTUL,
        **{
            str(p.relative_to(RADACINA)): cod.text(p)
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
            for p in RADACINA.glob(g)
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
        for capitol, adresa in cod.valoare(
            RADACINA / "scripturi/genereaza_site.py", "TINTE"
        ).items()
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
        for k, x in re.findall(r"(?m)^### ([AE]\.\d+) \(([^)]*)\)", TEXTUL)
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
    for r, x in re.findall(r"(?ms)^## \d+\. Ipoteza ([IVX]+)\. .*?\n(.*?)(?=^#{1,2} )", TEXTUL):
        e += [
            f"Ipoteza {r}: trimite la {k}, care ține de {S.get(k)}"
            for k in re.findall(r"(?<![\w.`–])[AE]\.\d+\b", x)
            if r not in S.get(k, []) and (r, k) not in ALTE
        ]
    hip = {
        h: r
        for r, x in re.findall(r"(?m)^## \d+\. Ipoteza ([IVX]+)\. .*?\((`HIP[^)]*)\)$", TEXTUL)
        for h in re.findall(r"HIP-\d+", x)
    }
    n = 0
    for p in sorted((RADACINA / "ipoteze").glob("*.md")):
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
    P = {p.name: p.read_text(encoding="utf8") for p in RADACINA.glob("*.html")}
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


@test("Capitolele sunt în ordine")
def _():
    n = [int(x) for x in re.findall(r"^## (\d+)\. ", TEXTUL, re.M)]
    return [] if n == sorted(set(n)) else [f"ordinea capitolelor: {n}"]


@test("Numerotarea capitolelor nu are goluri", "publicare")
def _():
    n = [int(x) for x in re.findall(r"^## (\d+)\. ", TEXTUL, re.M)]
    return (
        []
        if n == list(range(1, len(n) + 1))
        else [f"lipsesc capitolele {sorted(set(range(1, max(n) + 1)) - set(n))}"]
    )
