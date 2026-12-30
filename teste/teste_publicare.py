"""Testele de publicare: metadatele, licența, versiunea engleză, PDF-urile și numerele de versiune."""

import json
import re
import subprocess

import nume_protejate
import cod
import suprafete
from comun import OPTIUNI, TEXTUL, ERATA, CALE_LUCRARE, RADACINA, LUCRAREA, citeste, git, test
from rulari import NUME_GASITE


@test("README și .zenodo.json redau titlul, sinteza și capitolele din lucrare")
def _():
    import html, json

    c = lambda x: re.sub(
        r"\s+", " ", re.sub(r"[*`_]|<[^>]+>|^> ?", "", html.unescape(x), flags=re.M)
    ).strip()
    r = (RADACINA / "README.md").read_text(encoding="utf8")
    z = json.loads((RADACINA / ".zenodo.json").read_text(encoding="utf8"))
    t = LUCRAREA.split("\n", 1)[0][2:]
    P = [
        c(p).replace("SINTEZA STUDIULUI: ", "")
        for p in re.search(r"> \*\*SINTEZA STUDIULUI:\*\*.*?(?=\n\n)", LUCRAREA, re.S)[0].split(
            "\n>\n"
        )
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
    h = (RADACINA / "anexe.html").read_text(encoding="utf8")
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
    a, b = tab(LUCRAREA, 4), tab(r, 3)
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

    l = (RADACINA / "LICENSE").read_text(encoding="utf8")
    K = {
        m[1]: re.findall(r"`([^`]+)`", m[2])
        for m in re.finditer(r"(?ms)^(\d)\. [^\n]+\n.*?^   Se aplică: (.*?)\n\n", l)
    }
    if sorted(K) != ["1", "2", "3", "4"]:
        return [f"LICENSE: categorii găsite {sorted(K)}"]
    # în cârligele git și în arhive nu există .git: directorul conține exact fișierele versiunii
    F = (
        [f for f in git("-c", "core.quotePath=false", "ls-files").stdout.split("\n") if f]
        if (RADACINA / ".git").exists()
        else [
            f
            for f in (
                p.relative_to(RADACINA).as_posix() for p in RADACINA.rglob("*") if p.is_file()
            )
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
    c = (RADACINA / "CITATION.cff").read_text(encoding="utf8")
    z = json.loads((RADACINA / ".zenodo.json").read_text(encoding="utf8"))
    titlu = re.sub(r" \(Working Paper v[\d.]+\)$", "", z["title"])
    v = re.search(r"\*\*Working Paper v([\d.]+)", LUCRAREA)[1]
    doi = re.search(r"Concept DOI: `([^`]+)`", LUCRAREA)[1]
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
    g = (RADACINA / "CONTRIBUTING.md").read_text(encoding="utf8")
    e += [
        f"CONTRIBUTING.md: {f} nu există"
        for f in set(re.findall(r"\b((?:working-paper|scripturi|teste)/[\w./-]+\.\w+)", g))
        | set(re.findall(r"\]\((?!http)([^)]+)\)", g))
        if not (RADACINA / f).exists()
    ]
    return e + [
        f"CONTRIBUTING.md: opțiunea {o} nu există"
        for o in re.findall(r"(?m)^ +python3 -B teste/ruleaza\.py(.*)$", g)[0].split()
        if o not in cod.explicatie(RADACINA / "teste/ruleaza.py").split()
    ]


@test(
    "Autorul este același în lucrare, în engleză, în metadate și în licență, iar paginile site-ului nu îl numesc"
)
def _():
    m = re.search(r"(?m)^\*\*Autor:\*\* (\S+) (\S+) *$", LUCRAREA)
    if not m:
        return ["antetul lucrării nu numește autorul"]
    p, f = m.groups()
    n = f"{p} {f}"
    i = f"{f}, {p}"
    C = lambda x: (RADACINA / x).read_text(encoding="utf8")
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
        [*RADACINA.glob("*.html"), *RADACINA.glob("en/*.html")]
    ):  # paginile, inclusiv cea engleză, poartă numele proiectului (hotărârea autorului); lucrarea și PDF-urile sunt semnate
        t = x.read_text(encoding="utf8")
        a = re.findall(r'<meta name="author" content="([^"]*)"', t)
        if re.search(rf"{p}\s+{f}|{f},\s+{p}", t):
            e.append(f"{x.relative_to(RADACINA)}: pagina conține numele autorului")
        if a != [
            "Decembrie 1989 · Open Data" if x.parent == RADACINA else "December 1989 · Open Data"
        ]:
            e.append(f"{x.relative_to(RADACINA)}: autorul din metadate este {a}")
    z = [c["name"] for c in json.loads(C(".zenodo.json"))["creators"]]
    c = re.findall(r"family-names: (\S+)\n +given-names: (\S+)", C("CITATION.cff"))
    if z != [i]:
        e.append(f".zenodo.json: {z}")
    if c != [(f, p)] * 2:
        e.append(f"CITATION.cff: {c}")
    for x, s in (
        (CALE_LUCRARE, f"**Autor:** {n}  \n**Despre autor:** {n} "),
        (
            "working-paper/atlas-december-1989-short-en.md",
            f"**Author:** {n}\n\n**About the author:** {n} ",
        ),
    ):
        if s not in (LUCRAREA if x == CALE_LUCRARE else C(x)):
            e.append(f"{x}: prezentarea autorului nu urmează după numele lui")
    if "<p>The author has worked " not in C("en/index.html").split("</header>")[0]:
        e.append("en/index.html: prezentarea autorului nu se află în antetul paginii")
    if not re.search(
        r'<p class="hero-autor"><!-- [^>]*-->\s*Autorul ', C("index.html").split('id="planse"')[0]
    ):
        e.append("index.html: prezentarea autorului nu se află în antetul paginii")
    return e


@test("Niciun nume al persoanelor protejate nu apare în fișierele publice")
def _():
    n = nume_protejate.lista()
    if n is None:
        return (
            None
            if "--fara-lista-nume" in OPTIUNI
            else [
                "lipsește lista locală handoff-v3.3/nume-protejate.txt; pe GitHub se folosește --fara-lista-nume"
            ]
        )
    return NUME_GASITE


@test("Pagina unei lucrări citate nu duce la altă sursă")
def _():
    # „Marin 2010, p. 12” și „Marin (2010, p. 12)”: numărul paginii este al lucrării numite; numai Bălan 2011 face parte din corpus
    return [
        f"{p.name}: „{a} {b}, {c}” duce la {u}"
        for p in RADACINA.glob("*.html")
        for a, b, u, c in re.findall(
            r'([A-ZĂÂÎȘȚ][\w-]*[a-zăâîșț]) \(?((?:19|20)\d\d), <a class="src-ref" href="([^"]+)"[^>]*>(p\. [^<]*)',
            p.read_text(encoding="utf8"),
        )
        if (a, b) != ("Bălan", "2011") and not u.startswith("anexe.html#")
    ]


CALE_ENGLEZA = RADACINA / "working-paper/atlas-december-1989-short-en.md"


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
    E = CALE_ENGLEZA.read_text(encoding="utf8") if E is None else E
    ro = ro or LUCRAREA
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
        for p in [*(RADACINA / "texte").glob("*.txt"), *(RADACINA / "texte_mascate").rglob("*")]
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
    p = re.search(r"of (\d+) pages, remains the reference", CALE_ENGLEZA.read_text(encoding="utf8"))
    q = re.search(r"PDF, (\d+) p", (RADACINA / "index.html").read_text(encoding="utf8"))
    e += (
        [f"versiunea română are {q and q[1]} pagini pe site, {p and p[1]} în textul englez"]
        if not (p and q and p[1] == q[1])
        else []
    )
    if 'href="en/index.html"' not in (RADACINA / "index.html").read_text(encoding="utf8"):
        e.append("index.html nu are link către versiunea engleză")
    return e


@test("Prima pagină a fiecărui PDF numește autorul", "publicare")
def _():
    n = re.search(r"(?m)^\*\*Autor:\*\* (.+?) *$", LUCRAREA)[1]
    return [
        f"{f}: prima pagină nu conține „{n}”"
        for f in (
            CALE_LUCRARE.replace(".md", ".pdf"),
            "working-paper/atlas-december-1989-short-en.pdf",
        )
        if n
        not in subprocess.run(
            ["pdftotext", "-l", "1", str(RADACINA / f), "-"], capture_output=True, text=True
        ).stdout
    ]


@test("PDF-ul conține textul actual al lucrării", "publicare")
def _():
    f = [RADACINA / CALE_LUCRARE.replace(".md", ".pdf")]
    x = sorted(p.name for p in (RADACINA / "working-paper").glob("*.pdf"))
    y = sorted([f[0].name, CALE_ENGLEZA.with_suffix(".pdf").name])
    if x != y:
        return [f"fișierele PDF din working-paper/ sunt {x}, nu {y}"]
    n, e = suprafete.pdf(suprafete.suprafete()[0], f[0].read_bytes())
    return ([f"{len(e)} din {n} fraze lipsesc din PDF:"] if e else []) + e


@test("PDF-ul englez conține textul actual", "publicare")
def _():
    s = lambda t: re.sub(r"[^a-z0-9]", "", re.sub(r"<[^>]+>", "", t).lower())
    P = CALE_ENGLEZA.with_suffix(".pdf")
    b = s(
        re.sub(
            r"\n\s*\d+\s*\n?\f",
            "\n",
            subprocess.run(
                ["pdftotext", "-layout", str(P), "-"], capture_output=True, text=True
            ).stdout,
        )
    )
    h = (RADACINA / "en/index.html").read_text(encoding="utf8").split("<main>")[1]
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
            ["pdfinfo", str(RADACINA / "working-paper/atlas-december-1989-short-en.pdf")],
            capture_output=True,
            text=True,
        ).stdout,
    )[1]
    H = {p.name: p.read_text(encoding="utf8") for p in RADACINA.glob("*.html")}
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
        ["pdftohtml", "-xml", "-stdout", "-i", str(RADACINA / CALE_LUCRARE.replace(".md", ".pdf"))],
        capture_output=True,
        text=True,
    ).stdout
    ro = (RADACINA / CALE_LUCRARE).read_text(encoding="utf8")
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
        for p in RADACINA.glob("*.html")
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
        for v in re.findall(r"> \*\*Verdict:\*\* (.+)", TEXTUL)
        if re.sub(r"[*`]", "", v).strip()[:60] not in tot
    ]
    v = re.search(r"Working Paper v([\d.]+)", (RADACINA / "README.md").read_text(encoding="utf8"))
    z = re.search(
        r'"version": *"v?([\d.]+)"', (RADACINA / ".zenodo.json").read_text(encoding="utf8")
    )
    u = re.findall(r"(?m)^### Modificările din versiunile [\d.]+–([\d.]+)$", ERATA)[
        -1:
    ]  # titlul secțiunii, nu ultimul tabel de corecturi: o versiune poate să nu aibă corecturi
    z = z or re.search(
        r'"title": *"[^"]*Working Paper v([\d.]+)',
        (RADACINA / ".zenodo.json").read_text(encoding="utf8"),
    )
    x = {
        "README": v and v[1],
        ".zenodo.json": z and z[1],
        "Anexa D": u and u[0],
        "lucrarea": re.search(r"\*\*Working Paper v([\d.]+)", LUCRAREA)[1],
    }
    x |= {
        f"{f} („{k}”)": k
        for f in S
        for k in set(
            re.findall(
                r'(?:brand-ver">|<title>[^<]*|og:title" content="[^"]*|</strong> — |cite-text"[^>]*>[^<]*)Working Paper v([\d.]*\d)|PDF v([\d.]*\d)',
                (RADACINA / f).read_text(encoding="utf8"),
            )
        )
        for k in k
        if k
    }
    P = subprocess.run(
        ["pdfinfo", str(RADACINA / CALE_LUCRARE.replace(".md", ".pdf"))],
        capture_output=True,
        text=True,
    ).stdout
    P = re.search(r"Pages: +(\d+)", P)[1]
    e += [
        f"{f}: {n} pagini, PDF-ul are {P}"
        for f, t in [
            *((f, (RADACINA / f).read_text(encoding="utf8")) for f in S),
            ("README", (RADACINA / "README.md").read_text(encoding="utf8")),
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
