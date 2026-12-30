#!/usr/bin/env python3
"""Generează actori.html din tabelele locale ale actorilor și ale relațiilor.

Rulare: python3 -B scripturi/genereaza_actori.py [directorul cu date] [--momente]
Implicit, datele se citesc din ../handoff-v3.3/actori (local, nepublicat). Cu --momente, programul
afișează și componența instituțiilor la cele patru momente.

Citește, din directorul cu date: actori.json (actorii și instituțiile), relatii.csv (relațiile),
portrete.tsv și portrete-rezervate.tsv (fotografiile).
Scrie: actori.html, img-actori/*.jpg și .gitattributes. Cere biblioteca Pillow.

Reguli aplicate aici:
- intră în pagină numai relațiile cu afisare=da; celelalte nu lasă nicio urmă, nici măcar un număr
  lipsă (identificatorii relațiilor nu se scriu în pagină);
- în citate, numele persoanelor fără fișă de actor se înlocuiesc cu o descriere între paranteze
  drepte;
- fotografiile libere (portrete.tsv) au licență Creative Commons, sunt opere ale guvernului SUA sau
  sunt declarate în domeniul public pe Wikimedia Commons (fotografii românești publicate în 1990, cu
  autor necunoscut);
- imaginile din portrete-rezervate.tsv nu intră sub CC BY 4.0; creditul arată sursa, regimul
  drepturilor și temeiul identificării. „sursa”: reproducerea este permisă cu menționarea sursei.
  „rezervate”: acordul titularului se cere ulterior (hotărârea autorului, 27.12.2026), iar imaginea
  se retrage la cererea lui și lipsește din arhiva versiunii (.gitattributes, scris aici).
  „refuzate” și „neconfirmate” (identificare nesigură): imaginea nu se publică;
- nimeni nu este identificat după chip, ci numai după legendă, titlu sau prezentare verbală;
- meniul și subsolul se preiau din bucuresti.html, ca pagina să rămână la fel cu restul site-ului.
"""

import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from html import escape, unescape
from pathlib import Path

from PIL import Image

sys.dont_write_bytecode = True  # înaintea modulului de mai jos, ca să nu rămână fișiere .pyc
import navigare

RADACINA = Path(__file__).resolve().parent.parent
ARGUMENTE = [x for x in sys.argv[1:] if not x.startswith("--")]
DATE = Path(ARGUMENTE[0]) if ARGUMENTE else RADACINA.parent / "handoff-v3.3" / "actori"
DIRECTOR_FOTOGRAFII = RADACINA / "img-actori"
CIORNA = False


# Datele, citite o singură dată și folosite de toate funcțiile


def citeste_tabel(nume, separator=","):
    with open(DATE / nume, encoding="utf8") as fisier:
        return list(csv.DictReader(fisier, delimiter=separator))


ACTORI_SI_INSTITUTII = json.loads((DATE / "actori.json").read_text(encoding="utf8"))
ACTORI = {actor["id"]: actor for actor in ACTORI_SI_INSTITUTII["actori"]}
INSTITUTII = {institutie["id"]: institutie for institutie in ACTORI_SI_INSTITUTII["institutii"]}
TOATE_RELATIILE = citeste_tabel("relatii.csv")
RELATII = [r for r in TOATE_RELATIILE if r["afisare"] == "da"]  # numai acestea intră în pagină
RELATII_DUPA_ID = {r["id"]: r for r in RELATII}
RELATII_PE_TIP = Counter(r["tip"] for r in RELATII)
RELATII_PE_BAZA = Counter(r["baza"] for r in RELATII)

# Cele patru momente: cheia din actori.json, data și ora, numele din pagină
CHEI_MOMENTE = ["1989-12-21", "1989-12-22 seara", "1989-12-24", "1989-12-28"]
MOMENTE = [
    datetime(1989, 12, 21, 12),
    datetime(1989, 12, 22, 22),
    datetime(1989, 12, 24, 12),
    datetime(1989, 12, 28, 23, 59),
]
NUME_MOMENTE = [
    ("21 decembrie", "ora 12"),
    ("22 decembrie, seara", "ora 22"),
    ("24 decembrie", "ora 12"),
    ("28 decembrie", "sfârșitul zilei"),
]
INCEPUTUL_PERIOADEI = datetime(1989, 12, 16)  # ține locul momentului dinaintea celui dintâi

# Tipul relației și numele lui din pagină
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
NUME_TINTE = {
    "grup": "Grupul format înainte de 1989",
    "gru": "GRU",
    "kgb": "KGB",
    "sovietic": "Servicii sovietice, neprecizate",
    "dss": "Securitate (DSS), colaborare",
}
# Poziția la 22 decembrie, ora 22: cheia, numele, explicația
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
NUME_TABERE = {cheie: nume_tabara for cheie, nume_tabara, _ in TABERE}

# Textele scurte ale schemei; momentul se numără de la 0

NUME_SCURTE = {
    "cc-pcr": "Conducerea PCR și a statului",
    "dir-operatii": "Direcția Operații",
    "caat": "Apărarea Antiaeriană a Teritoriului",
    "usla": "USLA",
    "um-0110": "UM 0110",
}
# Formele numelui, de la cea mai lungă la cea mai scurtă: codul paginii o alege pe prima care încape
VARIANTE_NUME = {
    "stanculescu": ["Victor Stănculescu", "V. A. Stănculescu"],
    "voican": ["Gelu Voican Voiculescu", "G. Voican Voiculescu", "G. V. Voiculescu"],
    "dumitrescu": ["Emil Dumitrescu", "E. Dumitrescu"],
    "radu-nicolae": ["Radu Nicolae"],
}
NUME_DE_FAMILIE = {
    "ceausescu-n": "N. Ceaușescu",
    "ceausescu-e": "E. Ceaușescu",
    "voican": "Voiculescu",
    "radu-nicolae": "Radu Nicolae",
}
# Rolul scris sub nume, după relația din care rezultă
ROLURI = {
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
# Formele mai scurte ale unui rol sau ale unei stări, pentru casetele înguste
ROLURI_SCURTE = {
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
# Rolul care diferă la un singur moment: (actorul, instituția, momentul)
ROLURI_LA_MOMENT = {("gusa", "mstm", 2): "șef, numai titular"}
# Când cea mai recentă relație este una dintre acestea, rolul se ia de la prima relație din tabel
ROL_DE_LA_PRIMA_RELATIE = ("r020", "r036")
# Instituția în care apare o persoană cu mai multe funcții este prima din această listă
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
NOTE_CASETE = {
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
STARI = {
    "milea": {1: "decedat la 22.12.1989"},
    "ionita": {0: "decedat înainte de 1989"},
    "ceausescu-n": {1: "reținut la 22.12.1989", 3: "executat la 25.12.1989"},
    "ceausescu-e": {1: "reținută la 22.12.1989", 3: "executată la 25.12.1989"},
}

# Înlocuirile din citate: persoanele fără fișă de actor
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
CITATE_INLOCUITE = []  # completată de citat()

# Sursele care au un link
ADRESA_TEXTE = "https://github.com/decembrie1989open/atlas-decembrie-1989/blob/main/texte/"
FISIERE_TEXTE = {
    "OFF-1994, partea 3": "OFF-1994-comisia-senatoriala-part3-timisoara.txt",
    "OFF-1994, partea 4": "OFF-1994-comisia-senatoriala-part4-bucuresti.txt",
    "OFF-1994, partea 7": "OFF-1994-comisia-senatoriala-part7-national.txt",
    "OFF-1994, Opinii separate": "OFF-1994-comisia-senatoriala-opinii-separate.txt",
    "Monitorul Oficial nr. 1/1989": "PRM-1989-monitorul-oficial-nr1-22dec.txt",
    "Monitorul Oficial nr. 2/1989": "PRM-1989-monitorul-oficial-nr2-25dec.txt",
    "Stenograma CPEx, 17.12.1989": "PRM-1989-cpex-17dec.txt",
    "Stenograma de la CC, 22.12.1989": "PRM-1989-cc-cfsn-22dec.txt",
}
ADRESE_PDF = {
    "OFF-2022": "https://old.mpublic.ro/sites/default/files/PDF/rechizitoriu_revolutie.pdf",
    "OFF-2019-I": "https://luju.ro/static/files/2021/martie/26/rechizitoriu_Revolutia_1989.pdf",
}

# Fotografiile
LICENTE_LIBERE = ("CC ", "Domeniu public (guvernul SUA)", "Domeniu public (declarat")
MARIME_FOTOGRAFIE = (240, 300)
FOTOGRAFII = {}  # completate, ca și mulțimile următoare, de pregateste_fotografiile()
FARA_ACORD = set()  # există o imagine, dar titularul a refuzat reproducerea ei
NECONFIRMATE = set()  # există o imagine, dar sursa nu arată sigur că este a persoanei
NEPUBLICATE = ("refuzate", "neconfirmate")  # regimurile imaginilor care nu intră în pagină
DREPTURI = {
    "rezervate": (
        "Drepturile aparțin titularului; imaginea nu intră sub licența CC BY 4.0 și se retrage la "
        "cererea lui."
    ),
    "sursa": (
        "Sursa permite reproducerea cu menționarea ei; imaginea nu intră sub licența CC BY 4.0."
    ),
}

# Singurul actor cu o atribuire întemeiată pe un document anterior datei de 22 decembrie
ACTORUL_CU_DOCUMENT = "stanculescu"
# Parte a unor conflicte, dar fără fișă și fără loc în schemă
GRUPUL_DE_OFITERI = "ofiteri-mapn"
# Câmpurile unei relații neafișate care se caută în pagină și lungimea fragmentelor, în cuvinte
CAMPURI_ASCUNSE = ("citat", "relatie", "nota", "contraproba")
CUVINTE_LA_RAND = 6


# Datele calendaristice


def moment(data, sfarsit):
    """Data din tabel, ca moment exact.

    O dată fără oră, fără zi sau fără lună este un interval: `sfarsit` alege ultima lui clipă în
    locul celei dintâi. O dată lipsă vine înaintea sau după toate celelalte.
    """
    if not data:
        return datetime(9000, 1, 1) if sfarsit else datetime(1, 1, 1)
    if "T" in data:
        return datetime.fromisoformat(data)
    parti = [int(x) for x in data.split("-")]
    if not sfarsit:
        return datetime(*(parti + [1, 1])[:3])
    if len(parti) == 3:
        return datetime(*parti, 23, 59)
    if len(parti) == 1:
        an_urmator, luna_urmatoare = parti[0] + 1, 1
    else:
        an_urmator, luna_urmatoare = parti[0] + parti[1] // 12, parti[1] % 12 + 1
    return datetime(an_urmator, luna_urmatoare, 1) - timedelta(minutes=1)


def este_activa(relatie, clipa):
    """Dacă funcția sau subordonarea este în vigoare la momentul dat."""
    # O funcție începută înainte de 22.12 și încheiată „la 22.12”, fără oră, este încetată la ora
    # 22: așa o tratează actori.json (instituție desființată sau fără titular) și codificarea
    # taberei „regim” (funcție încetată în acea zi).
    incheiata_la_22 = relatie["pana_la"] == "1989-12-22" and relatie["de_la"] < "1989-12-22"
    if incheiata_la_22 and clipa >= MOMENTE[1]:
        return False
    return moment(relatie["de_la"], False) <= clipa < moment(relatie["pana_la"], True)


def vechime(relatie):
    """Cheia de ordonare a relațiilor: începutul, apoi identificatorul."""
    return moment(relatie["de_la"], False), relatie["id"]


def zi(data):
    """Data scrisă în pagină: 22.12.1989, ora 12:06."""
    if not data:
        return ""
    calendar, _, ora = data.partition("T")
    parti = calendar.split("-")
    if len(parti) == 3:
        text = f"{int(parti[2])}.{parti[1]}.{parti[0]}"
    else:
        text = ".".join(reversed(parti))
    return text + (f", ora {ora}" if ora else "")


def perioada(relatie):
    """Perioada unei relații, cu precizarea că este aproximativă ori contradictorie."""
    inceput, sfarsit = zi(relatie["de_la"]), zi(relatie["pana_la"])
    if not inceput and not sfarsit:
        return "nedatată în sursă"
    fara_sfarsit = relatie["tip"] == "atribuire" and not sfarsit
    if inceput and (inceput == sfarsit or fara_sfarsit):
        text = inceput
    else:
        text = f"{inceput or 'început nedat'} – {sfarsit or 'sfârșit nedat'}"
    precizari = {
        "contradictorie": " (sursele se contrazic)",
        "aproximativ": " (aproximativ)",
    }
    return text + precizari.get(relatie["precizie_data"], "")


# Textele: citate, note, numere, nume


def text_html(text):
    return escape(str(text), quote=True)


def fara_nume_straine(text):
    """Textul unui citat, cu numele persoanelor fără fișă înlocuite de o descriere."""
    for tipar, inlocuire in INLOCUIRI:
        text = re.sub(tipar, inlocuire, text)
    return text


def citat(relatie):
    """Citatul relației, așa cum apare în pagină; cele cu nume înlocuite se țin minte."""
    text = re.sub(r"\s+", " ", relatie["citat"]).strip()
    text_nou = fara_nume_straine(text)
    if text_nou != text:
        CITATE_INLOCUITE.append((relatie["id"], relatie["sursa"]))
    return text_nou


def nota_relatiei(relatie):
    """Nota din tabel, fără trimiterile de lucru; notele care trimit la v0 nu se publică."""
    nota = (
        relatie["nota"]
        .replace(" (rândul următor)", "")
        .replace(", vezi biografia", ", la biografie")
        .replace("vezi biografia", "la biografie")
    )
    return "" if re.search(r"\bv0\b", nota) else nota


def nota_actorului(actor):
    """Nota despre datele incerte, fără numele unui inculpat care nu are fișă."""
    nota = actor["nota"]
    if nota.startswith("A nu se confunda"):
        return ""
    return re.sub(
        r"numai pentru cpt\. \S+, din același dosar",
        "numai pentru un alt inculpat din același dosar",
        nota,
    )


def cate(numar, singular, plural):
    """Numărul și substantivul lui: „1 relație”, „12 relații”, „20 de relații”."""
    if numar == 1:
        return f"{numar} {singular}"
    if numar == 0 or 0 < numar % 100 < 20:
        return f"{numar} {plural}"
    return f"{numar} de {plural}"


def insiruire(elemente):
    """Elementele, cu virgulă între ele și cu „și” înaintea ultimului."""
    if len(elemente) > 1:
        return ", ".join(elemente[:-1]) + " și " + elemente[-1]
    return "".join(elemente)


def cine(relatie):
    """Autorul afirmației; calitatea fără nume primește articol: „un militar…”."""
    autor = relatie["cine_afirma"]
    return ("un " + autor) if re.match(r"(militar|membru)\b", autor) else autor


def nume(identificator):
    """Numele unui actor sau al unei instituții."""
    if identificator in ACTORI:
        return ACTORI[identificator]["nume"]
    return INSTITUTII[identificator]["nume"]


def initiale(id_actor):
    if id_actor == "voican":
        return "GV"
    cuvinte = re.sub(r"\(.*?\)", "", ACTORI[id_actor]["nume"]).split()
    return cuvinte[0][0] + cuvinte[-1][0]


def variante_nume(id_actor):
    """Formele numelui, de la cea întreagă la numele de familie."""
    intreg = ACTORI[id_actor]["nume"]
    cuvinte = intreg.split()
    variante = VARIANTE_NUME.get(id_actor)
    if not variante:
        initiala = "Șt." if cuvinte[0].startswith("Șt") else cuvinte[0][0] + "."
        variante = [intreg, initiala + " " + " ".join(cuvinte[1:])]
    familie = NUME_DE_FAMILIE.get(id_actor, cuvinte[-1])
    return list(dict.fromkeys(variante + [familie]))


# Linkurile


def link_extern(adresa, text, clasa="src-ext"):
    return (
        f'<a class="{clasa}" href="{text_html(adresa)}" target="_blank" rel="noopener">'
        f"{text_html(text)} &#8599;</a>"
    )


def sursa(trimitere):
    """Trimiterea, cu link la pagina din PDF, la rândul din text sau la pagina de internet."""
    pdf = re.match(r"(OFF-2022|OFF-2019-I), p\. (\d+)", trimitere)
    if pdf:
        return link_extern(f"{ADRESE_PDF[pdf[1]]}#page={pdf[2]}", trimitere)
    rand_text = re.match(r"(.*), L(\d+)$", trimitere)
    if rand_text and rand_text[1] in FISIERE_TEXTE:
        adresa = f"{ADRESA_TEXTE}{FISIERE_TEXTE[rand_text[1]]}#L{rand_text[2]}"
        return link_extern(adresa, trimitere, "src-ref")
    internet = re.match(r"(.*?) \((https://[^)]+)\)$", trimitere)
    if internet:
        return link_extern(internet[2], internet[1])
    return text_html(trimitere)


def catre(identificator, text=None):
    """Link către fișa unui actor sau a unei instituții."""
    fel = "actor" if identificator in ACTORI else "structura"
    fisa = f"{fel}-{identificator}"
    return f'<a href="#{fisa}" data-deschide="{fisa}">{text_html(text or nume(identificator))}</a>'


# Fotografiile


def este_libera(rand_tabel):
    """Dacă fotografia are una dintre licențele libere admise."""
    return rand_tabel["statut"] == "liber" and rand_tabel["licenta"].startswith(LICENTE_LIBERE)


def autorul_fotografiei(rand_tabel):
    """Autorul scris în credit; „necunoscut” și „anonim” primesc aceeași formă."""
    if "VRTS" in rand_tabel["licenta"]:
        return "autor necunoscut, colecția MApN"
    if re.match(r"(necunoscut|anonim)", rand_tabel["autor"]):
        return "autor necunoscut"
    return rand_tabel["autor"]


def deschide_imaginea(rand_tabel):
    return Image.open(DATE / rand_tabel["fisier_local"]).convert("RGB")


def salveaza_imaginea(imagine, id_actor):
    imagine = imagine.resize(MARIME_FOTOGRAFIE, Image.LANCZOS)
    imagine.info.clear()  # fără comentariile și metadatele fișierului original
    imagine.save(DIRECTOR_FOTOGRAFII / f"{id_actor}.jpg", quality=84, optimize=True)


def fotografie_libera(rand_tabel, id_actor):
    """Datele de care are nevoie creditul unei fotografii libere."""
    data = rand_tabel["data_foto"].split(" (")[0]
    an = re.match(r"\d{4}", data)
    return {
        "src": f"img-actori/{id_actor}.jpg",
        "autor": autorul_fotografiei(rand_tabel),
        "an": an[0] if an else "",
        "data": "fotografie din " + zi(data) if an else "data necunoscută",
        "lic": re.sub(r" \(.*\)", "", rand_tabel["licenta"]),
        "lic_url": rand_tabel["url_licenta"],
        "pag": rand_tabel["url_pagina"],
        "titlu": rand_tabel["titlu_fisier"],
    }


def decupata(imagine, rand_tabel):
    """Imaginea decupată după tabel; raportul laturilor trebuie să fie 4:5."""
    if rand_tabel["decupaj"]:
        imagine = imagine.crop(tuple(int(x) for x in rand_tabel["decupaj"].split(",")))
    if abs(imagine.width / imagine.height - 0.8) > 0.03:
        raise SystemExit(f"{rand_tabel['actor']}: decupajul nu are raportul 4:5")
    return imagine


def fotografie_rezervata(rand_tabel, id_actor):
    """Datele de care are nevoie creditul unei imagini care nu intră sub CC BY 4.0."""
    data = rand_tabel["data_foto"]
    text_data = "data necunoscută"
    if data:
        dupa_evenimente = " (după evenimente)" if int(data[:4]) > 1990 else ""
        text_data = "imagine din " + zi(data) + dupa_evenimente
    return {
        "src": f"img-actori/{id_actor}.jpg",
        "autor": rand_tabel["autor"],
        "an": data[:4],
        "data": text_data,
        "pag": rand_tabel["url_pagina"],
        "titlu": rand_tabel["titlu"],
        "sursa": rand_tabel["sursa"],
        "ident": rand_tabel["identificare"],
        "drepturi": DREPTURI[rand_tabel["drepturi"]],
    }


def adauga_fotografiile_libere(id_dupa_nume):
    """Adaugă fotografiile cu licență admisă ale persoanelor care au fișă."""
    for rand_tabel in citeste_tabel("portrete.tsv", "\t"):
        if este_libera(rand_tabel) and rand_tabel["actor"] in id_dupa_nume:
            id_actor = id_dupa_nume[rand_tabel["actor"]]
            salveaza_imaginea(deschide_imaginea(rand_tabel), id_actor)
            FOTOGRAFII[id_actor] = fotografie_libera(rand_tabel, id_actor)


def verifica_regimurile(randuri, id_dupa_nume):
    """Oprește programul dacă un actor are și o imagine care se publică, și una care nu se publică.

    După ordinea rândurilor, pagina ar putea arăta fotografia și ar spune totodată că lipsește.
    """
    regimuri = defaultdict(set)
    for rand_tabel in randuri:
        regimuri[rand_tabel["actor"]].add(rand_tabel["drepturi"])
    for actor, ale_lui in regimuri.items():
        nepublicate = sorted(ale_lui & set(NEPUBLICATE))
        if nepublicate and ale_lui - set(NEPUBLICATE):
            raise SystemExit(
                f"portrete-rezervate.tsv: {id_dupa_nume.get(actor, actor)} are și o imagine care "
                f"se publică, și una cu regimul „{', '.join(nepublicate)}”; se păstrează un "
                "singur regim"
            )


def adauga_fotografiile_rezervate(id_dupa_nume):
    """Adaugă imaginile cu alt regim; cele refuzate ori neconfirmate nu se publică.

    O imagine aleasă aici o înlocuiește pe cea liberă. Refuzul sau îndoiala se rețin numai când
    actorul nu are o imagine liberă.
    """
    randuri = citeste_tabel("portrete-rezervate.tsv", "\t")
    verifica_regimurile(randuri, id_dupa_nume)
    for rand_tabel in randuri:
        if rand_tabel["actor"] not in id_dupa_nume:
            raise SystemExit(f"portrete-rezervate.tsv: actor necunoscut, {rand_tabel['actor']}")
        id_actor = id_dupa_nume[rand_tabel["actor"]]
        if rand_tabel["drepturi"] == "neconfirmate":
            if id_actor not in FOTOGRAFII:
                NECONFIRMATE.add(id_actor)
        elif rand_tabel["drepturi"] == "refuzate":
            if id_actor not in FOTOGRAFII:
                FARA_ACORD.add(id_actor)
        else:
            salveaza_imaginea(decupata(deschide_imaginea(rand_tabel), rand_tabel), id_actor)
            FOTOGRAFII[id_actor] = fotografie_rezervata(rand_tabel, id_actor)


def scrie_gitattributes():
    """Scoate din arhivele versiunilor imaginile cu drepturi rezervate.

    Arhiva unei versiuni (Zenodo) nu mai poate fi modificată, deci nu cuprinde imaginile care se pot
    retrage la cerere.
    """
    text = (
        "# Imagini cu drepturi rezervate: rămân pe site, dar nu intră în arhivele versiunilor. "
        "Scris de scripturi/genereaza_actori.py\n"
    )
    for id_actor in sorted(FOTOGRAFII):
        if FOTOGRAFII[id_actor].get("drepturi") == DREPTURI["rezervate"]:
            text += f"img-actori/{id_actor}.jpg export-ignore\n"
    (RADACINA / ".gitattributes").write_text(text, encoding="utf8")


def pregateste_fotografiile():
    """Scrie imaginile publicabile și le șterge pe cele care nu se mai publică."""
    DIRECTOR_FOTOGRAFII.mkdir(exist_ok=True)
    id_dupa_nume = {actor["nume"]: actor["id"] for actor in ACTORI.values()}
    adauga_fotografiile_libere(id_dupa_nume)
    adauga_fotografiile_rezervate(id_dupa_nume)
    for fisier in DIRECTOR_FOTOGRAFII.glob("*.jpg"):
        if fisier.stem not in FOTOGRAFII:
            fisier.unlink()
    scrie_gitattributes()


def credit(id_actor):
    """Creditul fotografiei: autorul, data, sursa și licența ori regimul drepturilor."""
    foto = FOTOGRAFII[id_actor]
    autor, data = text_html(foto["autor"]), text_html(foto["data"])
    pagina_sursei = (
        f'<a href="{text_html(foto["pag"])}" target="_blank" rel="noopener">'
        f"{text_html(foto['titlu'])}</a>"
    )
    if "drepturi" in foto:
        return (
            f"Imagine: {autor}; {data}. {pagina_sursei}, {text_html(foto['sursa'])}. "
            f"Identificare: {text_html(foto['ident'])}. {foto['drepturi']} "
            "Decupaj și redimensionare."
        )
    licenta = (
        f'<a href="{text_html(foto["lic_url"])}" target="_blank" rel="noopener license">'
        f"{text_html(foto['lic'])}</a>"
    )
    return (
        f"Fotografie: {autor}; {data}. {pagina_sursei}, Wikimedia Commons, {licenta}. "
        "Decupaj și redimensionare."
    )


def avatar(id_actor):
    """Portretul mic din listă sau, în lipsa lui, inițialele."""
    tabara = ACTORI[id_actor]["tabara_22dec"]
    if id_actor in FOTOGRAFII:
        return (
            f'<span class="av t-{tabara}"><img src="{FOTOGRAFII[id_actor]["src"]}" alt="" '
            'width="40" height="50" loading="lazy"/></span>'
        )
    return f'<span class="av t-{tabara}" aria-hidden="true">{initiale(id_actor)}</span>'


# Relațiile, în fișe


def rand(titlu, continut):
    return f"<div><dt>{titlu}</dt><dd>{continut}</dd></div>"


def autor_si_an(relatie):
    """Autorul afirmației, în interiorul unui titlu care începe el însuși cu „după”."""
    autor = text_html(cine(relatie)).replace(", după ", ", care invocă ")
    return f"{autor} ({relatie['an_afirmatie']})"


def partea_conflictului(relatie, id_fisa):
    """Cealaltă parte a conflictului, văzută din fișa în care se scrie."""
    if id_fisa == relatie["actor_id"]:
        return f"Față de <b>{text_html(nume(relatie['tinta_id']))}</b>"
    if relatie["actor_id"] in ACTORI:
        return f"Din partea lui <b>{text_html(nume(relatie['actor_id']))}</b>"
    return "Din partea unor ofițeri din conducerea MApN"


def titlul_relatiei(relatie, id_fisa):
    """Titlul relației, văzut din fișa actorului sau a instituției în care se scrie."""
    continut = text_html(relatie["relatie"])
    if relatie["tip"] == "functie":
        din_fisa_actorului = id_fisa == relatie["actor_id"]
        cealalta_parte = relatie["tinta_id"] if din_fisa_actorului else relatie["actor_id"]
        return f"<b>{text_html(nume(cealalta_parte))}</b>: {continut}"
    if relatie["tip"] == "atribuire":
        return f"După {autor_si_an(relatie)}: {continut}"
    return f"{partea_conflictului(relatie, id_fisa)}, după {autor_si_an(relatie)}: {continut}"


def dependente(relatie):
    """Afirmațiile de care relația nu este independentă; cele neafișate nu se numesc."""
    identificatori = relatie["sursa_independenta_de"].replace(" ", "").split(";")
    afisate = [RELATII_DUPA_ID[x] for x in identificatori if x in RELATII_DUPA_ID]
    return list(dict.fromkeys(f"{cine(r)} ({r['an_afirmatie']})" for r in afisate))


def detaliile_relatiei(relatie):
    """Rândurile care apar la deschiderea relației: autorul, sursa, citatul, contraproba."""
    nume_perioada = {"atribuire": "Perioada invocată", "functie": "Perioada"}
    randuri = [
        rand("Cine afirmă", text_html(cine(relatie))),
        rand("Anul sursei", relatie["an_afirmatie"]),
        rand("Baza", text_html(relatie["baza"])),
        rand("Sursa", sursa(relatie["sursa"])),
        rand("Citat", f"<q>{text_html(citat(relatie))}</q>"),
        rand("Contraprobă", text_html(relatie["contraproba"] or "Nu a fost găsită.")),
        rand(nume_perioada.get(relatie["tip"], "Data"), text_html(perioada(relatie))),
    ]
    afirmatii = dependente(relatie)
    if afirmatii:
        randuri.append(rand("Nu este independentă de", text_html("; ".join(afirmatii))))
    nota = nota_relatiei(relatie)
    if nota:
        randuri.append(rand("Precizare", text_html(nota)))
    return "".join(randuri)


def relatie_cu_titlu(relatie, titlu):
    """O relație: titlul, perioada și baza ei, apoi detaliile, care se deschid la cerere."""
    clasa = {"functie": "fn", "atribuire": "at"}.get(relatie["tip"], "cf")
    data = ""
    if relatie["tip"] != "atribuire":  # perioada invocată de o atribuire apare numai în detalii
        data = f'<span class="rel-d">{text_html(perioada(relatie))}</span>'
    etichete = f'<span class="et">{text_html(relatie["baza"])}</span>'
    if relatie["contraproba"]:
        etichete += '<span class="et et-k">contraprobă</span>'
    return (
        f'<details class="rel {clasa}"><summary><span class="rel-t">{titlu}</span>{data}'
        f'<span class="ets">{etichete}</span></summary>'
        f"<dl>{detaliile_relatiei(relatie)}</dl></details>"
    )


def relatii_in_fisa(relatii, id_fisa):
    return "".join(relatie_cu_titlu(r, titlul_relatiei(r, id_fisa)) for r in relatii)


def subordonare(relatie):
    """Relația dintre două instituții, cu amândouă în titlu."""
    subordonata = text_html(nume(relatie["actor_id"]))
    superioara = text_html(nume(relatie["tinta_id"]))
    titlu = f"<b>{subordonata}</b> → <b>{superioara}</b>: {text_html(relatie['relatie'])}"
    return relatie_cu_titlu(relatie, titlu)


# Fișa unui actor


def motivul_lipsei(id_actor):
    """De ce fișa nu are fotografie."""
    if id_actor in FARA_ACORD:
        return "Titularul drepturilor nu a permis reproducerea fotografiei găsite."
    if id_actor in NECONFIRMATE:
        return (
            "Sursa fotografiei găsite nu arată cu certitudine cine este în imagine; fotografia va "
            "fi adăugată numai după confirmare."
        )
    return "Nu a fost găsită nicio imagine publică însoțită de numele acestei persoane."


def fotografia_fisei(id_actor):
    """Fotografia și creditul ei sau, în lipsă, inițialele și motivul."""
    actor = ACTORI[id_actor]
    if id_actor not in FOTOGRAFII:
        return (
            f'<div class="foto fara"><span class="av av-m t-{actor["tabara_22dec"]}" '
            f'aria-hidden="true">{initiale(id_actor)}</span>'
            f"<span>{motivul_lipsei(id_actor)}</span></div>"
        )
    foto = FOTOGRAFII[id_actor]
    fel = "Portret pictat" if "pictat" in foto["autor"] else "Fotografie"
    an = ", " + foto["an"] if foto["an"] else ""
    return (
        f'<figure class="foto"><img src="{foto["src"]}" width="240" height="300" loading="lazy" '
        f'alt="{fel}: {text_html(actor["nume"])}{an}"/>'
        f"<figcaption>{credit(id_actor)}</figcaption></figure>"
    )


def identitatea(actor):
    """Anii, funcția, poziția la 22 decembrie, studiile și situația judiciară."""
    tabara = actor["tabara_22dec"]
    studii = actor.get("studii_urss") or "neconsemnate în sursele consultate"
    pozitia = f'<span class="pct t-{tabara}"></span>{text_html(NUME_TABERE[tabara])}'
    randuri = [
        rand("Ani", text_html(actor["ani"])),
        rand("Funcția în decembrie 1989", text_html(actor["functie_1989"])),
        rand("Poziția la 22 decembrie, ora 22", pozitia),
        rand("Studii în URSS", text_html(studii)),
        rand("Situația judiciară", text_html(actor["situatie_judiciara"])),
    ]
    nota = nota_actorului(actor)
    if nota:
        randuri.append(rand("Date incerte", text_html(nota)))
    return "".join(randuri)


def sursa_biografiei(sursa_actor):
    """O sursă a biografiei: pagină de internet, cu data consultării, sau loc din corpus."""
    if sursa_actor["tip"] != "web":
        return f"<li>{sursa(sursa_actor['ref'])}</li>"
    return (
        f'<li><a href="{text_html(sursa_actor["url"])}" target="_blank" rel="noopener">'
        f"{text_html(sursa_actor['titlu'])}</a>, consultat la {zi(sursa_actor['consultat'])}</li>"
    )


def biografia(actor):
    """Biografia și sursele ei, într-un element care se deschide la cerere."""
    o_singura_sursa = ""
    if actor["o_singura_sursa_biografica"]:
        o_singura_sursa = (
            '<p class="mic">Cariera de dinainte de 1989 are, în afara corpusului, cel mult o '
            "sursă; fișa cere completare.</p>"
        )
    surse = "".join(sursa_biografiei(x) for x in actor["surse"])
    return (
        '<details class="bio"><summary>Biografie</summary>'
        f"<p>{text_html(actor['bio'])}</p>{o_singura_sursa}"
        f'<p class="mic">Surse:</p><ul class="mic">{surse}</ul></details>'
    )


def functiile_din_fisa(id_actor):
    """Funcțiile actorului, în ordinea începutului lor."""
    functii = [r for r in RELATII if r["actor_id"] == id_actor and r["tip"] == "functie"]
    functii.sort(key=vechime)
    continut = relatii_in_fisa(functii, id_actor)
    if not continut:
        continut = '<p class="mic">Nicio funcție codificată în structurile din schemă.</p>'
    return f"<h4>Funcții <span>{len(functii)}</span></h4>{continut}"


def atribuirile_din_fisa(id_actor):
    """Afilierile atribuite, grupate după organizația căreia i se atribuie actorul."""
    atribuiri = [r for r in RELATII if r["actor_id"] == id_actor and r["tip"] == "atribuire"]
    text = f"<h4>Afilieri atribuite <span>{len(atribuiri)}</span></h4>"
    if not atribuiri:
        return text + '<p class="mic">Nu este afișată nicio atribuire.</p>'
    text += '<p class="avert">Afirmații ale unor persoane sau instituții, nu fapte stabilite.</p>'
    for tinta in TINTE:
        despre_tinta = [r for r in atribuiri if r["tinta_id"] == tinta]
        if despre_tinta:
            numar = cate(len(despre_tinta), "afirmație", "afirmații")
            text += f"<h5>{text_html(NUME_TINTE[tinta])}: {numar}</h5>"
            text += relatii_in_fisa(despre_tinta, id_actor)
    return text


def ale_actorului(id_actor):
    """Relațiile în care actorul este una dintre părți."""
    return [r for r in RELATII if id_actor in (r["actor_id"], r["tinta_id"])]


def conflictele_din_fisa(id_actor):
    """Conflictele în care actorul este una dintre părți."""
    conflicte = [r for r in ale_actorului(id_actor) if r["tip"] == "conflict"]
    continut = relatii_in_fisa(conflicte, id_actor)
    if not continut:
        continut = '<p class="mic">Niciun conflict codificat.</p>'
    return f"<h4>Conflicte <span>{len(conflicte)}</span></h4>{continut}"


def fisa(id_actor):
    """Fișa: în stânga, identitatea și biografia; în dreapta, relațiile."""
    actor = ACTORI[id_actor]
    return (
        f'<div class="fisa"><div class="fisa-id">{fotografia_fisei(id_actor)}'
        f'<dl class="ident">{identitatea(actor)}</dl>{biografia(actor)}</div>'
        f'<div class="fisa-rel">{functiile_din_fisa(id_actor)}{atribuirile_din_fisa(id_actor)}'
        f"{conflictele_din_fisa(id_actor)}</div></div>"
    )


def actor_in_lista(id_actor):
    """Rândul actorului din listă; fișa apare la deschiderea lui."""
    actor = ACTORI[id_actor]
    numar = cate(len(ale_actorului(id_actor)), "relație", "relații")
    return (
        f'<details class="actor" id="actor-{id_actor}"><summary>{avatar(id_actor)}'
        f'<span class="ac-n"><strong>{text_html(actor["nume"])}</strong> '
        f"<span>{text_html(actor['ani'])}</span></span>"
        f'<span class="ac-f">{text_html(actor["functie_1989"])}</span>'
        f'<span class="ac-r">{numar}</span></summary>{fisa(id_actor)}</details>'
    )


# Schema la cele patru momente


def membrii_activi():
    """Pentru fiecare moment: instituția, actorii ei și funcțiile lor active atunci."""
    membri = []
    for clipa in MOMENTE:
        la_moment = defaultdict(lambda: defaultdict(list))
        for r in RELATII:
            if r["tip"] == "functie" and r["actor_id"] in ACTORI and este_activa(r, clipa):
                la_moment[r["tinta_id"]][r["actor_id"]].append(r)
        membri.append(la_moment)
    return membri


def institutia_principala(id_actor, la_moment):
    """Instituția în care actorul apare ca persoană, nu ca a doua funcție; None, dacă nu are."""
    for id_institutie in PRIORITATE:
        if id_actor in la_moment[id_institutie]:
            return id_institutie
    return None


def institutiile_principale(membri):
    """Pentru fiecare moment, instituția principală a fiecărui actor."""
    principale = []
    for la_moment in membri:
        principale.append({i: institutia_principala(i, la_moment) for i in ACTORI})
    return principale


def rol(id_actor, id_institutie, m, functii):
    """Rolul scris sub numele actorului, după cea mai recentă funcție din instituție."""
    if (id_actor, id_institutie, m) in ROLURI_LA_MOMENT:
        return ROLURI_LA_MOMENT[id_actor, id_institutie, m]
    functie = max(functii, key=vechime)
    if functie["id"] in ROL_DE_LA_PRIMA_RELATIE:
        functie = min(functii, key=lambda r: r["id"])
    if functie["id"] in ROLURI:
        return ROLURI[functie["id"]]
    return "membru" if functie["relatie"].startswith("membru") else functie["relatie"]


def superiorii_activi(id_institutie, m):
    """Instituțiile cărora, după relatii.csv, instituția le este subordonată la momentul dat."""
    return {
        r["tinta_id"]
        for r in RELATII
        if r["tip"] == "functie" and r["actor_id"] == id_institutie and este_activa(r, MOMENTE[m])
    }


def exista(stare):
    return stare["stare"] not in ("neînființată", "desființată")


def caseta(id_institutie, m, la_moment, principale):
    """O instituție la un moment, cu cheile scurte pe care le citește codul paginii.

    v: apare în schemă; st: starea; nota: precizarea; sub: instituțiile superioare (la) și dacă
    subordonarea are un citat (c); mem: actorii (a), cu rolul (r), dacă instituția este locul lor
    principal (p) și dacă o conduc (c).
    """
    stare = INSTITUTII[id_institutie]["momente"][CHEI_MOMENTE[m]]
    actori = [
        {
            "a": id_actor,
            "r": rol(id_actor, id_institutie, m, functii),
            "p": principale[id_actor] == id_institutie,
            "c": id_actor in stare["conducator"],
        }
        for id_actor, functii in la_moment[id_institutie].items()
    ]
    ordinea = list(ACTORI)
    actori.sort(key=lambda x: (not x["c"], not x["p"], ordinea.index(x["a"])))
    cu_citat = superiorii_activi(id_institutie, m)
    return {
        "v": exista(stare),
        "st": stare["stare"],
        "nota": NOTE_CASETE.get((id_institutie, m), ""),
        "sub": [{"la": superior, "c": superior in cu_citat} for superior in stare["subordonare"]],
        "mem": actori,
    }


def ale_schemei():
    """Instituțiile propriu-zise, fără țintele atribuirilor."""
    return [i for i in INSTITUTII if INSTITUTII[i]["tip"] == "institutie"]


def schema_institutiilor(membri, principale):
    """Numele (n) și casetele celor patru momente (m), pentru fiecare instituție."""
    schema = {}
    for id_institutie in ale_schemei():
        casete = [caseta(id_institutie, m, membri[m], principale[m]) for m in range(len(MOMENTE))]
        numele = NUME_SCURTE.get(id_institutie, nume(id_institutie))
        schema[id_institutie] = {"n": numele, "m": casete}
    return schema


def nepotriviri(membri):
    """Deosebirile dintre relatii.csv și actori.json, pentru fiecare instituție și moment."""
    gasite = []
    for id_institutie in ale_schemei():
        for m, cheie in enumerate(CHEI_MOMENTE):
            stare = INSTITUTII[id_institutie]["momente"][cheie]
            activi = membri[m][id_institutie]
            loc = f"{id_institutie} {cheie}"
            if activi and not exista(stare):
                gasite.append(f"{loc}: are membri activi, dar starea este „{stare['stare']}”")
            for conducator in stare["conducator"]:
                if conducator not in activi:
                    gasite.append(f"{loc}: conducătorul {conducator} nu are relație activă")
            for superior in superiorii_activi(id_institutie, m) - set(stare["subordonare"]):
                gasite.append(f"{loc}: relație activă către {superior}, absentă din actori.json")
    return gasite


def fara_functie(principale):
    """Pentru fiecare moment, actorii fără nicio instituție, în ordinea taberelor."""
    ordonati = []
    for tabara in NUME_TABERE:
        ordonati += [i for i in ACTORI if ACTORI[i]["tabara_22dec"] == tabara]
    pe_momente = []
    for la_moment in principale:
        pe_momente.append([i for i in ordonati if la_moment[i] is None])
    return pe_momente


def stare_fara_functie(id_actor, m):
    """Textul de sub numele unui actor fără funcție: ultima stare cunoscută sau anii de viață."""
    stari = STARI.get(id_actor, {})
    incepute = [inceput for inceput in stari if inceput <= m]
    return stari[max(incepute)] if incepute else ACTORI[id_actor]["ani"]


def atribuiri_pe_perechi():
    """Numărul atribuirilor (n) dintre un actor (a) și o țintă (t)."""
    perechi = Counter((r["actor_id"], r["tinta_id"]) for r in RELATII if r["tip"] == "atribuire")
    return [{"a": id_actor, "t": tinta, "n": n} for (id_actor, tinta), n in perechi.items()]


def conflicte_pe_momente():
    """Conflictele începute până la fiecare moment (de la a către b).

    Un conflict este nou dacă a început după momentul precedent.
    """
    pe_momente = []
    for m, clipa in enumerate(MOMENTE):
        momentul_precedent = MOMENTE[m - 1] if m else INCEPUTUL_PERIOADEI
        perechi = {}
        for r in RELATII:
            if r["tip"] != "conflict" or r["actor_id"] == GRUPUL_DE_OFITERI:
                continue
            if moment(r["de_la"], False) <= clipa:
                pereche = (r["actor_id"], r["tinta_id"])
                este_nou = moment(r["de_la"], True) > momentul_precedent
                perechi[pereche] = perechi.get(pereche, False) or este_nou
        pe_momente.append([{"a": a, "b": b, "nou": nou} for (a, b), nou in perechi.items()])
    return pe_momente


def datele_schemei(schema, afara, atribuiri):
    """Datele citite de codul paginii."""
    actori = {}
    for id_actor, actor in ACTORI.items():
        actori[id_actor] = {
            "n": variante_nume(id_actor),
            "c": actor["tabara_22dec"],
            "i": initiale(id_actor),
            "f": FOTOGRAFII[id_actor]["src"] if id_actor in FOTOGRAFII else "",
            "s": [stare_fara_functie(id_actor, m) for m in range(len(MOMENTE))],
        }
    return {
        "mom": [f"{ziua}, {ora}" for ziua, ora in NUME_MOMENTE],
        "inst": schema,
        "tinte": [[tinta, NUME_TINTE[tinta]] for tinta in TINTE],
        "act": actori,
        "afara": afara,
        "scurt": ROLURI_SCURTE,
        "atr": atribuiri,
        "con": conflicte_pe_momente(),
    }


# Fișa unei instituții sau a unei ținte a atribuirilor


def rand_moment(id_institutie, m, caseta_moment):
    """Instituția la un moment: starea, subordonarea, persoanele, precizarea."""
    stare = INSTITUTII[id_institutie]["momente"][CHEI_MOMENTE[m]]
    persoane = "; ".join(f"{catre(x['a'])}, {text_html(x['r'])}" for x in caseta_moment["mem"])
    superiori = ", ".join(text_html(INSTITUTII[x]["nume"]) for x in stare["subordonare"])
    return (
        f'<tr><th scope="row">{NUME_MOMENTE[m][0]}</th>'
        f'<td data-t="Starea">{text_html(stare["stare"])}</td>'
        f'<td data-t="Subordonată față de">{superiori or "–"}</td>'
        f'<td data-t="Persoane din tabel">{persoane or "–"}</td>'
        f'<td data-t="Precizare">{text_html(stare["nota"]) or "–"}</td></tr>'
    )


def institutia_pe_momente(id_institutie, casete):
    """Tabelul momentelor, subordonările cu sursa lor și conflictele care privesc instituția."""
    randuri = "".join(rand_moment(id_institutie, m, x) for m, x in enumerate(casete))
    text = (
        '<table class="mini"><thead><tr><th>Moment</th><th>Starea</th>'
        "<th>Subordonată față de</th><th>Persoane din tabel</th><th>Precizare</th></tr></thead>"
        f"<tbody>{randuri}</tbody></table>"
    )
    subordonari = [
        r
        for r in RELATII
        if r["tip"] == "functie"
        and r["actor_id"] in INSTITUTII
        and id_institutie in (r["actor_id"], r["tinta_id"])
    ]
    if subordonari:
        text += "<h5>Subordonări, cu sursa lor</h5>"
        text += "".join(subordonare(r) for r in subordonari)
    conflicte = [r for r in RELATII if r["tip"] == "conflict" and r["tinta_id"] == id_institutie]
    if conflicte:
        text += "<h5>Conflicte</h5>" + relatii_in_fisa(conflicte, id_institutie)
    return text


def atribuirile_tintei(id_tinta):
    """Actorii cărora li se atribuie afilierea, cu numărul afirmațiilor despre fiecare."""
    tinta = INSTITUTII[id_tinta]
    introducere = ""
    if tinta["tip"] == "institutie":
        introducere = "<h5>Colaborare atribuită</h5>"
    elif tinta["nota"]:
        introducere = f'<p class="mic">{text_html(tinta["nota"])}</p>'
    pe_actor = Counter(
        r["actor_id"] for r in RELATII if r["tip"] == "atribuire" and r["tinta_id"] == id_tinta
    )
    actori = "".join(
        f"<li>{catre(id_actor)}: {cate(numar, 'afirmație', 'afirmații')}</li>"
        for id_actor, numar in pe_actor.most_common()
    )
    return (
        f'{introducere}<p class="avert">Afirmații ale unor persoane sau instituții, nu fapte '
        "stabilite. Sursa fiecăreia se află în fișa actorului.</p>"
        f'<ul class="lt">{actori}</ul>'
    )


def fisa_institutiei(id_institutie, schema):
    """Fișa unei instituții ori a unei ținte; Securitatea este și una, și alta."""
    continut = ""
    if id_institutie in schema:
        continut += institutia_pe_momente(id_institutie, schema[id_institutie]["m"])
    if id_institutie in TINTE:
        continut += atribuirile_tintei(id_institutie)
    return (
        f'<details class="actor str" id="structura-{id_institutie}"><summary><span class="ac-n">'
        f"<strong>{text_html(nume(id_institutie))}</strong></span></summary>"
        f'<div class="fisa">{continut}</div></details>'
    )


# Tabelele de sinteză

TITULARI = [
    ("Apărare", "mapn"),
    ("Stat Major", "mstm"),
    ("Guvern", "guvern"),
    ("Interne", "mi"),
    ("Securitate", "dss"),
    ("CFSN", "cfsn"),
]


def titularul(id_institutie, m):
    """Conducătorul instituției la un moment sau, în lipsa lui, starea ei."""
    stare = INSTITUTII[id_institutie]["momente"][CHEI_MOMENTE[m]]
    if id_institutie == "guvern" and m == 0:
        return "Dăscălescu"  # nu are fișă de actor
    if stare["stare"] in ("neînființată", "demis", "neconstituit"):
        return text_html(stare["stare"].replace("neînființată", "neînființat"))
    conducatori = stare["conducator"]
    if id_institutie == "dss":
        conducatori = conducatori[:1]
    linkuri = [catre(id_actor, nume(id_actor).split()[-1]) for id_actor in conducatori]
    return ", ".join(linkuri) or "neprecizat"


def tabelul_titularilor():
    """Titularii principalelor instituții la cele patru momente."""
    coloane = ""
    for m, (ziua, _) in enumerate(NUME_MOMENTE):
        titlu = ziua.split(",")[0].replace("decembrie", "dec.")
        coloane += f'<th scope="col" data-m="{m}">{titlu}</th>'
    randuri = ""
    for eticheta, id_institutie in TITULARI:
        randuri += f'<tr><th scope="row">{eticheta}</th>'
        for m in range(len(MOMENTE)):
            randuri += f'<td data-m="{m}">{titularul(id_institutie, m)}</td>'
        randuri += "</tr>"
    return (
        '<table class="titulari"><caption>Titularii la cele patru momente</caption><thead><tr>'
        f'<th scope="col"></th>{coloane}</tr></thead><tbody>{randuri}</tbody></table>'
    )


def tabelul_bazelor():
    """Numărul relațiilor, după baza afirmației și după tip."""
    pe_tip_si_baza = Counter((r["tip"], r["baza"]) for r in RELATII)
    coloane = "".join(f'<th scope="col">{eticheta}</th>' for _, eticheta in TIPURI)
    randuri = ""
    for baza in BAZE:
        numere = "".join(f"<td>{pe_tip_si_baza[tip, baza]}</td>" for tip, _ in TIPURI)
        randuri += (
            f'<tr><th scope="row">{baza[0].upper() + baza[1:]}</th>{numere}'
            f"<td>{RELATII_PE_BAZA[baza]}</td></tr>"
        )
    totaluri = "".join(f"<td>{RELATII_PE_TIP[tip]}</td>" for tip, _ in TIPURI)
    return (
        '<div class="table-card"><table class="data-grid proc-table met"><thead><tr>'
        f'<th scope="col">Baza afirmației</th>{coloane}<th scope="col">Total</th></tr></thead>'
        f'<tbody>{randuri}<tr class="tot"><th scope="row">Total</th>{totaluri}'
        f"<td>{len(RELATII)}</td></tr></tbody></table></div>"
    )


# Stilul și codul paginii

STIL = r"""/* Pagina actorilor: schema, panoul și lista (numai pe această pagină) */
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
COD = r"""/* Schema actorilor: SVG calculat din datele paginii, fără biblioteci externe */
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

# Pagina


def partile_comune():
    """Fonturile, meniul, subsolul și versiunea lucrării, preluate din bucuresti.html."""
    model = (RADACINA / "bucuresti.html").read_text(encoding="utf8")
    meniu = re.search(r'<nav class="topbar".*?</nav>', model, re.S)[0]
    meniu = meniu.replace(' class="active" aria-current="page"', "")
    meniu = meniu.replace(
        '<a href="actori.html">', '<a href="actori.html" class="active" aria-current="page">'
    )
    assert "actori.html" in meniu
    subsol = re.search(r"<footer>.*?</footer>", model, re.S)[0]
    fonturi = re.search(
        r'<link rel="preconnect".*?<link rel="stylesheet" href="assets/site.css"/>', model, re.S
    )[0]
    versiune = re.search(r"Working Paper v[\d.]+", model)[0]
    return fonturi, meniu, subsol, versiune


def antetul():
    """Titlul paginii, prezentarea schemei și avertismentul despre atribuiri."""
    ciorna = " · ciornă nepublicată" if CIORNA else ""
    cu_atribuire = {r["actor_id"] for r in RELATII if r["tip"] == "atribuire"}
    atribuiri = cate(RELATII_PE_TIP["atribuire"], "", "atribuiri")
    return f"""<header class="page-hero ox">
  <div class="page-hero-inner">
    <div class="breadcrumb"><a href="index.html">Atlas Decembrie 1989</a><span>/</span><span>Actorii{ciorna}</span></div>
    <h1 class="serif">Actorii și relațiile dintre ei</h1>
    <p class="page-lead">
      Schema prezintă conducerea și subordonarea instituțiilor statului la patru momente din decembrie 1989. Separat, sunt afișate, la cerere, afilierile pe care martori, procurori sau autori de opinii le-au atribuit unora dintre cei {len(ACTORI)} de actori ({len(cu_atribuire)} au cel puțin o atribuire) și conflictele consemnate între actori. Cele trei categorii de relații au valori probatorii diferite și sunt prezentate distinct.
    </p>
    <div class="hip-tldr" style="max-width:none;">
      <span class="hip-tldr-head">Valoarea probatorie a atribuirilor</span>
      <p>O afiliere atribuită nu este un fapt stabilit. Pentru fiecare sunt indicate autorul afirmației, anul, temeiul și, dacă există, contraproba. Din cele {atribuiri} afișate, una singură invocă un document identificat, anterior datei de 22 decembrie 1989: angajamentul de colaborare cu Securitatea din 1953, despre care rechizitoriul din 2019 arată că a fost semnat de Victor Atanasie Stănculescu și că este atașat dosarului, fără să îl reproducă. Persoanele inculpate beneficiază de prezumția de nevinovăție.</p>
    </div>
    <div class="jump-pills">
      <a class="jump-pill" href="#schema">Schema</a>
      <a class="jump-pill" href="#lista">Lista actorilor</a>
      <a class="jump-pill" href="#structuri">Instituțiile</a>
      <a class="jump-pill" href="#metoda">Metoda și limitele</a>
    </div>
  </div>
</header>"""


def alegerea_momentului():
    """Butoanele celor patru momente; primul este ales la deschiderea paginii."""
    butoane = ""
    for m, (ziua, ora) in enumerate(NUME_MOMENTE):
        ales = " checked" if m == 0 else ""
        butoane += (
            f'<label><input type="radio" name="moment" value="{m}"{ales}/>'
            f"<span><b>{ziua}</b> {ora}</span></label>"
        )
    return butoane


def sectiunea_schemei():
    """Comenzile, legenda, locul schemei și panoul în care se deschid fișele."""
    legenda = "".join(
        f'<li><span class="pct t-{tabara}"></span>{text_html(eticheta)}</li>'
        for tabara, eticheta in NUME_TABERE.items()
    )
    return f"""<section id="schema" class="band">
  <div class="band-header">
    <div><div class="kicker">Funcții · atribuiri · conflicte</div><h2 class="serif">Schema la patru momente</h2></div>
    <a class="band-link" href="#lista">Aceleași date, ca listă &#8595;</a>
  </div>
  <noscript><p class="avert">Schema necesită JavaScript. Informațiile ei se află integral în <a href="#lista">lista actorilor</a> și în <a href="#structuri">lista instituțiilor</a>, accesibile fără JavaScript.</p></noscript>
  <div class="comenzi" id="comenzi">
    <fieldset class="momente"><legend>Momentul</legend>
      {alegerea_momentului()}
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
      <div id="panou-gol"><h3 class="serif">Fișa actorului sau a instituției</h3><p>Fișa se deschide prin selectarea unui element al schemei și cuprinde funcția din 1989, biografia, situația judiciară și toate relațiile afișate, fiecare cu sursa, citatul și, unde a fost găsită, contraproba.</p>{tabelul_titularilor()}<p class="mic">La Securitate, Iulian Vlad este trecut ca titular prin deducție: nu este cunoscut un act prin care să fi fost înlocuit până la 31 decembrie; după un martor, Gheorghe Logofătu a preluat conducerea unităților după 22 decembrie. După Comisia senatorială, din 24 decembrie Ștefan Gușă nu și-a mai exercitat de fapt funcția. Data numirii lui Nicolae Militaru diferă de la o sursă la alta.</p></div>
      <div id="panou-fisa" hidden></div>
    </aside>
  </div>
</section>"""


def sectiunea_listei():
    """Lista actorilor, grupată după poziția de la 22 decembrie, ora 22."""
    lista = ""
    for tabara, eticheta, explicatie in TABERE:
        actori = [i for i in ACTORI if ACTORI[i]["tabara_22dec"] == tabara]
        lista += (
            f'<section class="tabara" aria-labelledby="tab-{tabara}"><h3 id="tab-{tabara}">'
            f'<span class="pct t-{tabara}"></span>{text_html(eticheta)} '
            f"<small>{text_html(explicatie)}</small></h3>"
        )
        lista += "".join(actor_in_lista(i) for i in actori) + "</section>"
    return f"""<section id="lista" class="band alt">
  <div class="band-header"><div><div class="kicker">{len(ACTORI)} de actori</div><h2 class="serif">Lista actorilor</h2></div></div>
  <p class="intro">Lista conține aceleași informații ca schema și poate fi parcursă din tastatură. Gruparea urmează poziția instituțională de la 22 decembrie 1989, ora 22, nu opiniile sau loialitatea persoanelor.</p>
  {lista}
</section>"""


def sectiunea_institutiilor(schema):
    """Fișele instituțiilor și ale țintelor atribuirilor."""
    institutii = "".join(fisa_institutiei(i, schema) for i in ale_schemei())
    tinte = "".join(
        fisa_institutiei(i, schema) for i in INSTITUTII if INSTITUTII[i]["tip"] == "tinta_atribuire"
    )
    return f"""<section id="structuri" class="band">
  <div class="band-header"><div><div class="kicker">Instituții și ținte ale atribuirilor</div><h2 class="serif">Instituțiile la cele patru momente</h2></div></div>
  {institutii}
  <h3 class="sub-h serif">Țintele atribuirilor</h3>
  {tinte}
</section>"""


def explicatia_lipsei(actori, motiv):
    """Fraza despre actorii care nu au fotografie dintr-un anumit motiv; vidă, dacă nu există."""
    if not actori:
        return ""
    numele_lor = insiruire([ACTORI[i]["nume"] for i in actori])
    return f"Pentru {text_html(numele_lor)} {motiv}"


def actorii_fara_fotografie():
    """De ce unii actori sunt reprezentați prin inițiale."""
    fara_imagine = [
        i for i in ACTORI if i not in FOTOGRAFII and i not in FARA_ACORD and i not in NECONFIRMATE
    ]
    return (
        explicatia_lipsei(
            [i for i in ACTORI if i in FARA_ACORD],
            "se afișează inițialele, deoarece titularii drepturilor nu au permis reproducerea "
            "fotografiilor găsite. ",
        )
        + explicatia_lipsei(
            [i for i in ACTORI if i in NECONFIRMATE],
            "se afișează inițialele, deoarece sursa fotografiei găsite nu arată cu certitudine "
            "cine este în imagine. ",
        )
        + explicatia_lipsei(
            fara_imagine, "nu a fost găsită nicio imagine publică însoțită de nume."
        )
    )


def creditele_fotografiilor():
    """Regimul drepturilor, regula identificării și creditul fiecărei fotografii."""
    total = cate(len(FOTOGRAFII), "fotografie", "fotografii")
    regimuri = Counter(foto.get("drepturi") for foto in FOTOGRAFII.values())
    fara_regim = regimuri[None]  # imaginile libere nu au câmpul „drepturi”
    libere = cate(fara_regim, "imagine are", "imagini au")
    celelalte = len(FOTOGRAFII) - fara_regim
    cu_mentionarea_sursei = cate(regimuri[DREPTURI["sursa"]], "provine", "provin")
    rezervate = regimuri[DREPTURI["rezervate"]]
    probabila = ""
    if any("probabilă" in foto.get("ident", "") for foto in FOTOGRAFII.values()):
        probabila = "; unde identificarea este doar probabilă, creditul o spune"
    credite = "".join(
        f"<li><strong>{text_html(ACTORI[i]['nume'])}.</strong> {credit(i)}</li>"
        for i in ACTORI
        if i in FOTOGRAFII
    )
    return (
        '<details class="actor cred"><summary><span class="ac-n">'
        "<strong>Creditele fotografiilor</strong></span>"
        f'<span class="ac-r">{total}</span></summary><div class="fisa"><p class="mic">'
        "Toate imaginile au fost decupate și redimensionate; fețele nu au fost modificate. "
        f"{libere} licență liberă sau se află în domeniul public. "
        f"Celelalte {celelalte} nu intră sub licența CC BY 4.0: {cu_mentionarea_sursei} din surse "
        f"care permit reproducerea cu menționarea lor, iar {rezervate} au drepturi rezervate și se "
        "retrag la cererea titularului, la adresa decembrie1989.open@gmail.com. "
        "Nimeni nu a fost identificat după chip, ci numai după textul care însoțește imaginea "
        "(legendă, titlu, descrierea, numele ori metadatele fișierului, nume scris pe imagine) sau "
        f"după prezentarea verbală{probabila}. {actorii_fara_fotografie()}</p>"
        f'<ul class="mic">{credite}</ul></div></details>'
    )


def sectiunea_metodei():
    """Sursele relațiilor, regulile de afișare, limitele schemei și creditele fotografiilor."""
    relatii = cate(len(RELATII), "relație", "relații")
    functii = cate(RELATII_PE_TIP["functie"], "", "funcții și subordonări")
    atribuiri = cate(RELATII_PE_TIP["atribuire"], "", "atribuiri")
    conflicte = cate(RELATII_PE_TIP["conflict"], "", "conflicte")
    lista_atribuirilor = [r for r in RELATII if r["tip"] == "atribuire"]
    cu_contraproba = sum(1 for r in lista_atribuirilor if r["contraproba"])
    dependente_de_alta = sum(1 for r in lista_atribuirilor if r["sursa_independenta_de"])
    return f"""<section id="metoda" class="band alt">
  <div class="band-header"><div><div class="kicker">Metodă și limite</div><h2 class="serif">Sursele relațiilor și limitele schemei</h2></div></div>
  <div class="met-g">
    <div>
      <p>Relațiile provin din corpusul studiului: rechizitoriile din 2019 și din 2022, Raportul Comisiei senatoriale și opiniile separate, Monitorul Oficial, decretele CFSN și stenogramele din 17 și 22 decembrie 1989. Presa și Wikipedia sunt folosite numai pentru biografii și pentru situația judiciară. Fiecare citat a fost căutat în text, la locul indicat.</p>
      <p>Pagina afișează <strong>{relatii}</strong>: {functii}, {atribuiri} și {conflicte}. {cu_contraproba} dintre atribuiri au o contraprobă, iar {dependente_de_alta} repetă altă afirmație sau se sprijină pe ea. Nu sunt afișate atribuirile care privesc o persoană în viață, ori fără dată cunoscută a decesului, și care au o singură sursă, fără document.</p>
      <p>Au fost incluse persoane publice numite în corpus, cu funcție de decizie între 17 și 30 decembrie 1989 sau indicate de cel puțin trei persoane ca participante la grupul format înainte de 1989. Lista nu este exhaustivă: prim-ministrul Constantin Dăscălescu și generalul în rezervă numit la 22 decembrie comandant militar al Televiziunii nu au fișă. Al doilea este desemnat prin funcție, deoarece nu conducea o instituție centrală. Martorii apar cu inițiale și calitate, ca în rechizitoriu; în citate, numele persoanelor fără fișă sunt înlocuite cu o descriere între paranteze drepte, iar omisiunile sunt marcate cu […].</p>
    </div>
    <div>{tabelul_bazelor()}</div>
  </div>
  <h3 class="sub-h serif">Limitele schemei</h3>
  <ul class="limite">
    <li>O legătură atribuită nu este dovedită. Schema arată numai că legătura a fost afirmată de autorul indicat în fișă.</li>
    <li>Lipsa unei legături nu înseamnă că ea nu a existat, ci că sursele folosite nu o afirmă sau că nu îndeplinește regula de afișare.</li>
    <li>Numărul afirmațiilor nu măsoară tăria probei. Mai mulți martori au lucrat în aceleași servicii și au declarat după 23–29 de ani.</li>
    <li>Cele patru momente nu redau schimbările dintre ele, iar unele date diferă de la o sursă la alta; diferențele sunt consemnate în fișe.</li>
    <li>Subordonarea formală nu arată cine a hotărât de fapt și nici dacă un ordin a fost executat.</li>
  </ul>
  {creditele_fotografiilor()}
</section>"""


def pagina(schema, afara, atribuiri):
    """Pagina întreagă."""
    fonturi, meniu, subsol, versiune = partile_comune()
    descriere = (
        f"Funcțiile, subordonările, afilierile atribuite și conflictele a {len(ACTORI)} de actori "
        "ai Revoluției din decembrie 1989, la patru momente, cu sursa și baza fiecărei relații și, "
        "unde a fost găsită, cu contraproba."
    )
    robots = '<meta name="robots" content="noindex"/>' if CIORNA else ""
    date_schema = json.dumps(
        datele_schemei(schema, afara, atribuiri), ensure_ascii=False, separators=(",", ":")
    )
    date_schema = date_schema.replace("</", "<\\/")  # „</” ar putea încheia elementul script
    return f'''<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Actorii și relațiile dintre ei · {versiune}</title>
<meta name="description" content="{text_html(descriere)}"/>
{robots}
<meta name="author" content="Decembrie 1989 · Open Data"/>
{fonturi}
<style>
{STIL}</style>
</head>
<body>
<div id="progress-bar"></div>

{meniu}

<main id="main">
{antetul()}

{sectiunea_schemei()}

{sectiunea_listei()}

{sectiunea_institutiilor(schema)}

{sectiunea_metodei()}
</main>

{navigare.pager("actori.html")}

{subsol}

<script src="assets/site.js"></script>
<script type="application/json" id="date-actori">{date_schema}</script>
<script>
{COD}</script>
</body>
</html>
'''


# Verificările


def verifica_afirmatiile_fixe():
    """Oprește programul dacă tabelele contrazic propozițiile scrise de mână în pagină.

    Acestea spun că o singură atribuire invocă un document identificat, anterior datei de 22
    decembrie 1989, și că un singur conflict este ulterior ultimului moment.
    """
    cu_document = [
        r
        for r in RELATII
        if r["tip"] == "atribuire"
        and r["baza"] == "document din epocă"
        and r["anterior_22dec"] == "da"
    ]
    assert len(cu_document) == 1 and cu_document[0]["actor_id"] == ACTORUL_CU_DOCUMENT, cu_document
    assert set(RELATII_PE_BAZA) <= set(BAZE)
    tarzii = [
        r for r in RELATII if r["tip"] == "conflict" and moment(r["de_la"], False) > MOMENTE[3]
    ]
    assert len(tarzii) == 1


def simplificat(text):
    """Cuvintele textului, cu litere mici, fără diacritice, despărțite și mărginite de spații."""
    descompus = unicodedata.normalize("NFKD", text.lower())
    fara_semne = "".join(c for c in descompus if not unicodedata.combining(c))
    return f" {' '.join(re.findall(r'\w+', fara_semne))} "


def textul_din_html(html):
    """Textul unei părți din pagină, simplificat: fără etichete, dar cu valorile atributelor."""
    atribute = " ".join(re.findall(r'\w="([^"]*)"', html))
    return simplificat(unescape(re.sub(r"<[^<>]+>", " ", html) + " " + atribute))


def fisele_din_pagina(html):
    """Fișele actorilor și ale structurilor: {„actor-…” sau „structura-…”: HTML-ul fișei}."""
    tipar = (
        r'(?s)<details class="actor[^"]*" id="([^"]+)">(.*?)(?=<details class="actor|</section>)'
    )
    return dict(re.findall(tipar, html))


def perechile_din_pagina(html, fise):
    """Perechile pe care le arată pagina: (tipul relației, actorul, ținta, numărul afirmațiilor).

    Se citesc din pagina scrisă: datele schemei, listele țintelor și titlurile din fișele actorilor.
    Numărul este None unde pagina nu îl arată.
    """
    date_schema = json.loads(re.search(r'(?s) id="date-actori">(.*?)</script>', html)[1])
    perechi = [("atribuire", x["a"], x["t"], x["n"]) for x in date_schema["atr"]]
    for la_moment in date_schema["con"]:
        perechi += [("conflict", x["a"], x["b"], None) for x in la_moment]
    for id_institutie, institutie in date_schema["inst"].items():
        for la_moment in institutie["m"]:
            perechi += [("functie", x["a"], id_institutie, None) for x in la_moment["mem"]]
            perechi += [
                ("functie", id_institutie, x["la"], None) for x in la_moment["sub"] if x["c"]
            ]
    for tinta in TINTE:
        lista = re.findall(
            r'<li><a href="#actor-([^"]+)"[^>]*>[^<]*</a>: (\d+) ', fise[f"structura-{tinta}"]
        )
        perechi += [("atribuire", id_actor, tinta, int(numar)) for id_actor, numar in lista]
        titlu = rf"<h5>{re.escape(text_html(NUME_TINTE[tinta]))}: (\d+) "
        for id_actor in ACTORI:
            for numar in re.findall(titlu, fise[f"actor-{id_actor}"]):
                perechi.append(("atribuire", id_actor, tinta, int(numar)))
    return perechi


def perechi_nejustificate(perechi):
    """Perechile din pagină fără nicio relație afișabilă ori cu alt număr de afirmații.

    Relațiile afișabile se iau din tabelul întreg, nu din RELATII: astfel se verifică și alegerea
    lor.
    """
    identificatori = defaultdict(list)
    afisabile = Counter()
    for r in TOATE_RELATIILE:
        cheie = (r["tip"], r["actor_id"], r["tinta_id"])
        identificatori[cheie].append(r["id"])
        afisabile[cheie] += r["afisare"] == "da"
    probleme = []
    for *cheie, numar in perechi:
        cheie = tuple(cheie)
        relatii = ", ".join(identificatori[cheie]) or f"fără rând în relatii.csv ({cheie[0]})"
        if not afisabile[cheie]:
            probleme.append(f"{relatii}: perechea apare în pagină fără nicio relație afișabilă")
        elif numar not in (None, afisabile[cheie]):
            probleme.append(
                f"{relatii}: pagina numără {numar} afirmații, dar se afișează {afisabile[cheie]}"
            )
    return probleme


def texte_simplificate(relatie):
    """Textele relației, simplificate, în forma din tabel și în cea pe care ar avea-o în pagină."""
    texte = {camp: [relatie[camp]] for camp in CAMPURI_ASCUNSE}
    texte["citat"].append(fara_nume_straine(re.sub(r"\s+", " ", relatie["citat"]).strip()))
    texte["nota"].append(nota_relatiei(relatie))
    return {camp: [simplificat(forma) for forma in forme] for camp, forme in texte.items()}


def fragmente(text):
    """Șirurile de cuvinte căutate în pagină; un text mai scurt se caută întreg."""
    cuvinte = text.split()
    ultimul = max(0, len(cuvinte) - CUVINTE_LA_RAND)
    siruri = [cuvinte[i : i + CUVINTE_LA_RAND] for i in range(ultimul + 1)]
    return {f" {' '.join(sir)} " for sir in siruri if sir}


def texte_ascunse_gasite(ascunsa, text_pagina, afisate):
    """Câmpurile relației ascunse din care pagina cuprinde un fragment.

    Nu se socotesc fragmentele care aparțin și uneia dintre relațiile afișate, date aici.
    """
    permise = "|".join(
        forma for r in afisate for forme in texte_simplificate(r).values() for forma in forme
    )
    return [
        camp
        for camp, forme in texte_simplificate(ascunsa).items()
        if any(
            fragment in text_pagina and fragment not in permise
            for forma in forme
            for fragment in fragmente(forma)
        )
    ]


def fisa_partii(relatie, camp, fise):
    """Numele fișei în care ar apărea relația; None pentru grupul de ofițeri, care nu are fișă."""
    identificator = relatie[camp]
    for fel in ("actor", "structura"):
        if f"{fel}-{identificator}" in fise:
            return f"{fel}-{identificator}"
    if identificator == GRUPUL_DE_OFITERI:
        return None
    raise SystemExit(
        f"relatii.csv: relația {relatie['id']}, neafișată: „{camp}” nu are fișă în pagină"
    )


def verifica_relatiile_ascunse(html):
    """Oprește programul dacă pagina cuprinde ceva dintr-o relație care nu se afișează.

    Mesajele numesc relația prin identificatorul ei; textul ei nu se afișează.
    """
    fise = fisele_din_pagina(html)
    probleme = perechi_nejustificate(perechile_din_pagina(html, fise))
    text_pagina = textul_din_html(html)
    afisate = [r for r in TOATE_RELATIILE if r["afisare"] == "da"]
    for ascunsa in TOATE_RELATIILE:
        if ascunsa["afisare"] == "da":
            continue
        for camp in texte_ascunse_gasite(ascunsa, text_pagina, afisate):
            probleme.append(f"{ascunsa['id']}: pagina cuprinde un fragment din „{camp}”")
        for parte in ("actor_id", "tinta_id"):
            fisa_ei = fisa_partii(ascunsa, parte, fise)
            if fisa_ei is None:
                continue
            # în fișa unei părți se admit numai textele relațiilor afișate ale acelei părți
            ale_partii = [r for r in afisate if ascunsa[parte] in (r["actor_id"], r["tinta_id"])]
            text_fisa = textul_din_html(fise[fisa_ei])
            for camp in texte_ascunse_gasite(ascunsa, text_fisa, ale_partii):
                probleme.append(f"{ascunsa['id']}: fișa părții cuprinde un fragment din „{camp}”")
    if re.search(r"\br\d{3}\b", html):
        probleme.append("pagina cuprinde un identificator de relație")
    if probleme:
        raise SystemExit("actori.html nu a fost scris:\n" + "\n".join(dict.fromkeys(probleme)))


# Afișarea


def afiseaza_momentele(schema, afara):
    """Componența instituțiilor la fiecare moment; „~” marchează a doua funcție a unei persoane."""
    for m, cheie in enumerate(CHEI_MOMENTE):
        print("\n" + cheie)
        print("  fără funcție:", ", ".join(afara[m]))
        for id_institutie, institutie in schema.items():
            la_moment = institutie["m"][m]
            if la_moment["v"]:
                superiori = [(x["la"], x["c"]) for x in la_moment["sub"]]
                actori = [
                    ("" if x["p"] else "~") + x["a"] + " = " + x["r"] for x in la_moment["mem"]
                ]
                print(f"  {id_institutie} [{la_moment['st']}] sub {superiori}:", "; ".join(actori))


def main():
    """Scrie fotografiile și pagina; pagina se scrie numai după ce trece verificările."""
    pregateste_fotografiile()
    membri = membrii_activi()
    principale = institutiile_principale(membri)
    schema = schema_institutiilor(membri, principale)
    afara = fara_functie(principale)
    atribuiri = atribuiri_pe_perechi()

    verifica_afirmatiile_fixe()
    html = pagina(schema, afara, atribuiri)
    verifica_relatiile_ascunse(html)
    (RADACINA / "actori.html").write_text(html, encoding="utf8")

    print(
        f"actori.html: {len(html.encode()) // 1024} KB; actori {len(ACTORI)}; "
        f"relații afișate {len(RELATII)} {dict(RELATII_PE_TIP)}; fotografii {len(FOTOGRAFII)}"
    )
    print("Baze:", dict(RELATII_PE_BAZA))
    inlocuite = {
        f"{identificator} ({sursa_citatului})"
        for identificator, sursa_citatului in CITATE_INLOCUITE
    }
    print("Citate cu nume înlocuite:", "; ".join(sorted(inlocuite)))
    if "--momente" in sys.argv:
        afiseaza_momentele(schema, afara)
    print(
        "Nepotriviri între relatii.csv și actori.json:", "; ".join(nepotriviri(membri)) or "niciuna"
    )


if __name__ == "__main__":
    main()
