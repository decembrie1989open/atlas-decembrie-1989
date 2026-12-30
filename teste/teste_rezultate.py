"""Testele rezultatelor: cifrele, citatele și datele.

Rezultatele scripturilor, rulate de rulari.py, se compară cu fișierele din teste/referinta/, iar
cifrele, citatele și datele descrise în lucrare, cu aceste rezultate și cu fișierele din date/.
Modulul este încărcat de ruleaza.py. Opțiunile care îl privesc:
  --actualizeaza   scrie rezultatele și trimiterile de acum în teste/referinta/, ca referință nouă
  --fara-externe   admite lipsa textelor nepublicate din texte_externe/
"""

import csv
import difflib
import re
from collections import Counter
from functools import cache

import cod
import suprafete
from comun import (
    ARE_TEXTE_EXTERNE,
    CALE_LUCRARE,
    ISTORIC,
    LUCRAREA,
    OPTIUNI,
    RADACINA,
    REFERINTA,
    TEXTUL,
    citeste,
    git,
    numar,
    test,
)
from rulari import CITATE_FARA_EXTERNE, CU_REFERINTA, DE_AUDIT, REZULTATE, REZULTATE_PROBE

# Singurul script cu referință care nu poate fi rulat fără texte_externe/
CERE_TEXTE_EXTERNE = "analyze_pillar2_pillar3.py"


def continut(cale):
    """Textul unui fișier din repository."""
    return (RADACINA / cale).read_text(encoding="utf8")


def lipsa_nedeclarata():
    """Dacă texte_externe/ lipsește, iar testele nu au fost rulate cu --fara-externe."""
    return not ARE_TEXTE_EXTERNE and "--fara-externe" not in OPTIUNI


def tabele(prefix=""):
    """Numele fiecărui tabel CSV publicat → calea lui.

    Numele sunt scrise față de directorul date/. Prefixul se pune înaintea celor din
    texte_mascate/, pe care dicționarul și capitolul 3 le scriu diferit.
    """
    date = RADACINA / "date"
    gasite = {str(cale.relative_to(date)): cale for cale in date.rglob("*.csv")}
    for cale in (RADACINA / "texte_mascate").glob("*.csv"):
        gasite[f"{prefix}texte_mascate/{cale.name}"] = cale
    return gasite


def randuri_brute(cale):
    """Rândurile unui tabel CSV, ca liste, împreună cu antetul."""
    with open(cale, encoding="utf8") as fisier:
        return list(csv.reader(fisier))


def celulele(rand):
    """Celulele unui rând dintr-un tabel scris în Markdown."""
    return [celula.strip() for celula in rand.strip("|").split("|")]


# Rezultatele scripturilor


def randuri_schimbate(script, referinta, rezultat):
    """Primele opt rânduri care diferă între referință și rezultatul de acum."""
    comparatie = difflib.unified_diff(referinta.split("\n"), rezultat.split("\n"), lineterm="", n=0)
    # Primele două rânduri sunt antetul comparației („---” și „+++”). Ele se omit după loc, nu după
    # semne: un rând pierdut care începe cu „--” arată la fel.
    schimbate = [rand for rand in list(comparatie)[2:] if rand[:1] in "+-"]
    return [f"{script}: {rand[:170]}" for rand in schimbate[:8]]


def compara_cu_referinta(script):
    """Prinde o rulare nereușită și un rezultat care s-a schimbat față de referință.

    Cu --actualizeaza, rezultatul de acum devine întâi referință. O referință care lipsește se
    compară ca un text gol.
    """
    rulare = REZULTATE[script]
    if rulare.returncode:
        return [f"{script}: ieșire {rulare.returncode}: {rulare.stderr.strip()[-200:]}"]
    fisier = REFERINTA / (script[:-3] + ".txt")
    if "--actualizeaza" in OPTIUNI:
        fisier.write_text(rulare.stdout, encoding="utf8")
    referinta = fisier.read_text(encoding="utf8") if fisier.exists() else ""
    return randuri_schimbate(script, referinta, rulare.stdout)


@test("Rezultatele scripturilor sunt cele de referință")
def rezultatele_de_referinta():
    """Prinde un rezultat schimbat de o modificare a scripturilor sau a datelor."""
    erori = []
    for script in CU_REFERINTA:
        if ARE_TEXTE_EXTERNE or script != CERE_TEXTE_EXTERNE:
            erori += compara_cu_referinta(script)
        elif lipsa_nedeclarata():
            erori.append(
                f"{script}: lipsește texte_externe/ (vezi texte/README.md) "
                "sau rulați cu --fara-externe"
            )
    return erori


@test("Citatele se află în surse, la locul indicat")
def citatele_in_surse():
    """Programele de audit se încheie cu eroare dacă un citat nu se află la locul indicat."""
    erori = []
    for script in DE_AUDIT:
        rulare = REZULTATE[script]
        if rulare.returncode:
            sfarsitul = " ".join(rulare.stdout.split("\n")[-3:])
            erori.append(f"{script}: {sfarsitul[:300]}")
    if lipsa_nedeclarata():
        erori.append("texte_externe/ lipsește: o parte dintre citate nu a fost verificată")
    return erori


# Cifrele din text. Fiecare funcție calculează din date valorile și întoarce formulările pe care
# lucrarea trebuie să le conțină, fiecare cu numele mărimii.


def procent(parte, intreg):
    return numar(100 * parte / intreg, 1)


def cifre_decese_bucuresti():
    """Împrejurările deceselor din București, potrivit ordonanței din 2015."""
    decese = Counter()
    for rand in citeste("date/decese_ordonanta_2015_agregat.csv"):
        if rand["zona"] == "București":
            decese[rand["imprejurare"]] += int(rand["decese"])
    total = sum(decese.values())

    def cu_pondere(imprejurare):
        return f"{decese[imprejurare]} ({procent(decese[imprejurare], total)}%)"

    propriu = cu_pondere("foc_propriu_documentat")
    militar = cu_pondere("foc_militar_asupra_civililor")
    neidentificat = cu_pondere("autor_neidentificat")
    return {
        f"Dintre cele {total} de decese din București": "totalul deceselor din București",
        f"{propriu} pot fi atribuite focului între unități proprii": "focul propriu",
        f"{militar}, focului militarilor": "focul asupra civililor",
        f"pentru {neidentificat}": "decesele fără autor",
    }


def morti_dupa_22(judete):
    return sum(int(judet["morti_post22_dec"]) for judet in judete)


def cifra_garnizoanelor(judete):
    """Ponderea județelor cu garnizoane majore între morții din provincie."""
    provincie = [r for r in judete if not r["judet"].startswith(("Bucure", "Ilfov"))]
    total = morti_dupa_22(provincie)
    garnizoane = morti_dupa_22([r for r in provincie if r["nod_militar_major"] == "1"])
    return {f"{procent(garnizoane, total)}% ({garnizoane} din {total})": "ponderea garnizoanelor"}


def cifra_acordului_t3():
    """Acordul dintre cele două codificări ale deceselor (kappa Cohen)."""
    cazuri = citeste("date/teste_v4/t3_coduri.csv")
    prima = [r["cod_1"] for r in cazuri]
    a_doua = [r["cod_2"] for r in cazuri]
    identice = sum(x == y for x, y in zip(prima, a_doua))
    coduri = set(prima) | set(a_doua)
    asteptat = sum(prima.count(c) * a_doua.count(c) for c in coduri) / len(cazuri) ** 2
    kappa = numar((identice / len(cazuri) - asteptat) / (1 - asteptat), 3)
    return {f"coincid în {identice} de cazuri (kappa Cohen {kappa}": "acordul T3"}


def cifre_t1_t2():
    """Rezultatele principale ale testelor T1 și T2, citite din ieșirea scriptului."""
    iesire = REZULTATE["teste_v4.py"].stdout
    t1 = re.search(r"PRINCIPAL: N = (\d+); rho = -([\d,]+); p = ([\d,]+)", iesire)
    t2 = re.search(
        r"verificare: da → foc (\d+), fără foc (\d+); nu → foc (\d+), fără foc (\d+)", iesire
    )
    if not (t1 and t2):
        return {"(rezultatele T1 și T2)": "teste_v4.py nu a dat rezultate"}
    return {
        f"cuprinde {t1[1]} orașe": "T1, orașele",
        f"(ρ = −{t1[2]}; p = {t1[3]})": "T1, corelația",
        f"| Verificarea era posibilă | {t2[1]} | {t2[2]} |": "T2, primul rând",
        f"| Verificarea nu era posibilă | {t2[3]} | {t2[4]} |": "T2, al doilea rând",
    }


@test("Cifrele din text se regăsesc în date")
def cifrele_din_text():
    """Prinde o cifră schimbată numai în text ori numai în date."""
    judete = citeste("date/dataset_42_judete_1989.csv")
    asteptate = {
        **cifre_decese_bucuresti(),
        **cifra_garnizoanelor(judete),
        **cifra_acordului_t3(),
        f"{morti_dupa_22(judete)} de morți": "totalul din setul de date",
        **cifre_t1_t2(),
    }
    return [
        f"{marime}: textul nu conține „{formulare}”, valoarea calculată din date"
        for formulare, marime in asteptate.items()
        if formulare not in TEXTUL
    ]


# Afirmațiile retrase


def citeaza_valoarea_veche(text, gasire):
    """Dacă rândul în care s-a găsit tiparul prezintă formularea ca aparținând altei versiuni."""
    inceput = text.rfind("\n", 0, gasire.start()) + 1
    sfarsit = (text + "\n").find("\n", gasire.end())
    return ISTORIC.search(text[inceput:sfarsit])


def reaparitii(retrasa, texte):
    """Locurile în care se află din nou o afirmație retrasă.

    În fișe se admite citarea valorii vechi ca atare; în lucrare, nu.
    """
    erori = []
    for nume, text in texte.items():
        for gasire in re.finditer(retrasa["tipar"], text):
            if nume == CALE_LUCRARE or not citeaza_valoarea_veche(text, gasire):
                erori.append(f"{retrasa['id']} în {nume}: „{gasire[0][:80]}” ({retrasa['motiv']})")
    return erori


@cache
def lucrarea_din_versiunea(versiune):
    """Textul lucrării dintr-o versiune publicată; gol, dacă versiunea lipsește din git."""
    return git("show", f"{versiune}:{CALE_LUCRARE}").stdout


def tipar_fara_efect(retrasa):
    """Prinde un tipar care nu se află nici în versiunea greșită: el nu ar prinde eroarea."""
    versiune = retrasa["versiune"]
    text = lucrarea_din_versiunea(versiune)
    if not text:
        return [f"{retrasa['id']}: versiunea {versiune} nu este disponibilă (git fetch --tags)"]
    if not re.search(retrasa["tipar"], text):
        return [
            f"{retrasa['id']}: tiparul nu se găsește nici în {versiune}, "
            "deci testul nu ar prinde eroarea"
        ]
    return []


@test("Afirmațiile retrase nu reapar")
def afirmatiile_retrase():
    """Prinde revenirea unei greșeli corectate, în lucrare și în fișele ipotezelor."""
    texte = {CALE_LUCRARE: TEXTUL}
    for fisa in (RADACINA / "ipoteze").glob("*.md"):
        texte[str(fisa.relative_to(RADACINA))] = fisa.read_text(encoding="utf8")
    erori = []
    for retrasa in citeste("teste/afirmatii_retrase.csv"):
        erori += reaparitii(retrasa, texte) + tipar_fara_efect(retrasa)
    return erori


# Trimiterile și valorile statistice din text

TRIMITERE = (
    r"(?:OFF|ORD|SINT|STEN|MI|CAAT|DOS|PRM)-\d{4}[\w-]*,? (?:p|ep)\. \d+"
    r"|OFF-\d{4} L\d+|Partea [IVX]+, L\d+|Vol\. \d+, L\d+"
)


@test("Nicio trimitere la surse nu a dispărut neobservată")
def trimiterile_la_surse():
    """Prinde pierderea unei trimiteri la rescrierea unui paragraf, chiar dacă mai apare în text.

    Referința cuprinde trimiterile din text, fiecare cu numărul aparițiilor. Se semnalează și o
    trimitere adăugată: cu o referință rămasă în urmă, dispariția ei ulterioară nu s-ar mai vedea.
    Cu --actualizeaza, referința este scrisă din nou.
    """
    fisier = REFERINTA / "trimiteri.txt"
    actuale = Counter(re.findall(TRIMITERE, TEXTUL))
    if "--actualizeaza" in OPTIUNI:
        randuri = [f"{trimitere}\t{aparitii}" for trimitere, aparitii in sorted(actuale.items())]
        fisier.write_text("\n".join(randuri) + "\n", encoding="utf8")

    referinta = fisier.read_text(encoding="utf8") if fisier.exists() else ""
    anterioare = Counter()
    for rand in referinta.splitlines():
        trimitere, aparitii = rand.split("\t")
        anterioare[trimitere] = int(aparitii)
    if not anterioare:
        return ["lipsește referința; rulați o dată cu --actualizeaza"]
    pierdute = [
        f"trimitere pierdută: {trimitere}, {actuale[trimitere]} apariții; în referință, {n}"
        for trimitere, n in anterioare.items()
        if actuale[trimitere] < n
    ]
    adaugate = [
        f"trimitere adăugată: {trimitere}, {n} apariții; în referință, {anterioare[trimitere]}"
        for trimitere, n in sorted(actuale.items())
        if n > anterioare[trimitere]
    ]
    return pierdute + adaugate


NUMAR_ZECIMAL = r"(?<![\d.,])[−-]?\d*[.,]\d+(?![\d.,]*\d)"
VALOARE_STATISTICA = r"\bp(?:_\w+)? ?= ?(0,\d+)|(?:ρ|rho|\br|kappa|alfa) ?(?:= ?)?([−-]?0,\d{2,})"
CORELATIE_CU_P = r"(?:ρ|rho|\br) = ([−-]?0,\d+)[;,] p = (0,\d+)"
# În ieșiri: valoarea care urmează după numele unei corelații sau al unui coeficient de acord.
CORELATIE_NUMITA = r"(?:ρ|rho|\br|kappa|alfa)\b[^\d\n;,−-]{0,40}([−-]?\d*[.,]\d+)"


def valoare(scris):
    """Numărul scris cu virgulă sau cu punct, cu minus tipografic sau cu cratimă."""
    return float(scris.replace("−", "-").replace(",", "."))


def este_calculata(scris, calculate):
    """Dacă numărul din text, cu semnul lui, este rotunjirea uneia dintre valorile calculate."""
    zecimale = len(scris.split(",")[1])
    toleranta = 0.5 * 10**-zecimale + 1e-9
    return any(abs(valoare(scris) - calculat) <= toleranta for calculat in calculate)


def valori_calculate(tipar):
    """Numerele găsite de un tipar în ieșirile de referință, grupate pe rânduri."""
    randuri = []
    for fisier in REFERINTA.glob("*.txt"):
        for rand in fisier.read_text(encoding="utf8").split("\n"):
            valori = [valoare(scris) for scris in re.findall(tipar, rand)]
            if valori:
                randuri.append(valori)
    return randuri


def are_semnul_opus(scris, corelatii):
    """Dacă ieșirile dau corelația numai cu celălalt semn.

    Semnul se caută la valorile numite corelații: printre toate numerele, aceeași mărime poate
    apărea și cu semnul opus, de exemplu ca limită a unui interval.
    """
    opus = scris[1:] if scris[0] in "−-" else "-" + scris
    return este_calculata(opus, corelatii) and not este_calculata(scris, corelatii)


@test("Fiecare valoare p și fiecare corelație din text este calculată de un script")
def valorile_statistice():
    """Prinde o valoare sau un semn scris greșit și o corelație pusă lângă valoarea p a altui test.

    Valoarea din text trebuie să fie rotunjirea uneia calculate, cu același semn; perechile
    (corelație, p) se caută pe același rând al ieșirii.
    """
    randuri = valori_calculate(NUMAR_ZECIMAL)
    toate = set().union(*randuri)
    corelatii = set().union(*valori_calculate(CORELATIE_NUMITA))
    text = re.sub(r"[`*]", "", TEXTUL)
    erori = []
    for gasire in re.finditer(VALOARE_STATISTICA, text):
        if not este_calculata(gasire[1] or gasire[2], toate):
            erori.append(f"„{gasire[0]}” nu este calculat de niciun script")
        elif gasire[2] and are_semnul_opus(gasire[2], corelatii):
            erori.append(f"„{gasire[0]}”: în ieșiri, corelația are semnul opus")
    for gasire in re.finditer(CORELATIE_CU_P, text):
        corelatie, p = gasire.groups()
        if not any(este_calculata(corelatie, r) and este_calculata(p, r) for r in randuri):
            erori.append(f"„{gasire[0]}”: cele două valori nu apar împreună în nicio ieșire")
    return erori


@test("Funcțiile statistice dau valorile de control")
def functiile_statistice():
    """Opțiunea --proba a unui script se încheie cu eroare dacă o funcție dă alt rezultat."""
    return [
        f"{script} --proba: {(rulare.stderr or rulare.stdout).strip()[-200:]}"
        for script, rulare in REZULTATE_PROBE.items()
        if rulare.returncode
    ]


# Datele: forma și valorile permise


def numar_intreg(celula):
    return celula.isdigit()


def una_dintre(*valori):
    """Condiția ca o celulă să cuprindă una dintre valorile date."""

    def permisa(celula):
        return celula in valori

    return permisa


def valori_nepermise(fisier, permisa, *coloane):
    """Celulele care nu îndeplinesc condiția. Primul rând de date este rândul 2 al fișierului."""
    return [
        f"{fisier}, rândul {i}: {coloana} = „{rand[coloana]}”"
        for i, rand in enumerate(citeste("date/" + fisier), 2)
        for coloana in coloane
        if not permisa(rand[coloana])
    ]


def randuri_repetate(fisier, *coloane):
    """Prinde același caz introdus de două ori; coloanele date îl identifică."""
    chei = Counter()
    for rand in citeste("date/" + fisier):
        chei[tuple(rand[coloana] for coloana in coloane)] += 1
    return [f"{fisier}: rând repetat {cheie}" for cheie, aparitii in chei.items() if aparitii > 1]


def controleaza_judetele():
    """Prinde un județ repetat ori lipsă și o celulă în care nu se află numărul așteptat."""
    fisier = "dataset_42_judete_1989.csv"
    erori = [
        *randuri_repetate(fisier, "judet"),
        *randuri_repetate(fisier, "iso_code"),
        *valori_nepermise(fisier, numar_intreg, "morti_pre22_dec", "morti_post22_dec"),
        *valori_nepermise(fisier, una_dintre("0", "1"), "nod_militar_major"),
    ]
    judete = len(citeste("date/" + fisier))
    if judete != 42:
        erori.append(f"{fisier}: {judete} rânduri, nu 42")
    return erori


def bilanturi_neordonate():
    """Prinde un bilanț principal aflat în afara intervalului dintre minim și maxim."""
    erori = []
    for rand in citeste("date/teste_v4/t1_bilant.csv"):
        limite = rand["minim"], rand["principal"], rand["maxim"]
        if all(numar_intreg(limita) for limita in limite):
            minim, principal, maxim = map(int, limite)
            if not minim <= principal <= maxim:
                erori.append(
                    f"t1_bilant.csv, {rand['oras']}: minim ≤ principal ≤ maxim nu este respectat"
                )
    return erori


def orase_fara_bilant():
    """Prinde un oraș codificat, dar absent din tabelul bilanțurilor (ori scris altfel)."""
    codificate = {rand["oras"] for rand in citeste("date/teste_v4/t1_coduri.csv")}
    cu_bilant = {rand["oras"] for rand in citeste("date/teste_v4/t1_bilant.csv")}
    return [f"t1_coduri.csv: {oras} nu are bilanț" for oras in sorted(codificate - cu_bilant)]


def controleaza_t1():
    """Codurile orașelor și bilanțurile cu care sunt comparate."""
    fisier = "teste_v4/t1_coduri.csv"
    return [
        *randuri_repetate(fisier, "codificator", "oras"),
        *valori_nepermise(fisier, una_dintre("0", "1", "2", "NC"), "c1", "c2", "c3", "c4"),
        *valori_nepermise(fisier, una_dintre("da", "nu"), "recunoscut"),
        *randuri_repetate("teste_v4/t1_bilant.csv", "oras"),
        *bilanturi_neordonate(),
        *orase_fara_bilant(),
    ]


def controleaza_t2():
    """Codurile episoadelor; NC este admis numai la verificare și la alarmă."""
    fisier = "teste_v4/t2_episoade.csv"
    cu_nc = ("verificare_a", "verificare_b", "alarma")
    fara_nc = ("foc", "discutabil", "scurt", "indiciu")
    return [
        *randuri_repetate(fisier, "id"),
        *valori_nepermise(fisier, una_dintre("da", "nu", "NC"), *cu_nc),
        *valori_nepermise(fisier, una_dintre("da", "nu"), *fara_nc),
    ]


@test("Datele au forma și valorile permise")
def forma_datelor():
    """Prinde greșelile de introducere: un cod inexistent, un rând repetat, o limită inversată."""
    return [
        *controleaza_judetele(),
        *controleaza_t1(),
        *controleaza_t2(),
        *randuri_repetate("teste_v4/t3_coduri.csv", "caz"),
        *valori_nepermise("decese_ordonanta_2015_agregat.csv", numar_intreg, "decese"),
        *randuri_repetate("decese_timisoara_post22.csv", "id"),
    ]


# Fragmentele din experimente


def compara_cu_fragmentele(nume, publicate):
    """Prinde un fragment codificat, dar nepublicat (ori invers), și un oraș sau o condiție greșită.

    Fișierul strat.csv nu are coloana orașului, deci la el se compară numai codurile fragmentelor.
    """
    randuri = citeste(f"date/experimente_v4/{nume}.csv")
    nepereche = set(publicate) ^ {rand["id"] for rand in randuri}
    erori = []
    if nepereche:
        erori.append(f"{nume}.csv: {len(nepereche)} coduri fără pereche în fragmente.csv")
    diferite = []
    for rand in randuri:
        fragment = publicate.get(rand["id"])
        if fragment and "oras" in rand:
            if (rand["oras"], rand["conditie"]) != (fragment["oras"], fragment["conditie"]):
                diferite.append(
                    f"{nume}.csv, {rand['id']}: alt oraș sau altă condiție decât în fragmente.csv"
                )
    return erori + diferite[:5]


def fara_semne(text):
    """Textul fără punctuație, pentru comparația care nu depinde de tipografie."""
    return re.sub(r"\W+", " ", text)


def exemplul_este_publicat(publicate):
    """Dacă fragmentul reprodus în capitolul 5 se află între cele publicate."""
    exemplu = re.search(r"avea următorul conținut:\n\n> (.+)", TEXTUL)
    if not exemplu:
        return False
    cautat = fara_semne(exemplu[1])
    return any(fara_semne(fragment["text"]) == cautat for fragment in publicate.values())


@test("Fragmentele publicate sunt cele codificate")
def fragmentele_publicate():
    """Prinde o nepotrivire între textele publicate și codurile obținute pe ele."""
    publicate = {rand["id"]: rand for rand in citeste("texte_mascate/fragmente.csv")}
    erori = []
    for nume in ("strat", "e1", "e2"):
        erori += compara_cu_fragmentele(nume, publicate)
    if not exemplul_este_publicat(publicate):
        erori.append("exemplul din capitolul 5 nu este un fragment publicat")
    return erori


# Descrierea datelor: dicționarul și capitolul 3


def coduri_explicate(descriere, anterioare):
    """Codurile explicate la o coloană, direct ori prin trimitere la o coloană anterioară."""
    trimitere = re.match(r"aceleași ca la `(\w+)`", descriere)
    if trimitere:
        return anterioare.get(trimitere[1], set())
    return set(re.findall(r"`([^`]+)` = ", descriere))


def controleaza_coloana(loc, descriere, coduri, celule):
    """Prinde celulele goale, codurile și valorile pe care descrierea coloanei nu le prevede."""
    erori = []
    if "" in celule and "gol" not in re.split(r"; | sau ", descriere):
        erori.append(f"{loc}: are celule goale, neexplicate")
    completate = sorted(celule - {""})
    if coduri:
        erori += [f"{loc}: codul „{c}” nu este explicat" for c in completate if c not in coduri]
    elif descriere.startswith("număr întreg"):
        erori += [
            f"{loc}: „{c}” nu este număr întreg"
            for c in completate
            if not re.fullmatch(r"-?\d+", c)
        ]
    elif not descriere.startswith("text"):
        erori.append(f"{loc}: felul valorilor nu este indicat")
    return erori


def controleaza_descrierea(fisier, sectiune, tabel):
    """Compară secțiunea din dicționar cu fișierul: numărul de rânduri, coloanele și valorile."""
    antet, randuri = tabel[0], tabel[1:]
    descrise = re.findall(r"^\| `([^`]+)` \| (.+?) \| (.+) \|$", sectiune, re.M)
    gasit = re.search(r"^Rânduri: (\d+)\.", sectiune, re.M)
    declarate = gasit[1] if gasit else None
    erori = []
    if declarate is None or int(declarate) != len(randuri):
        erori.append(f"{fisier}: {len(randuri)} rânduri, dicționarul indică {declarate}")
    coloane = [coloana for coloana, _, _ in descrise]
    if coloane != antet:
        erori.append(f"{fisier}: coloanele {antet}, în dicționar {coloane}")
        return erori
    coduri = {}
    for i, (coloana, _, descriere) in enumerate(descrise):
        coduri[coloana] = coduri_explicate(descriere, coduri)
        celule = {rand[i] for rand in randuri}
        erori += controleaza_coloana(f"{fisier}, {coloana}", descriere, coduri[coloana], celule)
    return erori


@test("Dicționarul explică fiecare fișier, coloană și cod din date")
def dictionarul_datelor():
    """Prinde un fișier, o coloană sau un cod schimbat fără explicația lui."""
    gasite = re.findall(
        r"^### `([^`]+)`\n(.*?)(?=^##|\Z)", continut("date/DICTIONAR.md"), re.M | re.S
    )
    sectiuni = dict(gasite)
    fisiere = tabele(prefix="../")
    erori = [f"{fisier}: lipsește din dicționar" for fisier in sorted(set(fisiere) - set(sectiuni))]
    erori += [
        f"{fisier}: este în dicționar, dar nu în date"
        for fisier in sorted(set(sectiuni) - set(fisiere))
    ]
    for fisier in sorted(set(fisiere) & set(sectiuni)):
        erori += controleaza_descrierea(fisier, sectiuni[fisier], randuri_brute(fisiere[fisier]))
    return erori


def seturile_din_capitolul_3(sectiune):
    """Fișierul → numărul de rânduri indicat în tabelul din capitolul 3, și erorile tabelului.

    Un rând al tabelului poate numi mai multe fișiere; prinde un fișier fără număr sau invers.
    """
    declarate = {}
    erori = []
    for rand in re.findall(r"(?m)^\| \*\*.*$", sectiune):
        celule = celulele(rand)
        fisiere = re.findall(r"`([^`]+)`", celule[1])
        numere = [int(scris.replace(".", "")) for scris in celule[2].split(";")]
        if len(fisiere) != len(numere):
            erori.append(f"{celule[0]}: {len(fisiere)} fișiere, {len(numere)} numere")
        declarate.update(zip(fisiere, numere))
    return declarate, erori


def compara_seturile(declarate, fisiere):
    """Prinde un tabel nenumit, unul inexistent și un număr de rânduri rămas în urmă."""
    erori = [
        f"{fisier}: nu este numit în capitolul 3"
        for fisier in sorted(set(fisiere) - set(declarate))
    ]
    erori += [
        f"{fisier}: este numit, dar nu există" for fisier in sorted(set(declarate) - set(fisiere))
    ]
    for fisier in sorted(set(fisiere) & set(declarate)):
        randuri = len(randuri_brute(fisiere[fisier])) - 1
        if randuri != declarate[fisier]:
            erori.append(f"{fisier}: {randuri} rânduri, capitolul 3 indică {declarate[fisier]}")
    return erori


def fara_link_de_descarcare(fisiere):
    """Tabelele pe care pagina metodologiei le numește fără să le ofere cititorului."""
    pagina = continut("metodologie.html")
    return [
        f"metodologie.html: {fisier} nu are link de descărcare"
        for fisier in sorted(fisiere)
        if not re.search(rf'href="(?:date/)?{re.escape(fisier)}" download', pagina)
    ]


@test("Capitolul 3 numește fiecare set de date, cu numărul de rânduri")
def seturile_de_date():
    """Prinde un tabel adăugat ori schimbat fără actualizarea capitolului 3 sau a listei din README.

    Anexa D nu se compară: ea descrie versiunile anterioare, cu numărul de tabele de atunci.
    """
    gasita = re.search(r"(?s)### Seturile de date\n(.*?)\n### ", TEXTUL)
    if not gasita:
        return ["lipsește secțiunea"]
    sectiune = gasita[1]
    fisiere = tabele()
    declarate, erori = seturile_din_capitolul_3(sectiune)
    erori += compara_seturile(declarate, fisiere)
    erori += fara_link_de_descarcare(declarate)
    in_date = sum(not fisier.startswith("texte_mascate/") for fisier in fisiere)
    for text, loc, formulare in (
        (sectiune, "capitolul 3", f"{len(fisiere)} de tabele"),
        (continut("README.md"), "README", f"{in_date} dintre cele {len(fisiere)} de tabele"),
    ):
        if formulare not in text:
            erori.append(f"{loc} nu indică „{formulare}”")
    return erori


# Aceeași cifră, peste tot

NUMARUL_SURSELOR = r"(?:Lista celor|[Cc]orpus\w*[^.\n]{0,25}?|analizate) (\d+) de surse"
CUVINTE_IN_CORPUS = r"\b1[.,]4\d\d[.,]\d{3}\b"  # orice număr de ordinul totalului


@test("Cifrele corpusului sunt aceleași peste tot")
def cifrele_corpusului():
    """Prinde un număr de surse sau de cuvinte rămas dintr-o versiune anterioară."""
    total = re.search(
        r"Total corpus: (\d+) surse, ([\d.]+) cuvinte", REZULTATE["audit_corpus.py"].stdout
    )
    if not total:
        return ["audit_corpus.py nu a dat totalul corpusului"]
    surse, cuvinte = total.groups()
    texte = {CALE_LUCRARE: TEXTUL}
    for fisier in ("README.md", ".zenodo.json", "index.html", "metodologie.html"):
        texte[fisier] = continut(fisier)
    erori = []
    for fisier, text in texte.items():
        text = re.sub(r"<[^>]+>|[*`]", "", text)
        for scris in set(re.findall(NUMARUL_SURSELOR, text)):
            if scris != surse:
                erori.append(f"{fisier}: „{scris} de surse”, nu {surse}")
        for scris in {v.replace(",", ".") for v in re.findall(CUVINTE_IN_CORPUS, text)}:
            if scris != cuvinte:
                erori.append(f"{fisier}: {scris} cuvinte în corpus, nu {cuvinte}")
    return erori


# Sub aceste valori, comparația nu mai citește ceea ce trebuie.
MINIM_COMPARATE = {
    "cifre": 3000,
    "afirmații paralele": 700,
    "valori pe județe": 70,
    "județe pe hartă": 42,
    "trimiteri ipoteză–capitol": 45,
}


@test("Lucrarea, fișele, site-ul, README, metadatele și datele spun același lucru")
def suprafetele():
    """Comparația făcută de suprafete.py; prinde și o comparație rămasă fără obiect."""
    iesiri = [rulare.stdout for rulare in REZULTATE.values()]
    if not ARE_TEXTE_EXTERNE:
        # Scriptul care le cere nu poate fi rulat; se citește rezultatul de referință.
        referinta = REFERINTA / "analyze_pillar2_pillar3.txt"
        iesiri.append(referinta.read_text(encoding="utf8"))
    comparate, erori = suprafete.toate(iesiri)
    return erori + [
        f"numai {comparate[fel]} {fel} comparate; se așteptau cel puțin {minim}"
        for fel, minim in MINIM_COMPARATE.items()
        if comparate[fel] < minim
    ]


# Controlul citatelor


def numaratoare(iesire, rand):
    """Cifrele unui rând din tabelul scriptului audit_citate.py.

    Coloanele: citate, confirmate, repetate, declarate, fără text, fără loc, alt loc, negăsite.
    """
    return [int(n) for n in re.search(rf"(?m)^{rand} +([\d ]+)$", iesire)[1].split()]


def cu_punct(n):
    """Numărul cu punct la mii, ca în lucrare."""
    return f"{n:,}".replace(",", ".")


def cu_de(n):
    """Numărul urmat de „de”, dacă limba îl cere: „601 citate”, dar „474 de citate”."""
    return cu_punct(n) + (" de" if n % 100 == 0 or n % 100 > 19 else "")


def formulari_despre_citate(iesire):
    """Locul, textul lui și formularea pe care trebuie să o conțină."""
    citate, confirmate, repetate, declarate = numaratoare(iesire, "total")[:4]
    in_lucrare = cu_punct(numaratoare(iesire, "lucrare")[0])
    pe_site = cu_punct(numaratoare(iesire, "pagini HTML")[0])
    detalii = re.search(r"(\d+) numai după transcrierea.*?; (\d+) sub 12 caractere", iesire)
    dupa_transcriere, scurte = detalii.groups()
    din_surse = confirmate + repetate
    capitolul = ("capitolul 3", TEXTUL)
    figura = ("Figura 1", cod.siruri(RADACINA / "scripturi/generate_macro_figures.py"))
    return [
        (
            *capitolul,
            f"{cu_de(citate)} ocurențe ({in_lucrare} în lucrare și {pe_site} pe site), "
            f"{cu_punct(din_surse)} reproduc surse",
        ),
        (*capitolul, f"Celelalte {cu_punct(declarate)} sunt titluri"),
        (*capitolul, f"mai scurte de 12 caractere, {scurte} la număr"),
        (*capitolul, f"În {dupa_transcriere} de cazuri, comparația"),
        ("antetul lucrării", LUCRAREA, f"{cu_de(din_surse)} citate în lucrare și pe site"),
        ("anexe.html", continut("anexe.html"), f"{cu_de(din_surse)} citate în lucrare și pe site"),
        (
            "README",
            continut("README.md"),
            f"{cu_de(citate)} texte între ghilimele, dintre care {cu_punct(din_surse)} sunt citate",
        ),
        (*figura, f"{cu_de(citate)} texte între ghilimele"),
        (
            *figura,
            f"{cu_de(din_surse)} citate din surse, regăsite la locul indicat; "
            f"{cu_punct(declarate)} declarate separat",
        ),
    ]


def independenta_de_externe(formulare):
    """Dacă formularea cuprinde numai cifre care se pot calcula fără texte_externe/."""
    return formulare.startswith("Celelalte") or formulare.endswith("între ghilimele")


@test("Cifrele controlului de citate din capitolul 3 sunt cele calculate", "publicare")
def cifrele_controlului_de_citate():
    """Prinde o cifră despre citate rămasă în urmă după adăugarea ori scoaterea unui citat."""
    return [
        f"{loc} nu conține „{formulare}”"
        for loc, text, formulare in formulari_despre_citate(REZULTATE["audit_citate.py"].stdout)
        if (ARE_TEXTE_EXTERNE or independenta_de_externe(formulare)) and formulare not in text
    ]


@test("Numărul citatelor care cer texte nepublicate este cel calculat")
def citatele_din_texte_nepublicate():
    fara_text = numaratoare(CITATE_FARA_EXTERNE, "total")[4]
    if f"pentru {fara_text} dintre acestea este nevoie de texte neincluse" in TEXTUL:
        return []
    return [f"capitolul 3 nu indică {fara_text} de citate care cer texte neincluse"]


# Numărul ancorelor din fișe


def numarul_ancorelor(iesire):
    """Ancorele cu citat, cele fără citat și cele spre surse externe, din ieșirea auditului."""
    cu_citat = re.search(r"(\d+) ancore cu citat", iesire)
    fara_citat = re.search(r"Ancore fără citat, declarate în program: (\d+)", iesire)
    externe = re.search(r"(\d+) pe copii locale", iesire)
    return [int(gasit[1]) if gasit else 0 for gasit in (cu_citat, fara_citat, externe)]


@test("Numărul ancorelor este cel calculat, în toate locurile care îl afișează")
def ancorele_din_fise():
    """Prinde un număr de ancore rămas neschimbat după adăugarea ori scoaterea unei ancore.

    Fără sursele externe, programul nu poate verifica ancorele spre ele, iar testul este omis.
    """
    if not ARE_TEXTE_EXTERNE:
        return None
    cu_citat, fara_citat, externe = numarul_ancorelor(REZULTATE["audit_corpus.py"].stdout)
    toate = cu_citat + fara_citat
    fisele = len(list((RADACINA / "ipoteze").glob("HIP-*.md")))
    antetul = f"{cu_de(cu_citat)} ancore cu citat în fișele de ipoteză"
    cautate = [
        ("antetul lucrării", LUCRAREA, antetul),
        ("anexe.html", continut("anexe.html"), antetul),
        ("capitolul 3", TEXTUL, f"Fișele cuprind {cu_de(toate)} *ancore*"),
        ("capitolul 3", TEXTUL, f"Dintre ele, {cu_citat} însoțesc un citat"),
        ("capitolul 3", TEXTUL, f"Dintre ancorele cu citat, {externe} privesc surse neincluse"),
        ("README", continut("README.md"), f"conțin {cu_de(toate)} ancore către surse"),
        (
            "metodologie.html",
            continut("metodologie.html"),
            f"{cu_de(toate)} ancore în cele {fisele} fișe HIP: {cu_citat} cu citat",
        ),
    ]
    return [f"{loc} nu conține „{ce}”" for loc, text, ce in cautate if ce not in text]


# Comparația modelelor, din capitolul 5

NUMERALE = {7: "Șapte", 8: "Opt", 9: "Nouă", 10: "Zece"}
EFECTE_E2 = ("TESTUL PRINCIPAL 1", "TESTUL PRINCIPAL 2", "numar_mic − numar_mare")


def cu_minus(text):
    """Textul cu semnul minus tipografic în locul cratimei."""
    return text.replace("-", "−")


def de_la_experimentul(iesire, experiment, model):
    """Ieșirea începând cu experimentul cerut al unui model.

    Fiecare model are propria serie E1–E4, deschisă de titlul experimentului E1.
    """
    seria = iesire.index(f"E1. Cât de orb este codificatorul? ({model})")
    return iesire[iesire.index(f"{experiment}. ", seria) :]


def valori_e1(iesire, model):
    """Răspunsurile cu orașul identificat corect."""
    gasit = re.search(
        r"corect: ([\d,]+%) .*?95% \[([\d,]+)%; ([\d,]+%)\]",
        de_la_experimentul(iesire, "E1", model),
    )
    return f"{gasit[1]}; interval de 95%: {gasit[2]}–{gasit[3]}"


def valori_e2(iesire, model, efect):
    """Efectul unei informații adăugate asupra codului."""
    gasit = re.search(
        re.escape(efect) + r".*?diferența = ([-\d,]+);.*?90% \[([-\d,]+); ([-\d,]+)\]",
        de_la_experimentul(iesire, "E2", model),
    )
    return cu_minus(f"{gasit[1]}; interval de 90%: de la {gasit[2]} la {gasit[3]}")


def valori_e3(iesire, model):
    """Acordul dintre două codificări ale aceluiași model."""
    gasit = re.search(model + r", fara și fara_2: .*?acord ([\d,]+%); kappa .*?= ([\d,]+)", iesire)
    return f"Acord de {gasit[1]}; kappa {gasit[2]}"


def valori_e4(iesire, model):
    """Testul T1, repetat pe orașele cu destule fragmente codificate."""
    gasit = re.search(
        r"T1b: N = (\d+); rho = ([-\d,]+); p = ([\d,]+)", de_la_experimentul(iesire, "E4", model)
    )
    return cu_minus(f"{NUMERALE[int(gasit[1])]} orașe; ρ = {gasit[2]}; p = {gasit[3]}")


def compara_tabelul(iesire, randuri):
    """Prinde o celulă a tabelului care diferă de valoarea calculată, pentru fiecare model."""
    erori = []
    for coloana, model in ((1, "claude"), (2, "gemini")):
        calculate = [
            valori_e1(iesire, model),
            *(valori_e2(iesire, model, efect) for efect in EFECTE_E2),
            valori_e3(iesire, model),
            valori_e4(iesire, model),
        ]
        for rand, calculat in zip(randuri, calculate):
            if rand[coloana] != calculat:
                erori.append(f"{rand[0]}, {model}: „{rand[coloana]}”, calculat „{calculat}”")
    return erori


def compara_concordanta(iesire):
    """Prinde o cifră greșită din paragraful despre concordanța codurilor celor două modele."""
    gasit = re.search(
        r"COMPARAȚIA MODELELOR pe (\d+) .*?\n"
        r".*?același răspuns (\d+), dintre care NC la ambele (\d+); "
        r"cod la ambele (\d+), dintre care identic (\d+) și opus (\d+); NC numai la unul (\d+)\n"
        r".*?comune: ([\d,]+%)",
        iesire,
    )
    fragmente, acelasi, nc_la_ambele, cod_la_ambele, identic, opus, nc_la_unul, orasul = (
        gasit.groups()
    )
    formulari = (
        f"pentru {acelasi} dintre cele {fragmente} fragmente",
        f"coincidențe, {nc_la_ambele}, constau",
        f"un cod pentru {cod_la_ambele} de fragmente, iar pentru {identic} dintre ele",
        f"În {nc_la_unul} de cazuri, numai unul",
        f"orașul în {orasul} dintre răspunsuri",
    )
    erori = [f"textul nu conține „{f}”" for f in formulari if f not in TEXTUL]
    if opus != "0":
        erori.append("există coduri opuse")
    return erori


@test("Comparația Claude–Gemini din capitolul 5 este cea calculată")
def comparatia_modelelor():
    """Prinde o cifră a tabelului sau a paragrafului care diferă de ieșirea scriptului."""
    iesire = REZULTATE["experimente_v4.py"].stdout
    randuri = [celulele(rand) for rand in TEXTUL.splitlines() if re.match(r"\| E[1-4], ", rand)]
    if len(randuri) != 6:
        return [f"tabelul are {len(randuri)} rânduri, nu 6"]
    return compara_tabelul(iesire, randuri) + compara_concordanta(iesire)


# Sursele complementare

OFICIALE = "Documente oficiale"
NEOFICIALE = "Surse neoficiale"


def coduri_pe_categorii(text, loc):
    """Codurile din fiecare tabel, după titlul care îl precedă, și rândurile fără categorie."""
    coduri = {OFICIALE: [], NEOFICIALE: []}
    erori = []
    categorie = None
    for rand in text.splitlines():
        titlu = re.match(rf"(?:### |\*\*)({OFICIALE}|{NEOFICIALE})\b", rand)
        if titlu:
            categorie = titlu[1]
        if not rand.startswith("| ") or rand.startswith("| Formă"):
            continue
        if categorie:
            coduri[categorie].append(re.sub(r"[`*]", "", rand.split("|")[1]).strip())
        else:
            erori.append(f"{loc}: rând fără categorie: {rand[:60]}")
    return coduri, erori


def coduri_din_anexa_c():
    anexa = LUCRAREA[LUCRAREA.rindex("### Surse complementare") :]
    return coduri_pe_categorii(anexa[: anexa.index("### Bibliografie")], "Anexa C")


def coduri_din_atribuire():
    text = continut("date/ATRIBUIRE_SI_SURSE.md")
    sectiune = text[text.index("## Surse complementare") + 3 :]
    return coduri_pe_categorii(re.split(r"\n## ", sectiune)[0], "ATRIBUIRE")


def coduri_din_anexe_html():
    """Codurile din primele două tabele ale secțiunii: întâi oficialele, apoi neoficialele."""
    pagina = continut("anexe.html")
    sectiune = pagina[pagina.index('id="surse-complementare"') :]
    coduri = []
    for tabel in re.findall(r"(?s)<table.*?</table>", sectiune)[:2]:
        celule = re.findall(r"<tr><td>(.*?)</td>", tabel)
        coduri.append([re.sub(r"<[^>]+>", "", celula).strip() for celula in celule])
    return coduri


def neoficiale_in_verdicte(neoficiale):
    """Prinde o sursă neoficială citată în capitolul 1 sau în caseta unui verdict.

    Capitolul 3 spune că nicio probă principală și niciun verdict nu se sprijină pe o sursă
    neoficială.
    """
    capitolul_1 = LUCRAREA[LUCRAREA.index("\n## 1. ") : LUCRAREA.index("\n## 2. ")]
    casete = "\n".join(rand for rand in LUCRAREA.splitlines() if rand.startswith(">"))
    erori = []
    for forma_de_citare in neoficiale:
        sursa = re.sub(r", p\. N$", "", forma_de_citare)
        for loc, text in (("capitolul 1", capitolul_1), ("caseta unui verdict", casete)):
            if sursa in text or sursa.split()[0] in text:
                erori.append(f"{sursa}: citată în {loc}, deși este sursă neoficială")
    return erori


@test("Sursele complementare sunt separate în oficiale și neoficiale, la fel peste tot")
def sursele_complementare():
    """Prinde o sursă trecută în altă categorie ori lipsă dintr-unul dintre cele trei locuri."""
    anexa, erori_anexa = coduri_din_anexa_c()
    atribuire, erori_atribuire = coduri_din_atribuire()
    erori = erori_anexa + erori_atribuire
    for categorie in anexa:
        if sorted(anexa[categorie]) != sorted(atribuire[categorie]):
            diferite = sorted(set(anexa[categorie]) ^ set(atribuire[categorie]))
            erori.append(f"{categorie}: Anexa C și ATRIBUIRE diferă: {diferite}")
    erori += [f"{categorie}: listă goală" for categorie in anexa if not anexa[categorie]]
    if coduri_din_anexe_html() != [anexa[OFICIALE], anexa[NEOFICIALE]]:
        erori.append("anexe.html: cele două tabele nu sunt cele din Anexa C")
    return erori + neoficiale_in_verdicte(anexa[NEOFICIALE])
