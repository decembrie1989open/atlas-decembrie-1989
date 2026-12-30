#!/usr/bin/env python3
"""Scrie în paginile site-ului textul lucrării. Lucrarea (Markdown) este singura copie; paginile păstrează așezarea, meniurile, graficele și adresele.

  python3 -B scripturi/genereaza_site.py             rescrie zonele marcate
  python3 -B scripturi/genereaza_site.py --proba     nu scrie nimic; eșuează dacă o pagină diferă de lucrare sau dacă un bloc al lucrării lipsește de pe site

O zonă marcată:   <!-- lucrare: LOC | CE | opțiuni -->…<!-- /lucrare -->
  LOC   numărul capitolului (8), „P1” (secțiunile de la începutul părții I, dinaintea capitolului 2), anexa (A, A.2, B, C, D, E.4, F), „ER” (erata v3.2–v4.2, din fișierul ei), „sinteza”
  CE    titlu · titlu-intreg (cu „Ipoteza II.”) · numar · nota și autor (LOC antet) · caseta [k] · intro · text · infirmare [k] · tabel k · legenda k · randuri k · sectiune: Titlul · procedee · surse · lista · enunt II (propoziția ipotezei, până la primul „;”)
        „sectiune: Titlul / 2” sau „/ Începutul grupei” alege o grupă, adică paragrafele de după un titlu îngroșat de la începutul unui paragraf (0 = cele dinaintea primului)
  opțiuni  tabele (tabelele rămân în text) · fara-titlu · carduri · rand (casete pe rânduri, cu tabele) · grupa-titlu · stats · p=1-2 (paragrafele indicate) · f=1-3 (frazele indicate) · fara-lead (fără titlul îngroșat) · inline (fără <p>)
"""

import html, re, sys
from collections import defaultdict
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import genereaza_figuri as figuri, legaturi, navigare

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
# Adresa fiecărui capitol și a fiecărei anexe. Adresele publicate nu se schimbă, chiar dacă numărul capitolului se schimbă.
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
    "P1": "metodologie.html#verificare",
}
IPOTEZE = {
    m[2]: m[1]
    for m in re.finditer(
        r"(?m)^## (\d+)\. Ipoteza ([IVX]+)\.",
        (R / "working-paper/atlas-decembrie-1989-working-paper-v3.md").read_text(encoding="utf8"),
    )
}  # numărul ipotezei → capitolul


# ---------- textul ----------
def cod(x, tot=False):
    """Fișierele, comenzile, variabilele și simbolurile statistice rămân în <code>; celelalte valori marcate în Markdown sunt text obișnuit."""
    m = re.fullmatch(r"(p|r|ρ|k|p_\w+)( (?:=|&lt;|&gt;) .+)", x)
    if m:
        return f"<code>{m[1]}</code>{m[2]}"
    e = tot or re.fullmatch(
        r"[\w./-]+\.(?:py|csv|md|txt|json|geojson)|python3 .+|[\w./]+/|[a-z]+(?:_[a-z0-9]+)+|seed = \d+|p|r|ρ|k|T\d|3!",
        x,
    )
    return f"<code>{x}</code>" if e else x


def linie(t, tot=False):
    s = re.sub(r"`([^`]+)`", lambda m: cod(m[1], tot), html.escape(t, quote=False))
    s = re.sub(
        r"\[((?:[^\[\]]|\[…\])+)\]\((https?://[^)\s]+)\)",
        lambda m: f'<a class="src-ext" href="{m[2]}" target="_blank" rel="noopener">{m[1]} &#8599;</a>',
        s,
    )
    s = re.sub(r"\*\*((?:(?!\*\*).)+)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)


class Bloc:
    def __init__(b, fel, src, cap, sect, grupa):
        b.fel, b.src, b.cap, b.sect, b.grupa = fel, src, cap, sect, grupa
        b.html = ""
        b.folosit = 0
        b.fraze = set()


def blocuri(md, cap=None):
    """Blocurile lucrării, în ordine: caseta, titlu, p, lista, tabel, figura, infirmare."""
    B = []
    sect = None
    gr = 0
    L = md.split("\n")
    i = 0

    def pune(f, s):
        B.append(Bloc(f, s, cap, sect, gr))

    while i < len(L):
        l = L[i].rstrip()
        i += 1
        if re.match(r"# Partea I\. ", l):
            cap, sect, gr = "P1", None, 0  # secțiunile dintre titlul părții I și capitolul 2
        if not l or l == "---" or re.match(r"# ", l):
            continue
        m = re.match(r"(#{2,3}) (.+)", l)
        if m:
            t = m[2]
            a = re.match(r"(?:Anexa )?([A-F](?:\.\d+)?|\d+)\b", t)
            gr = 0
            if len(m[1]) == 2 or re.match(r"[AE]\.\d", t):
                cap, sect = a[1], None
                pune("titlu", t)
            else:
                sect = t
                pune("h3", t)
        elif l[0] == ">":
            q = [l]
            while i < len(L) and L[i].startswith(">"):
                q.append(L[i].rstrip())
                i += 1
            P = [x for x in "\n".join(y[1:].strip() for y in q).split("\n") if x]
            if P[0].startswith("**SINTEZA"):
                cap, sect = "sinteza", None
                [pune("p", x) for x in P]
                cap = None
            else:
                pune(
                    "caseta" if re.match(r"\*\*(IPOTEZA|OBIECTUL|PROCEDEUL)", P[0]) else "citat", P
                )  # „citat”: un text dat ca exemplu
        elif l[0] == "|":
            t = [l]
            while i < len(L) and L[i].startswith("|"):
                t.append(L[i].rstrip())
                i += 1
            pune("tabel", t)
        elif l.startswith("- "):
            t = [l[2:]]
            while i < len(L) and L[i].startswith("- "):
                t.append(L[i].rstrip()[2:])
                i += 1
            pune("lista", t)
        elif l.startswith("!["):
            m = re.match(r"!\[(.+)\]\((?:\.\./)?(.+)\)$", l)
            pune("figura", (m[1], m[2]))
        elif cap is None:  # antetul lucrării
            if l.startswith("**Notă de versiune:**"):
                cap = "antet"
                pune("nota", l.split("**", 2)[2].strip())
                cap = None
            if l.startswith("**Despre autor:**"):
                cap = "antet"
                pune(
                    "autor",
                    re.sub(
                        "^" + re.escape(re.search(r"(?m)^\*\*Autor:\*\* (.+?) *$", md)[1]),
                        "Autorul",
                        l.split("**", 2)[2].strip(),
                    ),
                )
                cap = None  # pe site, prezentarea nu dă numele
        elif l.startswith("**Criteriul de infirmare"):
            pune("infirmare", l)
        elif re.fullmatch(r"\*\*[IVX]+\. [^*]+\*\*", l):
            pune("h3b", l[2:-2])
        elif re.fullmatch(r"\*[IVX]+\.\d+\. [^*]+\*", l):
            pune("h4", l[1:-1])
        else:
            if sect and re.match(r"\*\*[^*]+\.\*\* ", l):
                gr += 1
            pune("p", l)
    return B


schema = lambda b: b.fel == "figura" and figuri.nume(
    b.src[1]
)  # „M1” pentru o figură explicativă: pe site intră întreagă, la locul ei din text
celule = lambda l: [c.strip() for c in re.split(r"(?<!\\)\|", l.strip()[1:-1])]


def tabel(b, titlu):
    a = celule(b.src[0])
    num = [x.endswith(":") and not x.startswith(":") for x in celule(b.src[1])]
    tot = b.cap == "3"

    def rand(r):
        c = celule(r)
        if len(c) > 1 and not any(c[1:]):
            return f'<tr class="rand-grup"><td colspan="{len(a)}">{linie(c[0])}</td></tr>'
        return (
            "<tr>"
            + "".join(
                (
                    f'<th scope="row">{linie(x)}</th>'
                    if k == 0 and b.cap in RAND_TH
                    else f"<td{' class=%snum%s' % (chr(34), chr(34)) if num[k] else ''}>{linie(x)}</td>"
                )
                for k, x in enumerate(c)
            )
            + "</tr>"
        )

    if (
        b.cap == "P1" and a[0] == "Etapa"
    ):  # etapele verificării statistice: același tabel, desenat ca schemă
        r = rand
        rand = lambda l: re.sub(
            r'<th scope="row">(\d\.) ', r'<th scope="row"><span class="et-nr">\1 </span>', r(l)
        )
        return (
            f'<div class="table-card etape"><table class="data-grid" aria-label="Etapele verificării statistice">\n<thead><tr>'
            + "".join(f'<th scope="col" style="cursor:default;">{linie(x)}</th>' for x in a)
            + "</tr></thead>\n<tbody>\n"
            + "\n".join(map(rand, b.src[2:]))
            + "\n</tbody></table></div>"
        )
    return (
        f'<div class="table-card"><div class="table-scroll full" tabindex="0" role="region" aria-label="{html.escape(titlu)}"><table class="data-grid">\n<thead><tr>'
        + "".join(
            f'<th scope="col"{" class=%snum%s" % (chr(34), chr(34)) if n else ""} style="cursor:default;">{linie(x)}</th>'
            for x, n in zip(a, num)
        )
        + "</tr></thead>\n<tbody>\n"
        + "\n".join(map(rand, b.src[2:]))
        + "\n</tbody></table></div></div>"
    )


RAND_TH = {"1", "2", "4", "7", "19", "20", "B", "F", "P1"}
fara_hip = lambda t: re.sub(r"\s*\((?:`HIP-\d+`(?: \+ )?)+\)$", "", t)


def caseta(P):
    o = []
    for x in P:
        m = re.match(r"\*\*(IPOTEZA|OBIECTUL|PROCEDEUL|Verdict|Proba)([^*:]*?)[.:]\*\*\s*(.+)", x)
        e = (m[1].capitalize() if m[1].isupper() else m[1]) + (
            m[2] if m[1] not in ("OBIECTUL", "PROCEDEUL") else m[2].lower()
        )
        o.append(
            f'<span class="thesis-label">{e}</span>\n<p{" class=%sverdict-text%s" % (chr(34), chr(34)) if m[1] in ("Verdict", "Proba") else ""}>{linie(m[3])}</p>'
        )
    return "\n".join(o)


def randare(B):
    n = defaultdict(int)
    for b in B:
        tot = b.sect in ("Bibliografie", "Sistemul de citare")
        if b.fel == "titlu":
            b.html = f"<h2>{linie(re.sub(r'^(?:Anexa [A-F] — |[0-9]+[.] (?:Ipoteza [IVX]+[.] )?)', '', fara_hip(b.src)))}</h2>"
        elif b.fel in ("h3", "h3b"):
            b.html = f"<h3>{linie(b.src)}</h3>"
        elif b.fel == "h4":
            b.html = f"<h4>{linie(b.src)}</h4>"
        elif b.fel == "caseta":
            b.html = caseta(b.src)
        elif b.fel == "citat":
            b.html = (
                '<blockquote class="text-exemplu">'
                + "".join(f"<p>{linie(x)}</p>" for x in b.src)
                + "</blockquote>"
            )
        elif b.fel == "tabel":
            k = b.sect or b.cap
            n[b.cap, k] += 1
            b.html = tabel(
                b,
                re.sub(
                    r"[`*]",
                    "",
                    b.sect
                    or fara_hip(next(x.src for x in B if x.cap == b.cap and x.fel == "titlu")),
                )
                + (f", tabelul {n[b.cap, k]}" if n[b.cap, k] > 1 else ""),
            )
        elif b.fel == "lista":
            b.html = (
                '<ul class="finding-list">\n'
                + "\n".join(f"<li>{linie(x, tot)}</li>" for x in b.src)
                + "\n</ul>"
            )
        elif schema(b):
            k = schema(b)
            t = b.src[0].split(" — ", 1)
            b.html = f'<figure class="fx-fig" id="fig-{k.lower()}">{figuri.figura(k)}<figcaption><strong>{t[0]}</strong> — {linie(t[1])}.</figcaption></figure>'
        elif b.fel == "figura":
            t = b.src[0].split(" — ", 1)
            b.html = f"<p><strong>{linie(t[0])}</strong> — {linie(t[1])}{'' if t[1].endswith('.') else '.'}</p>"
        elif (
            re.fullmatch(r"\*[^*].*[^*]\*", b.src)
            and b.src.count("*") % 2 == 0
            and not re.match(r"\*[^*]+\* ?[^*]", b.src)
        ):
            b.html = f'<p class="table-note">{re.sub(chr(92) + "b_([^_<>]+)_" + chr(92) + "b", "<em>" + chr(92) + "1</em>", linie(b.src[1:-1]))}</p>'
        else:
            b.html = f"<p>{linie(b.src, tot)}</p>"
    corp = "".join(
        f"<!--capitol {b.cap} {int(b.cap == 'C' and b.sect != None or b.cap == 'C' and b.fel == 'tabel')}--><!--bloc {i}-->{b.html}"
        for i, b in enumerate(B)
    )
    nou, jurnal = legaturi.leaga(corp, TINTE)
    for i, x in re.findall(r"(?s)<!--bloc (\d+)-->(.*?)(?=<!--capitol|\Z)", nou):
        B[int(i)].html = re.sub(r"(?s)<code>(.*?)</code>", rupe, x)
    for b in B:
        if b.fel == "tabel" and b.cap in ("1", "20", "P1"):
            b.html = ipoteze_in_tabel(b.html)
    return jurnal


def rupe(m):
    """Numele lungi de fișiere se pot despărți la capăt de rând, după linia de subliniere."""
    return (
        re.sub(r"(<[^>]+>)|_", lambda y: y[1] or "_<wbr/>", m[0])
        if len(re.sub(r"<[^>]+>", "", m[0])) > 30
        else m[0]
    )


def ipoteze_in_tabel(h):
    """Numerele ipotezelor și ale capitolelor din tabelele capitolelor 1 și 20 devin linkuri."""
    L = lambda n: f'<a href="{TINTE[IPOTEZE[n.split(".")[0]]]}">{n}</a>'
    I = r"(?:VIII|VII|VI|IX|IV|V|III|II|I|X)(?:\.[ab])?"
    h = re.sub(
        rf'(<th scope="row">(?:<strong>)?)({I})((?:</strong>)?</th>)',
        lambda m: m[1] + L(m[2]) + m[3],
        h,
    )
    h = re.sub(
        r"<td>((?:\d+(?:, )?)+)</td></tr>",
        lambda m: "<td>"
        + re.sub(r"\d+", lambda x: f'<a href="{TINTE[x[0]]}">{x[0]}</a>', m[1])
        + "</td></tr>",
        h,
    )
    return re.sub(
        rf"<td>({I}(?:, {I})*)</td></tr>",
        lambda m: "<td>" + re.sub(I, lambda x: L(x[0]), m[1]) + "</td></tr>",
        h,
    )


# ---------- zonele ----------
def alege(B, loc, ce, op):
    """Blocurile cerute de un marcaj."""
    C = [b for b in B if b.cap == loc]
    if not C:
        raise ValueError(f"{loc}: nu există în lucrare")
    m = re.fullmatch(
        r"(caseta|infirmare|nota|autor|enunt [IVX]+(?:\.[ab])?|titlu-intreg|numar|tabel|legenda|randuri|intro|text|titlu|procedee|surse|lista|erata)(?: (\d+))?|sectiune: (.+?)(?: / (.+))?",
        ce,
    )
    if not m:
        raise ValueError(f"marcaj necunoscut: {loc} | {ce}")
    if m[3]:
        S = [b for b in C if b.sect == m[3]]
        if not S:
            raise ValueError(f"capitolul {loc}: secțiunea „{m[3]}” nu există")
        if m[4] and m[4].isdigit():
            S = [b for b in S if b.grupa == int(m[4])]
        elif m[4]:
            g = {
                b.grupa
                for b in S
                if b.fel == "p" and re.sub(r"[`*]", "", str(b.src)).startswith(m[4])
            }
            if len(g) != 1:
                raise ValueError(f"capitolul {loc}: grupa „{m[4]}” nu este unică sau nu există")
            S = [b for b in S if b.grupa in g]
        if "p" in op:
            a, _, z = op["p"].partition("-")
            P = [b for b in S if b.fel == "p"][int(a) - 1 : int(z or (a if not _ else 99))]
            S = [b for b in S if b in P or b.fel == "h3"]
        return S
    if "p" in op:
        a, _, z = op["p"].partition("-")
        C = [b for b in C if b.fel == "p" and (b.sect is None)][int(a) - 1 : int(z or a)]
    if m[1].startswith("enunt"):
        return [[b for b in C if b.fel == "tabel"][1]]
    fel, k = m[1], int(m[2] or 1)
    D = {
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
    if fel in D:
        X = [b for b in C if b.fel == D[fel] and not schema(b)]
        X = X if fel == "infirmare" and not m[2] else X[k - 1 : k]
    elif fel == "intro":
        X = [b for b in C if b.sect is None and (b.fel in ("p", "lista") or schema(b))]
    elif fel == "surse":
        X = [b for b in C if b.fel == "tabel"][:1]
    elif fel == "procedee":
        X = [b for b in C if b.sect == C_PROC]
    else:
        X = [
            b
            for b in C
            if (b.sect is not None or loc[0] in "ABCDEFs")
            and b.fel not in ("titlu", "caseta", "infirmare")
        ]
    if not X:
        raise ValueError(f"{loc} | {ce}: niciun bloc")
    return X


def absent(b):
    """Blocurile care nu au loc pe site: nota fișierului cu erata veche și rezumatul ei din Anexa D, deoarece site-ul redă tot istoricul."""
    return (
        b.cap == "ER"
        and b.sect is None
        or b.cap == "D"
        and b.sect.startswith("Modificările din")
        and (b.fel == "lista" or b.src.startswith("Cele 177 de corecturi"))
    )


C_PROC = "Procedeele de calcul și scripturile"


def lead(b):
    """Desparte titlul îngroșat de la începutul unui paragraf de restul lui."""
    m = re.match(r"<p><strong>(.+?)[.:]</strong>\s*(.*)</p>$", b.html, re.S)
    return m[1], f"<p>{m[2]}</p>"


FRAZA = re.compile(r"(?<=[.!?])\s+(?=(?:<[^>]+>|[„*])*[A-ZĂÂÎȘȚ])")


def fraze(b, h, f):
    """Frazele a–b ale unui paragraf; se ține evidența celor folosite."""
    F = FRAZA.split(re.sub(r"^<p>|</p>$", "", h))
    a, _, z = f.partition("-")
    a, z = int(a), int(z or (a if not _ else len(F)))
    if z > len(F):
        raise ValueError(f"paragraful are {len(F)} fraze")
    b.fraze |= set(range(a, z + 1))
    b.folosit += b.fraze == set(range(1, len(F) + 1))
    return "<p>" + " ".join(F[a - 1 : z]) + "</p>"


def grupe(S):
    G = defaultdict(list)
    [G[b.grupa].append(b) for b in S]
    return [G[k] for k in sorted(G)]


def procedee(S):
    o = []
    G = grupe([b for b in S if b.fel != "h3"])

    def tab(b):
        return (
            re.search(r'(?s)<div class="table-scroll.*</table></div>', b.html)[0]
            .replace('class="data-grid"', 'class="data-grid proc-table"')
            .replace(' style="cursor:default;"', "")
        )

    x = lambda L: "".join(tab(b) if b.fel == "tabel" else b.html for b in L)
    prima = G[0]
    o.append(prima[0].html.replace("<p>", '<p class="proc-lead">', 1))
    o.append(
        f'<div class="proc"><div class="proc-idea"><h3>Datele exemplelor</h3>{x([b for b in prima[1:] if b.fel != "tabel"])}</div><div class="proc-ex">{x([b for b in prima[1:] if b.fel == "tabel"])}</div></div>'
    )
    for g in G[1:]:
        t, p = lead(g[0])
        if t == "Scripturile":
            continue
        P = {"": [p], "fig": [], "Exemplu de calcul": [], "Rezultatul din lucrare": []}
        k = ""
        for b in g[1:]:
            h = tab(b) if b.fel == "tabel" else b.html
            m = re.match(r"<p><em>(Exemplu de calcul|Rezultatul din lucrare)\.</em> (.*)", h, re.S)
            if m:
                k = m[1]
                h = "<p>" + m[2]
            P["fig" if schema(b) else k].append(h)
        o.append(
            f'<div class="proc"><div class="proc-idea"><h3>{t}</h3>{"".join(P[""])}</div>{"".join(P["fig"])}'
            + f'<details class="mai-mult"><summary>{" și ".join(n if i == 0 else n[0].lower() + n[1:] for i, n in enumerate(n for n in ("Exemplu de calcul", "Rezultatul din lucrare") if P[n]))}</summary>'
            + "".join(
                f'<div class="proc-{c}"><h4>{n}</h4>{"".join(P[n])}</div>'
                for n, c in (("Exemplu de calcul", "ex"), ("Rezultatul din lucrare", "res"))
                if P[n]
            )
            + "</details></div>"
        )
    return "\n".join(o)


ORIGINALE = {
    "PRM-1989-monitorul-oficial-nr1-22dec": "https://ro.wikisource.org/wiki/Monitorul_Oficial_al_Rom%C3%A2niei_nr._1/1989",
    "PRM-1989-monitorul-oficial-nr2-25dec": "https://ro.wikisource.org/wiki/Monitorul_Oficial_al_Rom%C3%A2niei_nr._2/1989",
    "PRM-1989-cc-cfsn-22dec": "https://ro.wikisource.org/wiki/Stenograma_convorbirilor_avute_%C3%AEn_sediul_CC_al_PCR,_%C3%AEnainte_de_constituirea_CFSN",
    "PRM-1989-proces-targoviste-25dec": "https://ro.wikisource.org/wiki/Stenograma_procesului_Ceau%C8%99escu",
    "PRM-1989-wikisource-10-20dec": "https://ro.wikisource.org/wiki/Revolu%C8%9Bia_rom%C3%A2n%C4%83_din_1989",
    "DOS-1999-csj-sentinta9-timisoara": "https://www.procesulcomunismului.com/marturii/fonduri/mmioc/curteasup/docs/0300cupr.htm",
}  # paginile de origine ale textelor incluse


def surse(b):
    """Rândurile listei surselor: stratul, numărul de cuvinte și accesul se deduc din Anexa C și din tabelul de atribuire."""
    o = []
    st = ""
    CL = {"T0": "t-blue", "T1": "t-green", "T2": "t-ochre", "T3": "t-red"}
    for r, h in zip(b.src[2:], re.findall(r"<tr[^>]*>.*?</tr>", b.html.split("<tbody>")[1], re.S)):
        c = celule(r)
        m = re.match(r"\*Strat `(T\d)`", c[0])
        if m:
            st = m[1]
            continue
        if c[0].startswith("**TOTAL"):
            continue
        sid = c[0].strip("`*")
        ext = "· *extern*" in c[1]
        T = re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", h, re.S)
        titlu = T[1].replace(" · <em>extern</em>", ' <span class="tag t-ochre">extern</span>')
        n = c[4].strip("`").replace(".", "")
        u = (
            legaturi.EXTERNE.get(sid)
            or legaturi.PDF_PAGINA.get(sid)
            or (re.search(r"\]\((https?://[^)]+)\)", c[1]) or [0, ""])[1]
        )
        v = re.fullmatch(r"PRM-1989-sri-fond-11408-vol(\d+).*", sid)
        orig = (
            f"https://www.sri.ro/assets/files/dosare-desecretizate/22.12.2022/Vol{v[1]}.pdf"
            if v
            else ORIGINALE.get(sid) or legaturi.HUDOC.get(sid)
        )
        L = (
            lambda c,
            h,
            t: f'<a class="{c}" href="{html.escape(h)}" target="_blank" rel="noopener">{t} &#8599;</a>'
        )
        a = (
            L("src-ext", u, "Sursă externă")
            if ext
            else L("src-ref", f"{legaturi.BLOB}/texte/{sid}.txt", "Text .txt")
            + (L("src-orig", orig, "Pagina de origine") if orig else "")
        )
        if ext and not u or not ext and sid not in legaturi.LOCALE:
            raise ValueError(f"Anexa C: {sid} nu are adresă")
        o.append(
            f'<tr data-strat="{st}" data-ext="{int(ext)}" data-words="{n}"><td><span class="tag {CL[st]}">{st}</span></td><th scope="row" class="mono" style="font-size:11.5px; font-weight:400;">{sid}</th><td>{titlu}</td><td style="white-space:nowrap;">{T[2]}</td><td>{T[3]}</td><td class="num"><strong>{T[4]}</strong></td><td><span class="src-actions">{a}</span></td></tr>'
        )
    return "\n".join(o)


def zona(B, marcaj):
    p = [x.strip() for x in marcaj.split("|")]
    loc, ce = p[0], p[1]
    op = dict((x.split("=", 1) + [""])[:2] for x in (p[2].split() if len(p) > 2 else []))
    X = alege(B, loc, ce, op)
    fel = ce.split()[0]
    T = (
        "tabele" in op
        or "rand" in op
        or fel in ("tabel", "procedee", "randuri", "surse", "erata", "enunt")
    )
    F = fel == "legenda"
    nota = (
        lambda b: B[k]
        if (k := next(i for i, x in enumerate(B) if x is b) + 1) < len(B)
        and B[k].fel == "p"
        and B[k].html.startswith('<p class="table-note">')
        else None
    )
    if fel == "tabel":
        X = [y for b in X for y in (b, nota(b)) if y]  # nota de sub un tabel rămâne lângă el
    elif not T:
        N = [id(nota(b)) for b in X if b.fel == "tabel"]
        X = [b for b in X if id(b) not in N]
    Y = [b for b in X if (b.fel != "tabel" or T) and (b.fel != "figura" or F or schema(b))]
    if fel == "procedee":
        Y = [b for b in Y if b.fel == "h3" or b.grupa != max(x.grupa for x in X)]
    for b in Y:
        if (
            not (b.fel == "h3" and ("fara-titlu" in op or "carduri" in op or "rand" in op))
            and "f" not in op
        ):
            b.folosit += 1
    if "f" in op or "fara-lead" in op or "inline" in op:
        P = [b for b in Y if b.fel in ("p", "autor")]
        o = []
        for b in P:
            h = lead(b)[1] if "fara-lead" in op else b.html
            o.append(fraze(b, h, op["f"]) if "f" in op else h)
        return " ".join(re.sub(r"^<p>|</p>$", "", x) for x in o) if "inline" in op else "\n".join(o)
    if fel == "enunt":
        return linie(
            next(c[1] for c in map(celule, Y[0].src[2:]) if c[0].strip("*") == ce.split()[1]).split(
                ";"
            )[0]
            + "."
        )
    if fel == "numar":
        return loc
    if fel == "titlu-intreg":
        return linie(re.sub(r"^[0-9]+[.] ", "", fara_hip(Y[0].src)))
    if fel == "titlu":
        return re.sub(r"</?h2>", "", Y[0].html)
    if fel == "procedee":
        return procedee(X)
    if fel == "surse":
        return surse(Y[0])
    if fel == "randuri":
        return Y[0].html.split("<tbody>\n")[1].split("\n</tbody>")[0]
    if fel == "legenda":
        return re.sub(r"^<p>|</p>$|<a [^>]*>| &#8599;</a>|</a>", "", Y[0].html)
    if fel == "infirmare":
        return "".join(re.sub(r"^<p>|</p>$", "", b.html) if len(Y) == 1 else b.html for b in Y)
    if (
        "rand" in op
    ):  # casete citite pe rânduri: cele lungi sau cu tabel ocupă toată lățimea, iar una rămasă singură pe rând, la fel
        o = []
        G = []
        for g in grupe([b for b in Y if b.fel != "h3"]):
            c = []
            while len(g) > 1 and g[-1].fel == "tabel":
                c.insert(0, g.pop())
            G += [g] + ([c] if c else [])  # tabelul de la sfârșit stă separat
        for g in G:
            if g[0].fel in ("tabel", "figura") or not g[0].grupa:
                o.append([" intro", "".join(b.html for b in g)])
                continue
            t, q = lead(g[0])
            x = f"<h3>{t}</h3>" + q + "".join(b.html for b in g[1:])
            o.append(
                [
                    " lat"
                    if any(b.fel in ("tabel", "citat", "lista", "figura") for b in g)
                    or len(re.sub(r"<[^>]+>", " ", x).split()) > 150
                    else "",
                    x,
                ]
            )
        k = 0
        while k < len(o):
            if not o[k][0] and (k + 1 == len(o) or o[k + 1][0]):
                o[k][0] = (
                    " lat" if len(re.sub(r"<[^>]+>", " ", o[k][1]).split()) > 90 else " lat scurt"
                )
            k += 1 if o[k][0] else 2
        return "\n".join(f'<div class="m-card{c}">{x}</div>' for c, x in o)
    if "carduri" in op:
        o = []
        for g in grupe([b for b in Y if b.fel != "h3"]):
            t, q = lead(g[0]) if g[0].grupa else (None, g[0].html)
            o.append(
                '<div class="m-card">'
                + (
                    f"<h3>{t}</h3>"
                    if t
                    else f"<h3>{linie(g[0].sect)}</h3>"
                    if "fara-titlu" not in op
                    else ""
                )
                + q
                + "".join(b.html for b in g[1:])
                + "</div>"
            )
        return "\n".join(o)
    if "grupa-titlu" in op:
        t, q = lead(Y[0])
        return f"<h3>{t}</h3>{q}" + "".join(b.html for b in Y[1:])
    s = "\n".join(b.html for b in Y if not (b.fel == "h3" and "fara-titlu" in op))
    if "stats" in op:
        s = s.replace('class="data-grid"', 'class="data-grid stats"')
    return s


MARCAJ = re.compile(r"(?s)(<!-- lucrare: (.*?) -->)(.*?)(<!-- /lucrare -->)")


def pagina(B, nume, s):
    """Conținutul nou al unei pagini; linkurile către aceeași pagină rămân fără numele ei."""

    def f(m):
        try:
            h = zona(B, m[2])
        except (ValueError, IndexError, AttributeError, TypeError) as e:
            raise ValueError(f"{nume}: „{m[2]}”: {e}")
        if not h.strip():
            raise ValueError(f"{nume}: „{m[2]}”: zona rămâne goală")
        h = h.replace(f'href="{nume}#', 'href="#')
        return m[1] + (h if "\n" not in h and len(h) < 400 else "\n" + h + "\n") + m[4]

    return legende(B, MARCAJ.sub(f, s))


def legende(B, s):
    """Legendele repetate în scripturile paginilor (lista figurilor mărite, comutatorul celor două planșe din pilon1.html)."""
    for b in B:
        if b.fel == "figura":
            t = b.src[0]
            n, c = t.split(" — ", 1)
            s, x = re.subn(rf'(src:"{re.escape(b.src[1])}", cap:")[^"]*', lambda m: m[1] + t, s)
            s, y = re.subn(rf'(<strong>{n}</strong> — )[^"<]*(?=")', lambda m: m[1] + c + ".", s)
            b.folosit += y
    return s


REPETATE = (
    "Niciuna dintre cele două versiuni nu a fost confirmată pe fond",
)  # statutul procesual și prezumția de nevinovăție: în caseta primei pagini și în capitolul 1


def genereaza():
    """Întoarce paginile noi și problemele: trimiteri fără adresă, adrese inexistente, blocuri absente de pe site."""
    B = blocuri(legaturi.LP.read_text(encoding="utf8")) + blocuri(
        legaturi.ERATA.read_text(encoding="utf8"), "ER"
    )
    V = {p: (R / p).read_text(encoding="utf8") for p in (*PAGINI, "assets/site.js")}
    for p, s in V.items():
        TINTE.update(
            {
                f"{x[0].upper()}.{x[1:]}": f"{p}#{d}-{x}"
                for d, x in re.findall(r'<details[^>]* id="(metoda|dosar)-([ae]\d+)"', s)
            }
        )
    nav = (
        lambda p, s: navigare.aplica(
            p,
            navigare.pune_cuprinsul(s, legaturi.LP.read_text(encoding="utf8"))
            if p == "index.html"
            else s,
        )
        if p.endswith(".html")
        else s
    )
    e = randare(B)
    N = {p: pagina(B, p, nav(p, s)) for p, s in V.items()}
    ID = {p: set(re.findall(r'\bid="([^"]+)"', s)) for p, s in N.items()}
    for p, s in N.items():
        for h in set(re.findall(r'href="((?:[\w-]+\.html)?#[^"]+)"', s)):
            q, _, a = h.partition("#")
            if a not in ID.get(q or p, {a} if q == "actori.html" else ()):
                e.append(f"{p}: adresa {h} nu există")
        d = [x for x in ID[p] if len(re.findall(rf'\bid="{re.escape(x)}"', s)) > 1]
        e += [f"{p}: identificatorul {x} se repetă" for x in d]
    for p, s in N.items():  # un paragraf întreg apare o singură dată pe pagină
        c = Counter(
            t
            for t in (
                re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", x)).strip()
                for m in MARCAJ.finditer(s)
                for x in re.split(r"</?(?:p|td|th|li|div)\b[^>]*>", m[0])
            )
            if len(t) > 120
        )
        e += [
            f"{p}: textul apare de {n} ori: „{t[:80]}”"
            for t, n in c.items()
            if n > 1 and not t.startswith(REPETATE)
        ]
    e += [
        f"lipsește de pe site: {b.cap}{', „' + b.sect + '”' if b.sect else ''}: {str(b.src)[:90]}"
        for b in B
        if not b.folosit and b.fel not in ("titlu", "h3") and not absent(b)
    ]
    return V, N, e, B


if __name__ == "__main__":
    try:
        V, N, e, B = genereaza()
    except ValueError as x:
        sys.exit(str(x))
    if "--proba" in sys.argv:
        e += [
            f"{p} nu este la zi cu lucrarea; rulați scripturi/genereaza_site.py"
            for p in N
            if N[p] != V[p]
        ]
    else:
        [(R / p).write_text(N[p], encoding="utf8") for p in N if N[p] != V[p]]
        print("Pagini rescrise:", ", ".join(p for p in N if N[p] != V[p]) or "niciuna")
    print(
        f"{len(B)} de blocuri; {sum(b.folosit > 0 for b in B)} pe site; {sum(len(MARCAJ.findall(s)) for s in N.values())} de zone marcate"
    )
    print("\n".join(e))
    sys.exit(bool(e))
