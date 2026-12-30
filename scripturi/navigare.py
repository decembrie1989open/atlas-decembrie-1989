"""Linkurile de la sfârșitul paginilor: secțiunea anterioară și cea următoare, în ordinea meniului.

Ordinea și denumirile se scriu numai aici. genereaza_site.py le pune în paginile scrise de mână, iar genereaza_actori.py, în pagina actorilor. Testul le compară cu meniul și cu titlurile paginilor.
"""

import re

PAGINI = (
    ("index.html", "Acasă", "Obiectul studiului, ipotezele și rezultatele"),
    (
        "metodologie.html",
        "Metodologie",
        "Capitolele 2–6: literatura, corpusul, procedeele și codificarea",
    ),
    (
        "ghid.html",
        "Ghid pentru istorici, juriști și jurnaliști",
        "Capitolul 19: utilizările metodei și un studiu de caz pe etape",
    ),
    ("pilon1.html", "Violența după 22 decembrie", "Capitolele 8–10: Ipotezele I–III"),
    ("bucuresti.html", "București", "Capitolul 11: studiu de caz pentru Ipotezele II și III"),
    (
        "pilon2.html",
        "Documentele oficiale, verificate prin calcul",
        "Capitolele 12–15: Ipotezele IV–VII",
    ),
    (
        "pilon3.html",
        "Explicațiile concurente și limitele calculului",
        "Capitolele 16–18: Ipotezele VIII–X",
    ),
    (
        "concluzii.html",
        "Întrebarea de cercetare, literatura și concluziile",
        "Capitolele 1, 7 și 20",
    ),
    ("actori.html", "Actorii și relațiile dintre ei", "Arborele actorilor, cu biografii și surse"),
    ("anexe.html", "Anexele: reguli, dosar, surse și erată", "Anexele A–F"),
)


def pager(f):
    i = [p[0] for p in PAGINI].index(f)
    L = []
    link = (
        lambda p,
        cl,
        et: f'    <a class="pager-link {cl}" href="{p[0]}">\n      <span class="pager-dir">{et}</span>\n      <span class="pager-title">{p[1]}</span>\n      <span class="pager-sub">{p[2]}</span>\n    </a>\n'
    )
    if i:
        L.append(link(PAGINI[i - 1], "prev", "&#8592; Secțiunea anterioară"))
    L.append(
        link(PAGINI[i + 1], "next", "Secțiunea următoare &#8594;")
        if i + 1 < len(PAGINI)
        else link(PAGINI[0], "next", "Înapoi la prima pagină &#8594;")
    )
    return f'<nav class="pager-band" aria-label="Navigare între capitole">\n  <div class="pager-grid">\n{"".join(L)}  </div>\n</nav>'


def aplica(f, t):
    t, n = re.subn(r'(?s)<nav class="pager-band".*?</nav>', lambda _: pager(f), t)
    if n != 1:
        raise ValueError(f"{f}: linkurile de la sfârșit apar de {n} ori")
    return t


# ---------- cuprinsul de pe prima pagină ----------
# pagina: (clasa culorii, eticheta, descrierea, [(capitol sau semn, ancora, textul; None = titlul din lucrare)])
CUPRINS = {
    "metodologie.html": (
        "ox",
        "Metoda · Capitolele 2–6",
        "Statistica, comparația textelor, modelul de limbaj drept codificator și erorile lor măsurate.",
        [
            ("–", "verificare", "Procedura de verificare a ipotezelor"),
            ("–", "provenienta", "Proveniența ipotezelor"),
            (2, "literatura-metodei", None),
            (3, "corpus", None),
            (4, "procedee", None),
            (5, "codificare", None),
            (6, "reproducere", None),
            ("–", "explorer", "Tabel interactiv: 42 de unități teritoriale"),
        ],
    ),
    "ghid.html": (
        "ox",
        "Ghidul · Capitolul 19",
        "Aplicarea procedeelor în istorie, drept și jurnalism; studiu de caz prezentat pe etape.",
        [(19, "ghid", None)],
    ),
    "pilon1.html": (
        "",
        "Aplicația · Capitolele 8–10",
        "Garnizoanele majore, condițiile locale, comunicațiile și alarmele.",
        [(8, "hip-018", None), (9, "hip-019", None), (10, "hip-017", None)],
    ),
    "bucuresti.html": (
        "",
        "Aplicația · Capitolul 11",
        "Studiu de caz pentru Ipotezele II și III.",
        [
            (11, "focare", None),
            (11, "tvr", "Televiziunea: distribuția în timp a răniților"),
            (11, "dispozitiv", "Dispozitivul militar, pe obiective (tabel interactiv)"),
        ],
    ),
    "pilon2.html": (
        "p2",
        "Aplicația · Capitolele 12–15",
        "Textul comun, mențiunile nominale, termenul „terorist” și bilanțurile.",
        [
            (12, "hip-027", None),
            (13, "hip-022", None),
            (14, "hip-003", None),
            (15, "hip-011", None),
        ],
    ),
    "pilon3.html": (
        "p3",
        "Aplicația · Capitolele 16–18",
        "Intervenția sovietică, primele focuri și muniția.",
        [(16, "hip-012", None), (17, "hip-028", None), (18, "hip-029", None)],
    ),
    "concluzii.html": (
        "",
        "Capitolele 1, 7 și 20",
        "Întrebarea de cercetare, explicațiile concurente din literatură și rezultatele verificate.",
        [(1, "intrebarea", None), (7, "literatura", None), (20, "concluzii", None)],
    ),
    "actori.html": (
        "ox",
        "Actorii",
        "Funcțiile, la patru momente din decembrie 1989, afilierile atribuite și conflictele consemnate.",
        [("–", "", "Schema interactivă și biografiile")],
    ),
    "anexe.html": (
        "ox",
        "Anexele A–F",
        "Regulile și testele, dosarul documentar, sursele și corecturile.",
        [
            ("A, E", "anexele-a-e", "Regulile și testele; dosarul documentar"),
            ("B", "anexa-b", "Abrevieri și notații"),
            ("C", "anexa-c", "Lista celor 43 de surse"),
            ("D", "anexa-d", "Erată"),
            ("F", "ipoteze-de-lucru", "Ipotezele de lucru care nu au fost reținute"),
        ],
    ),
}


def figuri(lucrare):
    """{capitolul sau anexa: „Fig. 3–5”}, după locul legendelor din lucrare"""
    import re

    c = None
    F = {}
    for l in lucrare.split("\n"):
        if m := re.match(r"## (?:(\d+)\.|Anexa ([A-F])\b)", l):
            c = m[1] or m[2]
        elif m := re.match(r"!\[Figura (\d+) ", l):
            F.setdefault(c, []).append(int(m[1]))
    for k, x in F.items():
        if x != list(range(x[0], x[-1] + 1)):
            raise ValueError(f"capitolul {k}: figurile {x} nu sunt consecutive")
    return {
        k: f"Fig. {x[0]}"
        if len(x) == 1
        else f"Fig. {x[0]} și {x[1]}"
        if len(x) == 2
        else f"Fig. {x[0]}–{x[-1]}"
        for k, x in F.items()
    }


def cuprins(lucrare):
    """Un grup pentru fiecare pagină, în ordinea meniului; titlurile capitolelor sunt completate apoi din lucrare."""
    F = figuri(lucrare)
    o = []
    if [p[0] for p in PAGINI[1:]] != list(CUPRINS):
        raise ValueError("cuprinsul nu urmează ordinea paginilor")
    for f, titlu, _ in PAGINI[1:]:
        cl, et, desc, L = CUPRINS[f]
        r = []
        pus = set()
        for c, a, text in L:
            fig = ", ".join(F[k] for k in str(c).split(", ") if k in F and k not in pus).replace(
                ", Fig.", " și"
            )
            pus |= set(str(c).split(", "))
            cod = f"<!-- lucrare: {c} | numar --><!-- /lucrare -->" if isinstance(c, int) else c
            r.append(
                f'          <li><a href="{f}{"#" + a if a else ""}"><span class="tl-code">{cod}</span><span>{text or f"<!-- lucrare: {c} | titlu-intreg --><!-- /lucrare -->"}{f' <span class="tl-fig">({fig})</span>' if fig else ""}</span></a></li>\n'
            )
        o.append(f'''    <div class="toc-group{" " + cl if cl else ""}">
      <div>
        <div class="toc-group-kicker">{et}</div>
        <h3>{titlu}</h3>
        <p class="toc-desc">{desc}</p>
        <ul class="toc-list">
{"".join(r)}        </ul>
      </div>
      <a class="toc-group-cta" href="{f}">Deschide pagina &#8594;</a>
    </div>
''')
    return '  <div class="toc-grid">\n' + "".join(o) + "  </div>\n</section>"


def pune_cuprinsul(t, lucrare):
    import re

    t, n = re.subn(r'(?s)  <div class="toc-grid">.*?</section>', lambda _: cuprins(lucrare), t)
    if n != 1:
        raise ValueError(f"index.html: cuprinsul apare de {n} ori")
    return t
