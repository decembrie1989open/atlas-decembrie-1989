#!/usr/bin/env python3
"""Scrie în paginile site-ului textul lucrării.

  python3 -B scripturi/genereaza_site.py           rescrie zonele marcate din pagini
  python3 -B scripturi/genereaza_site.py --proba   nu scrie nimic; eșuează dacă o pagină diferă de
                                                   lucrare sau dacă un bloc al lucrării lipsește de
                                                   pe site

Lucrarea (Markdown) este singura copie a textului. Paginile păstrează așezarea, meniurile, graficele
și adresele. Modulul citește lucrarea, erata v3.2–v4.2 și paginile și scrie fișierele din PAGINI și
assets/site.js. Figurile explicative sunt desenate de genereaza_figuri.py, iar navigare.py scrie
cuprinsul primei pagini și linkurile de la sfârșitul paginilor.

CUM AJUNGE UN PARAGRAF DIN LUCRARE PE SITE

1. desparte_in_blocuri() împarte lucrarea în blocuri: titluri, paragrafe, liste, tabele, figuri,
   casete. Fiecare bloc își reține capitolul, secțiunea și grupa.
2. randare() scrie fiecare bloc în HTML; legaturi.py transformă trimiterile din text în linkuri.
3. Pagina arată, printr-o zonă marcată, ce blocuri se pun în locul acela. alege() le găsește,
   html_zona() le așază, iar completeaza_pagina() le scrie în locul conținutului vechi al zonei.
   Restul paginii nu se schimbă.
4. genereaza() verifică rezultatul: fiecare bloc al lucrării apare pe site, un paragraf lung nu se
   repetă pe aceeași pagină, iar adresele din interiorul site-ului există.

Generarea se oprește dacă o zonă rămâne goală, dacă marcajul sau o opțiune a ei nu este cunoscută,
dacă numește un capitol, o secțiune ori o ipoteză care nu există în lucrare sau dacă opțiunile ei ar
lăsa pe dinafară o listă ori un tabel. Dacă verificarea de la pasul 4 găsește o problemă, nicio
pagină nu se scrie. O pagină rămasă în urma lucrării nu este o problemă: generarea o aduce la zi.

ZONELE MARCATE

  <!-- lucrare: LOC | CE | opțiuni -->…<!-- /lucrare -->

Exemple:
  <!-- lucrare: 8 | caseta -->              caseta de la începutul capitolului 8
  <!-- lucrare: 8 | tabel 2 -->             al doilea tabel al capitolului 8
  <!-- lucrare: 3 | sectiune: Corpusul | fara-titlu p=2 -->
                                            al doilea paragraf al secțiunii, fără titlul ei

LOC, locul din lucrare:
  8               numărul capitolului
  P1              secțiunile de la începutul părții I, dinaintea capitolului 2
  A, A.2, E.4, F  anexa sau subcapitolul ei
  ER              erata v3.2–v4.2, din fișierul ei
  sinteza         sinteza de la începutul lucrării
  antet           nota de versiune și prezentarea autorului

CE, conținutul cerut:
  titlu           titlul capitolului, fără număr
  titlu-intreg    titlul cu „Ipoteza II.”
  numar           numărul capitolului
  nota, autor     nota de versiune și prezentarea autorului (LOC este „antet”)
  caseta [k]      caseta cu enunțul ipotezei, verdictul și proba
  enunt II        propoziția ipotezei, până la primul „;”, din tabelul capitolului 1
  intro           paragrafele dinaintea primei secțiuni
  text            conținutul secțiunilor; la anexe și la sinteză, tot conținutul
  infirmare [k]   criteriul de infirmare; fără k, toate
  tabel k         tabelul k, cu nota de sub el
  randuri k       numai rândurile tabelului k
  legenda k       legenda figurii k
  procedee        procedeele de calcul din capitolul 4, ca fișe
  surse           rândurile listei surselor din Anexa C
  lista, erata    aceleași blocuri ca „text”; „erata” păstrează tabelele
  sectiune: Titlul                      o secțiune
  sectiune: Titlul / 2                  o grupă a secțiunii, după număr
  sectiune: Titlul / Începutul grupei   o grupă a secțiunii, după primele ei cuvinte
  O grupă cuprinde paragrafele de după un titlu îngroșat aflat la începutul unui paragraf; grupa 0
  cuprinde paragrafele dinaintea primului asemenea titlu.

Opțiuni, despărțite prin spații:
  tabele          tabelele rămân în text
  fara-titlu      fără titlul secțiunii
  carduri         fiecare grupă, într-o casetă
  rand            casete pe rânduri, cu tabele
  grupa-titlu     titlul îngroșat al grupei devine titlu de secțiune
  stats           tabelul primește stilul tabelelor cu cifre
  p=1-2           numai paragrafele indicate
  f=1-3           numai frazele indicate
  fara-lead       fără titlul îngroșat de la începutul paragrafului
  inline          fără <p>, pentru un text aflat în interiorul altui element
"""

import html
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import genereaza_figuri as figuri
import legaturi
import navigare

R = legaturi.R
PAGINI = (
    "index.html",
    "concluzii.html",
    "metodologie.html",
    "ghid.html",
    "pilon1.html",
    "bucuresti.html",
    "pilon2.html",
    "pilon3.html",
    "anexe.html",
)

# Adresa fiecărui capitol și a fiecărei anexe. Adresele publicate nu se schimbă, chiar dacă numărul
# capitolului se schimbă. Subcapitolele anexelor A și E sunt adăugate de adauga_tintele_anexelor().
TINTE = {
    "1": "index.html#ipoteze",
    "2": "metodologie.html#literatura-metodei",
    "19": "ghid.html#ghid",
    "3": "metodologie.html#corpus",
    "4": "metodologie.html#procedee",
    "5": "metodologie.html#codificare",
    "6": "metodologie.html#reproducere",
    "7": "concluzii.html#literatura",
    "8": "pilon1.html#hip-018",
    "9": "pilon1.html#hip-019",
    "10": "pilon1.html#hip-017",
    "11": "bucuresti.html#focare",
    "12": "pilon2.html#hip-027",
    "13": "pilon2.html#hip-022",
    "14": "pilon2.html#hip-003",
    "15": "pilon2.html#hip-011",
    "16": "pilon3.html#hip-012",
    "17": "pilon3.html#hip-028",
    "18": "pilon3.html#hip-029",
    "20": "concluzii.html#concluzii",
    "B": "anexe.html#anexa-b",
    "C": "anexe.html#anexa-c",
    "D": "anexe.html#anexa-d",
    "A": "anexe.html#anexele-a-e",
    "E": "anexe.html#anexele-a-e",
    "F": "anexe.html#ipoteze-de-lucru",
    "G": "anexe.html#persoane",
    "H": "anexe.html#bibliografie",
    "P1": "metodologie.html#verificare",
}
# Numărul ipotezei și capitolul ei, după titlurile din lucrare: {"I": "8", …}.
IPOTEZE = {
    titlu[2]: titlu[1]
    for titlu in re.finditer(
        r"(?m)^## (\d+)\. Ipoteza ([IVX]+)\.", legaturi.LP.read_text(encoding="utf8")
    )
}

SECTIUNEA_PROCEDEELOR = "Procedeele de calcul și scripturile"
# Aici, toate valorile marcate în Markdown rămân în <code>.
SECTIUNEA_CU_COD = "Sistemul de citare"
BIBLIOGRAFIA = "H"
# În tabelele acestor capitole, prima celulă a fiecărui rând este antetul rândului.
CAPITOLE_CU_ANTET_DE_RAND = {"1", "2", "4", "7", "19", "20", "B", "F", "G", "P1"}
# În tabelele acestor capitole, numerele ipotezelor și ale capitolelor devin linkuri.
CAPITOLE_CU_LINKURI_IN_TABEL = ("1", "20", "P1")

LUNGIME_COD = 30  # caractere; un nume de fișier mai lung se poate despărți la capăt de rând
CUVINTE_CASETA_LATA = 150  # o casetă mai lungă ocupă toată lățimea
CUVINTE_CASETA_SINGURA = 90  # la fel, pentru o casetă rămasă singură pe rând
LUNGIME_PARAGRAF = 120  # caractere; un text mai lung nu se repetă pe aceeași pagină

# Texte care se pot repeta pe o pagină: statutul procesual și prezumția de nevinovăție se află și în
# caseta primei pagini, și în capitolul 1.
REPETATE = ("Niciuna dintre cele două versiuni nu a fost confirmată pe fond",)


# 1. Lucrarea, despărțită în blocuri


class Bloc:
    """O unitate a lucrării și locul ei.

    fel       titlu, h3, h3b, h4, p, lista, tabel, figura, caseta, citat, infirmare, nota, autor
    sursa     textul Markdown; pentru liste, tabele, casete și citate, lista rândurilor; pentru
              figuri, legenda și fișierul imaginii
    html      forma de pe site, scrisă de randare()
    folosit   de câte ori apare pe site
    fraze     frazele ajunse pe site, când paragraful este împărțit între mai multe zone
    """

    def __init__(self, fel, sursa, capitol, sectiune, grupa):
        self.fel = fel
        self.sursa = sursa
        self.capitol = capitol
        self.sectiune = sectiune
        self.grupa = grupa
        self.html = ""
        self.folosit = 0
        self.fraze = set()


def grupuri_de_randuri(text):
    """Rândurile textului; cele consecutive ale unui citat, tabel ori liste stau împreună."""
    randuri = text.split("\n")
    i = 0
    while i < len(randuri):
        grup = [randuri[i].rstrip()]
        i += 1
        for semn in (">", "|", "- "):
            if grup[0].startswith(semn):
                while i < len(randuri) and randuri[i].startswith(semn):
                    grup.append(randuri[i].rstrip())
                    i += 1
        yield grup


class Cititor:
    """Parcurge textul și ține evidența capitolului, a secțiunii și a grupei curente."""

    def __init__(self, text, capitol):
        self.text = text
        self.capitol = capitol
        self.sectiune = None
        self.grupa = 0
        self.blocuri = []

    def adauga(self, fel, sursa):
        self.blocuri.append(Bloc(fel, sursa, self.capitol, self.sectiune, self.grupa))

    def citeste(self, randuri):
        """Adaugă blocul alcătuit din aceste rânduri; felul lui se recunoaște după primul rând."""
        rand = randuri[0]
        if re.match(r"# Partea I\. ", rand):
            # secțiunile dintre titlul părții I și capitolul 2
            self.capitol, self.sectiune, self.grupa = "P1", None, 0
        if not rand or rand == "---" or re.match(r"# ", rand):
            return
        titlu = re.match(r"(#{2,3}) (.+)", rand)
        if titlu:
            self.citeste_titlul(len(titlu[1]), titlu[2])
        elif rand[0] == ">":
            self.citeste_citatul(randuri)
        elif rand[0] == "|":
            self.adauga("tabel", randuri)
        elif rand.startswith("- "):
            self.adauga("lista", [element[2:] for element in randuri])
        elif rand.startswith("!["):
            figura = re.match(r"!\[(.+)\]\((?:\.\./)?(.+)\)$", rand)
            self.adauga("figura", (figura[1], figura[2]))
        elif self.capitol is None:
            self.citeste_antetul(rand)
        else:
            self.citeste_paragraful(rand)

    def citeste_titlul(self, nivel, titlu):
        """Titlul unui capitol, al unei anexe sau al unui subcapitol; altfel, o secțiune."""
        loc = re.match(r"(?:Anexa )?([A-H](?:\.\d+)?|\d+)\b", titlu)
        self.grupa = 0
        if nivel == 2 or re.match(r"[AE]\.\d", titlu):
            self.capitol, self.sectiune = loc[1], None
            self.adauga("titlu", titlu)
        else:
            self.sectiune = titlu
            self.adauga("h3", titlu)

    def citeste_citatul(self, randuri):
        """Sinteza, caseta unui capitol sau un text dat ca exemplu („citat”)."""
        paragrafe = [rand[1:].strip() for rand in randuri]
        paragrafe = [paragraf for paragraf in paragrafe if paragraf]
        if paragrafe[0].startswith("**SINTEZA"):
            self.capitol, self.sectiune = "sinteza", None
            for paragraf in paragrafe:
                self.adauga("p", paragraf)
            self.capitol = None
        elif re.match(r"\*\*(IPOTEZA|OBIECTUL|PROCEDEUL)", paragrafe[0]):
            self.adauga("caseta", paragrafe)
        else:
            self.adauga("citat", paragrafe)

    def citeste_antetul(self, rand):
        """Din antetul lucrării se rețin nota de versiune și prezentarea autorului."""
        self.capitol = "antet"
        if rand.startswith("**Notă de versiune:**"):
            self.adauga("nota", rand.split("**", 2)[2].strip())
        if rand.startswith("**Despre autor:**"):
            # pe site, prezentarea nu dă numele
            nume = re.search(r"(?m)^\*\*Autor:\*\* (.+?) *$", self.text)[1]
            prezentare = rand.split("**", 2)[2].strip()
            self.adauga("autor", re.sub("^" + re.escape(nume), "Autorul", prezentare))
        self.capitol = None

    def citeste_paragraful(self, rand):
        """Un paragraf; un titlu îngroșat la începutul lui deschide o grupă nouă."""
        if rand.startswith("**Criteriul de infirmare"):
            self.adauga("infirmare", rand)
        elif re.fullmatch(r"\*\*[IVX]+\. [^*]+\*\*", rand):
            self.adauga("h3b", rand[2:-2])
        elif re.fullmatch(r"\*[IVX]+\.\d+\. [^*]+\*", rand):
            self.adauga("h4", rand[1:-1])
        else:
            if self.sectiune and re.match(r"\*\*[^*]+\.\*\* ", rand):
                self.grupa += 1
            self.adauga("p", rand)


def desparte_in_blocuri(text, capitol=None):
    """Blocurile unui text Markdown, în ordine; `capitol` este dat când textul nu are capitole."""
    cititor = Cititor(text, capitol)
    for randuri in grupuri_de_randuri(text):
        cititor.citeste(randuri)
    return cititor.blocuri


# 2. Blocurile, scrise în HTML

FORMULA = re.compile(r"(p|r|ρ|k|p_\w+)( (?:=|&lt;|&gt;) .+)")
COD = re.compile(
    r"[\w./-]+\.(?:py|csv|md|txt|json|geojson)|python3 .+|[\w./]+/|[a-z]+(?:_[a-z0-9]+)+"
    r"|seed = \d+|p|r|ρ|k|T\d|3!"
)
NUMARUL_IPOTEZEI = r"(?:VIII|VII|VI|IX|IV|V|III|II|I|X)(?:\.[ab])?"


def html_cod(valoare, integral=False):
    """O valoare marcată cu „`” în Markdown.

    Fișierele, comenzile, variabilele și simbolurile statistice rămân în <code>; celelalte valori
    sunt text obișnuit, în afară de cazul în care se cere `integral`.
    """
    formula = FORMULA.fullmatch(valoare)
    if formula:
        return f"<code>{formula[1]}</code>{formula[2]}"
    if integral or COD.fullmatch(valoare):
        return f"<code>{valoare}</code>"
    return valoare


def html_linie(text, cod_integral=False):
    """Formatarea din interiorul unui rând: cod, linkuri, text îngroșat și cursiv."""
    rezultat = html.escape(text, quote=False)
    rezultat = re.sub(r"`([^`]+)`", lambda cod: html_cod(cod[1], cod_integral), rezultat)
    rezultat = re.sub(
        r"\[((?:[^\[\]]|\[…\])+)\]\((https?://[^)\s]+)\)",
        r'<a class="src-ext" href="\2" target="_blank" rel="noopener">\1 &#8599;</a>',
        rezultat,
    )
    rezultat = re.sub(r"\*\*((?:(?!\*\*).)+)\*\*", r"<strong>\1</strong>", rezultat)
    return re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", rezultat)


def fara_hip(titlu):
    """Titlul unui capitol fără numărul fișei de la sfârșit: „(`HIP-018`)”."""
    return re.sub(r"\s*\((?:`HIP-\d+`(?: \+ )?)+\)$", "", titlu)


def fara_p(continut):
    """Conținutul unui paragraf, fără elementul <p> care îl cuprinde."""
    return re.sub(r"^<p>|</p>$", "", continut)


def numele_schemei(bloc):
    """„M1” pentru o figură explicativă, care intră întreagă pe site, la locul ei din text."""
    return bloc.fel == "figura" and figuri.nume(bloc.sursa[1])


def celule(rand):
    """Celulele unui rând de tabel Markdown; „\\|” nu desparte celulele."""
    return [celula.strip() for celula in re.split(r"(?<!\\)\|", rand.strip()[1:-1])]


def html_rand(rand, numar_coloane, numerice, cu_antet):
    """Un rând de tabel; dacă numai prima celulă este completată, ea este titlul unei grupe."""
    valori = celule(rand)
    if len(valori) > 1 and not any(valori[1:]):
        return (
            f'<tr class="rand-grup"><td colspan="{numar_coloane}">{html_linie(valori[0])}</td></tr>'
        )
    rezultat = ""
    for k, valoare in enumerate(valori):
        if k == 0 and cu_antet:
            rezultat += f'<th scope="row">{html_linie(valoare)}</th>'
        else:
            clasa = ' class="num"' if numerice[k] else ""
            rezultat += f"<td{clasa}>{html_linie(valoare)}</td>"
    return f"<tr>{rezultat}</tr>"


# Tabelele din partea I desenate ca schemă, cu rândurile numerotate în cercuri: prima coloană →
# clasa CSS și denumirea
SCHEME = {
    "Etapa": ("etape", "Etapele verificării statistice"),
    "Criteriul": ("etape criterii", "Criteriile de reținere a unei ipoteze"),
}


def html_schema(antet, randuri):
    """Un tabel din SCHEME: același conținut, desenat ca schemă."""
    clasa, denumire = SCHEME[antet[0]]
    coloane = "".join(
        f'<th scope="col" style="cursor:default;">{html_linie(coloana)}</th>' for coloana in antet
    )
    continut = "\n".join(
        re.sub(r'<th scope="row">(\d\.) ', r'<th scope="row"><span class="et-nr">\1 </span>', rand)
        for rand in randuri
    )
    return (
        f'<div class="table-card {clasa}">'
        f'<table class="data-grid" aria-label="{denumire}">\n'
        f"<thead><tr>{coloane}</tr></thead>\n"
        f"<tbody>\n{continut}\n</tbody></table></div>"
    )


def html_tabel(bloc, denumire):
    """Un tabel al lucrării; coloanele aliniate la dreapta în Markdown sunt numerice."""
    antet = celule(bloc.sursa[0])
    numerice = [
        aliniere.endswith(":") and not aliniere.startswith(":")
        for aliniere in celule(bloc.sursa[1])
    ]
    cu_antet = bloc.capitol in CAPITOLE_CU_ANTET_DE_RAND
    randuri = [html_rand(rand, len(antet), numerice, cu_antet) for rand in bloc.sursa[2:]]
    if bloc.capitol == "P1" and antet[0] in SCHEME:
        return html_schema(antet, randuri)

    coloane = ""
    for coloana, este_numerica in zip(antet, numerice):
        clasa = ' class="num"' if este_numerica else ""
        coloane += f'<th scope="col"{clasa} style="cursor:default;">{html_linie(coloana)}</th>'
    continut = "\n".join(randuri)
    return (
        '<div class="table-card"><div class="table-scroll full" tabindex="0" role="region" '
        f'aria-label="{html.escape(denumire)}"><table class="data-grid">\n'
        f"<thead><tr>{coloane}</tr></thead>\n"
        f"<tbody>\n{continut}\n</tbody></table></div></div>"
    )


def denumirea_tabelului(bloc, blocuri, numar):
    """Denumirea citită de cititoarele de ecran: secțiunea sau capitolul și numărul tabelului."""
    denumire = bloc.sectiune
    if not denumire:
        titlu = next(x.sursa for x in blocuri if x.capitol == bloc.capitol and x.fel == "titlu")
        denumire = fara_hip(titlu)
    denumire = re.sub(r"[`*]", "", denumire)
    return f"{denumire}, tabelul {numar}" if numar > 1 else denumire


def html_caseta(paragrafe):
    """Caseta unui capitol: ipoteza sau obiectul, verdictul și proba, fiecare cu eticheta ei."""
    parti = []
    for paragraf in paragrafe:
        gasit = re.match(
            r"\*\*(IPOTEZA|OBIECTUL|PROCEDEUL|Verdict|Proba)([^*:]*?)[.:]\*\*\s*(.+)", paragraf
        )
        eticheta, completare, text = gasit[1], gasit[2], gasit[3]
        clasa = ' class="verdict-text"' if eticheta in ("Verdict", "Proba") else ""
        if eticheta in ("OBIECTUL", "PROCEDEUL"):
            completare = completare.lower()
        if eticheta.isupper():
            eticheta = eticheta.capitalize()
        parti.append(
            f'<span class="thesis-label">{eticheta}{completare}</span>\n'
            f"<p{clasa}>{html_linie(text)}</p>"
        )
    return "\n".join(parti)


def html_figura(bloc):
    """O figură explicativă întreagă, cu legenda ei; pentru o planșă, numai legenda."""
    parti = bloc.sursa[0].split(" — ", 1)
    numar, legenda = parti[0], parti[1]
    schema = numele_schemei(bloc)
    if schema:
        return (
            f'<figure class="fx-fig" id="fig-{schema.lower()}">{figuri.figura(schema)}'
            f"<figcaption><strong>{numar}</strong> — {html_linie(legenda)}.</figcaption></figure>"
        )
    punct = "" if legenda.endswith(".") else "."
    return f"<p><strong>{html_linie(numar)}</strong> — {html_linie(legenda)}{punct}</p>"


def este_nota_de_tabel(text):
    """Dacă paragraful este scris în întregime cursiv, ca notele de sub tabele."""
    return (
        re.fullmatch(r"\*[^*].*[^*]\*", text)
        and text.count("*") % 2 == 0
        and not re.match(r"\*[^*]+\* ?[^*]", text)
    )


def html_bloc(bloc):
    """Forma de pe site a unui bloc, în afară de tabele."""
    cod_integral = bloc.sectiune == SECTIUNEA_CU_COD or bloc.capitol == BIBLIOGRAFIA
    if bloc.fel == "titlu":
        titlu = re.sub(
            r"^(?:Anexa [A-H] — |[0-9]+[.] (?:Ipoteza [IVX]+[.] )?)", "", fara_hip(bloc.sursa)
        )
        return f"<h2>{html_linie(titlu)}</h2>"
    if bloc.fel in ("h3", "h3b"):
        return f"<h3>{html_linie(bloc.sursa)}</h3>"
    if bloc.fel == "h4":
        return f"<h4>{html_linie(bloc.sursa)}</h4>"
    if bloc.fel == "caseta":
        return html_caseta(bloc.sursa)
    if bloc.fel == "citat":
        paragrafe = "".join(f"<p>{html_linie(paragraf)}</p>" for paragraf in bloc.sursa)
        return f'<blockquote class="text-exemplu">{paragrafe}</blockquote>'
    if bloc.fel == "lista":
        elemente = "\n".join(f"<li>{html_linie(x, cod_integral)}</li>" for x in bloc.sursa)
        return f'<ul class="finding-list">\n{elemente}\n</ul>'
    if bloc.fel == "figura":
        return html_figura(bloc)
    if este_nota_de_tabel(bloc.sursa):
        # în interiorul textului cursiv, evidențierea este scrisă cu „_”
        nota = re.sub(r"\b_([^_<>]+)_\b", r"<em>\1</em>", html_linie(bloc.sursa[1:-1]))
        return f'<p class="table-note">{nota}</p>'
    return f"<p>{html_linie(bloc.sursa, cod_integral)}</p>"


def randare(blocuri):
    """Scrie în HTML toate blocurile și întoarce jurnalul trimiterilor fără adresă."""
    tabele = Counter()  # câte tabele are, până aici, fiecare secțiune
    for bloc in blocuri:
        if bloc.fel == "tabel":
            loc = (bloc.capitol, bloc.sectiune or bloc.capitol)
            tabele[loc] += 1
            bloc.html = html_tabel(bloc, denumirea_tabelului(bloc, blocuri, tabele[loc]))
        else:
            bloc.html = html_bloc(bloc)
    jurnal = pune_linkurile(blocuri)
    for bloc in blocuri:
        if bloc.fel == "tabel" and bloc.capitol in CAPITOLE_CU_LINKURI_IN_TABEL:
            bloc.html = linkuri_in_tabel(bloc.html)
    return jurnal


def pune_linkurile(blocuri):
    """Transformă trimiterile din toate blocurile în linkuri; întoarce jurnalul celor fără adresă.

    Blocurile se prelucrează împreună, în ordinea lucrării, deoarece o trimitere poate moșteni
    sursa numită într-un bloc anterior.
    """
    corp = ""
    for i, bloc in enumerate(blocuri):
        # bibliografia nu primește linkuri către surse, iar Anexa C, numai în textul dinaintea
        # primei secțiuni
        fara_surse = bloc.capitol == BIBLIOGRAFIA or (
            bloc.capitol == "C" and (bloc.sectiune is not None or bloc.fel == "tabel")
        )
        corp += f"<!--capitol {bloc.capitol} {int(fara_surse)}--><!--bloc {i}-->{bloc.html}"
    cu_linkuri, jurnal = legaturi.leaga(corp, TINTE)
    for i, continut in re.findall(r"(?s)<!--bloc (\d+)-->(.*?)(?=<!--capitol|\Z)", cu_linkuri):
        blocuri[int(i)].html = re.sub(r"(?s)<code>(.*?)</code>", cod_care_se_desparte, continut)
    return jurnal


def cod_care_se_desparte(cod):
    """Numele lungi de fișiere se pot despărți la capăt de rând, după linia de subliniere."""
    if len(re.sub(r"<[^>]+>", "", cod[0])) <= LUNGIME_COD:
        return cod[0]
    return re.sub(r"(<[^>]+>)|_", lambda parte: parte[1] or "_<wbr/>", cod[0])


def link_ipoteza(numar):
    """Linkul unei ipoteze („II.a”) către capitolul ei."""
    capitol = IPOTEZE[numar.split(".")[0]]
    return f'<a href="{TINTE[capitol]}">{numar}</a>'


def linkuri_in_tabel(continut):
    """Leagă numerele ipotezelor din antetul rândurilor și listele de numere din ultima coloană."""

    def leaga_capitolele(celula):
        linkuri = re.sub(
            r"\d+", lambda numar: f'<a href="{TINTE[numar[0]]}">{numar[0]}</a>', celula[1]
        )
        return f"<td>{linkuri}</td></tr>"

    def leaga_ipotezele(celula):
        linkuri = re.sub(NUMARUL_IPOTEZEI, lambda numar: link_ipoteza(numar[0]), celula[1])
        return f"<td>{linkuri}</td></tr>"

    continut = re.sub(
        rf'(<th scope="row">(?:<strong>)?)({NUMARUL_IPOTEZEI})((?:</strong>)?</th>)',
        lambda antet: antet[1] + link_ipoteza(antet[2]) + antet[3],
        continut,
    )
    continut = re.sub(r"<td>((?:\d+(?:, )?)+)</td></tr>", leaga_capitolele, continut)
    return re.sub(
        rf"<td>({NUMARUL_IPOTEZEI}(?:, {NUMARUL_IPOTEZEI})*)</td></tr>", leaga_ipotezele, continut
    )


# 3. Zonele marcate: alegerea blocurilor

MARCAJ = re.compile(r"(?s)(<!-- lucrare: (.*?) -->)(.*?)(<!-- /lucrare -->)")
CERERE = re.compile(
    r"(caseta|infirmare|nota|autor|enunt [IVX]+(?:\.[ab])?|titlu-intreg|numar|tabel|legenda|randuri"
    r"|intro|text|titlu|procedee|surse|lista|erata)(?: (\d+))?|sectiune: (.+?)(?: / (.+))?"
)
# Conținutul cerut și felul blocurilor din care se ia.
FELUL_BLOCULUI = {
    "caseta": "caseta",
    "infirmare": "infirmare",
    "tabel": "tabel",
    "randuri": "tabel",
    "legenda": "figura",
    "titlu": "titlu",
    "titlu-intreg": "titlu",
    "numar": "titlu",
    "nota": "nota",
    "autor": "autor",
}
# Opțiunile zonelor, explicate la începutul fișierului.
OPTIUNI = {
    "tabele",
    "fara-titlu",
    "carduri",
    "rand",
    "grupa-titlu",
    "stats",
    "fara-lead",
    "inline",
}
OPTIUNI_CU_INTERVAL = {"p", "f"}
SFARSIT_NELIMITAT = 99  # „p=2-”: până la ultimul paragraf
FRAZA = re.compile(r"(?<=[.!?])\s+(?=(?:<[^>]+>|[„*])*[A-ZĂÂÎȘȚ])")


def citeste_marcajul(marcaj):
    """„3 | sectiune: Corpusul | fara-titlu p=2” → locul, cererea și opțiunile, ca dicționar."""
    campuri = [camp.strip() for camp in marcaj.split("|")]
    if len(campuri) not in (2, 3):
        raise ValueError("marcajul are forma „LOC | CE | opțiuni”")
    optiuni = {}
    for optiune in campuri[2].split() if len(campuri) == 3 else ():
        nume, egal, valoare = optiune.partition("=")
        if nume in OPTIUNI_CU_INTERVAL:
            if not re.fullmatch(r"\d+(-\d*)?", valoare):
                raise ValueError(f"opțiunea „{optiune}” cere un interval, de forma „{nume}=1-2”")
        elif nume not in OPTIUNI or egal:
            raise ValueError(f"opțiune necunoscută: „{optiune}”")
        optiuni[nume] = valoare
    return campuri[0], campuri[1], optiuni


def interval(indicatie, nelimitat=None):
    """„2-4” → (2, 4); „2” → (2, 2); „2-” → (2, nelimitat) sau, fără `nelimitat`, (2, 2)."""
    inceput, cratima, sfarsit = indicatie.partition("-")
    if sfarsit:
        return int(inceput), int(sfarsit)
    if cratima and nelimitat is not None:
        return int(inceput), nelimitat
    return int(inceput), int(inceput)


def alege(blocuri, loc, cerere, optiuni):
    """Blocurile cerute de un marcaj."""
    din_loc = [bloc for bloc in blocuri if bloc.capitol == loc]
    if not din_loc:
        raise ValueError(f"{loc}: nu există în lucrare")
    gasit = CERERE.fullmatch(cerere)
    if not gasit:
        raise ValueError(f"marcaj necunoscut: {loc} | {cerere}")
    fel, numar, sectiune, grupa = gasit.groups()
    if sectiune:
        return alege_din_sectiune(din_loc, loc, sectiune, grupa, optiuni)
    if "p" in optiuni:
        prima, ultima = interval(optiuni["p"])
        paragrafe = [bloc for bloc in din_loc if bloc.fel == "p" and bloc.sectiune is None]
        din_loc = paragrafe[prima - 1 : ultima]
    if fel.startswith("enunt"):
        # enunțurile ipotezelor sunt în al doilea tabel al capitolului 1
        return [[bloc for bloc in din_loc if bloc.fel == "tabel"][1]]
    alese = alege_dupa_fel(din_loc, loc, fel, numar)
    if not alese:
        raise ValueError(f"{loc} | {cerere}: niciun bloc")
    return alese


def alege_din_sectiune(din_loc, loc, sectiune, grupa, optiuni):
    """Blocurile unei secțiuni, ale unei grupe din ea sau numai paragrafele indicate."""
    alese = [bloc for bloc in din_loc if bloc.sectiune == sectiune]
    if not alese:
        raise ValueError(f"capitolul {loc}: secțiunea „{sectiune}” nu există")
    if grupa and grupa.isdigit():
        alese = [bloc for bloc in alese if bloc.grupa == int(grupa)]
    elif grupa:
        potrivite = {
            bloc.grupa
            for bloc in alese
            if bloc.fel == "p" and re.sub(r"[`*]", "", str(bloc.sursa)).startswith(grupa)
        }
        if len(potrivite) != 1:
            raise ValueError(f"capitolul {loc}: grupa „{grupa}” nu este unică sau nu există")
        alese = [bloc for bloc in alese if bloc.grupa in potrivite]
    if "p" in optiuni:
        prima, ultima = interval(optiuni["p"], SFARSIT_NELIMITAT)
        paragrafe = [bloc for bloc in alese if bloc.fel == "p"][prima - 1 : ultima]
        alese = [bloc for bloc in alese if bloc in paragrafe or bloc.fel == "h3"]
    return alese


def alege_dupa_fel(din_loc, loc, fel, numar):
    """Blocurile unui capitol sau ale unei anexe, după conținutul cerut; `numar` este k."""
    if fel in FELUL_BLOCULUI:
        # Figurile explicative intră întregi, cu „text”; legenda se cere numai pentru planșe.
        de_acest_fel = [
            bloc
            for bloc in din_loc
            if bloc.fel == FELUL_BLOCULUI[fel]
            and numele_schemei(bloc) in (None, False, figuri.PLANSA_CA_TEXT)
        ]
        if fel == "infirmare" and not numar:
            return de_acest_fel
        k = int(numar or 1)
        return de_acest_fel[k - 1 : k]
    if fel == "intro":
        return [
            bloc
            for bloc in din_loc
            if bloc.sectiune is None and (bloc.fel in ("p", "lista") or numele_schemei(bloc))
        ]
    if fel == "surse":
        return [bloc for bloc in din_loc if bloc.fel == "tabel"][:1]
    if fel == "procedee":
        return [bloc for bloc in din_loc if bloc.sectiune == SECTIUNEA_PROCEDEELOR]
    # text, lista, erata: anexele, erata veche („ER”) și sinteza intră întregi, cu tot cu început
    intreg = loc[0] in "ABCDEFGHs"
    return [
        bloc
        for bloc in din_loc
        if (bloc.sectiune is not None or intreg)
        and bloc.fel not in ("titlu", "caseta", "infirmare")
    ]


def nota_tabelului(blocuri, tabel):
    """Nota aflată imediat după un tabel; None dacă tabelul nu are notă."""
    urmator = blocuri.index(tabel) + 1
    if urmator < len(blocuri):
        bloc = blocuri[urmator]
        if bloc.fel == "p" and bloc.html.startswith('<p class="table-note">'):
            return bloc
    return None


def blocuri_afisate(blocuri, alese, fel, optiuni):
    """Dintre blocurile alese, cele care intră în zonă.

    Tabelele intră numai dacă zona le cere, împreună cu nota de sub ele. Dintre figuri, intră
    schemele; planșele sunt puse de pagină, iar zona „legenda” le dă textul.
    """
    cu_tabele = (
        "tabele" in optiuni
        or "rand" in optiuni
        or fel in ("tabel", "procedee", "randuri", "surse", "erata", "enunt")
    )
    note = [nota_tabelului(blocuri, bloc) for bloc in alese if bloc.fel == "tabel"]
    if fel == "tabel":
        alese = alese + [nota for nota in note if nota]
    elif not cu_tabele:
        alese = [bloc for bloc in alese if bloc not in note]
    afisate = []
    for bloc in alese:
        if bloc.fel == "tabel" and not cu_tabele:
            continue
        if bloc.fel == "figura" and fel != "legenda" and not numele_schemei(bloc):
            continue
        afisate.append(bloc)
    if fel == "procedee":
        # ultima grupă, „Scripturile”, are zona ei
        ultima_grupa = max(bloc.grupa for bloc in alese)
        afisate = [bloc for bloc in afisate if bloc.fel == "h3" or bloc.grupa != ultima_grupa]
    return afisate


# 3. Zonele marcate: așezarea blocurilor


def html_zona(blocuri, marcaj):
    """Conținutul unei zone marcate; ține evidența blocurilor ajunse pe site."""
    loc, cerere, optiuni = citeste_marcajul(marcaj)
    alese = alege(blocuri, loc, cerere, optiuni)
    fel = cerere.split()[0]
    afisate = blocuri_afisate(blocuri, alese, fel, optiuni)

    fara_titlu = "fara-titlu" in optiuni or "carduri" in optiuni or "rand" in optiuni
    if "f" not in optiuni:  # frazele au evidența lor, în alege_fraze()
        for bloc in afisate:
            if not (bloc.fel == "h3" and fara_titlu):
                bloc.folosit += 1

    if "f" in optiuni or "fara-lead" in optiuni or "inline" in optiuni:
        return html_fragmente(afisate, optiuni)
    if fel == "enunt":
        return html_enunt(afisate[0], cerere.split()[1])
    if fel == "numar":
        return loc
    if fel == "titlu-intreg":
        return html_linie(re.sub(r"^[0-9]+[.] ", "", fara_hip(afisate[0].sursa)))
    if fel == "titlu":
        return re.sub(r"</?h2>", "", afisate[0].html)
    if fel == "procedee":
        return html_procedee(alese)
    if fel == "surse":
        return html_surse(afisate[0])
    if fel == "randuri":
        return afisate[0].html.split("<tbody>\n")[1].split("\n</tbody>")[0]
    if fel == "legenda":
        scrisa = afisate[0].html
        if numele_schemei(afisate[0]):  # planșa redată ca text: numai legenda ei, fără figură
            scrisa = re.search(r"(?s)<figcaption>(.*)</figcaption>", scrisa)[1]
        return re.sub(r"^<p>|</p>$|<a [^>]*>| &#8599;</a>|</a>", "", scrisa)
    if fel == "infirmare" and len(afisate) == 1:
        return fara_p(afisate[0].html)
    if fel == "infirmare":
        return html_alaturat(afisate)
    return html_text(afisate, optiuni)


def html_alaturat(blocuri):
    """Blocurile, unul după altul, fără nimic între ele."""
    return "".join(bloc.html for bloc in blocuri)


def html_text(afisate, optiuni):
    """Mai multe blocuri, așezate după opțiuni: casete, titlu de grupă sau text continuu."""
    if "rand" in optiuni:
        return html_casete_pe_randuri(afisate)
    if "carduri" in optiuni:
        return html_carduri(afisate, cu_titlu="fara-titlu" not in optiuni)
    if "grupa-titlu" in optiuni:
        titlu, inceput = desparte_titlul(afisate[0])
        return f"<h3>{titlu}</h3>{inceput}" + html_alaturat(afisate[1:])
    text = "\n".join(
        bloc.html for bloc in afisate if not (bloc.fel == "h3" and "fara-titlu" in optiuni)
    )
    if "stats" in optiuni:
        text = text.replace('class="data-grid"', 'class="data-grid stats"')
    return text


def html_enunt(tabel, numar):
    """Propoziția unei ipoteze din tabelul capitolului 1, până la primul „;”."""
    randuri = map(celule, tabel.sursa[2:])
    enunturi = [rand[1] for rand in randuri if rand[0].strip("*") == numar]
    if not enunturi:
        raise ValueError(f"ipoteza {numar} nu se află în tabelul capitolului 1")
    return html_linie(enunturi[0].split(";")[0] + ".")


def desparte_titlul(bloc):
    """Desparte titlul îngroșat de la începutul unui paragraf de restul lui."""
    gasit = re.match(r"<p><strong>(.+?)[.:]</strong>\s*(.*)</p>$", bloc.html, re.S)
    return gasit[1], f"<p>{gasit[2]}</p>"


def alege_fraze(bloc, continut, indicatie):
    """Frazele indicate ale unui paragraf; se ține evidența celor folosite."""
    fraze = FRAZA.split(fara_p(continut))
    prima, ultima = interval(indicatie, len(fraze))
    if ultima > len(fraze):
        raise ValueError(f"paragraful are {len(fraze)} fraze")
    bloc.fraze |= set(range(prima, ultima + 1))
    if bloc.fraze == set(range(1, len(fraze) + 1)):  # paragraful a ajuns întreg pe site
        bloc.folosit += 1
    return "<p>" + " ".join(fraze[prima - 1 : ultima]) + "</p>"


def html_fragmente(afisate, optiuni):
    """Paragrafe din care se ia numai o parte sau care intră în interiorul altui element.

    Numai titlul secțiunii poate lipsi; un alt bloc (listă, tabel, figură) ar rămâne neafișat.
    """
    fragmente = []
    for bloc in afisate:
        if bloc.fel == "h3":
            continue
        if bloc.fel not in ("p", "autor"):
            raise ValueError(
                f"un bloc de felul „{bloc.fel}” nu poate fi afișat cu „inline”, „fara-lead” sau „f=”"
            )
        continut = desparte_titlul(bloc)[1] if "fara-lead" in optiuni else bloc.html
        if "f" in optiuni:
            continut = alege_fraze(bloc, continut, optiuni["f"])
        fragmente.append(continut)
    if "inline" in optiuni:
        return " ".join(fara_p(fragment) for fragment in fragmente)
    return "\n".join(fragmente)


def grupe(blocuri):
    """Blocurile, fără titlul secțiunii, împărțite pe grupe, în ordinea lor."""
    pe_grupa = defaultdict(list)
    for bloc in blocuri:
        if bloc.fel != "h3":
            pe_grupa[bloc.grupa].append(bloc)
    return [pe_grupa[numar] for numar in sorted(pe_grupa)]


def html_carduri(afisate, cu_titlu):
    """Fiecare grupă într-o casetă; cea fără titlu propriu primește titlul secțiunii."""
    carduri = []
    for grup in grupe(afisate):
        primul = grup[0]
        titlu, inceput = desparte_titlul(primul) if primul.grupa else (None, primul.html)
        if not titlu and cu_titlu:
            titlu = html_linie(primul.sectiune)
        antet = f"<h3>{titlu}</h3>" if titlu else ""
        carduri.append(f'<div class="m-card">{antet}{inceput}{html_alaturat(grup[1:])}</div>')
    return "\n".join(carduri)


def numar_cuvinte(continut):
    return len(re.sub(r"<[^>]+>", " ", continut).split())


def html_caseta_de_rand(grup):
    """Lățimea și conținutul unei casete; o lățime goală înseamnă că pot sta două pe un rând."""
    if grup[0].fel in ("tabel", "figura") or not grup[0].grupa:
        return " intro", html_alaturat(grup)
    titlu, inceput = desparte_titlul(grup[0])
    continut = f"<h3>{titlu}</h3>{inceput}{html_alaturat(grup[1:])}"
    are_elemente_late = any(bloc.fel in ("tabel", "citat", "lista", "figura") for bloc in grup)
    if are_elemente_late or numar_cuvinte(continut) > CUVINTE_CASETA_LATA:
        return " lat", continut
    return "", continut


def html_casete_pe_randuri(afisate):
    """Casete citite pe rânduri, câte două.

    Cele lungi sau cu tabel ocupă toată lățimea, iar una rămasă singură pe rând, la fel.
    """
    casete = []
    for grup in grupe(afisate):
        tabele = []
        while len(grup) > 1 and grup[-1].fel == "tabel":
            tabele.insert(0, grup.pop())
        casete.append(html_caseta_de_rand(grup))
        if tabele:  # tabelul de la sfârșit stă separat
            casete.append(html_caseta_de_rand(tabele))

    latimi = [latime for latime, _ in casete]
    i = 0
    while i < len(casete):
        if latimi[i]:
            i += 1
        elif i + 1 < len(casete) and not latimi[i + 1]:
            i += 2  # două casete pe același rând
        elif numar_cuvinte(casete[i][1]) > CUVINTE_CASETA_SINGURA:
            latimi[i] = " lat"
        else:
            latimi[i] = " lat scurt"
    return "\n".join(
        f'<div class="m-card{latime}">{continut}</div>'
        for latime, (_, continut) in zip(latimi, casete)
    )


# Procedeele de calcul din capitolul 4

# Părțile unui procedeu care se deschid la cerere și clasa lor.
DETALII_PROCEDEU = {"Exemplu de calcul": "ex", "Rezultatul din lucrare": "res"}


def html_in_procedeu(blocuri):
    """Blocurile unui procedeu; tabelele rămân fără chenar și primesc stilul procedeelor."""
    rezultat = ""
    for bloc in blocuri:
        if bloc.fel == "tabel":
            tabel = re.search(r'(?s)<div class="table-scroll.*</table></div>', bloc.html)[0]
            tabel = tabel.replace('class="data-grid"', 'class="data-grid proc-table"')
            rezultat += tabel.replace(' style="cursor:default;"', "")
        else:
            rezultat += bloc.html
    return rezultat


def html_procedeu(grup):
    """Fișa unui procedeu: ideea și figura la vedere, exemplul și rezultatul la cerere."""
    titlu, idee = desparte_titlul(grup[0])
    schema = ""
    detalii = dict.fromkeys(DETALII_PROCEDEU, "")
    partea = None  # exemplul sau rezultatul în care se află blocul
    for bloc in grup[1:]:
        continut = html_in_procedeu([bloc])
        inceput = re.match(
            r"<p><em>(Exemplu de calcul|Rezultatul din lucrare)\.</em> (.*)", continut, re.S
        )
        if inceput:
            partea = inceput[1]
            continut = "<p>" + inceput[2]
        if numele_schemei(bloc):
            schema += continut
        elif partea:
            detalii[partea] += continut
        else:
            idee += continut

    completate = [denumire for denumire in detalii if detalii[denumire]]
    rezumat = " și ".join(completate[:1] + [denumire.lower() for denumire in completate[1:]])
    sectiuni = ""
    for denumire in completate:
        clasa = DETALII_PROCEDEU[denumire]
        sectiuni += f'<div class="proc-{clasa}"><h4>{denumire}</h4>{detalii[denumire]}</div>'
    return (
        f'<div class="proc"><div class="proc-idea"><h3>{titlu}</h3>{idee}</div>{schema}'
        f'<details class="mai-mult"><summary>{rezumat}</summary>{sectiuni}</details></div>'
    )


def html_procedee(alese):
    """Procedeele de calcul: datele exemplelor, apoi o fișă pentru fiecare procedeu."""
    grupuri = grupe(alese)
    introducere = grupuri[0]
    text = [bloc for bloc in introducere[1:] if bloc.fel != "tabel"]
    tabele = [bloc for bloc in introducere[1:] if bloc.fel == "tabel"]
    parti = [
        introducere[0].html.replace("<p>", '<p class="proc-lead">', 1),
        (
            '<div class="proc"><div class="proc-idea"><h3>Datele exemplelor</h3>'
            f'{html_in_procedeu(text)}</div><div class="proc-ex">{html_in_procedeu(tabele)}</div>'
            "</div>"
        ),
    ]
    for grup in grupuri[1:]:
        if desparte_titlul(grup[0])[0] != "Scripturile":
            parti.append(html_procedeu(grup))
    return "\n".join(parti)


# Lista surselor din Anexa C

CULOAREA_STRATULUI = {"T0": "t-blue", "T1": "t-green", "T2": "t-ochre", "T3": "t-red"}
# Paginile de origine ale textelor incluse în repository.
ORIGINALE = {
    "PRM-1989-monitorul-oficial-nr1-22dec": (
        "https://ro.wikisource.org/wiki/Monitorul_Oficial_al_Rom%C3%A2niei_nr._1/1989"
    ),
    "PRM-1989-monitorul-oficial-nr2-25dec": (
        "https://ro.wikisource.org/wiki/Monitorul_Oficial_al_Rom%C3%A2niei_nr._2/1989"
    ),
    "PRM-1989-cc-cfsn-22dec": (
        "https://ro.wikisource.org/wiki/Stenograma_convorbirilor_avute_%C3%AEn_sediul_CC_al_PCR,"
        "_%C3%AEnainte_de_constituirea_CFSN"
    ),
    "PRM-1989-proces-targoviste-25dec": (
        "https://ro.wikisource.org/wiki/Stenograma_procesului_Ceau%C8%99escu"
    ),
    "PRM-1989-wikisource-10-20dec": (
        "https://ro.wikisource.org/wiki/Revolu%C8%9Bia_rom%C3%A2n%C4%83_din_1989"
    ),
    "DOS-1999-csj-sentinta9-timisoara": (
        "https://www.procesulcomunismului.com/marturii/fonduri/mmioc/curteasup/docs/0300cupr.htm"
    ),
}


def pagina_de_origine(sursa):
    """Adresa la care a fost publicat inițial un text inclus în repository; None dacă nu se știe."""
    volum = re.fullmatch(r"PRM-1989-sri-fond-11408-vol(\d+).*", sursa)
    if volum:
        return f"https://www.sri.ro/assets/files/dosare-desecretizate/22.12.2022/Vol{volum[1]}.pdf"
    return ORIGINALE.get(sursa) or legaturi.HUDOC.get(sursa)


def link_sursa(clasa, href, text):
    return (
        f'<a class="{clasa}" href="{html.escape(href)}" target="_blank" rel="noopener">'
        f"{text} &#8599;</a>"
    )


def linkurile_sursei(sursa, titlu, este_externa):
    """Linkul către sursa externă ori către textul din repository și pagina lui de origine."""
    if este_externa:
        href = legaturi.EXTERNE.get(sursa) or legaturi.PDF_PAGINA.get(sursa)
        if not href:
            din_titlu = re.search(r"\]\((https?://[^)]+)\)", titlu)
            href = din_titlu[1] if din_titlu else ""
        if not href:
            raise ValueError(f"Anexa C: {sursa} nu are adresă")
        return link_sursa("src-ext", href, "Sursă externă")
    if sursa not in legaturi.LOCALE:
        raise ValueError(f"Anexa C: {sursa} nu are adresă")
    linkuri = link_sursa("src-ref", f"{legaturi.BLOB}/texte/{sursa}.txt", "Text .txt")
    origine = pagina_de_origine(sursa)
    if origine:
        linkuri += link_sursa("src-orig", origine, "Pagina de origine")
    return linkuri


def html_sursa(strat, valori, rand_html):
    """Rândul unei surse: stratul, codul, titlul, celelalte coloane și linkurile."""
    sursa = valori[0].strip("`*")
    este_externa = "· *extern*" in valori[1]
    cuvinte = valori[4].strip("`").replace(".", "")
    coloane = re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", rand_html, re.S)
    titlu = coloane[1].replace(" · <em>extern</em>", ' <span class="tag t-ochre">extern</span>')
    linkuri = linkurile_sursei(sursa, valori[1], este_externa)
    return (
        f'<tr data-strat="{strat}" data-ext="{int(este_externa)}" data-words="{cuvinte}">'
        f'<td><span class="tag {CULOAREA_STRATULUI[strat]}">{strat}</span></td>'
        '<th scope="row" class="mono" style="font-size:11.5px; font-weight:400;">'
        f"{sursa}</th><td>{titlu}</td>"
        f'<td style="white-space:nowrap;">{coloane[2]}</td><td>{coloane[3]}</td>'
        f'<td class="num"><strong>{coloane[4]}</strong></td>'
        f'<td><span class="src-actions">{linkuri}</span></td></tr>'
    )


def html_surse(tabel):
    """Rândurile listei surselor.

    Stratul, numărul de cuvinte și accesul se deduc din Anexa C și din tabelul de atribuire.
    """
    surse = []
    strat = ""
    corp = tabel.html.split("<tbody>")[1]
    randuri_html = re.findall(r"<tr[^>]*>.*?</tr>", corp, re.S)
    for rand, rand_html in zip(tabel.sursa[2:], randuri_html):
        valori = celule(rand)
        antet_strat = re.match(r"\*Strat `(T\d)`", valori[0])
        if antet_strat:
            strat = antet_strat[1]
        elif not valori[0].startswith("**TOTAL"):
            surse.append(html_sursa(strat, valori, rand_html))
    return "\n".join(surse)


# 4. Paginile și verificarea lor


def completeaza_pagina(blocuri, nume, continut):
    """Conținutul nou al unei pagini; linkurile către aceeași pagină rămân fără numele ei."""

    def zona_noua(gasit):
        inceput, marcaj, _, sfarsit = gasit.groups()
        try:
            zona = html_zona(blocuri, marcaj)
        except (ValueError, IndexError, AttributeError, TypeError) as eroare:
            raise ValueError(f"{nume}: „{marcaj}”: {eroare}")
        if not zona.strip():
            raise ValueError(f"{nume}: „{marcaj}”: zona rămâne goală")
        zona = zona.replace(f'href="{nume}#', 'href="#')
        if "\n" in zona or len(zona) >= 400:
            zona = f"\n{zona}\n"
        return inceput + zona + sfarsit

    return completeaza_legendele(blocuri, MARCAJ.sub(zona_noua, continut))


def completeaza_legendele(blocuri, continut):
    """Legendele repetate în scripturile paginilor.

    Sunt lista figurilor mărite și comutatorul celor două planșe din pilon1.html.
    """
    for bloc in blocuri:
        if bloc.fel != "figura":
            continue
        legenda, fisier = bloc.sursa
        numar, text = legenda.split(" — ", 1)
        continut = re.sub(
            rf'(src:"{re.escape(fisier)}", cap:")[^"]*',
            lambda gasit: gasit[1] + legenda,
            continut,
        )
        continut, inlocuiri = re.subn(
            rf'(<strong>{numar}</strong> — )[^"<]*(?=")',
            lambda gasit: gasit[1] + text + ".",
            continut,
        )
        bloc.folosit += inlocuiri
    return continut


def completeaza_navigarea(nume, continut, lucrare):
    """Cuprinsul primei pagini și linkurile de la sfârșitul paginilor."""
    if not nume.endswith(".html"):
        return continut
    if nume == "index.html":
        continut = navigare.pune_cuprinsul(continut, lucrare)
    return navigare.aplica(nume, continut)


def adauga_tintele_anexelor(pagini):
    """Adresele subcapitolelor din anexele A și E („A.2”), care sunt elemente <details>."""
    for nume, continut in pagini.items():
        for anexa, cod in re.findall(r'<details[^>]* id="(metoda|dosar)-([ae]\d+)"', continut):
            TINTE[f"{cod[0].upper()}.{cod[1:]}"] = f"{nume}#{anexa}-{cod}"


def adrese_gresite(pagini):
    """Linkurile interne către un loc care nu există și identificatorii care se repetă."""
    identificatori = {
        nume: set(re.findall(r'\bid="([^"]+)"', continut)) for nume, continut in pagini.items()
    }
    probleme = []
    for nume, continut in pagini.items():
        for adresa in set(re.findall(r'href="((?:[\w-]+\.html)?#[^"]+)"', continut)):
            pagina, _, ancora = adresa.partition("#")
            if pagina == "actori.html":  # pagina actorilor are generatorul ei
                continue
            if ancora not in identificatori.get(pagina or nume, ()):
                probleme.append(f"{nume}: adresa {adresa} nu există")
        for identificator in identificatori[nume]:
            if len(re.findall(rf'\bid="{re.escape(identificator)}"', continut)) > 1:
                probleme.append(f"{nume}: identificatorul {identificator} se repetă")
    return probleme


def texte_repetate(nume, continut):
    """Un paragraf întreg apare o singură dată pe pagină."""
    aparitii = Counter()
    for zona in MARCAJ.finditer(continut):
        for parte in re.split(r"</?(?:p|td|th|li|div)\b[^>]*>", zona[0]):
            text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", parte)).strip()
            if len(text) > LUNGIME_PARAGRAF:
                aparitii[text] += 1
    return [
        f"{nume}: textul apare de {numar} ori: „{text[:80]}”"
        for text, numar in aparitii.items()
        if numar > 1 and not text.startswith(REPETATE)
    ]


def este_absent_voit(bloc):
    """Blocurile care nu au loc pe site.

    Sunt nota fișierului cu erata veche și rezumatul ei din Anexa D, deoarece site-ul redă tot
    istoricul.
    """
    if bloc.capitol == "ER":
        return bloc.sectiune is None
    return (
        bloc.capitol == "D"
        and bloc.sectiune.startswith("Modificările din")
        and (bloc.fel == "lista" or bloc.sursa.startswith("Cele 177 de corecturi"))
    )


def blocuri_lipsa(blocuri):
    """Blocurile lucrării care nu apar pe nicio pagină; titlurile nu se cer."""
    probleme = []
    for bloc in blocuri:
        if bloc.folosit or bloc.fel in ("titlu", "h3") or este_absent_voit(bloc):
            continue
        sectiune = f", „{bloc.sectiune}”" if bloc.sectiune else ""
        probleme.append(f"lipsește de pe site: {bloc.capitol}{sectiune}: {str(bloc.sursa)[:90]}")
    return probleme


def genereaza():
    """Întoarce paginile vechi, paginile noi, problemele găsite și blocurile lucrării."""
    lucrare = legaturi.LP.read_text(encoding="utf8")
    blocuri = desparte_in_blocuri(lucrare)
    blocuri += desparte_in_blocuri(legaturi.ERATA.read_text(encoding="utf8"), "ER")
    vechi = {nume: (R / nume).read_text(encoding="utf8") for nume in (*PAGINI, "assets/site.js")}
    adauga_tintele_anexelor(vechi)
    probleme = randare(blocuri)
    noi = {}
    for nume, continut in vechi.items():
        continut = completeaza_navigarea(nume, continut, lucrare)
        noi[nume] = completeaza_pagina(blocuri, nume, continut)
    probleme += adrese_gresite(noi)
    for nume, continut in noi.items():
        probleme += texte_repetate(nume, continut)
    probleme += blocuri_lipsa(blocuri)
    return vechi, noi, probleme, blocuri


def main():
    """Rescrie paginile schimbate sau, cu --proba, numai le verifică.

    Paginile nu se scriu dacă s-a găsit o problemă: site-ul ar rămâne cu ea.
    """
    try:
        vechi, noi, probleme, blocuri = genereaza()
    except ValueError as eroare:
        sys.exit(str(eroare))
    schimbate = [nume for nume in noi if noi[nume] != vechi[nume]]
    if "--proba" in sys.argv:
        for nume in schimbate:
            probleme.append(f"{nume} nu este la zi cu lucrarea; rulați scripturi/genereaza_site.py")
    elif probleme:
        print("Nicio pagină nu a fost scrisă, din cauza problemelor de mai jos.")
    else:
        for nume in schimbate:
            (R / nume).write_text(noi[nume], encoding="utf8")
        print("Pagini rescrise:", ", ".join(schimbate) or "niciuna")
    pe_site = sum(bloc.folosit > 0 for bloc in blocuri)
    zone = sum(len(MARCAJ.findall(continut)) for continut in noi.values())
    print(f"{len(blocuri)} de blocuri; {pe_site} pe site; {zone} de zone marcate")
    print("\n".join(probleme))
    sys.exit(bool(probleme))


if __name__ == "__main__":
    main()
