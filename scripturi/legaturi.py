#!/usr/bin/env python3
"""Transformă trimiterile din textul lucrării („Partea VII, L160–192”, „OFF-2022, p. 246”, „capitolul 9”) în linkuri pentru site.

Textul nu se modifică: se adaugă numai elemente <a> și semnul ↗ după linkurile externe. Sursa unei trimiteri se stabilește cu regulile din
audit_citate.py, inclusiv sursa moștenită („L134” după „Partea VII, L130”). Folosit de genereaza_site.py.
"""

import html, importlib.util, re, sys
from pathlib import Path

R = Path(__file__).resolve().parent.parent
LP = R / "working-paper/atlas-decembrie-1989-working-paper-v3.md"
ERATA = R / "working-paper/erata-v3.2-v4.2.md"
BLOB = "https://github.com/decembrie1989open/atlas-decembrie-1989/blob/main"
_a, sys.argv = sys.argv, sys.argv[:1]
_s = importlib.util.spec_from_file_location("audit_citate", R / "scripturi/audit_citate.py")
A = importlib.util.module_from_spec(_s)
sys.modules["audit_citate"] = A
_s.loader.exec_module(A)
sys.argv = _a

PDF_PAGINA = {
    A.OFF22: "https://old.mpublic.ro/sites/default/files/PDF/rechizitoriu_revolutie.pdf",
    A.OFF19I: "https://luju.ro/static/files/2021/martie/26/rechizitoriu_Revolutia_1989.pdf",
    "ORD-2015": "https://mpublic.ro/old/presa/2015/ordonanta_clasare_14_10_2015.pdf",
    "ICCJ-2024": "https://luju.ro/static/files/2024/iulie/14/ICCJ_Revolutie.pdf",
    "SINT-1992": "https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf",
    "BALAN-2011": "https://www.editura-memorialulrevolutiei1989.ro/wp-content/uploads/2016/05/Victimele-Revolutiei.pdf",
}
NR_PAGINI = {
    A.OFF22: 345,
    A.OFF19I: 501,
    "ORD-2015": 1075,
    "ICCJ-2024": 145,
    "SINT-1992": 51,
    "BALAN-2011": 173,
}
HUDOC = {
    k: f"https://hudoc.echr.coe.int/eng?i=001-{v}"
    for k, v in {
        A.AS21: "123039",
        A.SANDRU: "123654",
        A.AGACHE: "123265",
        "DOS-2011-cedo-lapusan-cluj": "103780",
        "DOS-2016-cedo-elena-apostol": "160863",
        "DOS-2016-cedo-ecaterina-mirea": "161984",
    }.items()
}
# Denumiri din text care stabilesc sursa trimiterilor următoare, pe lângă cele din audit_citate.py.
DENUMIRI = [
    (r"[Rr]echizitori\w* (?:\(|din )(?:5 aprilie )?2019", {"L": A.OFF19, "p": A.OFF19I}),
    (r"[Rr]echizitori\w* (?:\(|din )(?:29 iulie )?2022", {"p": A.OFF22}),
    (r"[Ss]tenograma (?:procesului )?de la Târgoviște", {"L": "PRM-1989-proces-targoviste-25dec"}),
]
# Trimiteri a căror sursă moștenită a fost stabilită prin lectură: fragment din text, felul, sursa.
STABILITE = [
    ("citează un studiu militar din 1990", "p", A.OFF22),
    ("susține printr-o opinie, nu printr-un ordin", "p", A.OFF22),
    ("necorectată public, potrivit acuzării", "p", A.OFF22),
    ("sub focul întregului dispozitiv", "p", A.OFF22),
    ("concluziile membrilor ei sunt citate la", "p", A.OFF19I),
    ("aparțin unor note ale Securității", "p", A.OFF19I),
    ("a fost readministrată în 2022", "p", A.OFF22),
]
BLOC = re.compile(
    r"</?(?:p|li|ul|ol|tr|table|thead|tbody|h[1-6]|div|section|figcaption|blockquote)\b"
)
NR = r"\d+(?:\s?[–-]\s?L?\d+)?"


def adrese_externe():
    """Adresele surselor care nu sunt în repository, din tabelul de atribuire și din Anexa C."""
    o = {}
    ep = {}
    dosar = {}
    for l in (R / "date/ATRIBUIRE_SI_SURSE.md").read_text(encoding="utf8").splitlines():
        m = re.match(r"\| `((?:OFF|DOS|PRM|ARH)-[^`]+)` \| \[[^\]]+\]\(([^)\s]+)\)", l)
        if m:
            o[m[1]] = m[2]
    t = LP.read_text(encoding="utf8")
    for l in t[t.rindex("### Surse complementare") : t.index("### Bibliografie")].splitlines():
        c = [x.strip() for x in l.strip("|").split("|")]
        if len(c) != 3:
            continue
        k = re.findall(r"\[((?:[^\[\]])+)\]\((https?://[^)\s]+)\)", c[2])
        cod = c[0].replace("`", "").replace("*", "")
        if cod.startswith("ORD-2010"):
            ep |= {int(x[4:]): u for x, u in k if re.fullmatch(r"ep\. \d+", x)}
        if k:
            for a, b in (
                ("CAAT-1991", "CAAT-1991"),
                ("ICTM-1990", "ICTM-1990"),
                ("Sinteza", "SINTEZA-1994"),
                ("STEN-1989", "STEN-1989"),
            ):
                if cod.startswith(a):
                    o[b] = k[0][1]
            if cod.startswith("Dosar, "):
                dosar[cod] = k[0][1]
    return o, ep, dosar


EXTERNE, EPISOADE, DOSAR = adrese_externe()
SINTEZA = {
    33: EXTERNE["SINTEZA-1994"],
    128: EXTERNE["SINTEZA-1994"],
    304: "https://mariusmioc.wordpress.com/2010/01/28/diversiunea-radio-electronica-o-opinie-a-parchetului-militar/",
}
LOCALE = {
    p.stem: len(p.read_text(encoding="utf8").splitlines()) for p in (R / "texte").glob("*.txt")
}
TOATE = set(LOCALE) | set(EXTERNE) | set(PDF_PAGINA)
_pag = {}


def linia_paginii(sid, p):
    if sid not in _pag:
        _pag[sid] = {
            int(m[1]): n
            for n, l in enumerate(
                (R / f"texte/{sid}.txt").read_text(encoding="utf8").splitlines(), 1
            )
            if (m := re.match(r"=== PAGINA (\d+) ===", l))
        }
    return _pag[sid].get(p)


def adresa(sid, fel, a, b):
    if fel == "L" and sid in LOCALE:
        return (
            f"{BLOB}/texte/{sid}.txt#L{a}" + (f"-L{b}" if b != a else "")
            if b <= LOCALE[sid]
            else None
        )
    if fel == "p" and sid in PDF_PAGINA:
        return f"{PDF_PAGINA[sid]}#page={a}" if b <= NR_PAGINI[sid] else None
    if fel == "p" and sid in LOCALE:
        n = linia_paginii(sid, a)
        return f"{BLOB}/texte/{sid}.txt#L{n}" if n else None
    if fel == "§":
        return HUDOC.get(sid)
    if sid == "SINTEZA-1994":
        return SINTEZA.get(
            a, "anexe.html#surse-complementare"
        )  # fragmentele sunt publicate în locuri diferite
    if fel == "ep":
        return EPISOADE.get(a, "anexe.html#surse-complementare")
    return EXTERNE.get(sid)


def lista(cap, el, t):
    """Elementele unei enumerări după un cuvânt-cap: „capitolele 3 și 4”, „Anexele A.2 și E.2”."""
    for m in re.finditer(rf"\b{cap}\s+(?=((?:{el})(?:(?:\s?[–-]\s?|, | și | sau )(?:{el}))*))", t):
        for k, e in enumerate(re.finditer(el, m[1])):
            i = m.end() + e.start()
            yield (m.start() if k == 0 else i), m.end() + e.end(), e[0]


def eticheta(href, text):
    """Elementul <a> al site-ului, după felul adresei."""
    h = html.escape(href)
    if not href.startswith("http"):
        return (
            f'<a class="src-ref" href="{h}">{text}</a>'
            if href.endswith("#surse-complementare")
            else f'<a href="{h}" download>{text}</a>'
            if href.endswith(".csv")
            else f'<a href="{h}">{text}</a>'
        )
    return f'<a class="{"src-ref" if href.startswith(BLOB) else "src-ext"}" href="{h}" target="_blank" rel="noopener">{text} &#8599;</a>'


class Legator:
    """Parcurge corpul lucrării în ordinea lui; `tinte` dă adresa fiecărui capitol („8”) și a fiecărei anexe („A.2”)."""

    def __init__(s, corp, tinte):
        s.tok = re.split(r"(<[^>]+>)", corp)
        s.tinte = tinte
        s.numita, s.origine = {}, {}
        s.jurnal = []
        s.capitol = None
        s.fara_surse = False
        s.nr = 0

    def lucreaza(s):
        s.reset()
        in_a = 0
        titlu = False
        for i, t in enumerate(s.tok):
            if t.startswith("<!--"):
                m = re.match(r"<!--capitol (\S+) (\d)-->", t)
                if m:
                    s.inchide()
                    s.capitol = m[1]
                    s.fara_surse = m[2] == "1"
            elif t.startswith("<") and i % 2:
                if BLOC.match(t):
                    s.inchide()
                m = re.match(r"<(/?)([a-z0-9]+)", t)
                inchis, n = m[1] == "/", m[2]
                if n in ("h1", "h2"):
                    titlu = not inchis
                if n in ("td", "th") and not inchis:
                    s.adauga(None, " ¦ ", False)
                    s.celule.append(len(s.text) - 1)
                    s.antet = n == "th" and 'scope="col"' in t
                if n == "a":
                    if inchis:
                        in_a -= 1
                        s.adauga(None, f"⟦{len(s.hrefuri) - 1}⟧", False)
                    else:
                        in_a += 1
                        s.hrefuri.append(html.unescape(re.search(r'href="([^"]*)"', t)[1]))
            elif t:
                s.adauga(i, html.unescape(t), not (in_a or titlu))
        s.inchide()
        return "".join(s.tok)

    def reset(s):
        s.text, s.seg, s.hrefuri, s.celule, s.antet = "", [], [], [], False

    def adauga(s, i, x, ok):
        if i is not None:
            s.seg.append((i, len(s.text), len(s.text) + len(x), ok))
        s.text += x

    def inchide(s):
        if s.text.strip(" ¦\n"):
            s.nr += 1
            s.antet or s.leaga()
        s.reset()

    def leaga(s):
        erata = s.capitol in ("D", "ER")
        limita = s.celule[1] if erata and len(s.celule) > 1 else 0
        ales = []  # coloana cu textul vechi nu se leagă
        for x in sorted(
            ([] if s.fara_surse else s.surse()) + s.interne(), key=lambda x: (x[0], -x[1])
        ):
            if x[0] >= limita and x[2] and not (ales and x[0] < ales[-1][1]):
                ales.append(x)
        inl = {}
        for a, b, h in ales:
            for i, x, y, ok in s.seg:
                if ok and x <= a and b <= y:
                    inl.setdefault(i, []).append((a - x, b - x, h))
        for i, l in inl.items():
            t, o, p = html.unescape(s.tok[i]), "", 0
            for a, b, h in l:
                o += html.escape(t[p:a], quote=False) + eticheta(
                    h, html.escape(t[a:b], quote=False)
                )
                p = b
            s.tok[i] = o + html.escape(t[p:], quote=False)

    def surse(s):
        t, o, nume = s.text, [], None
        den = sorted((m.start(), d) for rx, d in DENUMIRI for m in re.finditer(rx, t))
        cel, rand = (
            list(s.celule[1:]),
            None,
        )  # în tabele, fiecare celulă pornește de la sursa din prima coloană
        for m in A.RX.finditer(t):
            while cel and cel[0] <= m.start():
                if rand is None:
                    rand = {f: x for f, x in s.numita.items() if s.origine[f] == s.nr}
                for f, x in rand.items():
                    s.numita[f], s.origine[f] = x, s.nr
                cel.pop(0)
            while den and den[0][0] <= m.start():
                for f, x in den.pop(0)[1].items():
                    s.numita[f], s.origine[f] = x, s.nr
            fel, sid = m.lastgroup, None
            if fel and fel[0] == "s" and fel[1:].isdigit():
                sid = A.NUME[int(fel[1:])][1]
            elif m["id"]:
                sid = next((x for x in sorted(TOATE) if x.startswith(m["id"])), m["id"])
            elif m["parte"]:
                sid = A.SENAT[m["rom"]]
            elif m["vol"]:
                sid = next(
                    (
                        x
                        for x in TOATE
                        if re.fullmatch(rf"PRM-1989-sri-fond-11408-vol{m['nrvol']}(?:-.*)?", x)
                    ),
                    None,
                )
            if sid:
                for f in A.tip_loc(sid):
                    s.numita[f], s.origine[f] = sid, s.nr
                nume = (m.end(), sid)
                if sid == "DOSAR":
                    k = max(
                        (k for k in DOSAR if t[m.start() :].startswith(k)), key=len, default=None
                    )
                    if k:
                        o.append((m.start(), m.start() + len(k), DOSAR[k]))
                continue
            if m["link"]:
                y = re.search(r"/([^/#]+\.pdf)#page=(\d+)$", s.hrefuri[int(m["nl"])])
                if y and y[1] in A.PDF:
                    s.numita["p"], s.origine["p"] = A.PDF[y[1]], s.nr
                continue
            f = next(f for f, g in (("L", "L"), ("p", "p"), ("§", "par"), ("ep", "ep")) if m[g])
            if f not in s.numita:
                continue
            # paginile unor volume din dosar („vol. XII Documente, p. 2–17”) sau ale altor lucrări nu aparțin sursei moștenite
            if (
                f == "p"
                and re.search(
                    r"(?:\b[Vv]ol\. ?[XVI\d]+|\b[Vv]olumul [XVI]+|Documente)[^();]{0,14}$",
                    t[: m.start()],
                )
                and not (nume and nume[1].startswith("PRM-1989-sri") and m.start() - nume[0] < 25)
            ):
                continue
            if (
                f == "p"
                and not (
                    nume and re.fullmatch(r"[ ,]*(?:(?:19|20)\d\d)?, ", t[nume[0] : m.start()])
                )
                and re.search(
                    r"\b(?!Rechizitoriu)[A-ZĂÂÎȘȚ][\w-]*[a-zăâîșț](?: et al\.)?,? \(?(?:19|20)\d\d, $",
                    t[: m.start()],
                )
            ):
                continue  # „(Marin 2010, p. 12)”: pagina este a lucrării citate, nu a sursei moștenite; „(Bălan 2011, p. 93)” numește o sursă din corpus
            if (
                t[: m.start()].endswith("trimiterile de forma ")
                or s.capitol in ("D", "ER")
                and s.origine[f] != s.nr
            ):
                continue
            sid = next(
                (
                    x
                    for frag, g, x in STABILITE
                    if g == f
                    and frag in t[max(0, m.start() - 160, nume[0] if nume else 0) : m.end()]
                ),
                s.numita[f],
            )  # numai dacă nicio altă sursă nu este numită între timp
            for k, e in enumerate(re.finditer(NR, m[0])):
                x = re.match(r"(\d+)(?:\s?[–-]\s?L?(\d+))?", e[0])
                a, b = int(x[1]), int(x[2] or x[1])
                if b < a:
                    b = int(str(a)[: len(str(a)) - len(str(b))] + str(b))
                if (
                    k
                    and f == "p"
                    and (
                        re.match(r" (?:de )?cuvinte\b", t[m.start() + e.end() :])
                        or b > NR_PAGINI.get(sid, b)
                    )
                ):
                    break  # „p. 129, 113 cuvinte”: al doilea număr nu este o pagină
                u = adresa(sid, f, a, b)
                if u:
                    o.append(
                        (m.start() if k == 0 else m.start() + e.start(), m.start() + e.end(), u)
                    )
                else:
                    s.jurnal.append(
                        f"fără adresă: {sid}, „{t[max(0, m.start() - 40) : m.end() + 10]}”"
                    )
        return o

    def interne(s):
        t, o = s.text, []
        for a, b, n in lista(r"[Cc]apitol(?:ul|ului|ele|elor)", r"\d+(?![\d.])", t):
            if s.capitol in ("D", "ER"):
                continue  # în erată, numerele capitolelor sunt cele vechi
            if n != s.capitol:
                o.append((a, b, s.tinta(n, t)))
        for a, b, n in lista(r"Anex(?:a|ei|ele|elor)", r"[A-F](?:\.\d+)?\b", t):
            if (
                n != s.capitol and s.capitol != "ER"
            ):  # în erata v3.2–v4.2, numerele anexelor sunt cele vechi
                o.append((a, b, s.tinta(n, t)))
        for m in re.finditer(r"\bHIP-\d{3}\b", t):
            f = next((R / "ipoteze").glob(m[0] + "-*.md"), None)
            if f:
                o.append((m.start(), m.end(), f"{BLOB}/ipoteze/{f.name}"))
        for m in re.finditer(
            r"\b(?:(?:date/)?(?:teste_v4|experimente_v4)/|(?:date|scripturi|ipoteze|texte|texte_mascate)/)?[\w.-]+\.(?:csv|py|md|geojson)\b",
            t,
        ):
            c = (
                (m[0] if (R / m[0]).exists() else f"date/{m[0]}")
                if "/" in m[0]
                else next(
                    (f"{d}/{m[0]}" for d in ("scripturi", "date") if (R / d / m[0]).exists()), ""
                )
            )
            if c and (R / c).exists():
                o.append((m.start(), m.end(), c if c.endswith(".csv") else f"{BLOB}/{c}"))
        return o

    def tinta(s, n, t):
        if n not in s.tinte:
            s.jurnal.append(f"fără țintă: {n}, capitolul {s.capitol}: „{t[:80]}”")
        return s.tinte.get(n)


def leaga(corp, tinte):
    """Întoarce HTML-ul cu linkuri și jurnalul trimiterilor fără adresă; textul trebuie să rămână identic."""
    g = Legator(corp, tinte)
    n = g.lucreaza()
    f = lambda h: html.unescape(re.sub(r"<[^>]+>", "", h.replace(" &#8599;</a>", "</a>")))
    if f(n) != f(corp):
        raise ValueError("linkurile au modificat textul")
    return n, g.jurnal
