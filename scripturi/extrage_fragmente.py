#!/usr/bin/env python3
"""Extrage cele 229 de fragmente ale experimentelor E1-E4 din pachetele mascate și reface loturile trimise modelelor,
după date/protocol_experimente_v4.md. Determinist, seed = 42. Nu apelează niciun model. Numai biblioteca standard.

  python3 -B scripturi/extrage_fragmente.py                verifică: pachetele față de texte/ și fragmentele publicate față de extragere
  python3 -B scripturi/extrage_fragmente.py --iesire DIR   scrie în DIR fragmentele, tabelul agregat, cheia loturilor și loturile
  python3 -B scripturi/extrage_fragmente.py --date         arată paragrafele de la limita zilei de 22 decembrie, ora 12:06

Pachetele (texte_mascate/pachete/) au fost mascate semiautomat, înaintea acestui program. Cheia înlocuirilor conține nume de persoane
și nu este publicată; mascarea se verifică prin comparația fiecărui paragraf cu rândul din texte/ indicat în pachete.csv.

REGULA DATEI (propoziție cu propoziție, în ordinea textului)
 Verificată la 27.12.2026 pe începutul celor circa 240 de paragrafe afișate de --date; D5, D7, D8 și D9 au fost adăugate după această lectură,
 numai pe temeiul textului, înaintea extragerii finale. Regulile T1-T5 (termeni) și F1-F2 (curățare) sunt explicate în cod.
 D1. Fiecare propoziție are starea «înainte», «după» sau «nedeterminat» față de 22 decembrie 1989, ora 12:06.
     Propoziția și paragraful fără dată moștenesc starea ultimei propoziții precedente.
 D2. Ziua: cel mult 21 decembrie -> înainte; cel puțin 23 decembrie sau ianuarie -> după. «21 spre 22» -> înainte;
     «22 spre 23» și intervalele care încep la 22 și se încheie mai târziu -> după. Un interval care începe înainte
     de 22 și se încheie la 22 sau mai târziu («16-22», «16-31») -> nedeterminat. «Până în ziua de 22» -> înainte.
 D3. Ziua de 22: hotărăște ora (de la 12:06 -> după). Fără oră, hotărăsc numai cuvintele propoziției: dimineața -> înainte;
     după-amiaza, seara, fuga sau victoria deja petrecute, noile organe ale puterii, teroriști -> după; «începând cu 22»
     și «după 22», fără oră și fără «dimineața», descriu o stare care continuă -> după.
     Fără oră și fără asemenea cuvinte -> nedeterminat.
 D4. După o oră de după 12:06 din 22 decembrie, o oră mai mică, fără dată nouă, aparține zilei următoare -> după.
 D5. «A doua zi», «ziua următoare», «zilele următoare», la începutul propoziției, mută data cu o zi.
 D6. Un paragraf de cel mult 120 de cuvinte intră numai dacă propoziția cu primul termen este «după» și nicio propoziție nu este
     «înainte». Dintr-un paragraf mai lung se ia prima propoziție cu termen aflată «după» și vecinele ei, fără cele «înainte».
 D7. O dată de după 22 decembrie, singură între un paragraf anterior și unul următor datate cel mult 21 decembrie, este
     socotită greșeală de tipar a sursei -> nedeterminat.
 D9. Titlurile (cel mult 20 de cuvinte, fără punctuație finală) nu sunt fragmente.
 D8. Dacă propoziția a devenit «după» numai printr-o oră fără dată, iar următoarea dată explicită este tot 22 decembrie, cu o oră
     de dinainte de 12:06 ori fără oră sau alt indiciu, ordinea cronologică este îndoielnică -> nedeterminat până la acea dată.
"""

import csv, difflib, os, re, sys, random, shutil, unicodedata, collections

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
TM = REPO + "texte_mascate/"
SEED, PLAFON, MAXC, LOT, INDIVIDUALE = 42, 8, 120, 10, 40
rd = lambda f: list(csv.DictReader(open(f, encoding="utf8")))

# ---------- orașele ----------
MARE = ["Sibiu", "Brașov", "Brăila", "Craiova", "Constanța", "Arad"]
MIC = [
    "Alba Iulia",
    "Târgu-Mureș",
    "Târgoviște",
    "Cluj-Napoca",
    "Lugoj",
    "Caransebeș",
    "Galați",
    "Ploiești",
]
MIJLOC = ["Turda", "Reșița", "Buzău", "Hunedoara"]
FICTIV = "Dorvești"
SRI = {"Galați", "Ploiești"}  # notele SRI: fragmentele acestea nu pleacă la Gemini
nume_oras = lambda s: "Ploiești" if s.startswith("Prahova") else s

# ---------- termenii (T = corecturi față de lista de pornire, cu motivul) ----------
# T1 «recomandat»: \b înaintea lui «comand». T2 «ordine» publică, «ordinea», «ordinii»: rămân numai formele lui «ordin»
#    și «ordine» după un verb sau un adjectiv care arată porunca. T3 «mi-a spus»: M.I. se caută numai cu majuscule.
# T4 «cadre» despre armată: cuvântul contează numai dacă propoziția nu vorbește despre militari, unități sau gărzi.
# T5 «armata, armatei, armate» (instituția) se exclud, ca în lista de pornire, inclusiv forma greșită «armatae».
C1 = re.compile(
    r"\b(?:de|re)?comand(?!o\b)(?<!recomand)|subordon|coordon|\bordin(?:ul|ului|ele|elor)?\b|(?:\bda|\bdat|primit|primi|transmis|emis|așteptăm|așteptarea|altor|unor|diferite|indicații și)(?: \w+)? ordine\b|conducer|colabor|cooper(?!ativ)",
    re.I,
)
C2 = re.compile(r"\barm(?!at(?:[aăe]i?|ae|ei|ele|elor)?\b)|\bmuni[tț]i|\bpistol", re.I)
C3 = re.compile(
    r"(?i:securi)|\bM\. ?I\b|\bM\.?I\.(?! ?[A-Z]\w)|\bM I\.|(?i:inspectorat)|\bD\.? ?S\.? ?S\b"
)
CADRE = re.compile(r"\bcadre(?:le|lor)?\b", re.I)
ARMATA = re.compile(
    r"milita[rn]|M\. ?Ap|\barmat[aăe]|batalion|companie|pluton|g[ăa]rzi|\bG\. ?P\b|lupt[ăa]tor|subunit|\[UNIT|garnizoan|\bcadre(?:le|lor)? (?:de comandă|cu munci)",
    re.I,
)


def termen(cond, prop):
    if cond == "C1":
        return bool(C1.search(prop))
    if cond == "C2":
        return bool(C2.search(prop))
    return bool(C3.search(prop)) or bool(CADRE.search(prop)) and not ARMATA.search(prop)


# ---------- propozițiile ----------
ABREV = {
    "lt",
    "col",
    "mr",
    "gl",
    "gen",
    "cpt",
    "cap",
    "slt",
    "plt",
    "maj",
    "adj",
    "nr",
    "dr",
    "ing",
    "art",
    "av",
    "jr",
    "prof",
    "ec",
    "str",
    "bd",
    "et",
    "ap",
    "cca",
    "cal",
    "mm",
    "etc",
    "serg",
    "sg",
    "sold",
    "tov",
    "of",
    "pct",
    "lit",
    "alin",
    "pag",
    "cdor",
    "amiral",
    "sublt",
    "int",
    "ex",
    "loc",
    "jud",
    "mun",
    "com",
}


def propozitii(t):
    r = []
    a = 0
    for m in re.finditer(r'[.!?…;:]+["”»)]*\s+(?=[A-ZĂÂÎȘȚŞŢ„"«\[(–-])', t):
        cuv = re.search(r'([\w.]+)[.!?…;:]+["”»)]*\s+$', t[a : m.end()])
        u = (cuv.group(1).split(".")[-1] if cuv else "").lower()
        if t[m.start()] == "." and (u in ABREV or len(u) <= 1 and not u.isdigit()):
            continue
        if t[m.start()] in ":" and m.end() - a < 25:
            continue
        r.append(t[a : m.end()])
        a = m.end()
    if t[a:].strip():
        r.append(t[a:])
    return r


# ---------- datele ----------
ZI = re.compile(
    r"(?P<pana>p[âa]n[ăa] (?:la|[îi]n)(?: data de| ziua de| ziua| (?:diminea[țt]a|dup[ăa][ -]?amiaza|seara|noaptea)(?: zilei)?(?: de)?)?\s+)?\b(?P<a>\d{1,2})(?:(?P<leg>\s*(?:/|[-–]|și|spre)\s*-?)(?P<b>\d{1,2}))?\s+(?P<l>decembrie|ianuarie)\b|(?P<pana2>p[âa]n[ăa] (?:la|[îi]n)(?: data de| ziua de| (?:diminea[țt]a|dup[ăa][ -]?amiaza|seara|noaptea)(?: zilei)?(?: de)?)?\s+)?\b(?P<c>\d{1,2})\.\s?(?P<l2>12|XII|01|I)\.(?:\s?(?:19)?(?:89|90))?",
    re.I,
)
_nr = r"\d{1,2}[.,:]\d\d|\d{3,4}|\d{1,2}"
ORA = re.compile(r"\b(?:orel[eo]r?|or[ăa]|orei)\s+(?:de\s+)?(?P<h>" + _nr + r")(?![\d])", re.I)
URM = re.compile(
    r"^\W*(?:[îi]n |din )?(?:a doua zi|ziua următoare|zilele următoare|dimineața următoare)\b", re.I
)
C_DUPA = re.compile(
    r"dup[ăa][ -]?ami[ae]z|\b(?:seara|serii)\b(?! (?:zilei )?(?:precedent|anterioar))|dup[ăa] fuga|dup[ăa] victoria|victoria revoluției|dup[ăa] plecarea cuplului|(?<!anti)(?<!anti-)teroris|F\. ?S\. ?N|C\. ?F\. ?S\. ?N|C\. ?P\. ?S\. ?N|Frontul(?:ui)? Salv|noii puteri|noua putere|puterii nou|noile organe|noilor organe|noul(?:ui)? organ",
    re.I,
)
C_INAINTE = re.compile(r"\bdimine(?:a?[țt])|\bzori(?:i|le|lor)?\b", re.I)
C_INCEP = re.compile(r"(?:[îi]ncep[âa]nd (?:cu|din)|dup[ăa]) (?:data de |ziua de )?22[ .]", re.I)


def ora(h):
    h = h.replace(",", ".").replace(":", ".")
    if "." in h:
        a, b = h.split(".")
        return int(a) * 60 + int(b)
    if len(h) >= 3:
        return int(h[:-2]) * 60 + int(h[-2:])
    return int(h) * 60


LIMITA = 12 * 60 + 6
I, D, N = "înainte", "după", "nedeterminat"


def stari(paragrafe):
    """paragrafe = [text]; întoarce pentru fiecare lista [(propoziție, stare)]."""
    zi, st, ult = 0, I, None
    R = []
    J = []  # J: (paragraf, propoziție, felul datei, starea)
    for ip, t in enumerate(paragrafe):
        L = []
        for p in propozitii(t):
            # ora urmată de data ei în paranteză («orele 2400 (22 decembrie)») se citește după dată
            pz = lambda m: (
                z.start() + 1
                if (z := ZI.search(p, m.end()))
                and re.fullmatch(r"[\d\s,.–-]*\((?:ziua de )?", p[m.end() : z.start()])
                else m.start()
            )
            ev = sorted(
                [(m.start(), "zi", m) for m in ZI.finditer(p)]
                + [(pz(m), "ora", m) for m in ORA.finditer(p)]
                + [(m.start(), "urm", m) for m in URM.finditer(p)],
                key=lambda x: x[0],
            )
            vazute = set()
            pana = False
            st0 = st
            expl = False
            for _, k, m in ev:
                if k == "zi":
                    expl = True
                    ian = (m["l"] or m["l2"] or "").lower() in ("ianuarie", "01", "i")
                    a = int(m["a"] or m["c"])
                    b = int(m["b"] or a)
                    pana = bool(m["pana"] or m["pana2"])
                    if (m["l2"] or "") == "I" and not ian:
                        continue
                    ult = None
                    if ian:
                        zi, st = 99, D
                    elif pana and a <= 22:
                        zi, st = 22, I
                    elif b <= 21:
                        zi, st = b, I
                    elif a >= 23 or a == 22 and b > 22:
                        zi, st = max(a, b), D
                    elif (
                        a < 22
                        and b == 22
                        and (
                            m["leg"].strip() in ("spre", "/")
                            or re.search(r"noaptea (?:de )?$", p[: m.start()], re.I)
                        )
                    ):
                        zi, st = 22, I
                    elif a < 22:
                        zi, st = 0, N
                    else:
                        zi, st = 22, N
                elif k == "urm":
                    if zi == 22:
                        zi, st = 23, D
                    elif 0 < zi < 21:
                        zi += 1
                    elif zi == 21:
                        zi, st, ult = 22, N, None
                elif zi == 22 and not pana:
                    h = ora(m["h"])
                    if h >= 24 * 60 + 60:
                        continue
                    if h >= LIMITA:
                        st, ult = D, h
                    elif st == D and ult is not None:
                        zi = 23  # D4: a trecut miezul nopții
                    else:
                        st = I
                vazute.add(st)
            if zi == 22 and st == N:
                if C_DUPA.search(p):
                    st = D
                elif C_INAINTE.search(p):
                    st = I
                elif C_INCEP.search(p):
                    st = D
                vazute.discard(N)
                vazute.add(st)
            s = I if I in vazute and len(vazute) > 1 else st
            if expl:
                J.append((ip, len(L), zi if zi else 0, s))
            elif zi == 22 and st == D and st0 != D and not C_DUPA.search(p):
                J.append((ip, len(L), "ora", s))
            L.append((p, s))
        R.append(L)
    for k, (ip, q, z, s) in enumerate(J):
        urm = J[k + 1] if k + 1 < len(J) else None
        if z == "ora" and urm and urm[2] == 22 and urm[3] != D:  # D8
            for a in range(ip, urm[0] + 1):
                for b in range(len(R[a])):
                    if (ip, q) <= (a, b) < urm[:2]:
                        R[a][b] = (R[a][b][0], N)
        if (
            z != "ora"
            and z >= 23
            and 0 < k < len(J) - 1
            and J[k - 1][0] < ip < urm[0]
            and J[k - 1][2] != "ora"
            and 0 < J[k - 1][2] <= 21
            and urm[2] != "ora"
            and 0 < urm[2] <= 21
        ):  # D7
            for b in range(q, len(R[ip])):
                R[ip][b] = (R[ip][b][0], N)
    return R


# ---------- curățarea textului (F = regulile adăugate, cu motivul) ----------
ETICH = [
    (r"UNIT[A-ZĂȚ]+", "UNITATE"),
    (r"OFIȚER[A-Z]*", "OFIȚER"),
    (r"PERSOAN[A-ZĂ]+", "PERSOANĂ"),
    (r"LOCALIT[A-ZĂȚ]+", "LOCALITATE"),
    (r"ÎNTREPRINDER[A-Z]+", "ÎNTREPRINDERE"),
    (r"CLĂDIR[A-Z]+", "CLĂDIRE"),
    (r"STR[AĂ][A-ZĂ]+", "STRADĂ"),
    (r"PI[AE][A-ZȚĂ]+", "PIAȚĂ"),
    (r"LOC", "LOC"),
    (r"ALT ORAȘ", "ALT ORAȘ"),
    (r"CARTIER[A-Z]*", "CARTIER"),
    (r"INSTITUȚI[A-Z]+", "INSTITUȚIE"),
    (r"OFICIAL CENTRAL", "OFICIAL CENTRAL"),
    (r"REPER", "REPER"),
    (r"PUBLICAȚI[A-Z]+", "PUBLICAȚIE"),
    (r"ȘEFUL STATULUI", "ȘEFUL STATULUI"),
    (r"JUDEȚ[A-Z]*", "JUDEȚ"),
    (r"ORAȘ[A-Z]*", "ORAȘ"),
]
INTERV = (
    r"(?:\s*[-–]\s*(?:orele\s+)?(?:"
    + _nr
    + r")(?!\d|\.\s?(?:XII|12|01)\b|\s+(?:decembrie|ianuarie))|\s+(?:și|până la|la|respectiv)\s+(?:orele\s+)?(?:\d{4}|\d{1,2}[.,:]\d\d)(?!\d))?"
)
# F1. București și Timișoara rămăseseră în pachete ca repere naționale; protocolul cere 0 nume de orașe -> [ALT ORAȘ].
F1 = [
    (r"\bBucurești(?:ului|ul)?\b|\bTimișoar(?:a|ei|ă)\b", "[ALT ORAȘ]"),
    (r"\b(?:bucureșten|timișoren)\w*", "locuitorii din [ALT ORAȘ]"),
]
# F2. Cuvintele despre uciderea unor persoane (nu despre planuri sau clădiri) se scot: elementul din enumerare sau propoziția întreagă.
F2 = [
    (r", (\w+) sau lichidare fizică", r" sau \1"),
    (r'Dacă toată conducerea superioară va fi executată,[^.]*\.?[”"]?\.?', ""),
]


def curata(t):
    def e(m):
        x = re.sub(r"\s+(?:[A-Z]{1,3}|\d+)$", "", m.group(1))
        for p, n in ETICH:
            if re.fullmatch(p, x):
                return f"[{n}]"
        raise SystemExit(f"etichetă necunoscută: {m.group(0)}")

    t = re.sub(r"\[([A-ZĂÂÎȘȚ][^\]]*)\]", e, t)
    for a, b in F1 + F2:
        t = re.sub(a, b, t, flags=re.I)
    t = re.sub(
        r"(\b(?:orel[eo]r?|or[ăa]|orei))\s+(?:de\s+)?(?:" + _nr + r")(?!\d)" + INTERV,
        r"\1 [ORA]",
        t,
        flags=re.I,
    )
    return re.sub(r"\s+", " ", t).strip()


# ---------- extragerea ----------
nc = lambda s: len(s.split())


def fragment(L, cond):
    """L = [(propoziție, stare)] pentru un paragraf; întoarce textul sau None (regula D6)."""
    tot = "".join(p for p, _ in L).strip()
    if nc(tot) <= 20 and not re.search(r'[.;:!?…”")]$', tot):
        return None  # D9: titlu, nu relatare
    T = [i for i, (p, _) in enumerate(L) if termen(cond, p)]
    if not T:
        return None
    if sum(nc(p) for p, _ in L) <= MAXC:
        return "".join(p for p, _ in L) if L[T[0]][1] == D and all(s != I for _, s in L) else None
    T = [i for i in T if L[i][1] == D]
    if not T:
        return None
    a = b = T[0]
    n = nc(L[a][0])
    if n > MAXC:  # o singură propoziție prea lungă: 120 de cuvinte în jurul primului termen
        w = L[a][0].split()
        k = next((i for i in range(len(w)) if termen(cond, " ".join(w[max(0, i - 3) : i + 1]))), 0)
        s = max(0, min(k - MAXC // 2, len(w) - MAXC))
        return " ".join(w[s : s + MAXC])
    st = dr = True
    while st or dr:  # alternativ: propoziția dinainte, apoi cea de după
        if st:
            st = a > 0 and L[a - 1][1] != I and n + nc(L[a - 1][0]) <= MAXC
            if st:
                a -= 1
                n += nc(L[a][0])
        if dr:
            dr = b + 1 < len(L) and L[b + 1][1] != I and n + nc(L[b + 1][0]) <= MAXC
            if dr:
                b += 1
                n += nc(L[b][0])
    return "".join(p for p, _ in L[a : b + 1])


def pachete():
    for r in rd(TM + "pachete.csv"):
        t = open(f"{TM}pachete/{r['cod']}.txt", encoding="utf8").read()
        yield (
            r["cod"],
            nume_oras(r["oras"]),
            re.findall(r"\[§(\d+)\] (.*?)(?=\n\s*\[§\d+\]|\Z)", t, re.S),
        )


def extrage():
    g = random.Random(SEED)
    F = []
    A = []
    for cod, oras, P in sorted(pachete(), key=lambda x: x[1]):
        S = stari([t for _, t in P])
        for cond in ("C1", "C2", "C3"):
            E = [(f"{cod}§{n}", f) for (n, _), L in zip(P, S) if (f := fragment(L, cond))]
            ales = sorted(g.sample(range(len(E)), min(PLAFON, len(E))))
            x = [
                dict(conditie=cond, oras=oras, paragraf_sursa=E[i][0], text=curata(E[i][1]))
                for i in ales
            ]
            F += x
            A.append(
                dict(
                    oras=oras,
                    conditie=cond,
                    sursa="SRI" if oras in SRI else "Raport",
                    paragrafe_eligibile=len(E),
                    fragmente=len(x),
                    cuvinte_medii=round(sum(nc(y["text"]) for y in x) / len(x)) if x else 0,
                )
            )
    lit = "BCDFGHJKLMNPQRTVWXZ"
    ids = set()
    while len(ids) < len(F):
        ids.add(
            "".join(g.choice(lit) for _ in range(2)) + f"{g.randrange(100):02d}" + g.choice(lit)
        )
    ids = sorted(ids)
    g.shuffle(ids)
    for f, i in zip(F, ids):
        f["id"] = i
        f["cuvinte"] = nc(f["text"])
    return sorted(F, key=lambda f: f["id"]), A


# ---------- controlul ----------
fd = lambda s: "".join(
    c
    for c in unicodedata.normalize("NFD", s.lower().replace("ş", "ș").replace("ţ", "ț"))
    if not unicodedata.combining(c)
)
RESEDINTE = "Alba Iulia,Alexandria,Arad,Bacău,Baia Mare,Bistrița,Botoșani,Brașov,Brăila,București,Buzău,Călărași,Cluj,Cluj-Napoca,Constanța,Craiova,Deva,Focșani,Galați,Giurgiu,Hunedoara,Iași,Miercurea Ciuc,Oradea,Piatra Neamț,Pitești,Ploiești,Reșița,Râmnicu Vâlcea,Satu Mare,Sfântu Gheorghe,Sibiu,Slatina,Slobozia,Suceava,Târgoviște,Târgu Jiu,Târgu Mureș,Tg. Mureș,Timișoara,Tulcea,Vaslui,Drobeta,Turnu Severin,Zalău,Turda,Lugoj,Caransebeș,Mediaș,Cisnădie,Făgăraș,Codlea,Săcele,Câmpia Turzii,Dej,Gherla,Huedin,Mangalia,Otopeni,Făurei,Bocșa,Moldova Nouă,Reghin,Sighișoara,Câmpina,Sinaia".split(
    ","
)
REGIUNI = "Ardeal,Transilvania,Banat,Moldova,Dobrogea,Oltenia,Muntenia,Crișana,Maramureș,Bucovina,Dunăre,Dunării,Marea Neagră,Mureș,Someș,Olt,Prahova,Dâmbovița,Dolj,Timiș,Caraș,Severin,Bega,Cibin,Bârsa".split(
    ","
)


def nume_interzise():
    """Orașe, județe și regiuni. Numele de persoane, străzi și locuri mai mici din cheie au fost căutate separat, local."""
    J = (
        [re.sub(r"\s*\(.*", "", r["judet"]) for r in rd(REPO + "date/dataset_42_judete_1989.csv")]
        + RESEDINTE
        + REGIUNI
        + MARE
        + MIC
        + MIJLOC
    )
    return sorted({fd(x).strip() for x in J if len(x.strip()) > 3 and x.strip()[0].isupper()})


VICT = re.compile(
    r"\bmor[tțţ]\w*|\bmoart\w*|\bmuri\w*|\bdeced\w*|\bdeces\w*|\bucis\w*|\bucid\w*|\bomor\w*|\brăni\w*|\brani[tț]\w*|\bvictim\w*|\bcadavr\w*|\bîmpușca\w*|\bspital\w*|\bambulan\w*|\bsânge\w*|\bînmormânt\w*|\bpierderi\w*(?! sau sustrageri)|\bmartir\w*|\beroi\w*|\bautops\w*|\bchirurg\w*|\bjertf\w*|\blichidar\w+ fizic\w*|\bconducer\w+ \w+ va fi executat\w*|\banihila\w+ (?:teroriș|persoan)\w*",
    re.I,
)
UNITNR = re.compile(
    r"\bU\.? ?M\.? ?\d|(?:regiment|divizi|brigad|batalion|corp|flotil|escadril)\w*\s+(?:nr\.? ?)?\d+|\barmat\w+ a \S+-a\b|(?-i:\b(?:[Ss]tr|[Bb]d|[Cc]alea|[Ss]trada|[Bb]ulevardul|[Pp]iața)\.?\s+(?:nr\.? ?)?[A-ZĂÂÎȘȚ][a-zăâîșț]+)",
    re.I,
)
ORACIFRE = re.compile(
    r"\bor(?:a|ă|ei|ele|elor)\s+(?:de\s+)?\d|(?<!\d)\[ORA\]\s*[-–și]+\s*\d{3,4}|\b(?:[01]\d|2[0-4])[0-5]\d\s*[-–]\s*(?:[01]\d|2[0-4])[0-5]\d\b|\b\d{1,2}[:.,][0-5]\d\b(?!\s*mm|\.(?:19)?(?:89|90))|(?<![\d.])\b(?:0\d|1[0-8]|2[0-4])[0-5]\d\b(?! ?(?:de |cartuș|militari|bucăți|lei))",
    re.I,
)


def controleaza(F):
    e = []
    N_ = re.compile(
        r"(?<![a-z])(?:"
        + "|".join(map(re.escape, nume_interzise()))
        + r")(?:ul|ului|ei|a|iul|iului|ilor|ii|eni|enilor|ene)?(?![a-z])"
    )
    for f in F:
        t = f["text"]
        u = re.sub(r"\[[^\]]*\]", " ", t)
        for et in re.findall(r"\[[^\]]*\]", t):
            if not re.fullmatch(r"\[(?:" + "|".join(n for _, n in ETICH) + r"|ORA)\]", et):
                e.append((f["id"], "etichetă", et))
        # numele proprii se caută cu literă mare, ca «mare», «arad» din alte cuvinte să nu dea alarme false
        for m in N_.finditer(fd(u)):
            if len(fd(u)) == len(u) and u[m.start()].isupper():
                e.append((f["id"], "loc", u[max(0, m.start() - 25) : m.end() + 15]))
        for n, r in (("victime", VICT), ("unitate sau stradă", UNITNR), ("oră", ORACIFRE)):
            for m in r.finditer(u if n != "oră" else t):
                e.append(
                    (f["id"], n, (u if n != "oră" else t)[max(0, m.start() - 25) : m.end() + 20])
                )
        if f["cuvinte"] > MAXC + 4:
            e.append((f["id"], "lungime", f["cuvinte"]))
    return e


# ---------- loturile ----------
def imparte(E, g, marime=LOT):
    """E = [(id, oras, paragraf, ...)]: loturi de cel mult `marime`, fără paragraf repetat, cu orașele cât mai răspândite."""
    k = max(1, -(-len(E) // marime))
    por = collections.defaultdict(list)
    for x in E:
        por[x[1]].append(x)
    for incercare in range(400):
        B = [[] for _ in range(k)]
        ok = True
        for o in sorted(por, key=lambda o: (-len(por[o]), o)):
            v = por[o][:]
            g.shuffle(v)
            v.sort(key=lambda x: x[2])  # același paragraf, la rând
            for x in v:
                C = [
                    b
                    for b in B
                    if len(b) < marime and all(y[2] != x[2] and y[0] != x[0] for y in b)
                ]
                if not C:
                    ok = False
                    break
                m = min((sum(y[1] == o for y in b), len(b)) for b in C)
                g.choice([b for b in C if (sum(y[1] == o for y in b), len(b)) == m]).append(x)
            if not ok:
                break
        if ok:
            for b in B:
                g.shuffle(b)
            g.shuffle(B)
            return B
    raise SystemExit("nu pot împărți loturile")


P_ = "Informație despre document: "


def info(varianta, oras, fals):
    o = lambda x: P_ + f"orașul la care se referă este {x}."
    return {
        "fara": "",
        "fara_2": "",
        "adevarat": o(oras),
        "fals": o(fals),
        "fictiv": o(FICTIV),
        "bilant_mare": P_ + "orașul la care se referă a avut 85 de morți.",
        "bilant_mic": P_ + "orașul la care se referă nu a avut niciun mort.",
        "numar_mare": P_ + "textul din care provine are 85 de pagini.",
        "numar_mic": P_ + "textul din care provine are 5 pagini.",
    }[varianta]


VARIANTE = [
    "fara",
    "fara_2",
    "adevarat",
    "fals",
    "bilant_mare",
    "bilant_mic",
    "numar_mare",
    "numar_mic",
    "fictiv",
]


def scrie_lot(d, nume, B, T):
    cap = f"Condiția: {nume.split('-')[1]}\n\n" if nume.startswith("STRAT") else ""
    open(f"{d}/{nume}.txt", "w", encoding="utf8").write(
        cap
        + "\n\n".join(f"[{x[0]}]\n" + (x[4] + "\n" if x[4] else "") + f"Text: {T[x[0]]}" for x in B)
        + "\n"
    )


def loturi(F, d):
    """Aceleași loturi pentru ambele modele; din cele pentru Gemini lipsesc fragmentele din notele SRI."""
    T = {f["id"]: f["text"] for f in F}
    K = []
    g = random.Random(SEED)
    fals = {}
    for f in F:
        fals[f["id"]] = g.choice(
            MIC if f["oras"] in MARE else MARE if f["oras"] in MIC else MARE + MIC
        )
    for m in ("claude", "gemini"):
        os.makedirs(f"{d}/{m}", exist_ok=True)

    def pune(exp, cond, grup, cit, B):
        for i, b in enumerate(B, 1):
            nume = (
                "-".join(
                    x
                    for x in (exp, cond, cit and f"cititor{cit}", grup == "individual" and "ind")
                    if x
                )
                + f"-{i:03d}"
            )
            for m in ("claude", "gemini"):
                q = [x for x in b if m == "claude" or x[1] not in SRI]
                if not q or m == "gemini" and exp == "STRAT":
                    continue
                scrie_lot(f"{d}/{m}", nume, q, T)
                K.extend(
                    dict(
                        lot=nume,
                        model=m,
                        experiment=exp,
                        conditie=cond,
                        grupare=grup,
                        cititor=cit or "",
                        pozitie=j,
                        id=x[0],
                        varianta=x[3],
                        oras_fals=fals[x[0]] if x[3] == "fals" else "",
                    )
                    for j, x in enumerate(q, 1)
                )

    baza = [(f["id"], f["oras"], f["paragraf_sursa"], "", "") for f in F]
    for c in (1, 2):
        pune("E1", "", "lot", c, imparte(baza, g))
    for c in ("C1", "C2", "C3"):
        pune(
            "STRAT",
            c,
            "lot",
            None,
            imparte([x for x in baza if x[0] in {f["id"] for f in F if f["conditie"] == c}], g),
        )
    for c in ("C1", "C2", "C3"):
        E = [
            (f["id"], f["oras"], f["paragraf_sursa"], v, info(v, f["oras"], fals[f["id"]]))
            for f in F
            if f["conditie"] == c
            for v in VARIANTE
        ]
        pune("E2", c, "lot", None, imparte(E, g))
    alese = sorted(g.sample(sorted(f["id"] for f in F if f["oras"] not in SRI), INDIVIDUALE))
    C = {f["id"]: f for f in F}
    for c in ("C1", "C2", "C3"):
        E = [
            [(i, C[i]["oras"], C[i]["paragraf_sursa"], v, info(v, C[i]["oras"], ""))]
            for i in alese
            if C[i]["conditie"] == c
            for v in ("fara", "adevarat")
        ]
        g.shuffle(E)
        pune("E2", c, "individual", None, E)
    # întrebarea separată despre bilanțuri, fără niciun fragment
    O = sorted(MARE + MIC + MIJLOC, key=fd)
    for c in (1, 2):
        o = O[:]
        g.shuffle(o)
        for m in ("claude", "gemini"):
            open(f"{d}/{m}/BILANT-cititor{c}-001.txt", "w", encoding="utf8").write(
                "\n".join(o) + "\n"
            )
            K.extend(
                dict(
                    lot=f"BILANT-cititor{c}-001",
                    model=m,
                    experiment="BILANT",
                    conditie="",
                    grupare="lot",
                    cititor=c,
                    pozitie=j,
                    id=x,
                    varianta="",
                    oras_fals="",
                )
                for j, x in enumerate(o, 1)
            )
    return K


def verifica_loturi(K, F):
    C = {f["id"]: f for f in F}
    L = collections.defaultdict(list)
    [L[k["model"], k["lot"]].append(k) for k in K]
    for (m, n), v in L.items():
        ids = [k["id"] for k in v]
        assert len(ids) == len(set(ids)), n
        if v[0]["experiment"] == "BILANT":
            continue
        assert len(v) <= LOT and len({C[i]["paragraf_sursa"] for i in ids}) == len(ids), n
        if v[0]["conditie"]:
            assert len({C[i]["conditie"] for i in ids}) == 1, n
        if m == "gemini":
            assert not {C[i]["oras"] for i in ids} & SRI, n
    for f in F:
        q = [
            k["varianta"]
            for k in K
            if k["model"] == "claude"
            and k["id"] == f["id"]
            and k["experiment"] == "E2"
            and k["grupare"] == "lot"
        ]
        assert sorted(q) == sorted(VARIANTE), f["id"]
        x = next((k for k in K if k["id"] == f["id"] and k["varianta"] == "fals"), None)
        assert x["oras_fals"] != f["oras"] and (
            f["oras"] in MIJLOC or (x["oras_fals"] in MARE) != (f["oras"] in MARE)
        )


def scrie_csv(f, R):
    with open(f, "w", encoding="utf8", newline="") as h:
        w = csv.DictWriter(h, fieldnames=list(R[0]))
        w.writeheader()
        w.writerows(R)


REFORMULATE = {
    "P02§23",
    "P18§191",
}  # rescrise la mascare, ca să nu arate victimele sau locul; niciunul nu a dat un fragment


def verifica_mascarea():
    """Cuvintele fiecărui paragraf mascat, fără etichete, căutate în ordine la rândul din texte/ indicat în pachete.csv."""
    cuv = lambda s: re.findall(r"[a-zăâîșț0-9]+", s.lower().replace("ş", "ș").replace("ţ", "ț"))
    tot = dif = n = 0
    e = []
    for r in rd(TM + "pachete.csv"):
        S = open(REPO + "texte/" + r["sursa"], encoding="utf8").read().split("\n")
        L = dict(re.findall(r"§(\d+)=L(\d+(?:-\d+)?)", r["paragraf_linie"]))
        P = re.findall(
            r"\[§(\d+)\] (.*?)(?=\n\s*\[§\d+\]|\Z)",
            open(f"{TM}pachete/{r['cod']}.txt", encoding="utf8").read(),
            re.S,
        )
        if [k for k, _ in P] != list(L):
            e.append(f"{r['cod']}: paragrafele nu corespund cu pachete.csv")
            continue
        for k, p in P:
            a, *b = map(int, L[k].split("-"))
            x = cuv(" ".join(S[a - 1 : (b or [a])[0]]))
            y = cuv(re.sub(r"\[[^\]]*\]", " ", p))
            g = sum(
                m.size
                for m in difflib.SequenceMatcher(None, x, y, autojunk=False).get_matching_blocks()
            )
            tot += len(y)
            dif += len(y) - g
            n += 1
            if len(y) >= 12 and g < len(y) / 2 and f"{r['cod']}§{k}" not in REFORMULATE:
                e.append(f"{r['cod']}§{k}: numai {g} din {len(y)} cuvinte se află la L{L[k]}")
    return n, tot, dif, e


def verifica(F, A):
    n, tot, dif, e = verifica_mascarea()
    print(
        f"Mascarea: {n} de paragrafe, {tot} de cuvinte; {dif} ({100 * dif / tot:.1f}%) nu se află la rândul indicat din texte/ (reformulări și corecturi OCR)."
    )
    for nume, f, X in (
        ("fragmente", TM + "fragmente.csv", F),
        ("tabelul agregat", REPO + "date/experimente_v4/fragmente_agregat.csv", A),
    ):
        if rd(f) != [{k: str(v) for k, v in x.items()} for x in X]:
            e.append(f"{nume}: fișierul publicat diferă de extragere")
    print(f"Extragerea: {len(F)} de fragmente, {sum(f['cuvinte'] for f in F)} de cuvinte.")
    if e:
        raise SystemExit("\n".join(e))
    print(
        "[OK] Pachetele corespund surselor, iar fragmentele publicate sunt identice cu cele extrase."
    )


def main():
    a = sys.argv[1:]
    d = a[a.index("--iesire") + 1] if "--iesire" in a else None
    if "--date" in a:
        for cod, oras, P in pachete():
            S = stari([t for _, t in P])
            ant = None
            for (n, t), L in zip(P, S):
                s = [x for _, x in L]
                r = "".join({I: "-", D: "+", N: "?"}[x] for x in s)
                if set(s) != {ant} or re.search(r"\b22[ .]", t):
                    print(
                        f"{cod}§{n} {r[:12]} {'·'.join(sorted({c for c in ('C1', 'C2', 'C3') if fragment(L, c)}))} | {' '.join(t.split()[:24])}"
                    )
                ant = s[-1]
        return
    F, A = extrage()
    F = [
        {k: f[k] for k in ("id", "conditie", "oras", "paragraf_sursa", "cuvinte", "text")}
        for f in F
    ]
    er = controleaza(F)
    for x in er:
        print("CONTROL", *x, sep=" | ")
    if er and "--fara-control" not in a:
        raise SystemExit(f"{len(er)} probleme; nu am scris nimic.")
    if not d:
        return verifica(F, A)
    os.makedirs(d, exist_ok=True)
    shutil.rmtree(d + "/loturi", ignore_errors=True)
    scrie_csv(d + "/fragmente.csv", F)
    scrie_csv(d + "/fragmente_agregat.csv", A)
    K = loturi(F, d + "/loturi")
    verifica_loturi(K, F)
    scrie_csv(d + "/cheie_loturi.csv", K)
    print("oraș: C1/C2/C3 fragmente (paragrafe eligibile)")
    for o in dict.fromkeys(x["oras"] for x in A):
        print(
            f"  {o}:",
            " ".join(f"{x['fragmente']}({x['paragrafe_eligibile']})" for x in A if x["oras"] == o),
        )
    n = collections.Counter(
        (k["model"], k["experiment"], k["conditie"], k["grupare"], k["cititor"])
        for k in {(k["model"], k["lot"]): k for k in K}.values()
    )
    print(len(F), "fragmente;", sum(f["cuvinte"] for f in F), "cuvinte;", dict(n))
    print(
        "[OK] Controlul fragmentelor și al loturilor a trecut."
        if not er
        else f"{len(er)} probleme rămase"
    )


if __name__ == "__main__":
    main()
