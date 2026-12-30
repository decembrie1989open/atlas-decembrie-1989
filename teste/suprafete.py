"""Compară suprafețele studiului: lucrarea, fișele, site-ul, README, .zenodo.json, PDF-ul și datele.

Aceeași afirmație și aceeași cifră trebuie să apară la fel peste tot. Funcțiile sunt chemate de
testele care le folosesc; fiecare întoarce câte comparații a făcut și lista diferențelor.
  python3 -B teste/suprafete.py   compară suprafețele cu lucrarea, cu datele și cu referința
"""

import csv
import html
import json
import re
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

from comun import CALE_LUCRARE, ISTORIC

R = Path(__file__).resolve().parent.parent  # rădăcina; numele este folosit și din afara modulului
sys.path.insert(0, str(R / "scripturi"))
import genereaza_figuri  # noqa: E402

FISA = "fișa "  # începutul numelui unei fișe, de exemplu „fișa HIP-016”
NEVERIFICATE = {"actori.html"}  # ciornă generată din relatii.csv, cu surse proprii

# Un număr: cu puncte la mii, cu virgulă zecimală sau întreg, de cel puțin două cifre.
NUMAR = re.compile(
    r"(?<![\w.,/–-])\d{1,3}(?:\.\d{3})+(?:,\d+)?(?!\w)|"
    r"(?<![\w.,/])\d+,\d+(?!\w)|"
    r"(?<![\w.,/:–-])\d{2,}(?![\w.,:/–-]*\d)(?!\w)"
)
# Citatele sunt verificate în surse de audit_citate.py.
CITAT = re.compile(r'(?m)^\s*>.*$|„[^”\n]{0,1200}”|"[^"\n]{0,1200}"|«[^»\n]*»')
# Paginile, volumele, articolele, dosarele, versiunile, orele și anii nu sunt cifre ale studiului.
TRIMITERE = re.compile(
    r"\b(?:p|pp|ep|vol|art|alin|nr|fila|filele|dosar\w*|UM|nota|partea|versiun\w*|versions?|v)\b"
    r"\.? ?[\dIVXL][\dIVXL.,–\- ]*(?: ?↗ ?,? ?[\d–\-]+)*|"
    r"\bL\d[\d–\-L]*|\b\d{1,2}[:.]\d\d\b|\b(?:19|20)\d\d\b",
    re.I,
)
CAPITOL = re.compile(r"[Cc]apitol\w* (\d+)")
FIGURA = re.compile(r"\bFig(?:ura|urile|\.) \d+(?:(?:, | și |–)\d+)*")

# Două fraze se compară după cuvintele de cel puțin trei litere, fără cele de legătură.
CUVINTE_DE_LEGATURA = set(
    "și de la în a al ale ai cu pe din că nu este sunt au fost ca o un unei unui mai prin pentru "
    "care dintre sau iar cel cea cei cele se s-a după între la fi are".split()
)
MINIM_CUVINTE = 6  # frazele mai scurte nu se compară
CUVANT_FRECVENT = 400  # un cuvânt prezent în atâtea fraze nu ajută la găsirea perechii
TEXT_ADMIS = 20  # o valoare admisă mai lungă de atât este începutul unei fraze, nu o cifră
MINIM_COMUNE = 0.4  # partea din cuvintele frazei care trebuie regăsită în pereche
ACEEASI_AFIRMATIE = 0.6  # asemănarea de la care două fraze spun același lucru
ACEEASI_FRAZA = 0.35  # asemănarea de la care o frază a site-ului urmează lucrarea


# Citirea suprafețelor


def citeste(cale):
    return (R / cale).read_text(encoding="utf8")


def numere(text):
    return {gasit[0] for gasit in NUMAR.finditer(text)}


def celula_pe_un_rand(gasita):
    """O celulă de tabel, pe un singur rând, precedată de separatorul „|”."""
    continut = re.sub(r"\s+", " ", gasita[2])
    return " | " + re.sub(r"<(?:/?(?:p|div|li|ul|ol)|br)\b[^>]*>", " ", continut)


def text_din_html(pagina):
    """Textul unei pagini, câte un paragraf pe rând, fără erată."""
    text = genereaza_figuri.fara_gradatii(pagina)
    text = re.sub(r"(?s)<(script|style|title)\b.*?</\1>", " ", text)
    # Elementele din interiorul cuvintelor nu le despart.
    text = re.sub(r"(?s)<!--.*?-->|</?(?:em|strong|code|wbr|sup|sub)\b[^>]*>", "", text)
    text = re.split(r"<h[1-4][^>]*>[^<]*Erat[ăa]", text)[0]
    text = re.sub(r"(?s)<t([dh])\b[^>]*>(.*?)</t\1>", celula_pe_un_rand, text)
    text = re.sub(
        r"</?(?:p|li|h\d|tr|div|figcaption|section|summary|dt|dd|table)\b[^>]*>", "\n", text
    )
    return html.unescape(re.sub(r"<[^>]+>", " ", text))


def curat(text, web=False):
    """Textul fără marcaje și fără adrese; `web` arată că este scris în HTML, nu în Markdown."""
    if web:
        text = text_din_html(text)
    else:
        text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"[`*]", "", text)
    return re.sub(r"[^\S\n]+", " ", text)


def notatie_romaneasca(text):
    """Numerele scrise ca în engleză (1,400,902; 0.5), trecute în notația lucrării."""
    schimbate = str.maketrans(".,", ",.")
    return re.sub(r"\d[\d.,]*\d", lambda numar: numar[0].translate(schimbate), text)


def fara_figuri(pagina):
    """Pagina fără figurile explicative; textul lor este verificat separat, față de date.

    Legenda, scrisă în lucrare, rămâne.
    """
    return re.sub(r'(?s)(<figure class="fx-fig"[^>]*>).*?(<figcaption>)', r"\1\2", pagina)


def suprafete(figuri=True):
    """Textul lucrării, erata și dicționarul celorlalte suprafețe (numele → textul).

    Erata cuprinde Anexa D și fișierul cu versiunile anterioare.
    """
    celelalte = {}
    for fisa in sorted((R / "ipoteze").glob("*.md")):
        celelalte[FISA + fisa.name[:7]] = curat(fisa.read_text(encoding="utf8"))
    for pagina in sorted(R.glob("*.html")):
        continut = pagina.read_text(encoding="utf8")
        celelalte[pagina.name] = curat(continut if figuri else fara_figuri(continut), web=True)
    celelalte["README.md"] = curat(citeste("README.md"))

    romana, *engleza = re.split(r"<strong>EN:", json.loads(citeste(".zenodo.json"))["description"])
    celelalte[".zenodo.json"] = curat(romana, web=True)
    if engleza:
        celelalte[".zenodo.json"] += notatie_romaneasca(curat(engleza[0], web=True))

    inainte, anexa_d = citeste(CALE_LUCRARE).split("\n## Anexa D", 1)
    anexa_d, dupa = anexa_d.split("\n## Anexa E", 1)
    erata = anexa_d + "\n" + citeste("working-paper/erata-v3.2-v4.2.md")
    return curat(inainte + "\n## Anexa E" + dupa), curat(erata), celelalte


def tabele(text):
    """Tabelele: liste de rânduri, fiecare rând o listă de celule. Antetul este primul rând."""
    tabel = []
    for rand in text.split("\n"):
        if "|" in rand:
            celule = [celula.strip() for celula in rand.strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", celula) for celula in celule):
                tabel.append(celule)
        elif rand.strip():  # un rând gol nu încheie tabelul
            if len(tabel) > 1:
                yield tabel
            tabel = []
    if len(tabel) > 1:
        yield tabel


# Diferențele admise


def eroare_calcul(rand):
    """Calculul declarat trebuie să dea valoarea admisă, cu același număr de zecimale."""
    valoare = rand["valoare"]
    zecimale = len(valoare.split(",")[1]) if "," in valoare else 0
    exact = eval(rand["calcul"], {"__builtins__": {}})
    calculat = f"{exact + 1e-9:.{zecimale}f}".replace(".", ",")  # jumătatea se rotunjește în sus
    if calculat == valoare.replace(".", ""):
        return []
    return [
        f"{rand['suprafata']}: {valoare} este admis cu calculul {rand['calcul']}, "
        f"care dă {calculat}"
    ]


def eroare_sursa(rand):
    """Valoarea admisă trebuie să se afle în rândurile indicate ale sursei (vol9:5080-5093).

    Sursa poate scrie „135 mii” în loc de 135.000, dacă un calcul arată echivalența.
    """
    valoare = rand["valoare"]
    volum, primul, ultimul = re.fullmatch(r"(vol\d+):(\d+)-(\d+)", rand["sursa"]).groups()
    fisier = next((R / "texte").glob(f"*-{volum}[-.]*"))
    randuri = fisier.read_text(encoding="utf8").split("\n")[int(primul) - 1 : int(ultimul)]
    pasaj = "\n".join(randuri)
    cu_orice_separator = valoare.replace(".", r"[.,\s]?")
    if re.search(rf"(?<!\d){cu_orice_separator}(?!\d)", pasaj):
        return []
    if rand["calcul"] and valoare.split(".")[0] + " mii" in pasaj:
        return []
    return [f"{rand['suprafata']}: {valoare} nu se află în {rand['sursa']}"]


def admise():
    """Diferențele voite, din teste/diferente_admise.csv.

    Întoarce valorile admise ale fiecărei suprafețe, perechile (suprafața, valoarea) care au o
    dovadă și erorile. Dovada este calculul sau locul din sursă; ea este verificată la fiecare
    rulare.
    """
    valori = defaultdict(set)
    dovedite = set()
    erori = []
    with open(R / "teste/diferente_admise.csv", encoding="utf8") as fisier:
        randuri = list(csv.DictReader(fisier))
    for rand in randuri:
        valori[rand["suprafata"]].add(rand["valoare"])
        if rand["calcul"] or rand["sursa"]:
            dovedite.add((rand["suprafata"], rand["valoare"]))
        if rand["calcul"]:
            if not re.fullmatch(r"[\d\s.+*/()-]+", rand["calcul"]):
                erori.append(f"calcul nepermis: {rand['calcul']}")
                continue
            erori += eroare_calcul(rand)
        if rand["sursa"]:
            erori += eroare_sursa(rand)
    return valori, dovedite, erori


def fara_cele_admise(diferente, valori_admise, dovedite):
    """Mesajele diferențelor neadmise și cifrele admise fără efect.

    O diferență este (suprafața, valorile, mesajul). Un rând din tabel fără nicio diferență a rămas
    de la un text schimbat și ar admite pe viitor o greșeală. Un rând cu dovadă se păstrează și fără
    diferență, pentru că leagă cifra din text de calculul sau de sursa ei.
    """
    folosite = set()
    erori = []
    for suprafata, valori, mesaj in diferente:
        if set(valori) <= valori_admise[suprafata]:
            folosite.update((suprafata, valoare) for valoare in valori)
        else:
            erori.append(mesaj)
    cifrele = {
        pereche for pereche in perechi_admise(valori_admise) if len(pereche[1]) <= TEXT_ADMIS
    }
    return erori + admise_fara_efect(cifrele - folosite - dovedite)


def perechi_admise(valori_admise):
    return {
        (suprafata, valoare) for suprafata, valori in valori_admise.items() for valoare in valori
    }


def admise_fara_efect(perechi):
    return [
        f"diferente_admise.csv: {suprafata}, „{valoare}” nu mai acoperă nicio diferență; "
        "rândul se elimină"
        for suprafata, valoare in sorted(perechi)
    ]


def dovezi_fara_obiect(dovedite, suprafete):
    """Rândurile cu dovadă a căror cifră nu se mai află în textul suprafeței."""
    return [
        f"diferente_admise.csv: {suprafata} nu mai cuprinde {valoare}; rândul se elimină"
        for suprafata, valoare in sorted(dovedite)
        if valoare not in numere(suprafete.get(suprafata, ""))
    ]


def citeaza_valoarea_veche(suprafata, rand):
    """Fișele pot cita o valoare corectată între timp, dacă spun că este cea veche."""
    return suprafata.startswith(FISA) and ISTORIC.search(rand)


# Cifrele, fiecare în parte


def fara_citate(text):
    """Citatele și trimiterile, înlocuite cu spații, ca pozițiile din text să rămână aceleași."""
    text = CITAT.sub(lambda citat: re.sub(r"[^\n]", " ", citat[0]), text)
    return TRIMITERE.sub(lambda trimitere: " " * len(trimitere[0]), text)


def numere_din_date():
    """Numerele din fișierele CSV, în notația lucrării."""
    gasite = set()
    for fisier in (R / "date").rglob("*.csv"):
        continut = fisier.read_text(encoding="utf8")
        for numar in re.findall(r"(?<![\d.])\d+(?:\.\d+)?(?![\d.])", continut):
            gasite.add(numar.replace(".", ","))
            if numar.isdigit():
                gasite.add(f"{int(numar):,}".replace(",", "."))
    return gasite


def randul(text, inceput, sfarsit):
    """Rândul întreg în care se află un fragment."""
    urmatorul = text.find("\n", sfarsit)
    return text[text.rfind("\n", 0, inceput) + 1 : urmatorul if urmatorul >= 0 else len(text)]


def cifre(lucrarea, celelalte, rezultate):
    """Cifrele unei suprafețe care nu se află în lucrare, în date sau în rezultatele programelor.

    Întoarce numărul cifrelor comparate și diferențele, ca la fara_cele_admise.
    """
    cunoscute = numere(lucrarea) | numere_din_date()
    for rezultat in rezultate:
        cunoscute |= numere(rezultat) | numere(rezultat.replace(".", ","))
    comparate = 0
    diferente = []
    for suprafata, text in celelalte.items():
        if suprafata in NEVERIFICATE:
            continue
        for gasit in NUMAR.finditer(fara_citate(text)):
            comparate += 1
            numar, inceput, sfarsit = gasit[0], gasit.start(), gasit.end()
            if numar in cunoscute:
                continue
            if citeaza_valoarea_veche(suprafata, randul(text, inceput, sfarsit)):
                continue
            context = text[max(0, inceput - 60) : sfarsit + 30].replace("\n", " ")
            mesaj = f"{suprafata}: {numar} nu se află în lucrare, în date sau în rezultate: "
            diferente.append((suprafata, [numar], f"{mesaj}„…{context}…”"))
    return comparate, diferente


# Frazele care spun același lucru


def fraze(text):
    """Frazele destul de lungi pentru a fi comparate: (fraza, cuvintele ei, paragraful)."""
    for paragraf in text.split("\n"):
        for fraza in re.split(r"(?<=[.!?;])\s+(?=[A-ZĂÂÎȘȚ„(])", paragraf):
            cuvinte = frozenset(
                cuvant
                for cuvant in re.findall(r"[^\W\d_]{3,}", fraza.lower())
                if cuvant not in CUVINTE_DE_LEGATURA
            )
            if len(cuvinte) >= MINIM_CUVINTE:
                yield fraza.strip(), cuvinte, paragraf


def index_de_cuvinte(frazele_lucrarii):
    """Cuvântul → pozițiile frazelor din lucrare care îl conțin."""
    index = defaultdict(set)
    for i, (_, cuvinte, _) in enumerate(frazele_lucrarii):
        for cuvant in cuvinte:
            index[cuvant].add(i)
    return index


def fraza_cea_mai_apropiata(cuvinte, frazele_lucrarii, index):
    """Asemănarea cu cea mai apropiată frază din lucrare și poziția ei; (0, None) dacă nu există.

    Asemănarea este numărul cuvintelor comune, împărțit la numărul tuturor cuvintelor celor două
    fraze.
    """
    comune = Counter()
    for cuvant in cuvinte:
        pozitii = index.get(cuvant, ())
        if len(pozitii) < CUVANT_FRECVENT:
            comune.update(pozitii)
    asemanari = []
    for i, numar in comune.items():
        if numar >= len(cuvinte) * MINIM_COMUNE:
            pereche = frazele_lucrarii[i][1]
            asemanari.append((len(cuvinte & pereche) / len(cuvinte | pereche), i))
    return max(asemanari, default=(0, None))


def fara_trimiteri(fraza):
    """Fraza fără trimiteri la capitole, la figuri și la surse; numărul figurii are testul lui."""
    return TRIMITERE.sub(" ", FIGURA.sub(" ", CAPITOL.sub(" ", fraza)))


def paralele(lucrarea, text):
    """Frazele unei suprafețe care repetă o frază din lucrare, dar cu altă cifră sau alt capitol.

    O cifră diferă dacă nu se află nici în fraza din lucrare, nici în paragraful ei, iar fraza din
    lucrare are, la rândul ei, o cifră absentă de pe suprafață. Întoarce numărul perechilor și
    diferențele: (cifrele, fraza de pe suprafață, fraza din lucrare).
    """
    frazele_lucrarii = list(fraze(lucrarea))
    index = index_de_cuvinte(frazele_lucrarii)
    perechi = 0
    diferente = []
    for fraza, cuvinte, _ in fraze(text):
        if not numere(fraza) and not CAPITOL.search(fraza):
            continue
        asemanare, i = fraza_cea_mai_apropiata(cuvinte, frazele_lucrarii, index)
        if asemanare < ACEEASI_AFIRMATIE:
            continue
        perechi += 1
        originalul, _, paragraful = frazele_lucrarii[i]
        numai_aici = numere(fara_trimiteri(fraza)) - numere(paragraful)
        numai_in_lucrare = numere(fara_trimiteri(originalul)) - numere(fraza)
        if numai_aici and numai_in_lucrare:
            diferente.append((sorted(numai_aici), fraza, originalul))
        capitole, din_lucrare = set(CAPITOL.findall(fraza)), set(CAPITOL.findall(originalul))
        if capitole and din_lucrare and capitole != din_lucrare:
            diferente.append((["capitolul " + "/".join(sorted(capitole))], fraza, originalul))
    return perechi, diferente


def numai_cuvinte(text):
    """Cuvintele și cifrele, cu litere mici, fără semne și fără trimiterile la capitole."""
    text = CAPITOL.sub("", text.replace("↗", "")).lower()
    return " ".join(re.sub(r"[\W_]+", " ", text).split())


def text_vechi(lucrarea, celelalte, valori_admise, erata=""):
    """Frazele site-ului care urmează lucrarea trebuie să fie identice cu ale ei.

    Zonele marcate sunt verificate și de genereaza_site.py. O frază admisă este recunoscută după
    începutul ei, mai lung de TEXT_ADMIS caractere; un început fără efect este semnalat.
    """
    adaugate_de_site = re.compile(r"^Anexa (?=[A-E]\.\d)|\s*\(Fig\. [^)]+\)")
    textul_actual = numai_cuvinte((lucrarea + " " + erata).replace("\n", " "))
    frazele_lucrarii = list(fraze(lucrarea))
    index = index_de_cuvinte(frazele_lucrarii)
    nefolosite = {
        pereche for pereche in perechi_admise(valori_admise) if len(pereche[1]) > TEXT_ADMIS
    }
    inceputuri = {
        suprafata: tuple(v for s, v in nefolosite if s == suprafata) for suprafata in celelalte
    }
    comparate = 0
    erori = []
    for suprafata, text in celelalte.items():
        if not suprafata.endswith(".html") or suprafata in NEVERIFICATE:
            continue
        for fraza, cuvinte, _ in fraze(text):
            if "|" in fraza:
                continue
            comparate += 1
            if numai_cuvinte(adaugate_de_site.sub("", fraza)) in textul_actual:
                continue
            asemanare, _ = fraza_cea_mai_apropiata(cuvinte, frazele_lucrarii, index)
            if asemanare < ACEEASI_FRAZA:
                continue
            admise_aici = [v for v in inceputuri[suprafata] if fraza.startswith(v)]
            nefolosite -= {(suprafata, valoare) for valoare in admise_aici}
            if not admise_aici:
                erori.append(f"{suprafata}: „{fraza[:150]}”")
    return comparate, erori + admise_fara_efect(nefolosite)


# Datele județelor

# Antetul unei coloane → câmpul din setul de date.
COLOANE = [
    (re.compile(r"^cadre (?:de securitate|dss)\b(?!.*(?:/|loc))", re.I), "efective_dss_22dec"),
    (re.compile(r"^morți după 22 dec(?:\.|embrie)?$", re.I), "morti_post22_dec"),
    (re.compile(r"^morți faza 1\b", re.I), "morti_pre22_dec"),
    (re.compile(r"^morți faza 2\b", re.I), "morti_post22_dec"),
]
# Câmpul hărții din metodologie.html → câmpul din setul de date.
CAMPURI_HARTA = {
    "dss": "efective_dss_22dec",
    "pre": "morti_pre22_dec",
    "post": "morti_post22_dec",
    "wnd": "raniti_post22_dec",
    "burn": "ardere_arhive_ordin_22dec",
    "nod": "nod_militar_major",
    "bul": "inarmare_civili_buletin",
    "fr": "frontiera_1989",
}


def nume_simplu(judet):
    """Numele județului numai cu litere mici, fără diacritice și fără paranteze."""
    litere = unicodedata.normalize("NFKD", re.sub(r"\(.*?\)", "", judet).lower())
    return re.sub(r"[^a-z]", "", litere)


def date_judete():
    """Numele simplu al județului → rândul lui din setul de date."""
    with open(R / "date/dataset_42_judete_1989.csv", encoding="utf8") as fisier:
        return {nume_simplu(rand["judet"]): rand for rand in csv.DictReader(fisier)}


def judete(suprafata, text):
    """Valorile județelor, oriunde sunt tipărite sub un antet cunoscut, față de setul de date.

    Întoarce numărul valorilor comparate pentru fiecare tipar din COLOANE și erorile.
    """
    date = date_judete()
    comparate = Counter()
    erori = []
    for antet, *randuri in tabele(text):
        coloane = [
            (i, camp, tipar.pattern)
            for i, titlu in enumerate(antet)
            for tipar, camp in COLOANE
            if tipar.search(titlu)
        ]
        for rand in randuri:
            judet = date.get(nume_simplu(rand[0]))
            if not judet or len(rand) != len(antet):
                continue
            for i, camp, tipar in coloane:
                if not re.match(r"[\d.]+$", rand[i]):
                    continue
                comparate[tipar] += 1
                if rand[i].replace(".", "") != judet[camp]:
                    erori.append(
                        f"{suprafata}: {rand[0]}, „{antet[i]}”: {rand[i]}, nu {judet[camp]}"
                    )
    return comparate, erori


def harta():
    """Setul de date încorporat în metodologie.html (harta și graficele)."""
    date = date_judete()
    prezente = set()
    erori = []
    for inregistrare in re.findall(r'\{j:"[^}]*\}', citeste("metodologie.html")):
        perechi = re.findall(r'(\w+):(?:"([^"]*)"|(-?\d+))', inregistrare)
        valori = {camp: text or numar for camp, text, numar in perechi}
        nume = nume_simplu(valori["j"])
        prezente.add(nume)
        if nume not in date:
            erori.append(f"metodologie.html, harta: {valori['j']} nu există în setul de date")
            continue
        for camp, coloana in CAMPURI_HARTA.items():
            corect = date[nume][coloana]
            if valori.get(camp) != corect:
                erori.append(
                    f"metodologie.html, harta: {valori['j']}, {camp} = {valori.get(camp)}, "
                    f"nu {corect}"
                )
    for nume in sorted(set(date) - prezente):
        erori.append(f"metodologie.html, harta: lipsește {nume}")
    return len(prezente), erori


# Capitolele ipotezelor

# „Ipoteza IV”, „Ipotezele II și III”
IPOTEZE_NUMITE = r"\bIpotez(?:a|ei|ele|elor) ([IVX]+(?:(?:, | și )[IVX]+)*)\b"


def capitole_din_titluri():
    """Fișa → capitolul ei și ipoteza → capitolele ei, după titlurile lucrării, ca liste.

    Ipotezele II și III au câte două: capitolul propriu și studiul de caz despre București, al cărui
    titlu le numește.
    """
    ale_fiselor, ale_ipotezelor = {}, {}
    for capitol, titlu in re.findall(r"(?m)^## (\d+)\. (.+)", citeste(CALE_LUCRARE)):
        for fisa in re.findall(r"HIP-\d+", titlu):
            ale_fiselor[fisa] = [capitol]
        for enumerare in re.findall(IPOTEZE_NUMITE, titlu):
            for ipoteza in re.findall(r"[IVX]+", enumerare):
                ale_ipotezelor.setdefault(ipoteza, []).append(capitol)
    return ale_fiselor, ale_ipotezelor


def trimiteri_din_rand(suprafata, rand, ale_fiselor, ale_ipotezelor):
    """Trimiterile la capitole dintr-un rând: (enunțul, capitolele indicate, capitolele corecte)."""
    # în fișe: „Locul în lucrare: capitolul 11”, „Locul în lucrare (v4.6): Ipoteza I. […]; capitolul
    # 8” sau „incadrare: "capitolul 16, […]”; primul capitol numit este al fișei
    locul = re.match(
        r"\W*(?:Locul în lucrare(?: \([^)]*\))?|incadrare):.*?\bcapitolul (\d+)", rand, re.I
    )
    if locul and suprafata.startswith(FISA):
        fisa = suprafata.removeprefix(FISA)
        yield f"{fisa}, capitolul {locul[1]}", [locul[1]], ale_fiselor.get(fisa, [])

    # tabelul ipotezelor: numărul ipotezei în prima celulă, capitolul sau capitolele în alta
    celule = [celula.strip() for celula in rand.strip().strip("|").split("|")]
    if len(celule) > 3 and re.fullmatch(r"[IVX]+(?:\.[ab])?", celule[0]):
        capitole = [c for c in celule[1:] if re.fullmatch(r"\d{1,2}(?: ?, ?\d{1,2})*", c)]
        if capitole:
            enunt = f"Ipoteza {celule[0]} este trimisă la capitolul {capitole[0]}"
            corecte = ale_ipotezelor.get(celule[0].split(".")[0], [])
            yield enunt, re.findall(r"\d+", capitole[0]), corecte

    # „Ipotezele II și III (capitolul 11)”, în fișe și în README: capitolul indicat este unul dintre
    # cele ale fiecărei ipoteze. În lucrare și pe paginile care o reproduc, paranteza poate trimite
    # și la alt capitol, de exemplu la descrierea sursei.
    if suprafata == "lucrarea" or suprafata.endswith(".html"):
        return
    for enumerare, capitol in re.findall(
        IPOTEZE_NUMITE + r"[^.;|]{0,40}?\([Cc]apitolul (\d+)", rand
    ):
        for ipoteza in re.findall(r"[IVX]+", enumerare):
            ale_ei = ale_ipotezelor.get(ipoteza, [])
            corecte = [capitol] if capitol in ale_ei else ale_ei
            yield f"Ipoteza {ipoteza}, capitolul {capitol}", [capitol], corecte


def ipoteze_capitole(texte):
    """Capitolul indicat împreună cu o ipoteză sau cu o fișă este cel din titlurile lucrării."""
    capitole = capitole_din_titluri()
    comparate = 0
    erori = []
    for suprafata, text in texte.items():
        for rand in text.split("\n"):
            for enunt, indicate, corecte in trimiteri_din_rand(suprafata, rand, *capitole):
                comparate += 1
                if indicate != corecte:
                    erori.append(
                        f"{suprafata}: {enunt}; după titluri, {', '.join(corecte) or 'niciunul'}"
                    )
    return comparate, erori


# Toate comparațiile


def toate(rezultate):
    """Compară toate suprafețele. `rezultate` sunt textele afișate de scripturi.

    Întoarce numărul comparațiilor de fiecare fel și lista erorilor.
    """
    lucrarea, _, celelalte = suprafete()
    texte = {"lucrarea": lucrarea, **celelalte}
    valori_admise, dovedite, erori = admise()
    erori += dovezi_fara_obiect(dovedite, celelalte)
    comparate = {}

    comparate["cifre"], de_admis = cifre(lucrarea, celelalte, rezultate)

    comparate["afirmații paralele"] = 0
    for suprafata, text in celelalte.items():
        if suprafata in NEVERIFICATE:
            continue
        perechi, diferente = paralele(lucrarea, text)
        comparate["afirmații paralele"] += perechi
        for diferite, fraza, originalul in diferente:
            if not citeaza_valoarea_veche(suprafata, fraza):
                mesaj = f"{suprafata}: {', '.join(diferite)} în „{fraza[:120]}”; "
                mesaj += f"în lucrare: „{originalul[:120]}”"
                de_admis.append((suprafata, diferite, mesaj))
    erori += fara_cele_admise(de_admis, valori_admise, dovedite)

    pe_coloane = Counter()
    for suprafata, text in texte.items():
        numere_comparate, gasite = judete(suprafata, text)
        pe_coloane += numere_comparate
        erori += gasite
    comparate["valori pe județe"] = pe_coloane.total()
    erori += [
        f"nicio valoare pe județe nu are antetul „{tipar.pattern}”; controlul nu compară nimic"
        for tipar, _ in COLOANE
        if not pe_coloane[tipar.pattern]
    ]

    comparate["județe pe hartă"], gasite = harta()
    erori += gasite
    comparate["trimiteri ipoteză–capitol"], gasite = ipoteze_capitole(texte)
    return comparate, erori + gasite


# PDF-ul

# Antetul și subsolul paginilor, care pot întrerupe o frază.
MARGINILE_PAGINII = re.compile(
    r"(?m)^\f?(?:DOI: \S+ · CC BY .*|Pagina \d+ / \d+|DECEMBRIE 1989 · OPEN DATA"
    r"|Working Paper v[\d.]+ · .*)$"
)
# Titlul unui capitol și codurile fișelor lui, tipărite separat.
CODURI_DIN_TITLU = re.compile(r" (?=\(HIP-\d+[^()]*\)$)")


def sir_de_cautat(text):
    """Textul fără spații și fără semnele pe care PDF-ul le poate așeza altfel.

    Fiecare număr rămâne întreg, între „<” și „>”, cu virgula și cu minusul lui, iar sfârșitul
    frazei își păstrează semnul: altfel, „0,5” s-ar găsi în „0,54”, iar „oraș”, în „orașe”. Cratima
    dintre două cifre se elimină, pentru că pdftotext o pierde la capătul rândului.
    """
    text = unicodedata.normalize("NFKC", text).lower()
    text = re.sub(r"(?<=\d)-\s*(?=\d)", "", text)
    bucati = re.findall(r"−?\d+(?:[.,]\d+)*|[^\W\d_]+|[.!?]", text)
    return "".join(f"<{bucata}>" if bucata[-1].isdigit() else bucata for bucata in bucati)


def pdf(lucrarea, octeti):
    """Fiecare frază a lucrării se află întreagă în PDF, inclusiv cifrele de la marginile ei."""
    extras = subprocess.run(["pdftotext", "-", "-"], input=octeti, capture_output=True, check=True)
    tiparit = sir_de_cautat(MARGINILE_PAGINII.sub("", extras.stdout.decode("utf8")))
    comparate = 0
    erori = []
    for fraza, _, paragraf in fraze(lucrarea):
        if "|" in fraza or fraza.startswith(("!", "#")):
            continue
        if "Notă de versiune" in paragraf[:40]:
            continue  # nota de versiune nu se tipărește
        parti = CODURI_DIN_TITLU.split(fraza) if paragraf.startswith("#") else [fraza]
        comparate += 1
        cautate = [sir_de_cautat(re.sub(r"<[^>]+>", "", parte)) for parte in parti]
        if not all(cautata in tiparit for cautata in cautate):
            erori.append(f"„{fraza[:140]}”")
    return comparate, erori


def main():
    referinte = (R / "teste/referinta").glob("*.txt")
    comparate, erori = toate([fisier.read_text(encoding="utf8") for fisier in referinte])
    print(comparate)
    print("\n".join(erori))


if __name__ == "__main__":
    main()
