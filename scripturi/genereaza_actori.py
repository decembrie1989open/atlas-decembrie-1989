#!/usr/bin/env python3
"""Generează actori.html din tabelele locale ale actorilor și ale relațiilor.

Rulare: python3 -B scripturi/genereaza_actori.py [directorul cu date]
Implicit, datele se citesc din ../handoff-v3.3/actori (local, nepublicat).

Reguli aplicate aici:
- intră în pagină numai relațiile cu afisare=da; celelalte nu lasă nicio urmă, nici măcar un număr lipsă
  (identificatorii relațiilor nu se scriu în pagină);
- în citate, numele persoanelor fără fișă de actor se înlocuiesc cu o descriere între paranteze drepte;
- fotografiile libere (portrete.tsv) au licență Creative Commons, sunt opere ale guvernului SUA sau sunt
  declarate în domeniul public pe Wikimedia Commons (fotografii românești publicate în 1990, cu autor necunoscut);
- imaginile din portrete-rezervate.tsv nu intră sub CC BY 4.0; creditul arată sursa, regimul drepturilor și temeiul
  identificării. „sursa”: reproducerea este permisă cu menționarea sursei. „rezervate”: acordul titularului se cere
  ulterior (hotărârea autorului, 27.12.2026), iar imaginea se retrage la cererea lui și lipsește din arhiva versiunii
  (.gitattributes, scris aici). „refuzate” și „neconfirmate” (identificare nesigură): imaginea nu se publică;
- nimeni nu este identificat după chip, ci numai după legendă, titlu sau prezentare verbală;
- meniul și subsolul se preiau din bucuresti.html, ca pagina să rămână la fel cu restul site-ului.
"""

import csv, json, re, sys

sys.dont_write_bytecode = True
import navigare
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from html import escape
from pathlib import Path

RAD = Path(__file__).resolve().parent.parent
ARG = [x for x in sys.argv[1:] if not x.startswith("--")]
DATE = Path(ARG[0]) if ARG else RAD.parent / "handoff-v3.3" / "actori"
CIORNA = False
e = lambda s: escape(str(s), quote=True)

# ---------- date ----------
J = json.loads((DATE / "actori.json").read_text(encoding="utf8"))
ACT = {a["id"]: a for a in J["actori"]}
INS = {i["id"]: i for i in J["institutii"]}
with open(DATE / "relatii.csv", encoding="utf8") as f:
    TOATE = list(csv.DictReader(f))
REL = [r for r in TOATE if r["afisare"] == "da"]
RID = {r["id"]: r for r in REL}
CHEI = ["1989-12-21", "1989-12-22 seara", "1989-12-24", "1989-12-28"]
MOM = [
    datetime(1989, 12, 21, 12),
    datetime(1989, 12, 22, 22),
    datetime(1989, 12, 24, 12),
    datetime(1989, 12, 28, 23, 59),
]
MOM_T = [
    ("21 decembrie", "ora 12"),
    ("22 decembrie, seara", "ora 22"),
    ("24 decembrie", "ora 12"),
    ("28 decembrie", "sfârșitul zilei"),
]


def moment(s, sfarsit):
    if not s:
        return datetime(9000, 1, 1) if sfarsit else datetime(1, 1, 1)
    if "T" in s:
        return datetime.fromisoformat(s)
    p = [int(x) for x in s.split("-")]
    if not sfarsit:
        return datetime(*(p + [1, 1])[:3])
    if len(p) == 3:
        return datetime(*p, 23, 59)
    a, l = (p[0] + 1, 1) if len(p) == 1 else (p[0] + p[1] // 12, p[1] % 12 + 1)
    return datetime(a, l, 1) - timedelta(minutes=1)


def activ(r, t):
    # O funcție începută înainte de 22.12 și încheiată „la 22.12”, fără oră, este încetată la ora 22: așa o tratează
    # actori.json (instituție desființată sau fără titular) și codificarea taberei „regim” (funcție încetată în acea zi).
    if r["pana_la"] == "1989-12-22" and r["de_la"] < "1989-12-22" and t >= MOM[1]:
        return False
    return moment(r["de_la"], False) <= t < moment(r["pana_la"], True)


TIPURI = [
    ("functie", "Funcții și subordonări"),
    ("atribuire", "Afilieri atribuite"),
    ("conflict", "Conflicte"),
]
BAZE = [
    "document din epocă",
    "constatare a Comisiei senatoriale",
    "afirmație a procurorului",
    "declarație",
    "opinie fără sursă",
]
TINTE = ["grup", "gru", "kgb", "sovietic", "dss"]
TINTE_N = {
    "grup": "Grupul format înainte de 1989",
    "gru": "GRU",
    "kgb": "KGB",
    "sovietic": "Servicii sovietice, neprecizate",
    "dss": "Securitate (DSS), colaborare",
}
TABERE = [
    ("regim", "Conducerea regimului", "funcție încetată în acea zi"),
    ("mapn", "Ministerul Apărării", "comandă militară, chiar dacă persoana este și pe lista CFSN"),
    (
        "dss_mi",
        "Securitate și Interne",
        "comandă în Departamentul Securității Statului sau în Ministerul de Interne",
    ),
    ("cfsn", "CFSN", "membru al Consiliului, fără comandă militară"),
    ("legatura", "Fără funcție", "fără funcție în vreo structură în acel moment"),
]
TAB_N = {k: n for k, n, _ in TABERE}

# ---------- texte scurte pentru schemă ----------
INST_S = {
    "cc-pcr": "Conducerea PCR și a statului",
    "dir-operatii": "Direcția Operații",
    "caat": "Apărarea Antiaeriană a Teritoriului",
    "usla": "USLA",
    "um-0110": "UM 0110",
}
NUME_S = {
    "stanculescu": ["Victor Stănculescu", "V. A. Stănculescu"],
    "voican": ["Gelu Voican Voiculescu", "G. Voican Voiculescu", "G. V. Voiculescu"],
    "dumitrescu": ["Emil Dumitrescu", "E. Dumitrescu"],
    "radu-nicolae": ["Radu Nicolae"],
}
ROL = {
    "r001": "comandant suprem",
    "r002": "conduce partidul și statul",
    "r003": "prerogative de conducere",
    "r004": "secretar al CC",
    "r005": "conduce acțiunea",
    "r006": "ministru",
    "r007": "ministru",
    "r008": "conduce, de fapt",
    "r018": "conduce, după un participant",
    "r020": "membru",
    "r025": "membru, după procuror",
    "r026": "membru, după procuror",
    "r028": "prim-adjunct",
    "r029": "comandant militar",
    "r030": "ministru, numit verbal",
    "r031": "ministrul economiei",
    "r032": "ministru, de fapt",
    "r033": "ministru, prin decret",
    "r035": "șef",
    "r036": "șef",
    "r037": "conduce grupa operativă",
    "r042": "locțiitor al șefului",
    "r050": "comandant",
    "r051": "ministru",
    "r063": "șef",
    "r064": "conduce, cu Ștefan Gușă",
    "r067": "preia unități, după un martor",
    "r068": "preia unitatea, după un martor",
    "r009": "președinte",
    "r038": "șef",
}
SCURT = {
    "conduce partidul și statul": ["partid și stat"],
    "prerogative de conducere": ["prerogative"],
    "conduce grupa operativă": ["grupa operativă"],
    "comandant militar": ["comandant"],
    "locțiitor al șefului": ["locțiitor"],
    "preia unități, după un martor": ["după un martor"],
    "preia unitatea, după un martor": ["după un martor"],
    "conduce, după un participant": ["după un participant", "după un martor"],
    "conduce, cu Ștefan Gușă": ["cu Ștefan Gușă", "cu Șt. Gușă"],
    "membru, după procuror": ["după procuror"],
    "ministru, numit verbal": ["numit verbal"],
    "ministru, de fapt": ["de fapt"],
    "ministru, prin decret": ["ministru"],
    "ministrul economiei": ["economie"],
    "șef, numai titular": ["numai titular"],
    "conduce, de fapt": ["de fapt"],
    "conduce acțiunea": ["conduce"],
    "viceprim-ministru": ["vicepremier"],
    "prim-ministru": ["premier"],
    "vicepreședinte": ["vicepreș."],
    "decedat la 22.12.1989": ["d. 22.12.1989"],
    "decedat înainte de 1989": ["d. înainte de 1989", "d. înainte de ’89"],
    "reținut la 22.12.1989": ["reținut 22.12"],
    "reținută la 22.12.1989": ["reținută 22.12"],
    "executat la 25.12.1989": ["executat 25.12"],
    "executată la 25.12.1989": ["executată 25.12"],
    "decedat în 2002 (o singură sursă)": [
        "decedat în 2002 (o sursă)",
        "d. 2002 (o sursă)",
        "d. în 2002",
    ],
}
ROL_LA = {("gusa", "mstm", 2): "șef, numai titular"}
PRIORITATE = [
    "guvern",
    "mapn",
    "dir-operatii",
    "mstm",
    "dia",
    "aviatie",
    "caat",
    "cit",
    "armata-1",
    "trupe-chimice",
    "academia-militara",
    "mi",
    "dss",
    "usla",
    "trupe-securitate",
    "comandament-suprem",
    "cc-pcr",
    "tvr-cmd",
    "cfsn",
    "comandament-civil-cc",
    "comandament-militar-cc",
    "comandament-timisoara",
    "cms",
    "um-0110",
]
NOTA_CARD = {
    ("cms", 1): "anunțat; componență neatestată",
    ("cms", 2): "anunțat; componență neatestată",
    ("cms", 3): "anunțat; componență neatestată",
    ("guvern", 0): "prim-ministru: C. Dăscălescu, fără fișă",
    ("guvern", 1): "demis",
    ("guvern", 2): "neconstituit",
    ("mi", 1): "fără titular cunoscut",
    ("mi", 2): "fără titular cunoscut",
    ("trupe-chimice", 3): "fără titular în tabel",
    ("um-0110", 0): "conducătorul nu are fișă",
    ("tvr-cmd", 1): "șef: un general în rezervă, fără fișă",
    ("tvr-cmd", 2): "șef: un general în rezervă, fără fișă",
    ("tvr-cmd", 3): "șef: un general în rezervă, fără fișă",
}
# Starea celor fără funcție, acolo unde biografia dă data: (actor, primul moment)
STARE = {
    "milea": {1: "decedat la 22.12.1989"},
    "ionita": {0: "decedat înainte de 1989"},
    "ceausescu-n": {1: "reținut la 22.12.1989", 3: "executat la 25.12.1989"},
    "ceausescu-e": {1: "reținută la 22.12.1989", 3: "executată la 25.12.1989"},
}

# ---------- citate: persoanele fără fișă de actor ----------
INLOCUIRI = [
    (r"^gl\. \(r\) Nicolae \S+?(, impus)", r"[un general în rezervă]\1"),
    (r"(Ion Iliescu, )[^,]+, [^,]+(, Ion Ioni)", r"\1[alte două persoane]\2"),
    (r"(generalul Militaru, )[^,]+, [^,]+(, Silviu Brucan)", r"\1[…]\2"),
    (r"(Virgil Măgureanu, )generalul [^,]+, .+?( care au început)", r"\1[alte două persoane]\2"),
    (
        r"(Kostyal Ştefan, )gl\. [^,]+, gl\. [^,]+, gl\. [^,]+(, gl\. Vasile Ionel)",
        r"\1[alți trei generali]\2",
    ),
    (r"(descoperit de )gl\. \S+( că este agent)", r"\1[un alt general]\2"),
    (r"(generali ca: )[^,]+(, Militaru)", r"\1[un alt general]\2"),
    (r"(persoane precum )[^,]+(, Silviu Brucan)", r"\1[o altă persoană]\2"),
]
SCHIMBATE = []


def citat(r):
    q = re.sub(r"\s+", " ", r["citat"]).strip()
    for tipar, nou in INLOCUIRI:
        q2 = re.sub(tipar, nou, q)
        if q2 != q:
            SCHIMBATE.append((r["id"], r["sursa"]))
        q = q2
    return q


def nota_rel(r):
    n = (
        r["nota"]
        .replace(" (rândul următor)", "")
        .replace(", vezi biografia", ", la biografie")
        .replace("vezi biografia", "la biografie")
    )
    return "" if re.search(r"\bv0\b", n) else n


def nota_actor(a):
    n = a["nota"]
    if n.startswith("A nu se confunda"):
        return ""
    return re.sub(
        r"numai pentru cpt\. \S+, din același dosar",
        "numai pentru un alt inculpat din același dosar",
        n,
    )


# ---------- surse și legături ----------
GH = "https://github.com/decembrie1989open/atlas-decembrie-1989/blob/main/texte/"
FIS = {
    "OFF-1994, partea 3": "OFF-1994-comisia-senatoriala-part3-timisoara.txt",
    "OFF-1994, partea 4": "OFF-1994-comisia-senatoriala-part4-bucuresti.txt",
    "OFF-1994, partea 7": "OFF-1994-comisia-senatoriala-part7-national.txt",
    "OFF-1994, Opinii separate": "OFF-1994-comisia-senatoriala-opinii-separate.txt",
    "Monitorul Oficial nr. 1/1989": "PRM-1989-monitorul-oficial-nr1-22dec.txt",
    "Monitorul Oficial nr. 2/1989": "PRM-1989-monitorul-oficial-nr2-25dec.txt",
    "Stenograma CPEx, 17.12.1989": "PRM-1989-cpex-17dec.txt",
    "Stenograma de la CC, 22.12.1989": "PRM-1989-cc-cfsn-22dec.txt",
}
PDF = {
    "OFF-2022": "https://old.mpublic.ro/sites/default/files/PDF/rechizitoriu_revolutie.pdf",
    "OFF-2019-I": "https://luju.ro/static/files/2021/martie/26/rechizitoriu_Revolutia_1989.pdf",
}


def leg(url, text, clasa="src-ext"):
    return (
        f'<a class="{clasa}" href="{e(url)}" target="_blank" rel="noopener">{e(text)} &#8599;</a>'
    )


def sursa(s):
    m = re.match(r"(OFF-2022|OFF-2019-I), p\. (\d+)", s)
    if m:
        return leg(f"{PDF[m[1]]}#page={m[2]}", s)
    m = re.match(r"(.*), L(\d+)$", s)
    if m and m[1] in FIS:
        return leg(f"{GH}{FIS[m[1]]}#L{m[2]}", s, "src-ref")
    m = re.match(r"(.*?) \((https://[^)]+)\)$", s)
    if m:
        return leg(m[2], m[1])
    return e(s)


def zi(s):
    if not s:
        return ""
    d, _, h = s.partition("T")
    p = d.split("-")
    t = f"{int(p[2])}.{p[1]}.{p[0]}" if len(p) == 3 else ".".join(reversed(p))
    return t + (f", ora {h}" if h else "")


def perioada(r):
    a, b = zi(r["de_la"]), zi(r["pana_la"])
    if not a and not b:
        return "nedatată în sursă"
    if a and a == b:
        t = a
    elif r["tip"] == "atribuire" and a and not b:
        t = a
    else:
        t = f"{a or 'început nedat'} – {b or 'sfârșit nedat'}"
    return t + {"contradictorie": " (sursele se contrazic)", "aproximativ": " (aproximativ)"}.get(
        r["precizie_data"], ""
    )


def cine(r):
    c = r["cine_afirma"]
    return ("un " + c) if re.match(r"(militar|membru)\b", c) else c


def nume(i):
    return ACT[i]["nume"] if i in ACT else INS[i]["nume"]


def catre(i, text=None):
    if i in ACT:
        return f'<a href="#actor-{i}" data-deschide="actor-{i}">{e(text or nume(i))}</a>'
    return f'<a href="#structura-{i}" data-deschide="structura-{i}">{e(text or nume(i))}</a>'


# ---------- fotografii ----------
FOTO = {}
FARA_ACORD = set()  # există o imagine, dar titularul a refuzat reproducerea ei
NECONFIRMATE = set()  # există o imagine, dar sursa nu arată sigur că este a persoanei
DREPTURI = {
    "rezervate": "Drepturile aparțin titularului; imaginea nu intră sub licența CC BY 4.0 și se retrage la cererea lui.",
    "sursa": "Sursa permite reproducerea cu menționarea ei; imaginea nu intră sub licența CC BY 4.0.",
}


def fotografii():
    from PIL import Image

    dest = RAD / "img-actori"
    dest.mkdir(exist_ok=True)
    dupa_nume = {a["nume"]: a["id"] for a in J["actori"]}
    with open(DATE / "portrete.tsv", encoding="utf8") as f:
        randuri = list(csv.DictReader(f, delimiter="\t"))
    for p in randuri:
        if (
            p["statut"] != "liber"
            or not p["licenta"].startswith(
                ("CC ", "Domeniu public (guvernul SUA)", "Domeniu public (declarat")
            )
            or p["actor"] not in dupa_nume
        ):
            continue
        i = dupa_nume[p["actor"]]
        img = Image.open(DATE / p["fisier_local"]).convert("RGB").resize((240, 300), Image.LANCZOS)
        img.info.clear()  # fără comentariile și metadatele fișierului original
        img.save(dest / f"{i}.jpg", quality=84, optimize=True)
        aut = p["autor"]
        if "VRTS" in p["licenta"]:
            aut = "autor necunoscut, colecția MApN"
        elif re.match(r"(necunoscut|anonim)", aut):
            aut = "autor necunoscut"
        d = p["data_foto"].split(" (")[0]
        an = re.match(r"\d{4}", d)
        FOTO[i] = {
            "src": f"img-actori/{i}.jpg",
            "autor": aut,
            "an": an[0] if an else "",
            "data": "data necunoscută" if not an else "fotografie din " + zi(d),
            "lic": re.sub(r" \(.*\)", "", p["licenta"]),
            "lic_url": p["url_licenta"],
            "pag": p["url_pagina"],
            "titlu": p["titlu_fisier"],
        }
    with open(DATE / "portrete-rezervate.tsv", encoding="utf8") as f:
        rezervate = list(csv.DictReader(f, delimiter="\t"))
    for p in rezervate:
        if p["actor"] not in dupa_nume:
            raise SystemExit(f"portrete-rezervate.tsv: actor necunoscut, {p['actor']}")
        i = dupa_nume[p["actor"]]  # o imagine aleasă aici o înlocuiește pe cea liberă
        if p["drepturi"] == "neconfirmate":
            if i not in FOTO:
                NECONFIRMATE.add(i)
            continue
        if p["drepturi"] == "refuzate":
            if i not in FOTO:
                FARA_ACORD.add(i)
            continue
        img = Image.open(DATE / p["fisier_local"]).convert("RGB")
        if p["decupaj"]:
            img = img.crop(tuple(int(x) for x in p["decupaj"].split(",")))
        if abs(img.width / img.height - 0.8) > 0.03:
            raise SystemExit(f"{p['actor']}: decupajul nu are raportul 4:5")
        img = img.resize((240, 300), Image.LANCZOS)
        img.info.clear()
        img.save(dest / f"{i}.jpg", quality=84, optimize=True)
        d = p["data_foto"]
        FOTO[i] = {
            "src": f"img-actori/{i}.jpg",
            "autor": p["autor"],
            "an": d[:4],
            "data": "imagine din " + zi(d) + (" (după evenimente)" if int(d[:4]) > 1990 else "")
            if d
            else "data necunoscută",
            "pag": p["url_pagina"],
            "titlu": p["titlu"],
            "sursa": p["sursa"],
            "ident": p["identificare"],
            "drepturi": DREPTURI[p["drepturi"]],
        }
    for f in dest.glob("*.jpg"):
        if f.stem not in FOTO:
            f.unlink()
    # arhiva unei versiuni (Zenodo) nu mai poate fi modificată, deci nu cuprinde imaginile care se pot retrage la cerere
    (RAD / ".gitattributes").write_text(
        "# Imagini cu drepturi rezervate: rămân pe site, dar nu intră în arhivele versiunilor. Scris de scripturi/genereaza_actori.py\n"
        + "".join(
            f"img-actori/{i}.jpg export-ignore\n"
            for i in sorted(FOTO)
            if FOTO[i].get("drepturi") == DREPTURI["rezervate"]
        ),
        encoding="utf8",
    )


fotografii()


def credit(i):
    p = FOTO[i]
    if "drepturi" in p:
        return (
            f'Imagine: {e(p["autor"])}; {e(p["data"])}. <a href="{e(p["pag"])}" target="_blank" rel="noopener">{e(p["titlu"])}</a>, {e(p["sursa"])}. '
            f"Identificare: {e(p['ident'])}. {p['drepturi']} Decupaj și redimensionare."
        )
    return (
        f'Fotografie: {e(p["autor"])}; {e(p["data"])}. <a href="{e(p["pag"])}" target="_blank" rel="noopener">{e(p["titlu"])}</a>, Wikimedia Commons, '
        f'<a href="{e(p["lic_url"])}" target="_blank" rel="noopener license">{e(p["lic"])}</a>. Decupaj și redimensionare.'
    )


def initiale(i):
    if i == "voican":
        return "GV"
    p = [x for x in re.sub(r"\(.*?\)", "", ACT[i]["nume"]).split()]
    return p[0][0] + p[-1][0]


def avatar(i):
    c = ACT[i]["tabara_22dec"]
    if i in FOTO:
        return f'<span class="av t-{c}"><img src="{FOTO[i]["src"]}" alt="" width="40" height="50" loading="lazy"/></span>'
    return f'<span class="av t-{c}" aria-hidden="true">{initiale(i)}</span>'


# ---------- HTML pentru relații ----------
def rand(titlu, continut):
    return f"<div><dt>{titlu}</dt><dd>{continut}</dd></div>"


def relatie(r, din):
    q = citat(r)
    tip = r["tip"]
    c = e(cine(r))
    ct = c.replace(", după ", ", care invocă ")
    if tip == "functie":
        titlu = f"<b>{e(nume(r['tinta_id']) if din == r['actor_id'] else nume(r['actor_id']))}</b>: {e(r['relatie'])}"
        clasa = "fn"
        sub = f"{e(perioada(r))}"
    elif tip == "atribuire":
        titlu = f"După {ct} ({r['an_afirmatie']}): {e(r['relatie'])}"
        clasa = "at"
        sub = ""
    else:
        if din == r["actor_id"]:
            fata = f"față de <b>{e(nume(r['tinta_id']))}</b>"
        elif r["actor_id"] in ACT:
            fata = f"din partea lui <b>{e(nume(r['actor_id']))}</b>"
        else:
            fata = "din partea unor ofițeri din conducerea MApN"
        titlu = f"{fata[0].upper()}{fata[1:]}, după {ct} ({r['an_afirmatie']}): {e(r['relatie'])}"
        clasa = "cf"
        sub = e(perioada(r))
    et = f'<span class="et">{e(r["baza"])}</span>' + (
        '<span class="et et-k">contraprobă</span>' if r["contraproba"] else ""
    )
    d = [
        rand("Cine afirmă", c),
        rand("Anul sursei", r["an_afirmatie"]),
        rand("Baza", e(r["baza"])),
        rand("Sursa", sursa(r["sursa"])),
        rand("Citat", f"<q>{e(q)}</q>"),
        rand("Contraprobă", e(r["contraproba"]) if r["contraproba"] else "Nu a fost găsită."),
    ]
    if tip == "atribuire":
        d.append(rand("Perioada invocată", e(perioada(r))))
    elif tip == "functie":
        d.append(rand("Perioada", e(perioada(r))))
    else:
        d.append(rand("Data", e(perioada(r))))
    dep = [RID[x] for x in r["sursa_independenta_de"].replace(" ", "").split(";") if x in RID]
    if dep:
        t = list(dict.fromkeys(f"{cine(x)} ({x['an_afirmatie']})" for x in dep))
        d.append(rand("Nu este independentă de", e("; ".join(t))))
    if nota_rel(r):
        d.append(rand("Precizare", e(nota_rel(r))))
    return (
        f'<details class="rel {clasa}"><summary><span class="rel-t">{titlu}</span>'
        + (f'<span class="rel-d">{sub}</span>' if sub else "")
        + f'<span class="ets">{et}</span></summary><dl>{"".join(d)}</dl></details>'
    )


def cate(n, unu, multe):
    return (
        f"{n} {unu}"
        if n == 1
        else f"{n} {multe}"
        if n == 0 or 0 < n % 100 < 20
        else f"{n} de {multe}"
    )


ale = lambda i: [r for r in REL if i in (r["actor_id"], r["tinta_id"])]


def fisa(i):
    a = ACT[i]
    f = sorted(
        (r for r in REL if r["actor_id"] == i and r["tip"] == "functie"),
        key=lambda r: (moment(r["de_la"], False), r["id"]),
    )
    at = [r for r in REL if r["actor_id"] == i and r["tip"] == "atribuire"]
    cf = [r for r in REL if i in (r["actor_id"], r["tinta_id"]) and r["tip"] == "conflict"]
    foto = (
        (
            f'<figure class="foto"><img src="{FOTO[i]["src"]}" width="240" height="300" loading="lazy" alt="{"Portret pictat" if "pictat" in FOTO[i]["autor"] else "Fotografie"}: {e(a["nume"])}{", " + FOTO[i]["an"] if FOTO[i]["an"] else ""}"/>'
            f"<figcaption>{credit(i)}</figcaption></figure>"
        )
        if i in FOTO
        else f'<div class="foto fara"><span class="av av-m t-{a["tabara_22dec"]}" aria-hidden="true">{initiale(i)}</span><span>{"Titularul drepturilor nu a permis reproducerea fotografiei găsite." if i in FARA_ACORD else "Sursa fotografiei găsite nu arată cu certitudine cine este în imagine; fotografia va fi adăugată numai după confirmare." if i in NECONFIRMATE else "Nu a fost găsită nicio imagine publică însoțită de numele acestei persoane."}</span></div>'
    )
    web = "".join(
        f'<li><a href="{e(s["url"])}" target="_blank" rel="noopener">{e(s["titlu"])}</a>, consultat la {zi(s["consultat"])}</li>'
        if s["tip"] == "web"
        else f"<li>{sursa(s['ref'])}</li>"
        for s in a["surse"]
    )
    stud = a.get("studii_urss") or "neconsemnate în sursele consultate"
    ident = (
        rand("Ani", e(a["ani"]))
        + rand("Funcția în decembrie 1989", e(a["functie_1989"]))
        + rand(
            "Poziția la 22 decembrie, ora 22",
            f'<span class="pct t-{a["tabara_22dec"]}"></span>{e(TAB_N[a["tabara_22dec"]])}',
        )
        + rand("Studii în URSS", e(stud))
        + rand("Situația judiciară", e(a["situatie_judiciara"]))
    )
    na = nota_actor(a)
    if na:
        ident += rand("Date incerte", e(na))
    unica = (
        '<p class="mic">Cariera de dinainte de 1989 are, în afara corpusului, cel mult o sursă; fișa cere completare.</p>'
        if a["o_singura_sursa_biografica"]
        else ""
    )
    h = [
        f'<div class="fisa"><div class="fisa-id">{foto}<dl class="ident">{ident}</dl>'
        f'<details class="bio"><summary>Biografie</summary><p>{e(a["bio"])}</p>{unica}<p class="mic">Surse:</p><ul class="mic">{web}</ul></details></div><div class="fisa-rel">'
    ]
    h.append(
        f"<h4>Funcții <span>{len(f)}</span></h4>"
        + (
            "".join(relatie(r, i) for r in f)
            or '<p class="mic">Nicio funcție codificată în structurile din schemă.</p>'
        )
    )
    h.append(f"<h4>Afilieri atribuite <span>{len(at)}</span></h4>")
    if at:
        h.append(
            '<p class="avert">Afirmații ale unor persoane sau instituții, nu fapte stabilite.</p>'
        )
        for t in TINTE:
            x = [r for r in at if r["tinta_id"] == t]
            if x:
                h.append(
                    f"<h5>{e(TINTE_N[t])}: {cate(len(x), 'afirmație', 'afirmații')}</h5>"
                    + "".join(relatie(r, i) for r in x)
                )
    else:
        h.append('<p class="mic">Nu este afișată nicio atribuire.</p>')
    h.append(
        f"<h4>Conflicte <span>{len(cf)}</span></h4>"
        + ("".join(relatie(r, i) for r in cf) or '<p class="mic">Niciun conflict codificat.</p>')
    )
    return "".join(h) + "</div></div>"


def actor_html(i):
    a = ACT[i]
    return (
        f'<details class="actor" id="actor-{i}"><summary>{avatar(i)}<span class="ac-n"><strong>{e(a["nume"])}</strong> <span>{e(a["ani"])}</span></span>'
        f'<span class="ac-f">{e(a["functie_1989"])}</span><span class="ac-r">{cate(len(ale(i)), "relație", "relații")}</span></summary>{fisa(i)}</details>'
    )


# ---------- structura la cele patru momente ----------
ABATERI = []


def rol(a, inst, m, rs):
    if (a, inst, m) in ROL_LA:
        return ROL_LA[a, inst, m]
    r = max(rs, key=lambda r: (moment(r["de_la"], False), r["id"]))
    if r["id"] in ("r020", "r036"):
        r = min(rs, key=lambda r: r["id"])
    return ROL.get(r["id"], "membru" if r["relatie"].startswith("membru") else r["relatie"])


S_INST = {}
AFARA = [[], [], [], []]
MEM = [defaultdict(lambda: defaultdict(list)) for _ in MOM]
for m, t in enumerate(MOM):
    for r in REL:
        if r["tip"] == "functie" and r["actor_id"] in ACT and activ(r, t):
            MEM[m][r["tinta_id"]][r["actor_id"]].append(r)
PRINC = [{a: next((i for i in PRIORITATE if a in MEM[m][i]), None) for a in ACT} for m in range(4)]
for i, x in INS.items():
    if x["tip"] != "institutie":
        continue
    S_INST[i] = {"n": INST_S.get(i, x["nume"]), "m": []}
    for m, k in enumerate(CHEI):
        v = x["momente"][k]
        viz = v["stare"] not in ("neînființată", "desființată")
        mem = []
        for a, rs in MEM[m][i].items():
            mem.append(
                {"a": a, "r": rol(a, i, m, rs), "p": PRINC[m][a] == i, "c": a in v["conducator"]}
            )
        if mem and not viz:
            ABATERI.append(f"{i} {k}: are membri activi, dar starea este „{v['stare']}”")
        for c in v["conducator"]:
            if c not in MEM[m][i]:
                ABATERI.append(f"{i} {k}: conducătorul {c} nu are relație activă")
        ordine = list(ACT)
        mem.sort(key=lambda z: (not z["c"], not z["p"], ordine.index(z["a"])))
        sub = []
        for s in v["subordonare"]:
            cu = any(
                r["tip"] == "functie"
                and r["actor_id"] == i
                and r["tinta_id"] == s
                and activ(r, MOM[m])
                for r in REL
            )
            sub.append({"la": s, "c": cu})
        extra = {
            r["tinta_id"]
            for r in REL
            if r["tip"] == "functie" and r["actor_id"] == i and activ(r, MOM[m])
        } - set(v["subordonare"])
        for s in extra:
            ABATERI.append(f"{i} {k}: relație activă către {s}, absentă din actori.json")
        S_INST[i]["m"].append(
            {"v": viz, "st": v["stare"], "nota": NOTA_CARD.get((i, m), ""), "sub": sub, "mem": mem}
        )
for m in range(4):
    AFARA[m] = [
        a for t, _, _ in TABERE for a in ACT if PRINC[m][a] is None and ACT[a]["tabara_22dec"] == t
    ]


def stare(a, m):
    s = STARE.get(a, {})
    k = [x for x in s if x <= m]
    return s[max(k)] if k else ACT[a]["ani"]


ATR = [
    {"a": a, "t": t, "n": n}
    for (a, t), n in Counter(
        (r["actor_id"], r["tinta_id"]) for r in REL if r["tip"] == "atribuire"
    ).items()
]
CON = []
for m, t in enumerate(MOM):
    prag = MOM[m - 1] if m else datetime(1989, 12, 16)
    x = {}
    for r in REL:
        if (
            r["tip"] == "conflict"
            and moment(r["de_la"], False) <= t
            and r["actor_id"] != "ofiteri-mapn"
        ):
            k = (r["actor_id"], r["tinta_id"])
            x[k] = x.get(k, False) or moment(r["de_la"], True) > prag
    CON.append([{"a": a, "b": b, "nou": n} for (a, b), n in x.items()])
FAMILIE = {
    "ceausescu-n": "N. Ceaușescu",
    "ceausescu-e": "E. Ceaușescu",
    "voican": "Voiculescu",
    "radu-nicolae": "Radu Nicolae",
}


def variante(i):
    n = ACT[i]["nume"]
    p = n.split()
    return list(
        dict.fromkeys(
            (
                NUME_S.get(i)
                or [n, ("Șt." if p[0].startswith("Șt") else p[0][0] + ".") + " " + " ".join(p[1:])]
            )
            + [FAMILIE.get(i, p[-1])]
        )
    )


DATE_JS = {
    "mom": [f"{a}, {b}" for a, b in MOM_T],
    "inst": S_INST,
    "tinte": [[t, TINTE_N[t]] for t in TINTE],
    "act": {
        i: {
            "n": variante(i),
            "c": ACT[i]["tabara_22dec"],
            "i": initiale(i),
            "f": FOTO[i]["src"] if i in FOTO else "",
            "s": [stare(i, m) for m in range(4)],
        }
        for i in ACT
    },
    "afara": AFARA,
    "scurt": SCURT,
    "atr": ATR,
    "con": CON,
}


# ---------- structuri (static) ----------
def structura(i):
    x = INS[i]
    h = []
    if x["tip"] == "institutie":
        tr = []
        for m, k in enumerate(CHEI):
            v = x["momente"][k]
            mm = S_INST[i]["m"][m]["mem"]
            pers = "; ".join(f"{catre(z['a'])}, {e(z['r'])}" for z in mm) or "–"
            sub = ", ".join(e(INS[s]["nume"]) for s in v["subordonare"]) or "–"
            tr.append(
                f'<tr><th scope="row">{MOM_T[m][0]}</th><td data-t="Starea">{e(v["stare"])}</td><td data-t="Subordonată față de">{sub}</td><td data-t="Persoane din tabel">{pers}</td><td data-t="Precizare">{e(v["nota"]) or "–"}</td></tr>'
            )
        h.append(
            f'<table class="mini"><thead><tr><th>Moment</th><th>Starea</th><th>Subordonată față de</th><th>Persoane din tabel</th><th>Precizare</th></tr></thead><tbody>{"".join(tr)}</tbody></table>'
        )
        rs = [
            r
            for r in REL
            if r["tip"] == "functie"
            and r["actor_id"] in INS
            and i in (r["actor_id"], r["tinta_id"])
        ]
        if rs:
            h.append("<h5>Subordonări, cu sursa lor</h5>" + "".join(relatie_inst(r, i) for r in rs))
        cf = [r for r in REL if r["tip"] == "conflict" and r["tinta_id"] == i]
        if cf:
            h.append("<h5>Conflicte</h5>" + "".join(relatie(r, i) for r in cf))
    if i in TINTE:
        n = Counter(r["actor_id"] for r in REL if r["tip"] == "atribuire" and r["tinta_id"] == i)
        if x["tip"] == "institutie":
            h.append("<h5>Colaborare atribuită</h5>")
        elif x["nota"]:
            h.append(f'<p class="mic">{e(x["nota"])}</p>')
        h.append(
            '<p class="avert">Afirmații ale unor persoane sau instituții, nu fapte stabilite. Sursa fiecăreia se află în fișa actorului.</p><ul class="lt">'
            + "".join(
                f"<li>{catre(a)}: {cate(k, 'afirmație', 'afirmații')}</li>"
                for a, k in n.most_common()
            )
            + "</ul>"
        )
    return f'<details class="actor str" id="structura-{i}"><summary><span class="ac-n"><strong>{e(x["nume"])}</strong></span></summary><div class="fisa">{"".join(h)}</div></details>'


def relatie_inst(r, i):
    t = relatie(r, r["actor_id"])
    a, b = nume(r["actor_id"]), nume(r["tinta_id"])
    return t.replace(
        f"<b>{e(b)}</b>: {e(r['relatie'])}", f"<b>{e(a)}</b> → <b>{e(b)}</b>: {e(r['relatie'])}", 1
    )


# ---------- tabele de sinteză ----------
TIT = [
    ("Apărare", "mapn"),
    ("Stat Major", "mstm"),
    ("Guvern", "guvern"),
    ("Interne", "mi"),
    ("Securitate", "dss"),
    ("CFSN", "cfsn"),
]


def titular(i, m):
    v = INS[i]["momente"][CHEI[m]]
    if i == "guvern" and m == 0:
        return "Dăscălescu"
    if v["stare"] in ("neînființată", "demis", "neconstituit"):
        return e(v["stare"].replace("neînființată", "neînființat"))
    c = v["conducator"][:1] if i == "dss" else v["conducator"]
    return ", ".join(catre(a, ACT[a]["nume"].split()[-1]) for a in c) or "neprecizat"


tab_tit = (
    '<table class="titulari"><caption>Titularii la cele patru momente</caption><thead><tr><th scope="col"></th>'
    + "".join(
        f'<th scope="col" data-m="{m}">{x.split(",")[0].replace("decembrie", "dec.")}</th>'
        for m, (x, _) in enumerate(MOM_T)
    )
    + "</tr></thead><tbody>"
    + "".join(
        f'<tr><th scope="row">{n}</th>'
        + "".join(f'<td data-m="{m}">{titular(i, m)}</td>' for m in range(4))
        + "</tr>"
        for n, i in TIT
    )
    + "</tbody></table>"
)
C = Counter((r["tip"], r["baza"]) for r in REL)
CT = Counter(r["tip"] for r in REL)
CB = Counter(r["baza"] for r in REL)
tab_met = (
    '<div class="table-card"><table class="data-grid proc-table met"><thead><tr><th scope="col">Baza afirmației</th>'
    + "".join(f'<th scope="col">{n}</th>' for _, n in TIPURI)
    + '<th scope="col">Total</th></tr></thead><tbody>'
    + "".join(
        f'<tr><th scope="row">{b[0].upper() + b[1:]}</th>'
        + "".join(f"<td>{C[t, b]}</td>" for t, _ in TIPURI)
        + f"<td>{CB[b]}</td></tr>"
        for b in BAZE
    )
    + '<tr class="tot"><th scope="row">Total</th>'
    + "".join(f"<td>{CT[t]}</td>" for t, _ in TIPURI)
    + f"<td>{len(REL)}</td></tr></tbody></table></div>"
)
at_doc = [
    r
    for r in REL
    if r["tip"] == "atribuire" and r["baza"] == "document din epocă" and r["anterior_22dec"] == "da"
]
at_k = sum(1 for r in REL if r["tip"] == "atribuire" and r["contraproba"])
at_dep = sum(1 for r in REL if r["tip"] == "atribuire" and r["sursa_independenta_de"])
assert len(at_doc) == 1 and at_doc[0]["actor_id"] == "stanculescu", at_doc
assert set(CB) <= set(BAZE)
tarziu = [r for r in REL if r["tip"] == "conflict" and moment(r["de_la"], False) > MOM[3]]
assert len(tarziu) == 1

# ---------- stil și cod pentru pagină ----------
css = r"""/* Pagina actorilor: schema, panoul și lista (numai pe această pagină) */
#main { --cf: #8B1E24; --at: #1B5E6E; --t-regim: #8B1E24; --t-mapn: #245B43; --t-dss_mi: #1D3557; --t-cfsn: #9A6318; --t-legatura: #666C7A; }
.t-regim { --t: var(--t-regim); } .t-mapn { --t: var(--t-mapn); } .t-dss_mi { --t: var(--t-dss_mi); } .t-cfsn { --t: var(--t-cfsn); } .t-legatura { --t: var(--t-legatura); }
.sr { position: absolute; width: 1px; height: 1px; margin: -1px; overflow: hidden; clip-path: inset(50%); }
.pct { display: inline-block; width: 10px; height: 10px; margin-right: 7px; border-radius: 50%; background: var(--t); vertical-align: 0; flex: none; }
.mic { font-size: 12.8px; line-height: 1.5; color: var(--muted); }
.avert { margin: 0 0 10px; padding: 7px 0 7px 11px; border-left: 2px solid var(--at); font-size: 13px; line-height: 1.45; color: var(--ink-2); }
.intro { max-width: 82ch; margin: 0 0 22px; font-size: 15px; color: var(--ink-2); }
#main a:not([class]) { color: var(--link, #1C3557); text-underline-offset: 2px; }

/* Comenzile */
.comenzi { display: flex; flex-wrap: wrap; gap: 14px 34px; margin-bottom: 14px; }
html:not(.js) .comenzi, html:not(.js) .legenda, html:not(.js) .graf { display: none; }
.comenzi fieldset { min-width: 0; margin: 0; padding: 0; border: 0; }
.comenzi legend { padding: 0; margin-bottom: 6px; font-size: 12.2px; font-weight: 600; color: var(--muted); }
.momente label { display: inline-block; margin: 0 -1px 0 0; cursor: pointer; }
.momente input { position: absolute; opacity: 0; pointer-events: none; }
.momente span { display: block; padding: 7px 14px 8px; border: 1px solid var(--rule-strong); background: var(--white); font-size: 12px; line-height: 1.35; color: var(--muted); }
.momente b { display: block; font-size: 13.4px; font-weight: 600; color: var(--ink); }
.momente label:hover span { background: var(--stone); }
.momente input:checked + span { position: relative; background: var(--oxford); border-color: var(--oxford); color: #D5DFE9; }
.momente input:checked + span b { color: #fff; }
.momente input:focus-visible + span { position: relative; outline: 2px solid var(--oxford); outline-offset: 2px; }
.straturi { display: flex; flex-wrap: wrap; align-items: center; align-content: flex-start; gap: 0 20px; }
.straturi legend { float: left; width: 100%; }
.straturi label { display: inline-flex; align-items: center; gap: 7px; min-height: 36px; font-size: 13.4px; font-weight: 500; cursor: pointer; }
.straturi input { width: 16px; height: 16px; margin: 0; accent-color: var(--oxford); }
.legenda { display: flex; flex-wrap: wrap; gap: 4px 18px; margin: 0 0 14px; padding: 9px 0 0; border-top: 1px solid var(--rule); list-style: none; font-size: 12.4px; color: var(--ink-2); }
.legenda .lg-t { color: var(--muted); }

/* Schema */
.scena { display: grid; grid-template-columns: minmax(0, 1fr) 372px; gap: 26px; align-items: start; }
.graf { min-width: 0; }
#graf { display: block; width: 100%; overflow: visible; font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }
#graf .mv { transition: transform .7s cubic-bezier(.4, 0, .2, 1), opacity .35s; }
#graf .nou { opacity: 0; }
#graf .fund { fill: var(--white); stroke: var(--rule-strong); stroke-width: 1; }
#graf .fund.st { stroke-dasharray: 4 3; fill: var(--paper); }
#graf .cadru { fill: var(--stone); fill-opacity: .55; stroke: none; }
#graf .ti { font-size: 11.8px; font-weight: 600; fill: var(--ink); }
#graf .no { font-size: 10.8px; font-style: italic; fill: var(--muted); }
#graf .halo { paint-order: stroke; stroke: #F6F4EF; stroke-width: 5px; stroke-linejoin: round; }
#graf .nm { font-size: 12.2px; font-weight: 600; fill: var(--ink); }
#graf .rl { font-size: 10.8px; fill: var(--muted); }
#graf .in { font-size: 10.6px; font-weight: 600; fill: #fff; text-anchor: middle; }
#graf .ce { fill: var(--t); stroke: var(--t); stroke-width: 2; }
#graf .inel { fill: none; stroke: var(--t); stroke-width: 2; }
#graf .fant .ce { fill: var(--white); stroke-width: 1.3; stroke-dasharray: 3 2.4; }
#graf .fant .inel { stroke-width: 1.3; stroke-dasharray: 3 2.4; }
#graf .fant .in { fill: var(--t); }
#graf .fant .nm { font-weight: 500; fill: var(--ink-2); }
#graf .hit { fill: transparent; }
#graf [role="button"] { cursor: pointer; outline: none; }
#graf [role="button"]:hover .hit { fill: var(--stone); }
#graf [role="button"]:focus-visible .hit { stroke: var(--oxford); stroke-width: 2; }
#graf .ales .hit { fill: var(--oxford-soft); stroke: var(--oxford); stroke-width: 1.4; }
.mu { fill: none; stroke-width: 1.4; transition: opacity .2s; }
.mu.sub { stroke: #6E7482; } .mu.sub.fc { stroke-dasharray: 1.5 3.5; stroke-linecap: round; }
.mu.atr { stroke: var(--at); stroke-dasharray: 5 3.5; stroke-width: 1.3; }
.mu.con { stroke: var(--cf); stroke-width: 1.2; } .mu.con.recent { stroke-width: 2.1; }
.vf { fill: var(--cf); } .nod { fill: #6E7482; }
#graf .muchii > g { animation: apare .35s .45s both; }
#graf .muchii > g.stins { opacity: .13; animation: none; } #graf .muchii > g.aprins { animation: none; }
#graf .aprins .atr { stroke-width: 2; } #graf .aprins .con { stroke-width: 2.4; } #graf .aprins .sub { stroke-width: 2.2; stroke: var(--ink); }
@keyframes apare { from { opacity: 0; } to { opacity: 1; } }
.note-graf { margin-top: 14px; }
.note-graf p { margin: 0 0 7px; max-width: 92ch; font-size: 12.8px; line-height: 1.5; color: var(--muted); }

/* Panoul */
.panou { position: sticky; top: 60px; max-height: calc(100vh - 76px); overflow-y: auto; overscroll-behavior: contain; padding: 14px 14px 18px 0; border-top: 2px solid var(--ink); scroll-margin-top: 12px; }
.panou h3 { margin: 0 0 8px; font-size: 21px; line-height: 1.2; font-weight: 600; }
.panou h3:focus { outline: none; }
.panou p { margin: 0 0 12px; font-size: 14px; line-height: 1.55; color: var(--ink-2); }
.panou p.mic { font-size: 12.4px; color: var(--muted); }
.panou-b { display: flex; gap: 8px; margin: 0 0 12px; }
.panou-b button { padding: 6px 11px; border: 1px solid var(--rule-strong); border-radius: 3px; background: var(--white); font: 500 12.4px/1.3 inherit; font-family: inherit; color: var(--ink); cursor: pointer; }
.panou-b button:hover { border-color: var(--ink); }
.titulari { width: 100%; margin: 4px 0 12px; border-collapse: collapse; font-size: 11.4px; line-height: 1.35; }
.titulari caption { padding-bottom: 6px; text-align: left; font-size: 12.8px; font-weight: 600; }
.titulari th, .titulari td { padding: 6px 6px 6px 0; border-top: 1px solid var(--rule); text-align: left; vertical-align: top; }
.titulari thead th { font-weight: 600; color: var(--muted); } .titulari tbody th { font-weight: 600; }
.titulari .acum { background: var(--oxford-soft); box-shadow: -4px 0 0 var(--oxford-soft); }

/* Fișa unui actor */
.av { display: inline-flex; align-items: center; justify-content: center; width: 38px; height: 38px; flex: none; overflow: hidden; border: 2px solid var(--t); border-radius: 50%; background: var(--t); color: #fff; font-size: 13px; font-weight: 600; }
.av img { width: 100%; height: 125%; object-fit: cover; object-position: top; align-self: flex-start; }
.av-m { width: 72px; height: 72px; font-size: 22px; }
.foto { display: flex; gap: 14px; align-items: flex-end; margin: 0 0 14px; }
.foto img { width: 116px; height: 145px; object-fit: cover; border: 1px solid var(--rule-strong); flex: none; }
.foto figcaption, .foto.fara span:last-child { font-size: 11.6px; line-height: 1.45; color: var(--muted); overflow-wrap: anywhere; }
.foto.fara { align-items: center; }
.fisa dl { margin: 0; } .fisa dd { margin: 0; }
.ident > div { padding: 7px 0; border-top: 1px solid var(--rule); }
.ident dt, .rel dt { font-size: 11.8px; font-weight: 600; color: var(--muted); }
.ident dd { font-size: 13.8px; line-height: 1.5; }
.bio { margin: 0 0 14px; border-top: 1px solid var(--rule); border-bottom: 1px solid var(--rule); }
.bio summary { padding: 9px 0; font-size: 13.8px; font-weight: 600; cursor: pointer; }
.bio p { margin: 0 0 9px; font-size: 14px; line-height: 1.58; color: var(--ink-2); }
.bio p.mic { margin: 0 0 4px; font-size: 12.4px; } .bio ul, .cred ul { margin: 0 0 12px; padding-left: 17px; overflow-wrap: anywhere; } .cred li { margin-bottom: 7px; }
.fisa h4 { display: flex; justify-content: space-between; margin: 20px 0 8px; padding-bottom: 5px; border-bottom: 1px solid var(--ink); font-size: 14.4px; line-height: 1.3; font-weight: 600; }
.fisa-rel h4:first-child { margin-top: 0; } .fisa h4 span { font-weight: 500; color: var(--muted); }
.fisa h5 { margin: 14px 0 4px; font-size: 13px; line-height: 1.35; font-weight: 600; color: var(--ink-2); }
.rel { border-bottom: 1px solid var(--rule); }
.rel summary { display: block; position: relative; padding: 8px 0 8px 17px; cursor: pointer; list-style: none; font-size: 13.4px; line-height: 1.45; }
.rel summary::-webkit-details-marker { display: none; }
.rel summary::before { content: ""; position: absolute; left: 2px; top: 14px; width: 6px; height: 6px; border: solid var(--k); border-width: 0 1.6px 1.6px 0; transform: rotate(-45deg); }
.rel[open] summary::before { transform: rotate(45deg); top: 12px; }
.rel summary:hover { background-color: var(--stone); }
.fn { --k: #6E7482; } .at { --k: var(--at); } .cf { --k: var(--cf); }
.rel b { font-weight: 600; } .rel-d { display: block; font-size: 12.2px; color: var(--muted); }
.ets { display: flex; flex-wrap: wrap; gap: 3px 10px; } .et { font-size: 11.8px; color: var(--muted); } .et-k { color: var(--burgundy); font-weight: 600; }
.rel dl { margin: 0 0 12px 17px; } .rel dl > div { display: grid; grid-template-columns: 104px minmax(0, 1fr); gap: 10px; padding: 4px 0; }
.rel dd { font-size: 13px; line-height: 1.5; overflow-wrap: anywhere; }
.rel q { font-family: "Newsreader", Georgia, serif; font-size: 15px; quotes: "„" "”" "«" "»"; }
.rel .src-ext, .rel .src-ref { white-space: normal; }

/* Lista */
.tabara { margin-bottom: 28px; } .tabara h3 { margin: 0 0 6px; font-size: 16px; line-height: 1.35; font-weight: 600; } .tabara small { margin-left: 6px; font-size: 12.8px; font-weight: 400; color: var(--muted); }
.actor { border-top: 1px solid var(--rule-strong); scroll-margin-top: 70px; } .actor:last-of-type { border-bottom: 1px solid var(--rule-strong); }
.actor > summary { display: grid; grid-template-columns: 38px minmax(190px, 1.1fr) minmax(0, 2fr) auto; gap: 14px; align-items: center; padding: 9px 4px; cursor: pointer; list-style: none; font-size: 13.8px; line-height: 1.4; }
.actor > summary::-webkit-details-marker { display: none; }
.actor.str > summary, .actor.cred > summary { grid-template-columns: minmax(0, 1fr) auto; min-height: 44px; }
.actor > summary:hover { background-color: var(--stone); } summary:focus-visible { outline: 2px solid var(--oxford); outline-offset: 1px; }
.ac-n strong { font-size: 14.8px; font-weight: 600; } .ac-n span, .ac-r { font-size: 12.6px; color: var(--muted); } .ac-f { color: var(--ink-2); } .ac-r { white-space: nowrap; }
.actor > .fisa { padding: 10px 4px 26px; }
.mini { width: 100%; border-collapse: collapse; font-size: 13px; line-height: 1.45; } .mini th, .mini td { padding: 7px 12px 7px 0; border-top: 1px solid var(--rule); text-align: left; vertical-align: top; } .mini thead th { font-size: 11.8px; color: var(--muted); border-top: 0; }
.lt { margin: 0; padding-left: 17px; font-size: 13.8px; }
.sub-h { margin: 30px 0 10px; font-size: 22px; line-height: 1.25; font-weight: 600; }
.met-g { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.05fr); gap: 34px; align-items: start; } .met-g p, .limite { margin: 0 0 12px; font-size: 14.8px; line-height: 1.6; color: var(--ink-2); }
.limite { max-width: 92ch; padding-left: 19px; } .limite li { margin-bottom: 6px; }
.met td, .met thead th:not(:first-child) { text-align: right; font-variant-numeric: tabular-nums; } .met .tot > * { font-weight: 600; border-top: 1px solid var(--ink); }
.cred { margin-top: 26px; }
@media (min-width: 900px) { .actor > .fisa:has(.fisa-rel) { display: grid; grid-template-columns: minmax(280px, 5fr) minmax(0, 8fr); gap: 36px; } }
.panou .mini, .panou .mini tbody, .panou .mini tr, .panou .mini td, .panou .mini tbody th { display: block; padding-right: 0; } .panou .mini thead { display: none; }
.panou .mini tr { padding: 8px 0; border-top: 1px solid var(--rule); } .panou .mini td, .panou .mini th { padding: 1px 0; border: 0; } .panou .mini td::before { content: attr(data-t) ": "; color: var(--muted); }
@media (max-width: 1080px) { .scena, .met-g { grid-template-columns: minmax(0, 1fr); } .panou { position: static; max-height: none; padding-right: 0; } }
@media (max-width: 700px) {
  .momente { width: 100%; } .momente label { width: calc(50% + 1px); margin: 0 -1px -1px 0; } .momente legend { width: 100%; } .momente { font-size: 0; }
  .momente span { min-height: 52px; } .straturi { gap: 0 20px; } .straturi label { min-height: 44px; }
  .actor > summary { grid-template-columns: 38px minmax(0, 1fr); gap: 2px 12px; } .actor > summary .av { grid-row: 1 / span 3; } .actor > summary .ac-f, .actor > summary .ac-r { grid-column: 2; }
  .actor.str > summary, .actor.cred > summary { grid-template-columns: minmax(0, 1fr); } .actor.cred > summary .ac-r { grid-column: 1; }
  .mini, .mini tbody, .mini tr, .mini td, .mini tbody th { display: block; } .mini thead { display: none; } .mini tr { padding: 8px 0; border-top: 1px solid var(--rule); } .mini td, .mini tbody th { padding: 1px 0; border: 0; } .mini td::before { content: attr(data-t) ": "; color: var(--muted); }
  .rel dl > div { grid-template-columns: minmax(0, 1fr); gap: 0; } .tabara small { display: block; margin: 0 0 0 17px; }
  .met th, .met td { padding-left: 6px !important; padding-right: 6px !important; font-size: 11.8px; }
}
@media (prefers-reduced-motion: reduce) { #graf .mv, .mu { transition: none; } #graf .muchii > g { animation: none; } html { scroll-behavior: auto; } }
@media print { .comenzi, .panou, .note-graf { display: none; } .scena { display: block; } }
"""
js = r"""/* Schema actorilor: SVG calculat din datele paginii, fără biblioteci externe */
document.documentElement.classList.add('js');
(() => {
  const D = JSON.parse(document.getElementById('date-actori').textContent);
  const NS = 'http://www.w3.org/2000/svg', FAM = 'Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif';
  const F = { ti: '600 11.8px ' + FAM, no: 'italic 400 10.8px ' + FAM, nm: '600 12.2px ' + FAM, rl: '400 10.8px ' + FAM };
  const $ = id => document.getElementById(id), svg = $('graf'), panou = $('panou'), gol = $('panou-gol'), pf = $('panou-fisa');
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const S = { m: 0, strat: { functii: true, atribuiri: false, conflicte: false }, ales: null };
  const COMENZI = ['aviatie', 'caat', 'cit', 'armata-1', 'trupe-chimice', 'academia-militara'];

  const el = (n, a = {}, ...c) => {
    const x = document.createElementNS(NS, n);
    for (const k in a) if (a[k] !== undefined && a[k] !== '') x.setAttribute(k, a[k]);
    x.append(...c); return x;
  };
  const ctx = document.createElement('canvas').getContext('2d');
  const lat = (t, f) => { ctx.font = f; return ctx.measureText(t).width; };
  const incape = (v, f, max) => {
    for (const t of v) if (lat(t, f) <= max) return t;
    let t = v[v.length - 1]; while (t.length > 3 && lat(t + '…', f) > max) t = t.slice(0, -1); return t.trimEnd() + '…';
  };
  const rupe = (text, f, max) => {
    const r = []; let l = '';
    for (const c of text.split(' ')) { const n = l ? l + ' ' + c : c; if (l && lat(n, f) > max) { r.push(l); l = c; } else l = n; }
    if (l) r.push(l); return r;
  };

  /* 1. Rândurile și casetele momentului ales */
  function randuri(m, larg) {
    const cas = (id, col = 0, span = 1) => {
      const x = D.inst[id].m[m]; if (!x.v) return null;
      return { k: 'i:' + id, tip: 'inst', id, col, span, chips: x.mem, cc: larg ? span : Math.min(2, Math.max(1, x.mem.length)), nota: x.nota, st: x.st !== 'activă' };
    };
    const R = [], pune = (l, cadru) => { l = l.filter(Boolean); if (l.length) R.push({ c: l, cadru }); };
    const titlu = (cadru, text) => R.push({ c: [], cadru, titlu: text });
    const afara = D.afara[m].map(a => ({ a, r: D.act[a].s[m], p: true }));
    if (larg) {
      pune([cas('comandament-suprem', 0), cas('cc-pcr', 1, 2), cas('cms', 0), cas('cfsn', 1, 2), cas('comandament-civil-cc', 3)]);
      pune([cas('mapn', 0), cas('comandament-timisoara', 1), cas('comandament-militar-cc', 1), cas('guvern', 2), cas('mi', 3)]);
      pune([cas('mstm', 0), cas('tvr-cmd', 1), cas('dss', 2), cas('trupe-securitate', 3)]);
      pune([cas('dir-operatii', 0), cas('dia', 1), cas('usla', 2), cas('um-0110', 3)]);
      titlu('cmd', 'Structuri subordonate direct Ministerului Apărării');
      for (let i = 0; i < COMENZI.length; i += 4) pune(COMENZI.slice(i, i + 4).map((c, j) => cas(c, j)), 'cmd');
      titlu('af', 'Fără funcție codificată în structurile de mai sus');
      for (let i = 0; i < afara.length; i += 4) pune(afara.slice(i, i + 4).map((c, j) => ({ k: 'o:' + c.a, tip: 'liber', col: j, span: 1, chips: [c], cc: 1 })), 'af');
    } else {
      ['comandament-suprem', 'cc-pcr', 'cfsn', 'cms', 'comandament-civil-cc', 'comandament-militar-cc', 'comandament-timisoara', 'guvern', 'mapn', 'mstm', 'dir-operatii', 'dia', 'tvr-cmd'].forEach(i => pune([cas(i)]));
      titlu('cmd', 'Structuri subordonate direct Ministerului Apărării');
      COMENZI.forEach(i => pune([cas(i)], 'cmd'));
      ['mi', 'dss', 'usla', 'um-0110', 'trupe-securitate'].forEach(i => pune([cas(i)]));
      titlu('af', 'Fără funcție codificată în structurile de mai sus');
      for (let i = 0; i < afara.length; i += 2) pune([{ k: 'o:' + i, tip: 'liber', col: 0, span: 1, chips: afara.slice(i, i + 2), cc: 2 }], 'af');
    }
    if (S.strat.atribuiri) {
      const t = D.tinte.map(([id, n]) => ({ k: 't:' + id, tip: 'tinta', id, n, chips: [], cc: 1 })), pas = larg ? 5 : 2;
      titlu('ti', 'Afilieri atribuite: despre cine se afirmă');
      for (let i = 0; i < t.length; i += pas) R.push({ c: t.slice(i, i + pas).map((x, j, l) => ({ ...x, col: j, din: larg ? 5 : l.length })), cadru: 'ti', tinte: true });
    }
    return R;
  }

  /* 2. Traseele: întâi culoarele folosite, apoi coordonatele */
  function calcul(W) {
    const larg = W >= 700, nc = larg ? 4 : 1, R = randuri(S.m, larg), m = S.m;
    const loc = {}, cas = {};
    R.forEach((r, i) => r.c.forEach(c => {
      c.r = i; cas[c.k] = c; c.chips.forEach((z, j) => { if (z.p) loc[z.a] = { c, j, z }; });
    }));
    const G = Array.from({ length: nc + 1 }, () => new Map()), H = Array.from({ length: R.length }, () => new Map());
    const g = (i, k) => { G[i].set(k, 0); return { t: 'g', i, k }; }, h = (i, k) => { H[i].set(k, 0); return { t: 'h', i, k }; };
    const M = [];
    const capat = (x, parte) => {                     /* actor sau instituție: caseta, rândul chipului și culoarul */
      const l = loc[x]; if (!l) { const c = cas['i:' + x]; return c && { c, r: c.r, stg: true, g: c.col, inst: true }; }
      const sj = l.j % l.c.cc, stg = l.c.cc > 1 ? sj === 0 : parte === 'stg';
      return { c: l.c, r: l.c.r, j: l.j, stg, g: stg ? l.c.col : l.c.col + l.c.span };
    };
    if (S.strat.functii) {
      const cadru = R.findIndex(r => r.cadru === 'cmd'), parinti = {};
      if (cas['i:mapn'] && cadru > 0) { const P = cas['i:mapn'], k = 's:mapn'; M.push({ f: 'sub', fc: true, a: 'mapn', b: 'cmd', P, C: { cadru }, via: [h(P.r, k), g(0, k), h(cadru - 1, k)] }); }
      for (const id in D.inst) {
        const C = cas['i:' + id]; if (!C || COMENZI.includes(id)) continue;
        for (const s of D.inst[id].m[m].sub) {
          const P = cas['i:' + s.la]; if (!P) continue;
          const k = 's:' + s.la, e = { f: 'sub', fc: !s.c, a: s.la, b: id, P, C, n: (parinti[id] = (parinti[id] || 0) + 1) - 1 };
          if (P.r === C.r) { if (C.col + C.span === P.col || P.col + P.span === C.col) e.drept = true; else e.via = [h(P.r, k)], e.jos = true; }
          else if (C.r === P.r + 1) e.via = [h(P.r, k)];
          else if (C.r > P.r) e.via = [h(P.r, k), g(C.col, k), h(C.r - 1, k)];
          else e.via = [h(P.r - 1, k), g(C.col, k), h(C.r, k)], e.jos = true, e.sus = true;
          M.push(e);
        }
      }
    }
    if (S.strat.atribuiri) for (const x of D.atr) {
      const A = capat(x.a, 'stg'), T = cas['t:' + x.t], k = 'a:' + x.t;
      M.push({ f: 'atr', a: x.a, b: x.t, A, T, via: [g(A.g, k), h(T.r - 1, k)] });
    }
    if (S.strat.conflicte) for (const x of D.con[m]) {
      const A = capat(x.a, 'dr'), B = capat(x.b, 'dr'), k = 'c:' + x.a; if (!A || !B) continue;
      const via = A.g === B.g ? [g(A.g, k)] : [g(A.g, k), h(A.r < B.r ? B.r - 1 : B.r, k), g(B.g, k)];
      M.push({ f: 'con', a: x.a, b: x.b, nou: x.nou, A, B, via });
    }
    const ord = { s: 0, a: 1, c: 2 };
    const aseaza = mp => { [...mp.keys()].sort((a, b) => ord[a[0]] - ord[b[0]]).forEach((k, i) => mp.set(k, i)); return mp.size; };
    const pasi = [], gl = G.map((x, i) => { const n = aseaza(x), marg = i === 0 || i === nc; pasi[i] = Math.min(larg ? 4.5 : 3.4, (larg ? 60 : 38) / Math.max(1, n - 1)); return n ? (larg ? 13 : 9) + (n - 1) * pasi[i] + (marg ? 0 : 3) : marg ? 1 : 16; });
    const cw = (W - gl.reduce((a, b) => a + b, 0)) / nc, X = [], GX = []; let x = 0;
    for (let i = 0; i <= nc; i++) { GX.push(x + (i === 0 ? 2 : 7.5)); x += gl[i]; X.push(x); x += cw; }
    let y = 2; const HY = [];
    R.forEach((r, i) => {
      r.y = y;
      if (r.titlu) { r.linii = rupe(r.titlu, F.ti, cw - 14); r.x = X[0] + 9; r.h = 12 + r.linii.length * 15; }
      else {
        r.h = 0;
        r.c.forEach(c => {
          if (c.tip === 'tinta') { const x0 = larg ? 12 : X[0], l = ((larg ? W - 24 : cw) - (c.din - 1) * 10) / c.din; c.x = x0 + c.col * (l + 10); c.w = l; c.tl = rupe(c.n, F.ti, l - 16); c.nr = D.atr.filter(z => z.t === c.id).length; c.h = 26 + c.tl.length * 14.5; }
          else {
            c.x = X[c.col]; c.w = cw * c.span + (c.span > 1 ? gl[c.col + 1] : 0);
            if (c.tip === 'inst') { c.tl = rupe(D.inst[c.id].n, F.ti, c.w - 18); c.nl = c.nota ? rupe(c.nota, F.no, c.w - 18) : []; c.cap = 8 + c.tl.length * 14.5 + c.nl.length * 13.5 + 3; } else { c.cap = 0; c.tl = []; c.nl = []; }
            c.h = c.cap + Math.ceil(c.chips.length / c.cc) * 40 + (c.tip === 'inst' ? 4 : 0);
            c.lc = c.tip === 'liber' && !larg ? c.w / 2 : larg ? cw : c.w / c.cc;
            c.chips.forEach((z, j) => { const sj = j % c.cc; z.x = c.x + (c.span > 1 && sj ? X[c.col + 1] - c.x : sj * c.lc); z.y = c.y0 = 0; z.dy = c.cap + Math.floor(j / c.cc) * 40; });
          }
          r.h = Math.max(r.h, c.h);
        });
        r.c.forEach(c => { c.y = y; c.chips.forEach(z => { z.y = y + z.dy; }); });
      }
      y += r.h;
      const n = aseaza(H[i]), cadruUrm = R[i + 1] && R[i + 1].cadru, acelasi = r.cadru && r.cadru === cadruUrm;
      HY.push(y + (n ? 9 : 0)); y += n ? 18 + (n - 1) * 4.5 + (acelasi ? 0 : 4) : r.titlu ? 2 : acelasi ? 9 : 20;
    });
    const gx = v => GX[v.i] + G[v.i].get(v.k) * pasi[v.i], hy = v => HY[v.i] + H[v.i].get(v.k) * 4.5;
    const lateral = (A, dy = 0) => ({ x: A.stg ? A.c.x : A.c.x + A.c.w, y: (A.inst ? A.c.y + 15 : A.c.chips[A.j].y + 19) + dy });
    for (const q of M) {
      const p = [];
      let fin;
      if (q.f === 'sub') {
        const px = larg ? q.P.x + q.P.w / 2 : q.P.x + 16, cx = q.C.cadru !== undefined ? 40 : larg ? q.C.x + q.C.w / 2 + (q.n ? 14 * q.n : 0) : q.C.x + 26 + 11 * q.n;
        if (q.drept) { const s = q.C.x < q.P.x, yy = Math.max(q.P.y, q.C.y) + 15; p.push([s ? q.P.x : q.P.x + q.P.w, yy]); fin = [s ? q.C.x + q.C.w : q.C.x, yy]; }
        else { p.push([px, q.sus ? q.P.y : q.P.y + q.P.h]); fin = q.C.cadru !== undefined ? [cx, R[q.C.cadru].y] : [cx, q.jos ? q.C.y + q.C.h : q.C.y]; }
        for (const v of q.via || []) { const u = p[p.length - 1]; p.push(v.t === 'g' ? [gx(v), u[1]] : [u[0], hy(v)]); }
        const u = p[p.length - 1]; if (!q.drept) p.push([fin[0], u[1]]); p.push(fin); q.nod = fin;
      } else {
        const a = lateral(q.A, q.f === 'atr' ? -3 : 0); p.push([a.x, a.y]);
        for (const v of q.via) { const u = p[p.length - 1]; p.push(v.t === 'g' ? [gx(v), u[1]] : [u[0], hy(v)]); }
        const u = p[p.length - 1];
        if (q.f === 'atr') { const tx = q.T.x + q.T.w / 2; p.push([tx, u[1]], [tx, q.T.y]); }
        else { const b = lateral(q.B, 5), s = q.B.stg ? -1 : 1; p.push([u[0], b.y], [b.x + 6 * s, b.y]); q.vf = `M${b.x} ${b.y}l${8 * s} -4v8Z`; }
      }
      if (q.f === 'atr') q.seg = segmente(p); else q.d = traseu(p);
    }
    return { R, M, loc, H: y, W, cw };
  }
  /* Segmentele care se suprapun au liniuțele în aceleași locuri, deci rămân vizibil întrerupte */
  function segmente(p) {
    const r = [];
    for (let i = 1; i < p.length; i++) {
      const [a, b] = [p[i - 1], p[i]].map(q => q.map(n => +n.toFixed(1))), oriz = a[1] === b[1], [u, v] = a[oriz ? 0 : 1] <= b[oriz ? 0 : 1] ? [a, b] : [b, a];
      if (u[0] !== v[0] || u[1] !== v[1]) r.push({ d: `M${u[0]} ${u[1]}L${v[0]} ${v[1]}`, o: u[oriz ? 0 : 1] });
    }
    return r;
  }
  function traseu(p) {
    p = p.filter((q, i) => !i || Math.hypot(q[0] - p[i - 1][0], q[1] - p[i - 1][1]) > .01);
    let d = `M${p[0].map(n => n.toFixed(1)).join(' ')}`;
    for (let i = 1; i < p.length; i++) {
      const [x, y] = p[i], a = p[i - 1], b = p[i + 1];
      if (!b) { d += `L${x.toFixed(1)} ${y.toFixed(1)}`; break; }
      const l1 = Math.hypot(x - a[0], y - a[1]), l2 = Math.hypot(b[0] - x, b[1] - y), r = Math.min(5, l1 / 2, l2 / 2);
      d += `L${(x - (x - a[0]) / l1 * r).toFixed(1)} ${(y - (y - a[1]) / l1 * r).toFixed(1)}Q${x.toFixed(1)} ${y.toFixed(1)} ${(x + (b[0] - x) / l2 * r).toFixed(1)} ${(y + (b[1] - y) / l2 * r).toFixed(1)}`;
    }
    return d;
  }

  /* 3. Desenarea; casetele și actorii își păstrează elementul, ca să se poată deplasa */
  const defs = el('defs', {}, el('clipPath', { id: 'cerc' }, el('circle', { cx: 21, cy: 19, r: 14.5 })));
  const gC = el('g'), gM = el('g', { class: 'muchii', 'aria-hidden': 'true' }), gK = el('g'), gA = el('g'); svg.append(defs, gC, gM, gK, gA);
  const viu = new Map();
  function element(k, parinte, x, y, clasa) {
    let n = viu.get(k); const nou = !n;
    if (nou) { n = el('g', { class: 'mv nou ' + clasa }); viu.set(k, n); parinte.append(n); n.style.transition = 'none'; }
    n.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`;
    if (nou) { n.getBoundingClientRect(); n.style.transition = ''; n.classList.remove('nou'); }
    n._viu = true; return n;
  }
  const buton = (n, cheie, eticheta, tab) => {
    n.setAttribute('role', 'button'); n.setAttribute('tabindex', tab ? 0 : -1); n.setAttribute('aria-label', eticheta); n.dataset.cheie = cheie; return n;
  };
  function chip(z, w) {
    const a = D.act[z.a], max = w - 46, f = document.createDocumentFragment();
    f.append(el('rect', { class: 'hit', x: 3, y: 1, width: Math.max(10, w - 6), height: 37, rx: 3 }), el('circle', { class: 'ce', cx: 21, cy: 19, r: 14.5 }));
    if (a.f) f.append(el('image', { href: a.f, x: 6.5, y: 4.5, width: 29, height: 36.25, preserveAspectRatio: 'xMidYMin slice', 'clip-path': 'url(#cerc)' }), el('circle', { class: 'inel', cx: 21, cy: 19, r: 14.5 }));
    else f.append(el('text', { class: 'in', x: 21, y: 22.8 }, a.i));
    f.append(el('text', { class: 'nm', x: 42, y: 17 }, incape(a.n, F.nm, max)), el('text', { class: 'rl', x: 42, y: 30.5 }, incape([z.r, ...(D.scurt[z.r] || [])], F.rl, max)), el('title', {}, `${a.n[0]}: ${z.r}`));
    return f;
  }
  function deseneaza() {
    const W = Math.floor(svg.parentElement.clientWidth); if (W < 200) return;
    const L = calcul(W); viu.forEach(n => { n._viu = false; });
    svg.setAttribute('viewBox', `0 0 ${W} ${Math.ceil(L.H)}`); svg.setAttribute('height', Math.ceil(L.H));
    /* cadrele de grup */
    gC.replaceChildren(); const cad = {};
    L.R.forEach(r => { if (r.cadru) { const c = cad[r.cadru] ||= { y: r.y, t: r }; c.b = r.y + r.h; } });
    for (const k in cad) gC.append(el('rect', { class: 'cadru', x: 0, y: cad[k].y, width: W, height: cad[k].b - cad[k].y + 7, rx: 3 }));
    /* casetele */
    L.R.forEach(r => {
      if (r.titlu) { const n = element('h:' + r.cadru, gK, 0, r.y, ''); n.replaceChildren(...r.linii.map((t, i) => el('text', { class: 'ti halo', x: r.x, y: 19 + i * 15 }, t))); return; }
      r.c.forEach(c => {
        if (c.tip === 'liber') return;
        const n = element(c.k, gK, c.x, c.y, ''); n.replaceChildren();
        const b = buton(el('g'), 'structura-' + c.id, (c.tip === 'tinta' ? c.n : D.inst[c.id].n) + (c.nota ? ', ' + c.nota : '') + '; deschide fișa', true);
        n.append(el('rect', { class: 'fund' + (c.st ? ' st' : ''), width: c.w, height: c.h, rx: 3 }));
        b.append(el('rect', { class: 'hit', x: 2, y: 2, width: c.w - 4, height: (c.tip === 'tinta' ? c.h : c.cap) - 4, rx: 2 }));
        c.tl.forEach((t, i) => b.append(el('text', { class: 'ti', x: 9, y: 19 + i * 14.5 }, t)));
        (c.nl || []).forEach((t, i) => b.append(el('text', { class: 'no', x: 9, y: 18.5 + c.tl.length * 14.5 + i * 13.5 }, t)));
        if (c.tip === 'tinta') b.append(el('text', { class: 'rl', x: 9, y: 18 + c.tl.length * 14.5 }, incape([c.nr === 1 ? 'despre un actor' : `despre ${c.nr} actori`, `${c.nr} actori`], F.rl, c.w - 18)));
        n.append(b);
        c.chips.forEach(z => { if (z.p) return; const q = buton(el('g', { class: 'fant t-' + D.act[z.a].c, transform: `translate(${(z.x - c.x).toFixed(1)} ${z.dy})` }), 'actor-' + z.a, `${D.act[z.a].n[0]}, ${z.r}, a doua funcție; deschide fișa`, false); q.append(chip(z, c.lc)); n.append(q); });
      });
    });
    for (const a in L.loc) {
      const { c, z } = L.loc[a], n = element('a:' + a, gA, z.x, z.y, 'actor-s t-' + D.act[a].c);
      buton(n, 'actor-' + a, `${D.act[a].n[0]}, ${z.r}; deschide fișa`, true); n.replaceChildren(chip(z, c.lc));
    }
    viu.forEach((n, k) => { if (!n._viu) { n.remove(); viu.delete(k); } });
    /* muchiile */
    gM.replaceChildren(...L.M.map(q => {
      const n = el('g'); n._q = q;
      if (q.seg) n.append(...q.seg.map(x => el('path', { class: 'mu atr', d: x.d, 'stroke-dashoffset': x.o })));
      else n.append(el('path', { class: 'mu ' + q.f + (q.fc ? ' fc' : '') + (q.nou ? ' recent' : ''), d: q.d }));
      if (q.nod) n.append(el('circle', { class: 'nod', cx: q.nod[0], cy: q.nod[1], r: 2.8 }));
      if (q.vf) n.append(el('path', { class: 'vf', d: q.vf }));
      return n;
    }));
    marcheaza();
  }
  function marcheaza() {
    const id = S.ales && S.ales.replace(/^(actor|structura)-/, '');
    let atinse = 0; gM.childNodes.forEach(n => { n._on = id && (n._q.a === id || n._q.b === id); atinse += n._on ? 1 : 0; });
    gM.childNodes.forEach(n => n.setAttribute('class', atinse ? (n._on ? 'aprins' : 'stins') : ''));
    [...gM.childNodes].filter(n => n._on).forEach(n => gM.append(n));
    svg.querySelectorAll('[data-cheie]').forEach(n => { const da = n.dataset.cheie === S.ales; n.classList.toggle('ales', da); n.setAttribute('aria-pressed', da); });
  }

  /* 4. Panoul: copia fișei din listă */
  let ultim = null;
  function deschide(cheie, tastatura) {
    const src = $(cheie); if (!src) return;
    S.ales = cheie; const f = src.querySelector('.fisa').cloneNode(true); f.querySelectorAll('[id]').forEach(x => x.removeAttribute('id')); f.querySelectorAll('img').forEach(x => x.removeAttribute('loading'));
    const h = document.createElement('h3'); h.className = 'serif'; h.tabIndex = -1; h.textContent = src.querySelector('summary strong').textContent;
    const b = document.createElement('div'); b.className = 'panou-b';
    const b1 = document.createElement('button'); b1.type = 'button'; b1.textContent = 'Înapoi la schemă'; b1.onclick = () => { const n = ultim && ultim.isConnected ? ultim : svg; n.focus({ preventScroll: true }); n.scrollIntoView({ block: 'center', behavior: calm.matches ? 'auto' : 'smooth' }); };
    const b2 = document.createElement('button'); b2.type = 'button'; b2.textContent = 'Închide fișa'; b2.onclick = () => { S.ales = null; pf.hidden = true; pf.replaceChildren(); gol.hidden = false; panou.scrollTop = 0; marcheaza(); b1.onclick(); };
    b.append(b1, b2); pf.replaceChildren(h, b, f); gol.hidden = true; pf.hidden = false; panou.scrollTop = 0; marcheaza();
    const ingust = getComputedStyle(panou).position === 'static';
    if (tastatura || ingust) h.focus({ preventScroll: true });
    if (ingust) panou.scrollIntoView({ block: 'start', behavior: calm.matches ? 'auto' : 'smooth' });
  }
  svg.addEventListener('click', e => { const n = e.target.closest('[data-cheie]'); if (n) { ultim = n; deschide(n.dataset.cheie, false); } });
  svg.addEventListener('keydown', e => { const n = e.target.closest('[data-cheie]'); if (n && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); ultim = n; deschide(n.dataset.cheie, true); } });
  panou.addEventListener('click', e => { const a = e.target.closest('[data-deschide]'); if (a) { e.preventDefault(); deschide(a.dataset.deschide, true); } });
  const dinAdresa = () => { const d = location.hash && $(decodeURIComponent(location.hash.slice(1))); if (d && d.tagName === 'DETAILS') { d.open = true; d.scrollIntoView(); } };
  addEventListener('hashchange', dinAdresa); dinAdresa();

  /* 5. Comenzile */
  function anunta() {
    const t = id => D.inst[id].m[S.m].mem.filter(z => z.c).map(z => D.act[z.a].n[0]).join(', ') || 'fără titular în tabel';
    $('anunt').textContent = `${D.mom[S.m]}. Ministerul Apărării: ${t('mapn')}. Marele Stat Major: ${t('mstm')}. Ministerul de Interne: ${t('mi')}.`;
    document.querySelectorAll('.titulari [data-m]').forEach(x => x.classList.toggle('acum', +x.dataset.m === S.m));
  }
  $('comenzi').addEventListener('change', e => {
    if (e.target.name === 'moment') { S.m = +e.target.value; anunta(); }
    else { S.strat[e.target.value] = e.target.checked; document.querySelectorAll('[data-strat]').forEach(p => { p.hidden = !S.strat[p.dataset.strat]; }); }
    deseneaza();
  });
  /* browserul poate păstra alegerile la reîncărcare */
  S.m = +document.querySelector('[name=moment]:checked').value;
  document.querySelectorAll('[name=strat]').forEach(x => { S.strat[x.value] = x.checked; });
  document.querySelectorAll('[data-strat]').forEach(p => { p.hidden = !S.strat[p.dataset.strat]; });
  anunta(); deseneaza();
  let lw = innerWidth, t; addEventListener('resize', () => { if (innerWidth === lw) return; lw = innerWidth; clearTimeout(t); t = setTimeout(deseneaza, 120); });
  if (document.fonts) document.fonts.ready.then(deseneaza);
})();
"""

# ---------- pagina ----------
model = (RAD / "bucuresti.html").read_text(encoding="utf8")
nav = re.search(r'<nav class="topbar".*?</nav>', model, re.S)[0]
nav = nav.replace(' class="active" aria-current="page"', "")
nav = nav.replace(
    '<a href="actori.html">', '<a href="actori.html" class="active" aria-current="page">'
)
assert "actori.html" in nav
footer = re.search(r"<footer>.*?</footer>", model, re.S)[0]
fonturi = re.search(
    r'<link rel="preconnect".*?<link rel="stylesheet" href="assets/site.css"/>', model, re.S
)[0]
versiune = re.search(r"Working Paper v[\d.]+", model)[0]

lista = "".join(
    f'<section class="tabara" aria-labelledby="tab-{k}"><h3 id="tab-{k}"><span class="pct t-{k}"></span>{e(n)} <small>{e(d)}</small></h3>'
    + "".join(actor_html(i) for i in ACT if ACT[i]["tabara_22dec"] == k)
    + "</section>"
    for k, n, d in TABERE
)
struct = "".join(structura(i) for i in INS if INS[i]["tip"] == "institutie")
tinte = "".join(structura(i) for i in INS if INS[i]["tip"] == "tinta_atribuire")


def insiruire(L):
    return ", ".join(L[:-1]) + " și " + L[-1] if len(L) > 1 else "".join(L)


_r = [ACT[i]["nume"] for i in ACT if i in FARA_ACORD]
_n = [
    ACT[i]["nume"] for i in ACT if i not in FOTO and i not in FARA_ACORD and i not in NECONFIRMATE
]
_c = [ACT[i]["nume"] for i in ACT if i in NECONFIRMATE]
fara_foto = (
    (
        f"Pentru {e(insiruire(_r))} se afișează inițialele, deoarece titularii drepturilor nu au permis reproducerea fotografiilor găsite. "
        if _r
        else ""
    )
    + (
        f"Pentru {e(insiruire(_c))} se afișează inițialele, deoarece sursa fotografiei găsite nu arată cu certitudine cine este în imagine. "
        if _c
        else ""
    )
    + (
        f"Pentru {e(insiruire(_n))} nu a fost găsită nicio imagine publică însoțită de nume."
        if _n
        else ""
    )
)
credite = "".join(
    f"<li><strong>{e(ACT[i]['nume'])}.</strong> {credit(i)}</li>" for i in ACT if i in FOTO
)
legenda = "".join(f'<li><span class="pct t-{k}"></span>{e(n)}</li>' for k, n, _ in TABERE)
descriere = f"Funcțiile, subordonările, afilierile atribuite și conflictele a {len(ACT)} de actori ai Revoluției din decembrie 1989, la patru momente, cu sursa și baza fiecărei relații și, unde a fost găsită, cu contraproba."

html = f'''<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Actorii și relațiile dintre ei · {versiune}</title>
<meta name="description" content="{e(descriere)}"/>
{'<meta name="robots" content="noindex"/>' if CIORNA else ""}
<meta name="author" content="Decembrie 1989 · Open Data"/>
{fonturi}
<style>
{css}</style>
</head>
<body>
<div id="progress-bar"></div>

{nav}

<main id="main">
<header class="page-hero ox">
  <div class="page-hero-inner">
    <div class="breadcrumb"><a href="index.html">Atlas Decembrie 1989</a><span>/</span><span>Actorii{" · ciornă nepublicată" if CIORNA else ""}</span></div>
    <h1 class="serif">Actorii și relațiile dintre ei</h1>
    <p class="page-lead">
      Schema prezintă conducerea și subordonarea instituțiilor statului la patru momente din decembrie 1989. Separat, sunt afișate, la cerere, afilierile pe care martori, procurori sau autori de opinii le-au atribuit unora dintre cei {len(ACT)} de actori ({len({r["actor_id"] for r in REL if r["tip"] == "atribuire"})} au cel puțin o atribuire) și conflictele consemnate între actori. Cele trei categorii de relații au valori probatorii diferite și sunt prezentate distinct.
    </p>
    <div class="hip-tldr" style="max-width:none;">
      <span class="hip-tldr-head">Valoarea probatorie a atribuirilor</span>
      <p>O afiliere atribuită nu este un fapt stabilit. Pentru fiecare sunt indicate autorul afirmației, anul, temeiul și, dacă există, contraproba. Din cele {cate(CT["atribuire"], "", "atribuiri")} afișate, una singură invocă un document identificat, anterior datei de 22 decembrie 1989: angajamentul de colaborare cu Securitatea din 1953, despre care rechizitoriul din 2019 arată că a fost semnat de Victor Atanasie Stănculescu și că este atașat dosarului, fără să îl reproducă. Persoanele inculpate beneficiază de prezumția de nevinovăție.</p>
    </div>
    <div class="jump-pills">
      <a class="jump-pill" href="#schema">Schema</a>
      <a class="jump-pill" href="#lista">Lista actorilor</a>
      <a class="jump-pill" href="#structuri">Instituțiile</a>
      <a class="jump-pill" href="#metoda">Metoda și limitele</a>
    </div>
  </div>
</header>

<section id="schema" class="band">
  <div class="band-header">
    <div><div class="kicker">Funcții · atribuiri · conflicte</div><h2 class="serif">Schema la patru momente</h2></div>
    <a class="band-link" href="#lista">Aceleași date, ca listă &#8595;</a>
  </div>
  <noscript><p class="avert">Schema necesită JavaScript. Informațiile ei se află integral în <a href="#lista">lista actorilor</a> și în <a href="#structuri">lista instituțiilor</a>, accesibile fără JavaScript.</p></noscript>
  <div class="comenzi" id="comenzi">
    <fieldset class="momente"><legend>Momentul</legend>
      {"".join(f'<label><input type="radio" name="moment" value="{m}"{" checked" if m == 0 else ""}/><span><b>{a}</b> {b}</span></label>' for m, (a, b) in enumerate(MOM_T))}
    </fieldset>
    <fieldset class="straturi"><legend>Straturile</legend>
      <label><input type="checkbox" name="strat" value="functii" checked/><svg width="30" height="10" aria-hidden="true"><path class="mu sub" d="M1 5H29"/></svg>Funcții și subordonări</label>
      <label><input type="checkbox" name="strat" value="atribuiri"/><svg width="30" height="10" aria-hidden="true"><path class="mu atr" d="M1 5H29"/></svg>Afilieri atribuite</label>
      <label><input type="checkbox" name="strat" value="conflicte"/><svg width="30" height="10" aria-hidden="true"><path class="mu con" d="M1 5H23"/><path class="vf" d="M22 1.5L29 5L22 8.5Z"/></svg>Conflicte</label>
    </fieldset>
  </div>
  <ul class="legenda" aria-label="Poziția la 22 decembrie, ora 22"><li class="lg-t">Culoarea: poziția codificată la 22 decembrie, ora 22</li>{legenda}</ul>
  <div class="scena">
    <div class="graf">
      <svg id="graf" role="group" aria-label="Schema instituțiilor și a actorilor"></svg>
      <p class="sr" id="anunt" aria-live="polite"></p>
      <div class="note-graf">
        <p>Linia continuă leagă o structură de cea căreia îi este subordonată; punctul marchează structura subordonată. Linia punctată arată o subordonare fără citat explicit în corpus. Cercul întrerupt marchează a doua funcție a unei persoane care apare și în altă structură.</p>
        <p data-strat="atribuiri" hidden>Liniile întrerupte reprezintă afirmații atribuite unui autor, nu legături dovedite. Ele nu depind de momentul ales, iar grosimea lor nu indică tăria probei. Autorul și temeiul fiecărei afirmații sunt indicate în fișa actorului.</p>
        <p data-strat="conflicte" hidden>Săgeata pornește de la cel care acționează sau reproșează. Sunt afișate conflictele începute până la momentul selectat; cele ulterioare momentului precedent sunt trasate cu o linie mai groasă. Un conflict din 7 ianuarie 1990 apare numai în fișe.</p>
      </div>
    </div>
    <aside class="panou" id="panou" aria-label="Fișa elementului ales">
      <div id="panou-gol"><h3 class="serif">Fișa actorului sau a instituției</h3><p>Fișa se deschide prin selectarea unui element al schemei și cuprinde funcția din 1989, biografia, situația judiciară și toate relațiile afișate, fiecare cu sursa, citatul și, unde a fost găsită, contraproba.</p>{tab_tit}<p class="mic">La Securitate, Iulian Vlad este trecut ca titular prin deducție: nu este cunoscut un act prin care să fi fost înlocuit până la 31 decembrie; după un martor, Gheorghe Logofătu a preluat conducerea unităților după 22 decembrie. După Comisia senatorială, din 24 decembrie Ștefan Gușă nu și-a mai exercitat de fapt funcția. Data numirii lui Nicolae Militaru diferă de la o sursă la alta.</p></div>
      <div id="panou-fisa" hidden></div>
    </aside>
  </div>
</section>

<section id="lista" class="band alt">
  <div class="band-header"><div><div class="kicker">{len(ACT)} de actori</div><h2 class="serif">Lista actorilor</h2></div></div>
  <p class="intro">Lista conține aceleași informații ca schema și poate fi parcursă din tastatură. Gruparea urmează poziția instituțională de la 22 decembrie 1989, ora 22, nu opiniile sau loialitatea persoanelor.</p>
  {lista}
</section>

<section id="structuri" class="band">
  <div class="band-header"><div><div class="kicker">Instituții și ținte ale atribuirilor</div><h2 class="serif">Instituțiile la cele patru momente</h2></div></div>
  {struct}
  <h3 class="sub-h serif">Țintele atribuirilor</h3>
  {tinte}
</section>

<section id="metoda" class="band alt">
  <div class="band-header"><div><div class="kicker">Metodă și limite</div><h2 class="serif">Sursele relațiilor și limitele schemei</h2></div></div>
  <div class="met-g">
    <div>
      <p>Relațiile provin din corpusul studiului: rechizitoriile din 2019 și din 2022, Raportul Comisiei senatoriale și opiniile separate, Monitorul Oficial, decretele CFSN și stenogramele din 17 și 22 decembrie 1989. Presa și Wikipedia sunt folosite numai pentru biografii și pentru situația judiciară. Fiecare citat a fost căutat în text, la locul indicat.</p>
      <p>Pagina afișează <strong>{cate(len(REL), "relație", "relații")}</strong>: {cate(CT["functie"], "", "funcții și subordonări")}, {cate(CT["atribuire"], "", "atribuiri")} și {cate(CT["conflict"], "", "conflicte")}. {at_k} dintre atribuiri au o contraprobă, iar {at_dep} repetă altă afirmație sau se sprijină pe ea. Nu sunt afișate atribuirile care privesc o persoană în viață, ori fără dată cunoscută a decesului, și care au o singură sursă, fără document.</p>
      <p>Au fost incluse persoane publice numite în corpus, cu funcție de decizie între 17 și 30 decembrie 1989 sau indicate de cel puțin trei persoane ca participante la grupul format înainte de 1989. Lista nu este exhaustivă: prim-ministrul Constantin Dăscălescu și generalul în rezervă numit la 22 decembrie comandant militar al Televiziunii nu au fișă. Al doilea este desemnat prin funcție, deoarece nu conducea o instituție centrală. Martorii apar cu inițiale și calitate, ca în rechizitoriu; în citate, numele persoanelor fără fișă sunt înlocuite cu o descriere între paranteze drepte, iar omisiunile sunt marcate cu […].</p>
    </div>
    <div>{tab_met}</div>
  </div>
  <h3 class="sub-h serif">Limitele schemei</h3>
  <ul class="limite">
    <li>O legătură atribuită nu este dovedită. Schema arată numai că legătura a fost afirmată de autorul indicat în fișă.</li>
    <li>Lipsa unei legături nu înseamnă că ea nu a existat, ci că sursele folosite nu o afirmă sau că nu îndeplinește regula de afișare.</li>
    <li>Numărul afirmațiilor nu măsoară tăria probei. Mai mulți martori au lucrat în aceleași servicii și au declarat după 23–29 de ani.</li>
    <li>Cele patru momente nu redau schimbările dintre ele, iar unele date diferă de la o sursă la alta; diferențele sunt consemnate în fișe.</li>
    <li>Subordonarea formală nu arată cine a hotărât de fapt și nici dacă un ordin a fost executat.</li>
  </ul>
  <details class="actor cred"><summary><span class="ac-n"><strong>Creditele fotografiilor</strong></span><span class="ac-r">{cate(len(FOTO), "fotografie", "fotografii")}</span></summary><div class="fisa"><p class="mic">Toate imaginile au fost decupate și redimensionate; fețele nu au fost modificate. {cate(sum("drepturi" not in p for p in FOTO.values()), "imagine are", "imagini au")} licență liberă sau se află în domeniul public. Celelalte {sum("drepturi" in p for p in FOTO.values())} nu intră sub licența CC BY 4.0: {cate(sum(p.get("drepturi") == DREPTURI["sursa"] for p in FOTO.values()), "provine", "provin")} din surse care permit reproducerea cu menționarea lor, iar {sum(p.get("drepturi") == DREPTURI["rezervate"] for p in FOTO.values())} au drepturi rezervate și se retrag la cererea titularului, la adresa decembrie1989.open@gmail.com. Nimeni nu a fost identificat după chip, ci numai după textul care însoțește imaginea (legendă, titlu, descrierea, numele ori metadatele fișierului, nume scris pe imagine) sau după prezentarea verbală{"; unde identificarea este doar probabilă, creditul o spune" if any("probabilă" in p.get("ident", "") for p in FOTO.values()) else ""}. {fara_foto}</p><ul class="mic">{credite}</ul></div></details>
</section>
</main>

{navigare.pager("actori.html")}

{footer}

<script src="assets/site.js"></script>
<script type="application/json" id="date-actori">{json.dumps(DATE_JS, ensure_ascii=False, separators=(",", ":")).replace("</", "<" + chr(92) + "/")}</script>
<script>
{js}</script>
</body>
</html>
'''

# ---------- verificarea regulii de afișare ----------
ascunse = [r for r in TOATE if r["afisare"] != "da"]
per = {(r["actor_id"], r["tinta_id"]) for r in REL if r["tip"] == "atribuire"}
for r in ascunse:
    assert (r["actor_id"], r["tinta_id"]) not in {(x["a"], x["t"]) for x in ATR} or (
        r["actor_id"],
        r["tinta_id"],
    ) in per
    fel = [x for x in REL if x["citat"] == r["citat"] or x["relatie"] == r["relatie"]]
    for camp in ("citat", "relatie", "nota", "contraproba"):
        t = r[camp]
        if t and not any(x[camp] == t for x in REL):
            assert e(t) not in html, ("relație neafișabilă în pagină", camp)
    sect = html.split(f'id="actor-{r["actor_id"]}"')[1].split('<details class="actor"')[0]
    assert e(r["citat"][:60]) not in sect
assert not re.search(r"\br\d{3}\b", html), "identificator de relație în pagină"
(RAD / "actori.html").write_text(html, encoding="utf8")
print(
    f"actori.html: {len(html.encode()) // 1024} KB; actori {len(ACT)}; relații afișate {len(REL)} {dict(CT)}; fotografii {len(FOTO)}"
)
print("Baze:", dict(CB))
print("Citate cu nume înlocuite:", "; ".join(sorted({f"{a} ({b})" for a, b in SCHIMBATE})))
if "--momente" in sys.argv:
    for m in range(4):
        print("\n" + CHEI[m])
        print("  fără funcție:", ", ".join(AFARA[m]))
        for i, x in S_INST.items():
            if x["m"][m]["v"]:
                print(
                    f"  {i} [{x['m'][m]['st']}] sub {[(z['la'], z['c']) for z in x['m'][m]['sub']]}:",
                    "; ".join(
                        ("" if z["p"] else "~") + z["a"] + " = " + z["r"] for z in x["m"][m]["mem"]
                    ),
                )
print("Nepotriviri între relatii.csv și actori.json:", "; ".join(ABATERI) or "niciuna")
