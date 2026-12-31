"""Linkurile de la sfârșitul paginilor și cuprinsul de pe prima pagină.

Ordinea și denumirile paginilor se scriu numai aici. genereaza_site.py le pune în paginile scrise de
mână, iar genereaza_actori.py, în pagina actorilor. Testul le compară cu meniul și cu titlurile
paginilor. Modulul nu citește și nu scrie fișiere: primește textul paginii și îl întoarce completat.

  pager, aplica    linkurile către secțiunea anterioară și cea următoare, în ordinea meniului
  pune_cuprinsul   cuprinsul din index.html, cu figurile fiecărui capitol
"""

import re

# Pagina, denumirea din meniu, descrierea de sub denumire.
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
    ("anexe.html", "Anexele: reguli, dosar, surse și erată", "Anexele A–G"),
)

# Pagina: (clasa culorii, eticheta, descrierea, rândurile).
# Un rând: (capitolul, anexa sau semnul, ancora, textul); None înseamnă titlul din lucrare.
CUPRINS = {
    "metodologie.html": (
        "ox",
        "Metoda · Capitolele 2–6",
        (
            "Statistica, comparația textelor, modelul de limbaj drept codificator și erorile lor "
            "măsurate."
        ),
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
        (
            "Întrebarea de cercetare, explicațiile concurente din literatură și rezultatele "
            "verificate."
        ),
        [(1, "intrebarea", None), (7, "literatura", None), (20, "concluzii", None)],
    ),
    "actori.html": (
        "ox",
        "Actorii",
        (
            "Funcțiile, la patru momente din decembrie 1989, afilierile atribuite și conflictele "
            "consemnate."
        ),
        [("–", "", "Schema interactivă și biografiile")],
    ),
    "anexe.html": (
        "ox",
        "Anexele A–G",
        "Regulile și testele, dosarul documentar, sursele, corecturile și bibliografia.",
        [
            ("A, E", "anexele-a-e", "Regulile și testele; dosarul documentar"),
            ("B", "anexa-b", "Abrevieri și notații"),
            ("C", "anexa-c", "Lista celor 43 de surse"),
            ("D", "anexa-d", "Erată"),
            ("F", "ipoteze-de-lucru", "Ipotezele de lucru care nu au fost reținute"),
            ("G", "bibliografie", "Bibliografie"),
        ],
    ),
}


# Linkurile de la sfârșitul paginilor


def link_pagina(pagina, clasa, directie):
    """Un link de la sfârșitul paginii: direcția, denumirea și descrierea paginii de destinație."""
    fisier, titlu, descriere = pagina
    return (
        f'    <a class="pager-link {clasa}" href="{fisier}">\n'
        f'      <span class="pager-dir">{directie}</span>\n'
        f'      <span class="pager-title">{titlu}</span>\n'
        f'      <span class="pager-sub">{descriere}</span>\n'
        "    </a>\n"
    )


def pager(fisier):
    """Linkurile de la sfârșitul unei pagini; după ultima pagină urmează cea dintâi."""
    pozitie = [pagina[0] for pagina in PAGINI].index(fisier)
    linkuri = ""
    if pozitie > 0:
        linkuri += link_pagina(PAGINI[pozitie - 1], "prev", "&#8592; Secțiunea anterioară")
    if pozitie + 1 < len(PAGINI):
        linkuri += link_pagina(PAGINI[pozitie + 1], "next", "Secțiunea următoare &#8594;")
    else:
        linkuri += link_pagina(PAGINI[0], "next", "Înapoi la prima pagină &#8594;")
    return (
        '<nav class="pager-band" aria-label="Navigare între capitole">\n'
        '  <div class="pager-grid">\n'
        f"{linkuri}"
        "  </div>\n"
        "</nav>"
    )


def aplica(fisier, continut):
    """Pagina cu linkurile de la sfârșit scrise din nou; ele trebuie să apară o singură dată."""
    continut, aparitii = re.subn(
        r'(?s)<nav class="pager-band".*?</nav>', lambda _: pager(fisier), continut
    )
    if aparitii != 1:
        raise ValueError(f"{fisier}: linkurile de la sfârșit apar de {aparitii} ori")
    return continut


# Cuprinsul de pe prima pagină


def interval_figuri(capitol, numere):
    """Numerele figurilor unui capitol, scrise „Fig. 3”, „Fig. 3 și 4” sau „Fig. 3–5”."""
    prima, ultima = numere[0], numere[-1]
    if numere != list(range(prima, ultima + 1)):
        raise ValueError(f"capitolul {capitol}: figurile {numere} nu sunt consecutive")
    if len(numere) == 1:
        return f"Fig. {prima}"
    if len(numere) == 2:
        return f"Fig. {prima} și {ultima}"
    return f"Fig. {prima}–{ultima}"


def figurile_capitolelor(lucrare):
    """Figurile fiecărui capitol și ale fiecărei anexe, după locul legendelor din lucrare."""
    capitol = None
    figuri = {}
    for rand in lucrare.split("\n"):
        if titlu := re.match(r"## (?:(\d+)\.|Anexa ([A-G])\b)", rand):
            capitol = titlu[1] or titlu[2]
        elif legenda := re.match(r"!\[Figura (\d+) ", rand):
            figuri.setdefault(capitol, []).append(int(legenda[1]))
    return {capitol: interval_figuri(capitol, numere) for capitol, numere in figuri.items()}


def rand_cuprins(fisier, rand, figuri, afisate):
    """Un rând al cuprinsului.

    Numărul și titlul unui capitol sunt zone marcate, pe care genereaza_site.py le completează din
    lucrare. Figurile unui capitol se arată numai la primul lui rând; `afisate` ține evidența.
    """
    loc, ancora, text = rand
    locuri = str(loc).split(", ")  # „A, E” numește două anexe
    figuri_noi = [figuri[cod] for cod in locuri if cod in figuri and cod not in afisate]
    afisate.update(locuri)

    adresa = f"{fisier}#{ancora}" if ancora else fisier
    numar = f"<!-- lucrare: {loc} | numar --><!-- /lucrare -->" if isinstance(loc, int) else loc
    titlu = text or f"<!-- lucrare: {loc} | titlu-intreg --><!-- /lucrare -->"
    if figuri_noi:
        numerotare = ", ".join(figuri_noi).replace(", Fig.", " și")
        titlu += f' <span class="tl-fig">({numerotare})</span>'
    return (
        f'          <li><a href="{adresa}"><span class="tl-code">{numar}</span>'
        f"<span>{titlu}</span></a></li>\n"
    )


def grup_cuprins(fisier, titlu, figuri):
    """Grupul unei pagini: eticheta, denumirea, descrierea, capitolele și linkul către pagină."""
    culoare, eticheta, descriere, continut = CUPRINS[fisier]
    clasa = f"toc-group {culoare}" if culoare else "toc-group"
    afisate = set()
    randuri = "".join(rand_cuprins(fisier, rand, figuri, afisate) for rand in continut)
    return f'''    <div class="{clasa}">
      <div>
        <div class="toc-group-kicker">{eticheta}</div>
        <h3>{titlu}</h3>
        <p class="toc-desc">{descriere}</p>
        <ul class="toc-list">
{randuri}        </ul>
      </div>
      <a class="toc-group-cta" href="{fisier}">Deschide pagina &#8594;</a>
    </div>
'''


def cuprins(lucrare):
    """Un grup pentru fiecare pagină, în ordinea meniului."""
    figuri = figurile_capitolelor(lucrare)
    restul_paginilor = PAGINI[1:]  # fără prima pagină, pe care se află cuprinsul
    if [pagina[0] for pagina in restul_paginilor] != list(CUPRINS):
        raise ValueError("cuprinsul nu urmează ordinea paginilor")
    grupuri = "".join(grup_cuprins(fisier, titlu, figuri) for fisier, titlu, _ in restul_paginilor)
    return f'  <div class="toc-grid">\n{grupuri}  </div>\n</section>'


def pune_cuprinsul(continut, lucrare):
    """Prima pagină cu cuprinsul scris din nou; el trebuie să apară o singură dată."""
    continut, aparitii = re.subn(
        r'(?s)  <div class="toc-grid">.*?</section>', lambda _: cuprins(lucrare), continut
    )
    if aparitii != 1:
        raise ValueError(f"index.html: cuprinsul apare de {aparitii} ori")
    return continut
