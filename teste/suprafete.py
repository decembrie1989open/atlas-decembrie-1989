"""Consecvența dintre suprafețe: lucrarea, fișele, site-ul, README, .zenodo.json, PDF-ul și datele. Folosit de ruleaza.py."""

import csv, html, json, re, subprocess, sys, unicodedata
from collections import defaultdict
from pathlib import Path

R = Path(__file__).resolve().parent.parent
LP = "working-paper/atlas-decembrie-1989-working-paper-v3.md"
NR = re.compile(
    r"(?<![\w.,/–-])\d{1,3}(?:\.\d{3})+(?:,\d+)?(?!\w)|(?<![\w.,/])\d+,\d+(?!\w)|(?<![\w.,/:–-])\d{2,}(?![\w.,:/–-]*\d)(?!\w)"
)
sys.path.insert(0, str(R / "scripturi"))
import genereaza_figuri

citeste = lambda f: (R / f).read_text(encoding="utf8")
nr = lambda s: {m[0] for m in NR.finditer(s)}


def curat(s, web=False, erata=False):
    if web:
        s = genereaza_figuri.fara_gradatii(s)
        s = re.sub(r"(?s)<(script|style|title)\b.*?</\1>", " ", s)
        s = re.sub(
            r"(?s)<!--.*?-->|</?(?:em|strong|code|wbr|sup|sub)\b[^>]*>", "", s
        )  # elementele din interiorul cuvintelor nu le despart
        if not erata:
            s = re.split(r"<h[1-4][^>]*>[^<]*Erat[ăa]", s)[0]
        s = html.unescape(
            re.sub(
                r"<[^>]+>",
                " ",
                re.sub(
                    r"</?(?:p|li|h\d|tr|div|figcaption|section|summary|dt|dd|table)\b[^>]*>",
                    "\n",
                    re.sub(
                        r"(?s)<t([dh])\b[^>]*>(.*?)</t\1>",
                        lambda m: " | "
                        + re.sub(
                            r"<(?:/?(?:p|div|li|ul|ol)|br)\b[^>]*>", " ", re.sub(r"\s+", " ", m[2])
                        ),
                        s,
                    ),
                ),
            )
        )
    else:
        s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    return re.sub(r"[^\S\n]+", " ", re.sub(r"[`*]", "", re.sub(r"https?://\S+", " ", s)))


def englez(s):
    return re.sub(r"\d[\d.,]*\d", lambda m: m[0].translate(str.maketrans(".,", ",.")), s)


def fara_figuri(s):
    """Pagina fără figurile explicative; textul lor este verificat separat, față de date. Legenda, scrisă în lucrare, rămâne."""
    return re.sub(r'(?s)(<figure class="fx-fig"[^>]*>).*?(<figcaption>)', r"\1\2", s)


def suprafete(figuri=True):
    T = citeste(LP)
    S = {
        "fișa " + p.name[:7]: curat(p.read_text(encoding="utf8"))
        for p in sorted((R / "ipoteze").glob("*.md"))
    }
    S |= {
        p.name: curat(
            (lambda s: s if figuri else fara_figuri(s))(p.read_text(encoding="utf8")), True
        )
        for p in sorted(R.glob("*.html"))
    }
    S["README.md"] = curat(citeste("README.md"))
    d = json.loads(citeste(".zenodo.json"))["description"]
    a = re.split(r"<strong>EN:", d)
    S[".zenodo.json"] = curat(a[0], True) + (englez(curat(a[1], True)) if len(a) > 1 else "")
    a, d = T.split("\n## Anexa D", 1)
    d, z = d.split("\n## Anexa E", 1)  # erata: Anexa D și fișierul cu versiunile anterioare
    return (
        curat(a + "\n## Anexa E" + z),
        curat(d + "\n" + citeste("working-paper/erata-v3.2-v4.2.md")),
        S,
    )


CITAT = re.compile(
    r'(?m)^\s*>.*$|„[^”\n]{0,1200}”|"[^"\n]{0,1200}"|«[^»\n]*»'
)  # citatele sunt verificate în surse de audit_citate.py
TRIMITERE = re.compile(
    r"\b(?:p|pp|ep|vol|art|alin|nr|fila|filele|dosar\w*|UM|nota|partea|versiun\w*|versions?|v)\b\.? ?[\dIVXL][\dIVXL.,–\- ]*(?: ?↗ ?,? ?[\d–\-]+)*|\bL\d[\d–\-L]*|\b\d{1,2}[:.]\d\d\b|\b(?:19|20)\d\d\b",
    re.I,
)


def fara_citate(s):
    return TRIMITERE.sub(
        lambda m: " " * len(m[0]), CITAT.sub(lambda m: re.sub(r"[^\n]", " ", m[0]), s)
    )


STOP = set(
    "și de la în a al ale ai cu pe din că nu este sunt au fost ca o un unei unui mai prin pentru care dintre sau iar cel cea cei cele se s-a după între la fi are".split()
)


def fraze(s):
    for p in s.split("\n"):
        for f in re.split(r"(?<=[.!?;])\s+(?=[A-ZĂÂÎȘȚ„(])", p):
            c = frozenset(x for x in re.findall(r"[^\W\d_]{3,}", f.lower()) if x not in STOP)
            if len(c) >= 6:
                yield f.strip(), c, p


CAP = re.compile(r"[Cc]apitol\w* (\d+)")
FIG = re.compile(r"\bFig(?:ura|urile|\.) \d+(?:(?:, | și |–)\d+)*")
fara_trimiteri = lambda f: TRIMITERE.sub(
    " ", FIG.sub(" ", CAP.sub(" ", f))
)  # numărul figurii are testul lui


def paralele(P, s, prag=0.6):
    """Frazele cu același conținut ca o frază din lucrare, dar cu o cifră pe care aceasta (sau paragraful ei) nu o are."""
    F = list(fraze(P))
    I = defaultdict(set)
    [I[w].add(i) for i, (_, c, _) in enumerate(F) for w in c]
    n = 0
    e = []
    for f, c, _ in fraze(s):
        if not nr(f) and not CAP.search(f):
            continue
        k = defaultdict(int)
        [k.__setitem__(i, k[i] + 1) for w in c if len(I.get(w, ())) < 400 for i in I[w]]
        j, i = max(
            ((len(c & F[i][1]) / len(c | F[i][1]), i) for i, z in k.items() if z >= len(c) * 0.4),
            default=(0, None),
        )
        if j < prag:
            continue
        n += 1
        g = F[i][0]
        d = nr(fara_trimiteri(f)) - nr(F[i][2])
        m = nr(fara_trimiteri(g)) - nr(f)
        if d and m:
            e.append((sorted(d), f, g))
        a, b = set(CAP.findall(f)), set(CAP.findall(g))
        if a and b and a != b:
            e.append((["capitolul " + "/".join(sorted(a))], f, g))
    return n, e


sarac = lambda x: re.sub(
    r"[^a-z]",
    "",
    "".join(
        c
        for c in unicodedata.normalize("NFKD", re.sub(r"\(.*?\)", "", x).lower())
        if not unicodedata.combining(c)
    ),
)
JUD = lambda: {
    sarac(r["judet"]): r
    for r in csv.DictReader(open(R / "date/dataset_42_judete_1989.csv", encoding="utf8"))
}
COL = [
    (re.compile(r"^cadre (?:de securitate|dss)\b(?!.*(?:/|loc))", re.I), "efective_dss_22dec"),
    (re.compile(r"^morți după 22 dec(?:\.|embrie)?$", re.I), "morti_post22_dec"),
    (re.compile(r"^răniți după 22 dec(?:\.|embrie)?$", re.I), "raniti_post22_dec"),
]


def tabele(s):
    """Tabelele: liste de rânduri, fiecare rând o listă de celule. Antetul este primul rând."""
    t = []
    for l in s.split("\n") + [""]:
        if "|" in l:
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", x) for x in c):
                t.append(c)
        elif l.strip() or not t:
            if len(t) > 1:
                yield t
            t = []
    if len(t) > 1:
        yield t


def judete(nume, s):
    """Valorile județelor, oriunde sunt tipărite sub un antet cunoscut, față de setul de date."""
    J = JUD()
    n = 0
    e = []
    for t in tabele(s):
        k = [(i, c) for i, h in enumerate(t[0]) for r, c in COL if r.search(h)]
        for r in t[1:]:
            j = J.get(sarac(r[0]))
            if j and len(r) == len(t[0]):
                for i, c in k:
                    v = re.match(r"[\d.]+$", r[i])
                    if v:
                        n += 1
                        e += (
                            [f"{nume}: {r[0]}, „{t[0][i]}”: {r[i]}, nu {j[c]}"]
                            if v[0].replace(".", "") != j[c]
                            else []
                        )
    return n, e


def harta():
    """Setul de date încorporat în metodologie.html (harta și graficele)."""
    J = JUD()
    C = dict(
        dss="efective_dss_22dec",
        pre="morti_pre22_dec",
        post="morti_post22_dec",
        wnd="raniti_post22_dec",
        burn="ardere_arhive_ordin_22dec",
        nod="nod_militar_major",
        bul="inarmare_civili_buletin",
        fr="frontiera_1989",
    )
    e = []
    v = set()
    for l in re.findall(r'\{j:"[^}]*\}', citeste("metodologie.html")):
        d = {k: (a or b) for k, a, b in re.findall(r'(\w+):(?:"([^"]*)"|(-?\d+))', l)}
        v.add(sarac(d["j"]))
        r = J.get(sarac(d["j"]))
        e += (
            [f"metodologie.html, harta: {d['j']} nu există în setul de date"]
            if not r
            else [
                f"metodologie.html, harta: {d['j']}, {k} = {d.get(k)}, nu {r[c]}"
                for k, c in C.items()
                if d.get(k) != r[c]
            ]
        )
    return len(v), e + [f"metodologie.html, harta: lipsește {j}" for j in sorted(set(J) - v)]


def admise():
    """Diferențe voite: valoarea, motivul și, unde se poate, calculul sau rândurile din sursă, verificate la fiecare rulare."""
    A = defaultdict(set)
    e = []
    for r in csv.DictReader(open(R / "teste/diferente_admise.csv", encoding="utf8")):
        A[r["suprafata"]].add(r["valoare"])
        if r["calcul"]:
            if not re.fullmatch(r"[\d\s.+*/()-]+", r["calcul"]):
                e.append(f"calcul nepermis: {r['calcul']}")
                continue
            z = len(r["valoare"].split(",")[1]) if "," in r["valoare"] else 0
            x = f"{eval(r['calcul'], {'__builtins__': {}}) + 1e-9:.{z}f}".replace(".", ",")
            if x != r["valoare"].replace(".", ""):
                e.append(
                    f"{r['suprafata']}: {r['valoare']} este admis cu calculul {r['calcul']}, care dă {x}"
                )
        if r["sursa"]:
            v, i, j = re.fullmatch(r"(vol\d+):(\d+)-(\d+)", r["sursa"]).groups()
            t = (
                next((R / "texte").glob(f"*-{v}[-.]*"))
                .read_text(encoding="utf8")
                .split("\n")[int(i) - 1 : int(j)]
            )
            z = r["valoare"].replace(".", r"[.,\s]?")
            if not re.search(rf"(?<!\d){z}(?!\d)", "\n".join(t)) and not (
                r["calcul"] and r["valoare"].split(".")[0] + " mii" in "\n".join(t)
            ):
                e.append(f"{r['suprafata']}: {r['valoare']} nu se află în {r['sursa']}")
    return A, e


def cifre(P, S, rezultate, A):
    """Fiecare cifră de pe o suprafață secundară se află în lucrare, în date sau în rezultatele scripturilor."""
    D = set(nr(P))
    for t in rezultate:
        D |= nr(t) | nr(t.replace(".", ","))
    for f in (R / "date").rglob("*.csv"):
        for v in re.findall(r"(?<![\d.])\d+(?:\.\d+)?(?![\d.])", f.read_text(encoding="utf8")):
            D |= (
                {v.replace(".", ","), f"{int(v):,}".replace(",", ".")}
                if v.isdigit()
                else {v.replace(".", ",")}
            )
    n = 0
    e = []
    for k, s in S.items():
        if k in NEVERIFICATE:
            continue
        for m in NR.finditer(fara_citate(s)):
            n += 1
            l = s[s.rfind("\n", 0, m.start()) + 1 : (s.find("\n", m.end()) + 1 or len(s) + 1) - 1]
            if (
                m[0] not in D
                and m[0] not in A[k]
                and not (k.startswith("fișa") and ISTORIC.search(l))
            ):
                e.append(
                    f"{k}: {m[0]} nu se află în lucrare, în date sau în rezultate: „…{s[max(0, m.start() - 60) : m.end() + 30]}…”".replace(
                        "\n", " "
                    )
                )
    return n, e


ISTORIC = re.compile(
    r"în loc de|publicate în v|[Vv]ersiun"
)  # rândurile din fișe care citează valoarea veche ca atare
NEVERIFICATE = {"actori.html"}  # ciornă generată din relatii.csv, cu surse proprii


def ipoteze_capitole(S):
    """Capitolul fiecărei ipoteze, după titlurile lucrării, oriunde este indicat împreună cu ipoteza sau cu fișa."""
    T = citeste(LP)
    H = {}
    I = {}
    e = []
    n = 0
    for c, t in re.findall(r"(?m)^## (\d+)\. (.+)", T):
        for h in re.findall(r"HIP-\d+", t):
            H[h] = c
        for r in re.findall(r"^Ipoteza ([IVX]+)\.", t):
            I[r] = c
    for k, s in S.items():
        for l in s.split("\n"):
            for h, c in re.findall(r"Locul în lucrare: ()[^.\n]*?[Cc]apitolul (\d+)", l):
                n += 1
                h = k[5:]
                e += (
                    [f"{k}: capitolul {c}; în lucrare, {H[h]}"]
                    if k.startswith("fișa") and h in H and H[h] != c
                    else []
                )
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if len(c) > 3 and re.fullmatch(r"[IVX]+(?:\.[ab])?", c[0]):
                v = [x for x in c[1:] if re.fullmatch(r"\d{1,2}", x)]
                if v:
                    n += 1
                    e += (
                        [
                            f"{k}: Ipoteza {c[0]} este trimisă la capitolul {v[0]}; în lucrare, {I[c[0].split('.')[0]]}"
                        ]
                        if v[0] != I[c[0].split(".")[0]]
                        else []
                    )
            for r, x in re.findall(
                r"\bIpotez(?:a|ei) ([IVX]+)\b[^.;|]{0,40}?\([Cc]apitolul (\d+)", l
            ):
                n += 1
                e += (
                    [f"{k}: Ipoteza {r}, capitolul {x}; în lucrare, {I[r]}"]
                    if I[r] != x and k != "index.html"
                    else []
                )
    return n, e


def text_vechi(P, S, A, D=""):
    """Frazele site-ului care urmează lucrarea trebuie să fie identice cu ale ei; zonele marcate sunt verificate și de genereaza_site.py."""
    F0 = re.compile(r"^Anexa (?=[A-E]\.\d)|\s*\(Fig\. [^)]+\)")
    N = lambda f: " ".join(re.sub(r"[\W_]+", " ", CAP.sub("", f.replace("↗", "")).lower()).split())
    T = N((P + " " + D).replace("\n", " "))
    n = 0
    e = []
    F = list(fraze(P))
    I = defaultdict(set)
    [I[w].add(i) for i, (_, c, _) in enumerate(F) for w in c]
    for k, s in S.items():
        if not k.endswith(".html") or k in NEVERIFICATE:
            continue
        for f, c, _ in fraze(s):
            if "|" in f:
                continue
            n += 1
            if N(F0.sub("", f)) in T or any(len(v) > 20 and f.startswith(v) for v in A[k]):
                continue
            q = defaultdict(int)
            [q.__setitem__(i, q[i] + 1) for w in c if len(I.get(w, ())) < 400 for i in I[w]]
            j = max(
                (len(c & F[i][1]) / len(c | F[i][1]) for i, z in q.items() if z >= len(c) * 0.4),
                default=0,
            )
            if j >= 0.35:
                e.append(f"{k}: „{f[:150]}”")
    return n, e


def toate(rezultate):
    P, _, S = suprafete()
    A, e = admise()
    n, x = cifre(P, S, rezultate, A)
    e += x
    N = {"cifre": n, "afirmații paralele": 0, "valori pe județe": 0}
    for k, s in S.items():
        if k in NEVERIFICATE:
            continue
        m, x = paralele(P, s)
        N["afirmații paralele"] += m
        e += [
            f"{k}: {', '.join(d)} în „{f[:120]}”; în lucrare: „{g[:120]}”"
            for d, f, g in x
            if set(d) - A[k] and not (k.startswith("fișa") and ISTORIC.search(f))
        ]
    for k, s in {"lucrarea": P, **S}.items():
        m, x = judete(k, s)
        N["valori pe județe"] += m
        e += x
    m, x = harta()
    N["județe pe hartă"] = m
    e += x
    m, x = ipoteze_capitole(S)
    N["trimiteri ipoteză–capitol"] = m
    return N, e + x


def pdf(P, octeti):
    """Fiecare frază a lucrării se află în PDF; antetele de pagină pot întrerupe o frază o singură dată."""
    L = lambda x: re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", x).lower())
    D = L(
        subprocess.run(
            ["pdftotext", "-", "-"], input=octeti, capture_output=True, check=True
        ).stdout.decode("utf8")
    )
    n = 0
    e = []
    for f, _, p in fraze(P):
        if "|" in f or f.startswith(("!", "#")) or "Notă de versiune" in p[:40]:
            continue  # nota de versiune nu se tipărește
        x = L(re.sub(r"<[^>]+>", "", f))
        n += 1
        if x in D:
            continue
        a, b = 0, len(x)
        while a < b:
            m = (a + b + 1) // 2
            a, b = (m, b) if x[:m] in D else (a, m - 1)
        if x[a:] not in D:
            e.append(f"„{f[:140]}”")
    return n, e


if __name__ == "__main__":
    N, e = toate([p.read_text(encoding="utf8") for p in (R / "teste/referinta").glob("*.txt")])
    print(N)
    print("\n".join(e))
