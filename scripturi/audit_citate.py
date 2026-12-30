#!/usr/bin/env python3
"""
Controlul citatelor „…” din lucrare (fără Anexa D) și din paginile HTML (fără tabelele de erată).

Fără dependențe externe (Python 3 standard).

Rulare: python3 scripturi/audit_citate.py [--detalii] [--radacina DIRECTOR]

1. Citatul este împărțit la punctele de omisiune și la intervențiile dintre paranteze drepte. Se compară segmentele de cel
   puțin 12 caractere, fără diacritice, punctuație și spații. Marcajele de pagină și de episod nu intră în textul comparat.
2. Locul indicat este dat de trimiterile din aceeași propoziție; în lipsa lor, de trimiterea cea mai apropiată, dinainte sau
   de după citat, din același paragraf. O trimitere fără sursă, de forma (L655) sau (p. 311), moștenește ultima sursă
   de același fel numită în text. În HTML, linkul dă fișierul și liniile exacte ori PDF-ul și pagina.
3. Toleranța este de 5 linii și de o pagină. Pentru CEDO se folosește și paragraful (§), pentru ordonanța din 2010, episodul.
4. Citatele care nu provin din surse și cele care nu pot fi controlate pe text sunt declarate în date/citate_exceptii.csv.
   O declarație cu forma din sursă (variantă OCR, traducere) este ea însăși verificată la locul indicat. Declarațiile
   rămase nefolosite sunt semnalate.
5. Citatele mai scurte de 12 caractere sunt căutate numai la locul indicat și sunt numărate separat.

Cod de ieșire 1 dacă un citat nu este găsit, este găsit în afara locului indicat sau nu are trimitere, dacă textul unui link
nu corespunde adresei lui ori dacă lista de excepții conține intrări nefolosite.
"""

import bisect
import csv
import html
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if "--radacina" in sys.argv:
    ROOT = Path(sys.argv[sys.argv.index("--radacina") + 1]).resolve()
LUCRARE = "working-paper/atlas-decembrie-1989-working-paper-v3.md"
PAGINI = (
    "index.html",
    "concluzii.html",
    "pilon1.html",
    "pilon2.html",
    "pilon3.html",
    "bucuresti.html",
    "metodologie.html",
    "ghid.html",
    "anexe.html",
)
MINIM, TOL_LINII, TOL_PAGINI = 12, 5, 1

SENAT = {
    r: f"OFF-1994-comisia-senatoriala-{p}"
    for r, p in {
        "I": "part1",
        "II": "part2-media",
        "III": "part3-timisoara",
        "IV": "part4-bucuresti",
        "V": "part5-cluj",
        "VI": "part6-sibiu",
        "VII": "part7-national",
        "VIII": "part8-extern",
    }.items()
}
OPINII = "OFF-1994-comisia-senatoriala-opinii-separate"
OFF19, OFF19I, OFF22 = (
    "OFF-2019-parchet-militar-rechizitoriu",
    "OFF-2019-parchet-militar-rechizitoriu-integral",
    "OFF-2022-parchet-militar-rechizitoriu",
)
AS21, SANDRU, AGACHE = (
    "DOS-2011-cedo-asociatia-21-decembrie",
    "DOS-2009-cedo-sandru-timisoara",
    "DOS-2009-cedo-agache-tg-secuiesc",
)

# Transcrieri făcute de autor după scanări: confirmă numai concordanța cu transcrierea, nu cu documentul.
TRANSCRIERI = {"CAAT-1991", "SINT-1992", "ICTM-1990", "DOSAR", "SINTEZA-1994"}

# Publicații fără pagini sau linii: locul indicat este documentul întreg.
FARA_PAGINI = {"STEN-1989"}

# Cum este numită fiecare sursă în text.
NUME = [
    (r"OFF-2019-I\b", OFF19I),
    (r"OFF-2019\b(?!-)", OFF19),
    (r"OFF-2022\b(?!-)", OFF22),
    (r"OFF-2006\b(?!-)", "OFF-2006-comisia-tismaneanu-raport"),
    (r"ORD-2010", "ORD-2010"),
    (r"ORD-2015", "ORD-2015"),
    (r"SINT-1992", "SINT-1992"),
    (r"ÎCCJ-2024", "ICCJ-2024"),
    (r"CAAT-1991", "CAAT-1991"),
    (r"ICTM-1990", "ICTM-1990"),
    (r"STEN-1989", "STEN-1989"),
    (r"Dosar, ", "DOSAR"),
    (r"Bălan\b", "BALAN-2011"),
    (r"ARH-1998\b(?!-)", "ARH-1998-cwihp-bulletin10-end-cold-war"),
    (r"Opini\w+ separat\w*", OPINII),
    (r"\bSinteza(?: Parchetelor)?\b(?! acțiunilor)", "SINTEZA-1994"),
    (r"Șandru", SANDRU),
    (r"„21 Decembrie 1989”", AS21),
    (r"Agache", AGACHE),
    (r"Lăpușan", "DOS-2011-cedo-lapusan-cluj"),
    (r"Mirea\b", "DOS-2016-cedo-ecaterina-mirea"),
    (r"Apostol\b", "DOS-2016-cedo-elena-apostol"),
    (r"CPEx", "PRM-1989-cpex-17dec"),
    (r"nr\. 9/1999|DOS-1999\b(?!-)", "DOS-1999-csj-sentinta9-timisoara"),
]
PDF = {
    "rechizitoriu_revolutie.pdf": OFF22,
    "rechizitoriu_Revolutia_1989.pdf": OFF19I,
    "ICCJ_Revolutie.pdf": "ICCJ-2024",
    "Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf": "SINT-1992",
    "Victimele-Revolutiei.pdf": "BALAN-2011",
    "ordonanta_clasare_14_10_2015.pdf": "ORD-2015",
}

BLOCURI = (
    "p|li|ul|ol|tr|table|thead|tbody|h[1-6]|div|section|article|header|footer|main|nav|figure|figcaption|details|summary|"
    "blockquote|dl|dt|dd|svg|text|button|aside|caption"
)
INTERVAL = r"(\d+)(?:\s?[–-]\s?L?(\d+))?"
RX = re.compile(
    "|".join(
        [f"(?P<s{i}>{rx})" for i, (rx, _) in enumerate(NUME)]
        + [
            r"(?P<id>\b(?:OFF|ARH|DOS|PRM)-\d{4}-[A-Za-z0-9-]*[A-Za-z0-9])",
            r"(?P<parte>\b(?:Partea|Părții|Părțile|P\.) (?:a )?(?P<rom>VIII|VII|VI|V|IV|III|II|I)\b(?:-a)?)",
            r"(?P<vol>\bVol\. ?(?P<nrvol>1[0-3]|[1-9])\b)",
            rf"(?P<L>\bL ?{INTERVAL})",
            rf"(?P<p>\bp\. ?{INTERVAL}(?P<rest>(?:(?:, | și ){INTERVAL}(?![\d.:]| (?:de|decembrie|ianuarie|morți|răniți)\b))*))",
            rf"(?P<par>§ ?{INTERVAL})",
            rf"(?P<ep>\bep\. ?{INTERVAL}(?P<repi>(?:, \d+)*))",
            r"(?P<link>⟦(?P<nl>\d+)⟧)",
        ]
    )
)


def norm(s):
    return "".join(
        c for c in unicodedata.normalize("NFKD", s.lower()) if c.isascii() and c.isalnum()
    )


def segmente(citat):
    """Segmentele dintre punctele de omisiune și intervențiile editoriale."""
    return [s for s in re.split(r"\[[^\]]*\]|\((?:…|\.{3})\)|…|\.{3}", citat) if s and norm(s)]


# --- Textele-sursă ---------------------------------------------------------------------------------------------------------


class Sursa:
    def __init__(self, cale):
        self.linii = cale.read_text(encoding="utf-8", errors="replace").split("\n")
        self.start, self.pagina, bucati, poz, pg = [], [], [], 0, None
        for t in self.linii:
            m = re.fullmatch(r"\s*=== (?:PAGINA PDF|PAGINA|p\.|ep\.) (\d+) ===\s*", t)
            pg = int(m[1]) if m else pg
            nr = re.fullmatch(r"\s*[-–]?\s*(\d+)\s*[-–]?\s*", t)
            n = "" if m or (nr and pg is not None and abs(int(nr[1]) - pg) <= 1) else norm(t)
            self.start.append(poz)
            self.pagina.append(pg)
            bucati.append(n)
            poz += len(n)
        self.text = "".join(bucati)
        self.paragraf = {}
        for i, t in enumerate(self.linii, 1):
            m = re.match(r"\s*(\d+)\. ", t)
            if m and 0 < int(m[1]) - max(self.paragraf, default=0) <= 3:
                self.paragraf[int(m[1])] = i

    def linie(self, poz):
        """Linia (de la 1) în care se află caracterul de la poziția dată din textul normalizat."""
        return bisect.bisect_right(self.start, poz)

    def aparitii(self, seg):
        i = self.text.find(seg)
        while i >= 0:
            yield self.linie(i), self.linie(i + len(seg) - 1)
            i = self.text.find(seg, i + 1)

    def in_loc(self, a, b, loc):
        fel, x, y = loc
        if fel == "tot":
            return True
        if fel == "L":
            return a >= x - TOL_LINII and b <= y + TOL_LINII
        if fel == "§":
            if x not in self.paragraf:
                return False
            urm = min((n for n in self.paragraf if n > y), default=None)
            return (
                a >= self.paragraf[x] - TOL_LINII
                and b <= (self.paragraf[urm] if urm else len(self.linii)) + TOL_LINII
            )
        tol = 0 if fel == "ep" else TOL_PAGINI
        pa, pb = self.pagina[a - 1], self.pagina[b - 1]
        return pa is not None and pa >= x - tol and pb <= y + tol

    def descrie(self, a, b):
        pg = self.pagina[a - 1]
        return f"L{a}" + (f"–{b}" if b != a else "") + (f" (p./ep. {pg})" if pg is not None else "")


def incarca_surse():
    surse = {}
    for d in (
        ("texte",)
        if "--fara-externe" in sys.argv
        else ("texte", "texte_externe", "texte_externe/complementare")
    ):  # opțiunea arată ce poate verifica un cititor care are numai repository-ul
        for p in sorted((ROOT / d).glob("*.txt")):
            surse[p.stem] = Sursa(p)
    return surse


# --- Documentele verificate --------------------------------------------------------------------------------------------------


def blocuri_md(t):
    """[(linia, text, linkuri)] pentru fiecare rând din Markdown (un rând este un paragraf sau un rând de tabel)."""
    i, j = t.index("\n## Anexa D"), t.index("\n## Anexa E")
    t = t[:i] + "\n" * t.count("\n", i, j) + t[j:]  # erata lipsește, dar numerele liniilor rămân
    out = []
    for nr, rand in enumerate(t.split("\n"), 1):
        linkuri = []

        def link(m):
            linkuri.append(m[2])
            return f"{m[1]}⟦{len(linkuri) - 1}⟧"

        rand = re.sub(r"\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)\)", link, rand)
        rand = re.sub(r"[*`]", "", re.sub(r"!(?=\S)", "", rand))
        if rand.strip():
            out.append((nr, rand, linkuri))
    return out


def blocuri_html(t):
    """Aceeași structură pentru textul vizibil al unei pagini HTML; tabelele de erată sunt excluse."""

    def gol(m):
        return "\n" * m[0].count("\n")

    for rx in (
        r"<!--.*?-->",
        r"<(script|style|head|noscript)\b.*?</\1>",
        r"<tbody id=\"errata.*?</tbody>",
    ):
        t = re.sub(rx, gol, t, flags=re.S)
    linkuri_toate, out = [], []

    def link(m):
        linkuri_toate.append(html.unescape(m[1]))
        return f"{m[2]}⟦{len(linkuri_toate) - 1}⟧"

    t = re.sub(r"<a\b[^>]*?href=\"([^\"]*)\"[^>]*>(.*?)</a>", link, t, flags=re.S)
    t = re.sub(rf"</?(?:{BLOCURI})\b[^>]*>", "\x00", t)
    t = re.sub(r"</t[dh]>", " | ", t)
    t = html.unescape(re.sub(r"<[^>]*>", "", t))
    nr = 1
    for b in t.split("\x00"):
        text = re.sub(r"\s+", " ", b).strip()
        if text:
            out.append(
                (nr + len(b[: len(b) - len(b.lstrip())].split("\n")) - 1, text, linkuri_toate)
            )
        nr += b.count("\n")
    return out


def citate(text):
    """Pozițiile citatelor „…”; ghilimelele deschise în interiorul unui citat îl continuă."""
    out, stiva = [], []
    for i, c in enumerate(text):
        if c == "„":
            stiva.append(i)
        elif c == "”" and stiva:
            j = stiva.pop()
            if not stiva:
                out.append((j, i + 1))
    return out, bool(stiva)


class Trimitere:
    def __init__(self, poz, sursa, locuri, exact=False):
        self.poz, self.sursa, self.locuri, self.exact = poz, sursa, locuri, exact


def intervale(m, grup, rest=None):
    """Intervalele unei trimiteri: „p. 163, 251–252” → [(163, 163), (251, 252)]."""
    coada = m[rest] or "" if rest else ""
    out = []
    for x in re.findall(INTERVAL, m[grup][: len(m[grup]) - len(coada)])[:1] + re.findall(
        INTERVAL, coada
    ):
        a, b = int(x[0]), int(x[1] or x[0])
        if b < a:  # forma prescurtată: 1043–47
            b = int(str(a)[: len(str(a)) - len(str(b))] + str(b))
        out.append((a, b))
    return out


def tip_loc(sid):
    """Felul de trimitere pe care îl admite o sursă."""
    if sid == "ORD-2010":
        return {"ep"}
    if sid in FARA_PAGINI:
        return set()
    if sid.startswith("DOS-20"):
        return {"L", "§"}
    if sid.startswith("PRM-1989-sri"):
        return {"L", "p"}
    if (
        sid in (OFF22, OFF19I)
        or sid in TRANSCRIERI
        or sid in ("ORD-2015", "BALAN-2011", "ICCJ-2024")
    ):
        return {"p"}
    return {"L"}


def trimiteri(blocuri, toate_id):
    """Trimiterile fiecărui bloc, cu sursa moștenită; întoarce și linkurile al căror text nu corespunde adresei."""
    numita, rezultat, nepotriviri = {}, [], []
    for nr, text, linkuri in blocuri:
        out = []
        for m in RX.finditer(text):
            fel = m.lastgroup
            sid = None
            if fel and fel[0] == "s" and fel[1:].isdigit():
                sid = NUME[int(fel[1:])][1]
            elif m["id"]:
                sid = next((s for s in sorted(toate_id) if s.startswith(m["id"])), m["id"])
            elif m["parte"]:
                sid = SENAT[m["rom"]]
            elif m["vol"]:
                sid = next(
                    (
                        s
                        for s in toate_id
                        if re.fullmatch(rf"PRM-1989-sri-fond-11408-vol{m['nrvol']}(?:-.*)?", s)
                    ),
                    None,
                )
            if sid:
                for t in tip_loc(sid):
                    numita[t] = sid
                if sid in FARA_PAGINI:
                    out.append(Trimitere(m.start(), sid, [("tot", 0, 0)]))
                continue
            if m["link"]:
                href = linkuri[int(m["nl"])]
                x = re.search(r"/texte/([^/#]+)\.txt#L(\d+)(?:-L?(\d+))?$", href)
                y = re.search(r"/([^/#]+\.pdf)#page=(\d+)$", href)
                if x:
                    nou = Trimitere(m.start(), x[1], [("L", int(x[2]), int(x[3] or x[2]))], True)
                elif y and y[1] in PDF:
                    nou = Trimitere(m.start(), PDF[y[1]], [("p", int(y[2]), int(y[2]))], True)
                else:
                    continue
                ant = (
                    out[-1]
                    if out
                    and not out[-1].exact
                    and not re.search(r"[;()⟧]", text[out[-1].poz : m.start()])
                    else None
                )
                if (
                    ant and ant.locuri[0][0] == nou.locuri[0][0]
                ):  # textul linkului: „L160–192”, „p. 25”
                    fel_l, a, b = nou.locuri[0]
                    if (
                        fel_l == "L"
                        and ant.locuri[0][1:] != (a, b)
                        or fel_l == "p"
                        and not any(p1 <= a <= p2 for _, p1, p2 in ant.locuri)
                    ):
                        nepotriviri.append((nr, f"{ant.locuri} ≠ {href.rsplit('/', 1)[-1]}"))
                    if fel_l == "p":
                        nou.locuri = ant.locuri
                    out.pop()
                out.append(nou)
                numita[nou.locuri[0][0]] = nou.sursa
                continue
            fel, loc = next(
                (f, intervale(m, g, r))
                for f, g, r in (
                    ("L", "L", None),
                    ("p", "p", "rest"),
                    ("§", "par", None),
                    ("ep", "ep", "repi"),
                )
                if m[g]
            )
            if fel in numita:
                out.append(Trimitere(m.start(), numita[fel], [(fel, a, b) for a, b in loc]))
        rezultat.append(out)
    return rezultat, nepotriviri


def propozitie(text, a, b):
    """Limitele propoziției care conține citatul; rândurile de tabel se iau întregi."""
    if text.lstrip().startswith("|") or " | " in text:
        return 0, len(text)
    limite = (
        [0]
        + [
            m.end()
            for m in re.finditer(
                r"(?<![ (][A-Za-z])(?<!\b[Aa]rt)(?<!\bgl)(?<!\bnr)[.!?]”?\)?\s+(?=[A-ZĂÂÎȘȚ„*])",
                text,
            )
        ]
        + [len(text)]
    )
    return max(x for x in limite if x <= a), min(x for x in limite if x >= b)


# --- Verificarea ----------------------------------------------------------------------------------------------------------------


def controleaza(segs, trimise, surse):
    """(confirmat, sursa, locul, surse lipsă): toate segmentele trebuie să se afle la locurile indicate."""
    sursa, loc, gasite = None, None, 0
    for seg in segs:
        for t in trimise:
            ap = (
                next(
                    (
                        (a, b)
                        for a, b in surse[t.sursa].aparitii(seg)
                        if any(surse[t.sursa].in_loc(a, b, x) for x in t.locuri)
                    ),
                    None,
                )
                if t.sursa in surse
                else None
            )
            if ap:
                sursa, loc, gasite = t.sursa, surse[t.sursa].descrie(*ap), gasite + 1
                break
    return (
        bool(segs) and gasite == len(segs),
        sursa,
        loc,
        sorted({t.sursa for t in trimise if t.sursa not in surse}),
    )


def cauta(segs, surse, intai=()):
    """Sursele care conțin toate segmentele, cele indicate fiind primele."""
    out = []
    for sid in [*intai, *(s for s in surse if s not in intai)]:
        if sid in surse:
            ap = [next(surse[sid].aparitii(s), None) for s in segs]
            if all(ap):
                out.append((sid, surse[sid].descrie(*ap[0])))
    return out


def incarca_exceptii():
    cale = ROOT / "date/citate_exceptii.csv"
    out = defaultdict(list)
    if cale.exists():
        for r in csv.DictReader(cale.open(encoding="utf-8")):
            r["folosita"] = False
            out[norm(r["text"])].append(r)
    return out


def verifica_document(nume, blocuri, surse, exceptii):
    refs, nepotriviri = trimiteri(blocuri, list(surse) + [s for s in EXTERNE if s not in surse])
    rez = []
    for (nr, text, _), tr in zip(blocuri, refs):
        poz, deschis = citate(text)
        if deschis:
            nepotriviri.append((nr, "ghilimele deschise și neînchise"))
        for a, b in poz:
            citat = re.sub(r"⟦\d+⟧", "", text[a + 1 : b - 1])
            segs = [norm(s) for s in segmente(citat)]
            r = {
                "doc": nume,
                "linie": nr,
                "citat": citat,
                "scurt": all(len(s) < MINIM for s in segs),
                "sursa": None,
                "loc": None,
            }
            rez.append(r)
            if not r["scurt"]:
                segs = [s for s in segs if len(s) >= MINIM]
            exc = [e for e in exceptii.get(norm(citat), []) if e["document"] in ("", nume)]
            declarat = next((e for e in exc if not e["forma_in_sursa"]), None)
            p1, p2 = propozitie(text, a, b)
            afara = [t for t in tr if not a <= t.poz < b]
            vecine = [t for t in afara if p1 <= t.poz < p2] or [t for t in afara if t.poz >= b][
                :1
            ] + [t for t in afara if t.poz < a][-1:]
            par = re.match(
                r"[\s,;.⟦⟧\d]*(\([^()]*(?:\([^()]*\)[^()]*)*\))", text[b:]
            )  # paranteza lipită de citat are întâietate
            vecine = [
                t for t in afara if par and b + par.start(1) <= t.poz < b + par.end(1)
            ] or vecine
            r["indicat"] = "; ".join(
                f"{t.sursa} {', '.join(f'{f} {x}' + (f'–{y}' if y != x else '') for f, x, y in t.locuri)}"
                for t in vecine
            )
            if declarat:
                declarat["folosita"] = True
                r.update(stare="exceptie", motiv=declarat["categorie"])
                continue
            ok, sid, loc, lipsa = controleaza(segs, vecine, surse)
            for e in exc if not ok else ():
                ok, sid, loc, lipsa_e = controleaza(
                    [norm(s) for s in segmente(e["forma_in_sursa"])], vecine, surse
                )
                lipsa = lipsa or lipsa_e
                if ok or lipsa:
                    e["folosita"] = True
                    r["varianta"] = e["categorie"]
                    break
            if ok:
                r.update(stare="confirmat", sursa=sid, loc=loc)
            elif lipsa:
                r.update(stare="indisponibil", sursa=", ".join(lipsa))
            else:
                r["gasit"] = [] if r["scurt"] else cauta(segs, surse, [t.sursa for t in vecine])[:3]
                r["stare"] = "fara_loc" if not vecine else "alt_loc" if r["gasit"] else "negasit"
    return rez, nepotriviri


EXTERNE = [
    "OFF-2006-comisia-tismaneanu-raport",
    OFF19I,
    OFF22,
    AS21,
    SANDRU,
    AGACHE,
    "PRM-1989-teleconferinta-17dec",
    "ARH-1989-cwihp-edossier5-romania",
    "ARH-1989-nsarchive-malta-summit",
    "ARH-1989-uk-fcdo-british-eyes",
    "ARH-1998-cwihp-bulletin10-end-cold-war",
    "ORD-2010",
    "ORD-2015",
    "SINT-1992",
    "BALAN-2011",
    "ICCJ-2024",
    "CAAT-1991",
    "ICTM-1990",
    "SINTEZA-1994",
    "STEN-1989",
]


def main():
    surse, exceptii = incarca_surse(), incarca_exceptii()
    documente = {"lucrare": blocuri_md((ROOT / LUCRARE).read_text(encoding="utf-8"))}
    for p in PAGINI:
        documente[p] = blocuri_html((ROOT / p).read_text(encoding="utf-8"))
    rez, linkuri = [], []
    for nume, bl in documente.items():
        r, n = verifica_document(nume, bl, surse, exceptii)
        rez += r
        linkuri += [(nume, *x) for x in n]

    # Un citat fără trimitere în paragraf este acceptat numai dacă textul lui este confirmat la altă apariție.
    controlate = [(norm(r["citat"]), r) for r in rez if r["stare"] in ("confirmat", "indisponibil")]
    for r in rez:
        if r["stare"] == "fara_loc" and (
            c := next(
                (
                    c
                    for n, c in controlate
                    if norm(r["citat"]) in n and (not r["scurt"] or norm(r["citat"]) == n)
                ),
                None,
            )
        ):
            r.update(
                stare="repetat" if c["stare"] == "confirmat" else "indisponibil",
                sursa=c["sursa"],
                loc=c["loc"],
            )

    print("=== CONTROLUL CITATELOR DIN LUCRARE ȘI DIN PAGINILE HTML ===")
    lipsa = [s for s in EXTERNE if s not in surse]
    print(
        f"Texte-sursă disponibile: {len(surse)}"
        + (f"; lipsesc local {len(lipsa)}" if lipsa else "")
    )
    stari = ("confirmat", "repetat", "exceptie", "indisponibil", "fara_loc", "alt_loc", "negasit")
    etichete = (
        "confirmate",
        "repetate",
        "declarate",
        "fără text",
        "fără loc",
        "alt loc",
        "negăsite",
    )
    print(f"\n{'document':18s}{'citate':>8s}" + "".join(f"{e:>12s}" for e in etichete))
    for nume in [*documente, "pagini HTML", "total"]:
        c = Counter(
            r["stare"]
            for r in rez
            if nume in (r["doc"], "total") or nume == "pagini HTML" and r["doc"] != "lucrare"
        )
        print(f"{nume:18s}{sum(c.values()):8d}" + "".join(f"{c[s]:12d}" for s in stari))
    conf = [r for r in rez if r["stare"] in ("confirmat", "repetat")]
    print(
        f"\nDintre cele {len(conf)} confirmate sau repetate: {sum(r['sursa'] in TRANSCRIERI for r in conf)} numai după transcrierea de lucru a unei scanări; "
        f"{sum(r['scurt'] for r in conf)} sub {MINIM} caractere; {sum('varianta' in r for r in conf)} prin forma din sursă declarată în listă."
    )
    print(
        "Declarate în date/citate_exceptii.csv: "
        + "; ".join(
            f"{k}: {v}"
            for k, v in sorted(Counter(r["motiv"] for r in rez if r["stare"] == "exceptie").items())
        )
    )
    fara_text = [r for r in rez if r["stare"] == "indisponibil"]
    if fara_text:
        n = Counter(s for r in fara_text for s in r["sursa"].split(", "))
        print(
            f"Necontrolate: {len(fara_text)} citate, deoarece textul-sursă nu se află în texte_externe/ (vezi texte/README.md). Pe surse, un citat putând "
            "trimite la mai multe: " + "; ".join(f"{k}: {v}" for k, v in n.most_common())
        )

    if "--detalii" in sys.argv:
        for r in rez:
            print(
                f"  {r['doc']}:{r['linie']} [{r['stare']}{', ' + r['motiv'] if 'motiv' in r else ''}] „{r['citat'][:70]}” {r['sursa'] or ''} {r['loc'] or ''}"
            )

    probleme = [r for r in rez if r["stare"] in ("negasit", "alt_loc", "fara_loc")]
    nefolosite = [e for x in exceptii.values() for e in x if not e["folosita"]]
    for r in probleme:
        fel = {
            "negasit": "NEGĂSIT",
            "alt_loc": "ÎN AFARA LOCULUI INDICAT",
            "fara_loc": "FĂRĂ TRIMITERE",
        }[r["stare"]]
        print(
            f"  [{fel}] {r['doc']}:{r['linie']} „{r['citat'][:110]}” | indicat: {r['indicat'] or '—'}"
            + (
                " | găsit: " + "; ".join(f"{s} {l}" for s, l in r["gasit"])
                if r.get("gasit")
                else ""
            )
        )
    for d, nr, x in linkuri:
        print(f"  [LINK] {d}:{nr} {x}")
    for e in nefolosite:
        print(f"  [EXCEPȚIE NEFOLOSITĂ] „{e['text'][:90]}”")
    if probleme or linkuri or nefolosite:
        print(
            f"\n[EROARE] {len(probleme)} citate, {len(linkuri)} linkuri, {len(nefolosite)} excepții nefolosite."
        )
        sys.exit(1)
    print(
        "\n[OK] Fiecare citat controlat se află în sursa și la locul indicate. Interpretarea, contextul omis și exactitatea transcrierilor nu sunt verificate."
    )


if __name__ == "__main__":
    main()
