"""Testele site-ului: navigarea, planșele și forma paginilor."""

import re

import suprafete
from comun import TEXTUL, CALE_LUCRARE, RADACINA, REFERINTA, LUCRAREA, test, tinte_ipoteze


@test("Figurile, linkurile interne și ancorele există")
def _():
    d = (RADACINA / CALE_LUCRARE).parent
    e = [
        f"figura {x} lipsește"
        for x in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", TEXTUL)
        if not (d / x).exists()
    ]
    I = set(re.findall(r"!\[Figura (\d+) ", TEXTUL))
    e += [
        f"Figura {x} este citată, dar nu există"
        for x in sorted(set(re.findall(r"\bFigura ([A-Z]?\d+[A-Z]?)\b", TEXTUL)) - I)
    ]
    H = {p.name: p.read_text(encoding="utf8") for p in RADACINA.glob("*.html")}
    A = {f: set(re.findall(r'\bid="([^"]+)"', s)) for f, s in H.items()}
    for f, s in H.items():
        for h in re.findall(r'(?:href|src)="([^"]+)"', s):
            if re.match(r"\w+:|//", h) or "${" in h:
                continue
            g, _, x = h.partition("#")
            g = (g or f).split("?")[0]
            if not (RADACINA / g).exists():
                e.append(f"{f}: {h} nu există")
            elif x and g in A and x not in A[g]:
                e.append(f"{f}: ancora #{x} nu există în {g}")
    return e


@test("Adresele publicate în v4.0 duc în continuare la o secțiune")
def _():
    # PDF-urile și citările vechi trimit la aceste adrese; o secțiune mutată lasă în urmă <span id data-moved>
    H = {p.name: p.read_text(encoding="utf8") for p in RADACINA.glob("*.html")}
    e = []
    for a in (REFERINTA / "adrese_publicate.txt").read_text(encoding="utf8").split():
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


@test("Caruselul cuprinde toate planșele, cu numărul, legenda, imaginea și ipoteza lor")
def _():
    F = re.findall(
        r'src:"(figuri/[^"]+)", cap:"([^"]+)"',
        (RADACINA / "assets/site.js").read_text(encoding="utf8"),
    )
    h = (RADACINA / "index.html").read_text(encoding="utf8")
    L = {
        b.split("../")[-1]: a
        for a, b in re.findall(r"!\[(Figura \d[^\]]+)\]\(([^)]+)\)", LUCRAREA)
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
        if f'id="{u[2]}"' not in (RADACINA / u[1]).read_text(encoding="utf8"):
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

    h = (RADACINA / "index.html").read_text(encoding="utf8")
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
        for x in re.findall(r"(?m)^#{2,4} (.+)$", LUCRAREA)
        + re.findall(r"(?m)^\*\*([^*\n]{4,90}[.?])\*\*", LUCRAREA)
        + re.findall(r"!\[Figura \d+ — ([^\]]+)\]", LUCRAREA)
    ]
    for f in sorted(RADACINA.glob("*.html")):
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


@test("Fiecare clasă folosită pe site are un stil")
def _():
    st = lambda s: set(re.findall(r"\.(-?[A-Za-z_][\w-]*)", s))
    C = st(
        "".join(
            (RADACINA / f).read_text(encoding="utf8")
            for f in ("assets/site.css", "assets/figuri.css")
        )
    )
    e = []
    for p in sorted(RADACINA.glob("*.html")):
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
    return latime.depasiri(RADACINA, c)


@test("Fiecare fotografie are autor, sursă, regim juridic și temeiul identificării")
def _():
    h = (RADACINA / "actori.html").read_text(encoding="utf8")
    F = {p.stem for p in (RADACINA / "img-actori").glob("*.jpg")}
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
        if b"Exif" in (RADACINA / f"img-actori/{x}.jpg").read_bytes()[:4000]:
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
            (RADACINA / ".gitattributes").read_text(encoding="utf8"),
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
    if rez and "drepturi rezervate" not in (RADACINA / "LICENSE").read_text(encoding="utf8"):
        e.append("LICENSE: nu pomenește imaginile cu drepturi rezervate")
    e += [
        f"{f}: nu spune că fotografiile au alt regim juridic"
        for f in ("LICENSE", "README.md", ".zenodo.json", "index.html")
        if "img-actori/" not in (RADACINA / f).read_text(encoding="utf8")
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
    for f in sorted(x.name for x in RADACINA.glob("*.html")):
        p = P()
        p.feed((RADACINA / f).read_text(encoding="utf8"))
        e += [f"{f}:{n}: tabel în interiorul unei coloane; se mută după închiderea ei" for n in p.e]
    return e


@test("Cuprinsul primei pagini corespunde meniului, capitolelor și figurilor")
def _():
    c = lambda s: re.sub(r"\s+", " ", re.sub(r"<!--.*?-->|<[^>]+>|&nbsp;", " ", s)).strip()
    I = (RADACINA / "index.html").read_text(encoding="utf8")
    L = (
        (RADACINA / "working-paper/atlas-decembrie-1989-working-paper-v3.md")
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
        t = (RADACINA / f).read_text(encoding="utf8")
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
    P = {p.name: p.read_text(encoding="utf8") for p in RADACINA.glob("*.html")}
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
    css = (RADACINA / "assets/site.css").read_text(encoding="utf8")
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
                    (RADACINA / "actori.html").read_text(encoding="utf8"),
                )
            ):
                e.append(f"{f}: „{a}” șterge semnul")

    verifica("assets/site.css", css)
    for p in sorted(RADACINA.glob("*.html")):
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


@test("Textul introductiv al unei pagini prezintă ipotezele ei")
def _():
    e = []
    R_ = "I II III IV V VI VII VIII IX X".split()
    for f in ("pilon2.html", "pilon3.html"):
        s = (RADACINA / f).read_text(encoding="utf8")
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
    for f in sorted(RADACINA.glob("*.html")):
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


@test("Textul site-ului este cel din lucrare")
def _():
    P, D, S = suprafete.suprafete(figuri=False)
    n, e = suprafete.text_vechi(P, S, suprafete.admise()[0], D)
    return ([f"{len(e)} din {n} fraze ale site-ului diferă de lucrare:"] if e else []) + e
