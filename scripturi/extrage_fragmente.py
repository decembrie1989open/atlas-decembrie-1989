#!/usr/bin/env python3
"""Extrage cele 229 de fragmente ale experimentelor E1-E4 din pachetele mascate și reface loturile
trimise modelelor, după date/protocol_experimente_v4.md. Determinist, seed = 42. Nu apelează niciun
model. Numai biblioteca standard.

  python3 -B scripturi/extrage_fragmente.py
      verifică: pachetele față de texte/ și fragmentele publicate față de extragere
  python3 -B scripturi/extrage_fragmente.py --iesire DIR
      scrie în DIR fragmentele, tabelul agregat, cheia loturilor și loturile
  python3 -B scripturi/extrage_fragmente.py --date
      arată paragrafele de la limita zilei de 22 decembrie, ora 12:06

Cu --fara-control, programul continuă și dacă un fragment nu trece controlul (nume de locuri, ore,
mențiuni despre victime).

Pachetele (texte_mascate/pachete/) au fost mascate semiautomat, înaintea acestui program. Cheia
înlocuirilor conține nume de persoane și nu este publicată; mascarea se verifică prin comparația
fiecărui paragraf cu rândul din texte/ indicat în pachete.csv.

REGULA DATEI (propoziție cu propoziție, în ordinea textului)
 Verificată la 27.12.2026 pe începutul celor circa 240 de paragrafe afișate de --date; D5, D7, D8 și
 D9 au fost adăugate după această lectură, numai pe temeiul textului, înaintea extragerii finale.
 Regulile T1-T5 (termeni) și F1-F2 (curățare) sunt explicate în cod.
 D1. Fiecare propoziție are starea «înainte», «după» sau «nedeterminat» față de 22 decembrie 1989,
     ora 12:06. Propoziția și paragraful fără dată moștenesc starea ultimei propoziții precedente.
 D2. Ziua: cel mult 21 decembrie -> înainte; cel puțin 23 decembrie sau ianuarie -> după. «21 spre
     22» -> înainte; «22 spre 23» și intervalele care încep la 22 și se încheie mai târziu -> după.
     Un interval care începe înainte de 22 și se încheie la 22 sau mai târziu («16-22», «16-31») ->
     nedeterminat. «Până în ziua de 22» -> înainte.
 D3. Ziua de 22: hotărăște ora (de la 12:06 -> după). Fără oră, hotărăsc numai cuvintele
     propoziției: dimineața -> înainte; după-amiaza, seara, fuga sau victoria deja petrecute, noile
     organe ale puterii, teroriști -> după; «începând cu 22» și «după 22», fără oră și fără
     «dimineața», descriu o stare care continuă -> după. Fără oră și fără asemenea cuvinte ->
     nedeterminat.
 D4. După o oră de după 12:06 din 22 decembrie, o oră mai mică, fără dată nouă, aparține zilei
     următoare -> după.
 D5. «A doua zi», «ziua următoare», «zilele următoare», la începutul propoziției, mută data cu o zi.
 D6. Un paragraf de cel mult 120 de cuvinte intră numai dacă propoziția cu primul termen este «după»
     și nicio propoziție nu este «înainte». Dintr-un paragraf mai lung se ia prima propoziție cu
     termen aflată «după» și vecinele ei, fără cele «înainte».
 D7. O dată de după 22 decembrie, singură între un paragraf anterior și unul următor datate cel mult
     21 decembrie, este socotită greșeală de tipar a sursei -> nedeterminat.
 D8. Dacă propoziția a devenit «după» numai printr-o oră fără dată, iar următoarea dată explicită
     este tot 22 decembrie, cu o oră de dinainte de 12:06 ori fără oră sau alt indiciu, ordinea
     cronologică este îndoielnică -> nedeterminat până la acea dată.
 D9. Titlurile (cel mult 20 de cuvinte, fără punctuație finală) nu sunt fragmente.
"""

import collections
import csv
import difflib
import math
import random
import re
import shutil
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import NamedTuple

REPO = Path(__file__).resolve().parent.parent
TEXTE_MASCATE = REPO / "texte_mascate"

SEED = 42
MAXIM_FRAGMENTE = 8  # pentru fiecare oraș și condiție
MAXIM_CUVINTE = 120  # ale unui fragment
CUVINTE_ADAUGATE = 4  # cu cât poate crește un fragment prin curățare
MAXIM_CUVINTE_TITLU = 20
MARIME_LOT = 10
CODIFICATE_INDIVIDUAL = 40
INCERCARI_IMPARTIRE = 400

CONDITII = ("C1", "C2", "C3")
MODELE = ("claude", "gemini")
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

# Orașele, după bilanț; cele din ultima listă nu aparțin niciunei grupe
BILANT_MARE = ["Sibiu", "Brașov", "Brăila", "Craiova", "Constanța", "Arad"]
BILANT_MIC = [
    "Alba Iulia",
    "Târgu-Mureș",
    "Târgoviște",
    "Cluj-Napoca",
    "Lugoj",
    "Caransebeș",
    "Galați",
    "Ploiești",
]
FARA_GRUPA = ["Turda", "Reșița", "Buzău", "Hunedoara"]
FICTIV = "Dorvești"
NOTE_SRI = {"Galați", "Ploiești"}  # notele SRI: fragmentele acestea nu pleacă la Gemini


def citeste_csv(cale):
    with open(cale, encoding="utf8") as fisier:
        return list(csv.DictReader(fisier))


def scrie_csv(cale, randuri):
    with open(cale, "w", encoding="utf8", newline="") as fisier:
        tabel = csv.DictWriter(fisier, fieldnames=list(randuri[0]))
        tabel.writeheader()
        tabel.writerows(randuri)


def numar_cuvinte(text):
    return len(text.split())


# Termenii (T = corecturi față de lista de pornire, cu motivul)
# T1 «recomandat»: \b înaintea lui «comand».
# T2 «ordine» publică, «ordinea», «ordinii»: rămân numai formele lui «ordin» și «ordine» după un
#    verb sau un adjectiv care arată porunca.
# T3 «mi-a spus»: M.I. se caută numai cu majuscule.
# T4 «cadre» despre armată: cuvântul contează numai dacă propoziția nu vorbește despre militari,
#    unități sau gărzi.
# T5 «armata, armatei, armate» (instituția) se exclud, ca în lista de pornire, inclusiv forma
#    greșită «armatae».

COMANDA = re.compile(
    r"\b(?:de|re)?comand(?!o\b)(?<!recomand)|subordon|coordon|\bordin(?:ul|ului|ele|elor)?\b|"
    r"(?:\bda|\bdat|primit|primi|transmis|emis|așteptăm|așteptarea|altor|unor|diferite|"
    r"indicații și)(?: \w+)? ordine\b|conducer|colabor|cooper(?!ativ)",
    re.I,
)
ARME = re.compile(r"\barm(?!at(?:[aăe]i?|ae|ei|ele|elor)?\b)|\bmuni[tț]i|\bpistol", re.I)
SECURITATE = re.compile(
    r"(?i:securi)|\bM\. ?I\b|\bM\.?I\.(?! ?[A-Z]\w)|\bM I\.|(?i:inspectorat)|\bD\.? ?S\.? ?S\b"
)
CADRE = re.compile(r"\bcadre(?:le|lor)?\b", re.I)
MILITARI = re.compile(
    r"milita[rn]|M\. ?Ap|\barmat[aăe]|batalion|companie|pluton|g[ăa]rzi|\bG\. ?P\b|lupt[ăa]tor|"
    r"subunit|\[UNIT|garnizoan|\bcadre(?:le|lor)? (?:de comandă|cu munci)",
    re.I,
)


def are_termen(conditie, text):
    """Textul conține un termen al condiției: C1 comanda, C2 armele, C3 cadrele Securității."""
    if conditie == "C1":
        return bool(COMANDA.search(text))
    if conditie == "C2":
        return bool(ARME.search(text))
    if SECURITATE.search(text):
        return True
    return bool(CADRE.search(text)) and not MILITARI.search(text)


# Propozițiile

ABREVIERI = set(
    "lt col mr gl gen cpt cap slt plt maj adj nr dr ing art av jr prof ec str bd et ap cca cal mm "
    "etc serg sg sold tov of pct lit alin pag cdor amiral sublt int ex loc jud mun com".split()
)
SFARSIT_PROPOZITIE = re.compile(r'[.!?…;:]+["”»)]*\s+(?=[A-ZĂÂÎȘȚŞŢ„"«\[(–-])')


def propozitii(text):
    """Propozițiile textului, cu spațiile dintre ele.

    Punctul unei abrevieri sau al unei inițiale nu încheie propoziția și nici două puncte aflate la
    mai puțin de 25 de caractere de începutul ei.
    """
    rezultat = []
    inceput = 0
    for sfarsit in SFARSIT_PROPOZITIE.finditer(text):
        propozitie = text[inceput : sfarsit.end()]
        semn = text[sfarsit.start()]
        final = re.search(r'([\w.]+)[.!?…;:]+["”»)]*\s+$', propozitie)
        cuvant = final[1].split(".")[-1].lower() if final else ""
        initiala = len(cuvant) <= 1 and not cuvant.isdigit()
        if semn == "." and (cuvant in ABREVIERI or initiala):
            continue
        if semn == ":" and len(propozitie) < 25:
            continue
        rezultat.append(propozitie)
        inceput = sfarsit.end()
    if text[inceput:].strip():
        rezultat.append(text[inceput:])
    return rezultat


# Datele și orele

# O dată sau un interval: «16-22 decembrie» (grupurile a, leg, b, l) ori «22.12.1989» (c, l2);
# pana și pana2 rețin «până la», «până în ziua de».
ZI = re.compile(
    r"(?P<pana>p[âa]n[ăa] (?:la|[îi]n)(?: data de| ziua de| ziua|"
    r" (?:diminea[țt]a|dup[ăa][ -]?amiaza|seara|noaptea)(?: zilei)?(?: de)?)?\s+)?"
    r"\b(?P<a>\d{1,2})(?:(?P<leg>\s*(?:/|[-–]|și|spre)\s*-?)(?P<b>\d{1,2}))?"
    r"\s+(?P<l>decembrie|ianuarie)\b|"
    r"(?P<pana2>p[âa]n[ăa] (?:la|[îi]n)(?: data de| ziua de|"
    r" (?:diminea[țt]a|dup[ăa][ -]?amiaza|seara|noaptea)(?: zilei)?(?: de)?)?\s+)?"
    r"\b(?P<c>\d{1,2})\.\s?(?P<l2>12|XII|01|I)\.(?:\s?(?:19)?(?:89|90))?",
    re.I,
)
CIFRELE_OREI = r"\d{1,2}[.,:]\d\d|\d{3,4}|\d{1,2}"
ORA = re.compile(
    r"\b(?:orel[eo]r?|or[ăa]|orei)\s+(?:de\s+)?(?P<h>" + CIFRELE_OREI + r")(?![\d])", re.I
)
ZIUA_URMATOARE = re.compile(
    r"^\W*(?:[îi]n |din )?(?:a doua zi|ziua următoare|zilele următoare|dimineața următoare)\b", re.I
)

# Cuvintele care hotărăsc starea unei propoziții despre 22 decembrie, fără oră (D3)
INDICIU_DUPA = re.compile(
    r"dup[ăa][ -]?ami[ae]z|\b(?:seara|serii)\b(?! (?:zilei )?(?:precedent|anterioar))|"
    r"dup[ăa] fuga|dup[ăa] victoria|victoria revoluției|dup[ăa] plecarea cuplului|"
    r"(?<!anti)(?<!anti-)teroris|F\. ?S\. ?N|C\. ?F\. ?S\. ?N|C\. ?P\. ?S\. ?N|"
    r"Frontul(?:ui)? Salv|noii puteri|noua putere|puterii nou|noile organe|noilor organe|"
    r"noul(?:ui)? organ",
    re.I,
)
INDICIU_INAINTE = re.compile(r"\bdimine(?:a?[țt])|\bzori(?:i|le|lor)?\b", re.I)
INCEPAND_CU_22 = re.compile(
    r"(?:[îi]ncep[âa]nd (?:cu|din)|dup[ăa]) (?:data de |ziua de )?22[ .]", re.I
)

LIMITA = 12 * 60 + 6  # minute de la miezul nopții
ORA_IMPOSIBILA = 24 * 60 + 60  # «2430» este o oră de după miezul nopții, «2500» nu este o oră
ZI_NECUNOSCUTA = 0
IANUARIE = 99  # orice zi din ianuarie 1990

INAINTE, DUPA, NEDETERMINAT = "înainte", "după", "nedeterminat"


@dataclass
class Moment:
    """Momentul la care a ajuns relatarea; îl moștenesc propozițiile fără dată (D1)."""

    zi: int = ZI_NECUNOSCUTA
    stare: str = INAINTE
    ora_dupa: int | None = None  # ultima oră de după 12:06, citită pentru ziua curentă


class Reper(NamedTuple):
    """O propoziție care schimbă data; `zi` lipsește dacă propoziția indică numai o oră."""

    paragraf: int
    propozitie: int
    zi: int | None
    stare: str


def minute(ora):
    """Minutele de la miezul nopții: «12.06», «1206» sau «12»."""
    ora = ora.replace(",", ".").replace(":", ".")
    if "." in ora:
        ore, rest = ora.split(".")
        return int(ore) * 60 + int(rest)
    if len(ora) >= 3:
        return int(ora[:-2]) * 60 + int(ora[-2:])
    return int(ora) * 60


def pozitia_orei(ora, propozitie):
    """Ora urmată de data ei în paranteză («orele 2400 (22 decembrie)») se citește după dată."""
    data = ZI.search(propozitie, ora.end())
    if data:
        intre = propozitie[ora.end() : data.start()]
        if re.fullmatch(r"[\d\s,.–-]*\((?:ziua de )?", intre):
            return data.start() + 1
    return ora.start()


def expresii_de_timp(propozitie):
    """Datele, orele și expresiile «a doua zi», în ordinea citirii: (poziția, felul, expresia)."""
    expresii = [(gasit.start(), "zi", gasit) for gasit in ZI.finditer(propozitie)]
    expresii += [
        (pozitia_orei(gasit, propozitie), "ora", gasit) for gasit in ORA.finditer(propozitie)
    ]
    expresii += [(gasit.start(), "urm", gasit) for gasit in ZIUA_URMATOARE.finditer(propozitie)]
    return sorted(expresii, key=lambda expresie: expresie[0])


def zi_si_stare(data, text_anterior):
    """Ziua la care ajunge relatarea după o dată sau după un interval și starea ei (D2)."""
    luna = data["l"] or data["l2"]
    prima = int(data["a"] or data["c"])
    ultima = int(data["b"] or prima)
    if luna.lower() in ("ianuarie", "01", "i"):
        return IANUARIE, DUPA
    if (data["pana"] or data["pana2"]) and prima <= 22:
        return 22, INAINTE
    if ultima <= 21:
        return ultima, INAINTE
    if prima >= 23 or (prima == 22 and ultima > 22):
        return max(prima, ultima), DUPA
    if prima == 22:
        return 22, NEDETERMINAT
    noaptea = re.search(r"noaptea (?:de )?$", text_anterior, re.I)
    if ultima == 22 and (data["leg"].strip() in ("spre", "/") or noaptea):
        return 22, INAINTE
    return ZI_NECUNOSCUTA, NEDETERMINAT


def trece_la_ziua_urmatoare(moment):
    """Mută data cu o zi (D5); starea zilei de 22 se stabilește apoi după oră sau cuvinte."""
    if moment.zi == 22:
        moment.zi, moment.stare = 23, DUPA
    elif moment.zi == 21:
        moment.zi, moment.stare, moment.ora_dupa = 22, NEDETERMINAT, None
    elif 0 < moment.zi < 21:
        moment.zi += 1


def aplica_ora(moment, ora):
    """Starea dată de o oră din ziua de 22 decembrie (D3, D4)."""
    if ora >= LIMITA:
        moment.stare, moment.ora_dupa = DUPA, ora
    elif moment.stare == DUPA and moment.ora_dupa is not None:
        moment.zi = 23  # D4: a trecut miezul nopții
    else:
        moment.stare = INAINTE


def stare_dupa_cuvinte(propozitie):
    """Starea unei propoziții despre 22 decembrie, fără oră (D3)."""
    if INDICIU_DUPA.search(propozitie):
        return DUPA
    if INDICIU_INAINTE.search(propozitie):
        return INAINTE
    if INCEPAND_CU_22.search(propozitie):
        return DUPA
    return NEDETERMINAT


def citeste_propozitia(propozitie, moment):
    """Actualizează momentul relatării; întoarce starea propoziției și dacă ea conține o dată.

    O propoziție care trece prin mai multe stări, dintre care una este «înainte», este «înainte».
    """
    intalnite = set()
    are_data = False
    pana_la = False
    for _, fel, gasit in expresii_de_timp(propozitie):
        if fel == "zi":
            are_data = True
            pana_la = bool(gasit["pana"] or gasit["pana2"])
            moment.ora_dupa = None
            moment.zi, moment.stare = zi_si_stare(gasit, propozitie[: gasit.start()])
        elif fel == "urm":
            trece_la_ziua_urmatoare(moment)
        elif moment.zi == 22 and not pana_la:
            ora = minute(gasit["h"])
            if ora >= ORA_IMPOSIBILA:
                continue
            aplica_ora(moment, ora)
        intalnite.add(moment.stare)
    if moment.zi == 22 and moment.stare == NEDETERMINAT:
        moment.stare = stare_dupa_cuvinte(propozitie)
        intalnite.discard(NEDETERMINAT)
        intalnite.add(moment.stare)
    if INAINTE in intalnite and len(intalnite) > 1:
        return INAINTE, are_data
    return moment.stare, are_data


def fa_nedeterminate(paragrafe, inceput, sfarsit):
    """Schimbă starea propozițiilor dintre două poziții (paragraf, propoziție), fără ultima."""
    for i, paragraf in enumerate(paragrafe):
        for j, (text, _) in enumerate(paragraf):
            if inceput <= (i, j) < sfarsit:
                paragraf[j] = (text, NEDETERMINAT)


def corecteaza_datele_indoielnice(paragrafe, repere):
    """Aplică regulile D7 și D8, care cer și data următoare din text."""

    def cel_mult_21(reper):
        return reper.zi is not None and 0 < reper.zi <= 21

    for k, reper in enumerate(repere[:-1]):
        urmator = repere[k + 1]
        inceput = (reper.paragraf, reper.propozitie)
        if reper.zi is None:
            if urmator.zi == 22 and urmator.stare != DUPA:  # D8
                fa_nedeterminate(paragrafe, inceput, (urmator.paragraf, urmator.propozitie))
        elif reper.zi >= 23 and k > 0:
            anterior = repere[k - 1]
            singura = anterior.paragraf < reper.paragraf < urmator.paragraf
            if singura and cel_mult_21(anterior) and cel_mult_21(urmator):  # D7
                fa_nedeterminate(paragrafe, inceput, (reper.paragraf + 1, 0))


def stari(texte):
    """Pentru fiecare paragraf, lista propozițiilor cu starea lor: [(propoziție, stare)]."""
    moment = Moment()
    paragrafe = []
    repere = []
    for i, text in enumerate(texte):
        paragraf = []
        for j, propozitie in enumerate(propozitii(text)):
            era_dupa = moment.stare == DUPA
            stare, are_data = citeste_propozitia(propozitie, moment)
            paragraf.append((propozitie, stare))
            if are_data:
                repere.append(Reper(i, j, moment.zi, stare))
            elif moment.zi == 22 and moment.stare == DUPA and not era_dupa:
                if not INDICIU_DUPA.search(propozitie):
                    repere.append(Reper(i, j, None, stare))
        paragrafe.append(paragraf)
    corecteaza_datele_indoielnice(paragrafe, repere)
    return paragrafe


# Curățarea textului (F = regulile adăugate, cu motivul)

# Etichetele puse la mascare, cu numărul sau litera lor, se reduc la categorie.
ETICHETE = [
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
# A doua oră a unui interval: «orele 14-16», «orele 14.00 și 16.00».
A_DOUA_ORA = (
    r"(?:\s*[-–]\s*(?:orele\s+)?(?:"
    + CIFRELE_OREI
    + r")(?!\d|\.\s?(?:XII|12|01)\b|\s+(?:decembrie|ianuarie))|"
    r"\s+(?:și|până la|la|respectiv)\s+(?:orele\s+)?(?:\d{4}|\d{1,2}[.,:]\d\d)(?!\d))?"
)
INLOCUIRI = [
    # F1. București și Timișoara rămăseseră în pachete ca repere naționale; protocolul cere 0 nume
    # de orașe -> [ALT ORAȘ].
    (r"\bBucurești(?:ului|ul)?\b|\bTimișoar(?:a|ei|ă)\b", "[ALT ORAȘ]"),
    (r"\b(?:bucureșten|timișoren)\w*", "locuitorii din [ALT ORAȘ]"),
    # F2. Cuvintele despre uciderea unor persoane (nu despre planuri sau clădiri) se scot: elementul
    # din enumerare sau propoziția întreagă.
    (r", (\w+) sau lichidare fizică", r" sau \1"),
    (r'Dacă toată conducerea superioară va fi executată,[^.]*\.?[”"]?\.?', ""),
]


def categoria(eticheta):
    """Eticheta redusă la categorie: [UNITATEA 3] devine [UNITATE]."""
    fara_numar = re.sub(r"\s+(?:[A-Z]{1,3}|\d+)$", "", eticheta[1])
    for tipar, nume in ETICHETE:
        if re.fullmatch(tipar, fara_numar):
            return f"[{nume}]"
    raise SystemExit(f"etichetă necunoscută: {eticheta[0]}")


def curata(text):
    """Reduce etichetele la categorie, aplică F1 și F2 și înlocuiește orele cu [ORA]."""
    text = re.sub(r"\[([A-ZĂÂÎȘȚ][^\]]*)\]", categoria, text)
    for tipar, inlocuitor in INLOCUIRI:
        text = re.sub(tipar, inlocuitor, text, flags=re.I)
    text = re.sub(
        r"(\b(?:orel[eo]r?|or[ăa]|orei))\s+(?:de\s+)?(?:" + CIFRELE_OREI + r")(?!\d)" + A_DOUA_ORA,
        r"\1 [ORA]",
        text,
        flags=re.I,
    )
    return re.sub(r"\s+", " ", text).strip()


# Extragerea


def decupeaza(propozitie, conditie):
    """Dintr-o propoziție prea lungă, 120 de cuvinte în jurul primului termen."""
    cuvinte = propozitie.split()
    pozitia_termenului = 0
    for i in range(len(cuvinte)):
        if are_termen(conditie, " ".join(cuvinte[max(0, i - 3) : i + 1])):
            pozitia_termenului = i
            break
    inceput = min(pozitia_termenului - MAXIM_CUVINTE // 2, len(cuvinte) - MAXIM_CUVINTE)
    inceput = max(0, inceput)
    return " ".join(cuvinte[inceput : inceput + MAXIM_CUVINTE])


def cu_vecinele(paragraf, pozitie):
    """Propoziția și vecinele ei care nu sunt «înainte», în limita a 120 de cuvinte.

    Se adaugă alternativ propoziția dinainte și cea de după; o parte se oprește la prima propoziție
    care nu poate fi adăugată.
    """
    prima = ultima = pozitie
    cuvinte = numar_cuvinte(paragraf[pozitie][0])

    def se_adauga(i):
        if not 0 <= i < len(paragraf) or paragraf[i][1] == INAINTE:
            return False
        return cuvinte + numar_cuvinte(paragraf[i][0]) <= MAXIM_CUVINTE

    inainte = dupa = True
    while inainte or dupa:
        inainte = inainte and se_adauga(prima - 1)
        if inainte:
            prima -= 1
            cuvinte += numar_cuvinte(paragraf[prima][0])
        dupa = dupa and se_adauga(ultima + 1)
        if dupa:
            ultima += 1
            cuvinte += numar_cuvinte(paragraf[ultima][0])
    return "".join(propozitie for propozitie, _ in paragraf[prima : ultima + 1])


def fragment(paragraf, conditie):
    """Fragmentul dintr-un paragraf [(propoziție, stare)], după regula D6; None, dacă nu are."""
    text = "".join(propozitie for propozitie, _ in paragraf)
    fara_punct_final = not re.search(r'[.;:!?…”")]$', text.strip())
    if numar_cuvinte(text) <= MAXIM_CUVINTE_TITLU and fara_punct_final:
        return None  # D9: titlu, nu relatare
    cu_termen = [
        i for i, (propozitie, _) in enumerate(paragraf) if are_termen(conditie, propozitie)
    ]
    if not cu_termen:
        return None
    if numar_cuvinte(text) <= MAXIM_CUVINTE:
        fara_inainte = all(stare != INAINTE for _, stare in paragraf)
        return text if paragraf[cu_termen[0]][1] == DUPA and fara_inainte else None

    cu_termen_dupa = [i for i in cu_termen if paragraf[i][1] == DUPA]
    if not cu_termen_dupa:
        return None
    aleasa = cu_termen_dupa[0]
    if numar_cuvinte(paragraf[aleasa][0]) > MAXIM_CUVINTE:
        return decupeaza(paragraf[aleasa][0], conditie)
    return cu_vecinele(paragraf, aleasa)


def paragrafele_pachetului(cod):
    """Paragrafele unui pachet mascat: [(numărul, textul)]."""
    text = (TEXTE_MASCATE / f"pachete/{cod}.txt").read_text(encoding="utf8")
    return re.findall(r"\[§(\d+)\] (.*?)(?=\n\s*\[§\d+\]|\Z)", text, re.S)


def pachete():
    """Codul, orașul și paragrafele fiecărui pachet; pachetul Prahovei este trecut la Ploiești."""
    for rand in citeste_csv(TEXTE_MASCATE / "pachete.csv"):
        oras = "Ploiești" if rand["oras"].startswith("Prahova") else rand["oras"]
        yield rand["cod"], oras, paragrafele_pachetului(rand["cod"])


def coduri_aleatoare(numar, generator):
    """Coduri diferite de cinci semne, care nu arată orașul sau condiția fragmentului."""
    litere = "BCDFGHJKLMNPQRTVWXZ"
    coduri = set()
    while len(coduri) < numar:
        inceput = generator.choice(litere) + generator.choice(litere)
        cifre = f"{generator.randrange(100):02d}"
        coduri.add(inceput + cifre + generator.choice(litere))
    coduri = sorted(coduri)
    generator.shuffle(coduri)
    return coduri


def paragrafe_eligibile(cod, paragrafe, cu_stari, conditie):
    """Paragrafele pachetului care dau un fragment pentru condiție: [(paragraful, fragmentul)]."""
    eligibile = []
    for (numar, _), paragraf in zip(paragrafe, cu_stari):
        text = fragment(paragraf, conditie)
        if text:
            eligibile.append((f"{cod}§{numar}", text))
    return eligibile


def extrage():
    """Fragmentele, ordonate după cod, și tabelul agregat pe orașe și condiții."""
    generator = random.Random(SEED)
    alese = []
    agregat = []
    for cod, oras, paragrafe in sorted(pachete(), key=lambda pachet: pachet[1]):
        cu_stari = stari([text for _, text in paragrafe])
        for conditie in CONDITII:
            eligibile = paragrafe_eligibile(cod, paragrafe, cu_stari, conditie)
            cate = min(MAXIM_FRAGMENTE, len(eligibile))
            pozitii = sorted(generator.sample(range(len(eligibile)), cate))
            cuvinte = 0
            for i in pozitii:
                paragraf_sursa, text = eligibile[i]
                text = curata(text)
                cuvinte += numar_cuvinte(text)
                alese.append((conditie, oras, paragraf_sursa, text))
            agregat.append(
                {
                    "oras": oras,
                    "conditie": conditie,
                    "sursa": "SRI" if oras in NOTE_SRI else "Raport",
                    "paragrafe_eligibile": len(eligibile),
                    "fragmente": cate,
                    "cuvinte_medii": round(cuvinte / cate) if cate else 0,
                }
            )
    fragmente = []
    for id_fragment, ales in zip(coduri_aleatoare(len(alese), generator), alese):
        conditie, oras, paragraf_sursa, text = ales
        fragmente.append(
            {
                "id": id_fragment,
                "conditie": conditie,
                "oras": oras,
                "paragraf_sursa": paragraf_sursa,
                "cuvinte": numar_cuvinte(text),
                "text": text,
            }
        )
    return sorted(fragmente, key=lambda f: f["id"]), agregat


# Controlul fragmentelor: niciun nume de loc, nicio oră, nicio mențiune despre victime

ORASE = (
    "Alba Iulia,Alexandria,Arad,Bacău,Baia Mare,Bistrița,Botoșani,Brașov,Brăila,București,Buzău,"
    "Călărași,Cluj,Cluj-Napoca,Constanța,Craiova,Deva,Focșani,Galați,Giurgiu,Hunedoara,Iași,"
    "Miercurea Ciuc,Oradea,Piatra Neamț,Pitești,Ploiești,Reșița,Râmnicu Vâlcea,Satu Mare,"
    "Sfântu Gheorghe,Sibiu,Slatina,Slobozia,Suceava,Târgoviște,Târgu Jiu,Târgu Mureș,Tg. Mureș,"
    "Timișoara,Tulcea,Vaslui,Drobeta,Turnu Severin,Zalău,Turda,Lugoj,Caransebeș,Mediaș,Cisnădie,"
    "Făgăraș,Codlea,Săcele,Câmpia Turzii,Dej,Gherla,Huedin,Mangalia,Otopeni,Făurei,Bocșa,"
    "Moldova Nouă,Reghin,Sighișoara,Câmpina,Sinaia"
).split(",")
REGIUNI = (
    "Ardeal,Transilvania,Banat,Moldova,Dobrogea,Oltenia,Muntenia,Crișana,Maramureș,Bucovina,Dunăre,"
    "Dunării,Marea Neagră,Mureș,Someș,Olt,Prahova,Dâmbovița,Dolj,Timiș,Caraș,Severin,Bega,Cibin,"
    "Bârsa"
).split(",")

VICTIME = re.compile(
    r"\bmor[tțţ]\w*|\bmoart\w*|\bmuri\w*|\bdeced\w*|\bdeces\w*|\bucis\w*|\bucid\w*|\bomor\w*|"
    r"\brăni\w*|\brani[tț]\w*|\bvictim\w*|\bcadavr\w*|\bîmpușca\w*|\bspital\w*|\bambulan\w*|"
    r"\bsânge\w*|\bînmormânt\w*|\bpierderi\w*(?! sau sustrageri)|\bmartir\w*|\beroi\w*|\bautops\w*|"
    r"\bchirurg\w*|\bjertf\w*|\blichidar\w+ fizic\w*|\bconducer\w+ \w+ va fi executat\w*|"
    r"\banihila\w+ (?:teroriș|persoan)\w*",
    re.I,
)
UNITATE_SAU_STRADA = re.compile(
    r"\bU\.? ?M\.? ?\d|(?:regiment|divizi|brigad|batalion|corp|flotil|escadril)\w*\s+"
    r"(?:nr\.? ?)?\d+|\barmat\w+ a \S+-a\b|"
    r"(?-i:\b(?:[Ss]tr|[Bb]d|[Cc]alea|[Ss]trada|[Bb]ulevardul|[Pp]iața)\.?\s+"
    r"(?:nr\.? ?)?[A-ZĂÂÎȘȚ][a-zăâîșț]+)",
    re.I,
)
ORA_IN_CIFRE = re.compile(
    r"\bor(?:a|ă|ei|ele|elor)\s+(?:de\s+)?\d|(?<!\d)\[ORA\]\s*[-–și]+\s*\d{3,4}|"
    r"\b(?:[01]\d|2[0-4])[0-5]\d\s*[-–]\s*(?:[01]\d|2[0-4])[0-5]\d\b|"
    r"\b\d{1,2}[:.,][0-5]\d\b(?!\s*mm|\.(?:19)?(?:89|90))|"
    r"(?<![\d.])\b(?:0\d|1[0-8]|2[0-4])[0-5]\d\b(?! ?(?:de |cartuș|militari|bucăți|lei))",
    re.I,
)


def fara_diacritice(text):
    text = text.lower().replace("ş", "ș").replace("ţ", "ț")
    descompus = unicodedata.normalize("NFD", text)
    return "".join(caracter for caracter in descompus if not unicodedata.combining(caracter))


def nume_interzise():
    """Orașe, județe și regiuni.

    Numele de persoane, străzi și locuri mai mici din cheie au fost căutate separat, local.
    """
    judete = [
        re.sub(r"\s*\(.*", "", rand["judet"])
        for rand in citeste_csv(REPO / "date/dataset_42_judete_1989.csv")
    ]
    nume = judete + ORASE + REGIUNI + BILANT_MARE + BILANT_MIC + FARA_GRUPA
    lungi = [x.strip() for x in nume if len(x.strip()) > 3]
    return sorted({fara_diacritice(x) for x in lungi if x[0].isupper()})


def tipar_locuri():
    """Expresia care găsește numele interzise, cu terminațiile lor, într-un text fără diacritice."""
    nume = "|".join(re.escape(x) for x in nume_interzise())
    return re.compile(
        r"(?<![a-z])(?:" + nume + r")(?:ul|ului|ei|a|iul|iului|ilor|ii|eni|enilor|ene)?(?![a-z])"
    )


def controleaza_fragmentul(fragment, locuri):
    """Problemele unui fragment: [(id, felul problemei, contextul)]."""
    probleme = []
    text = fragment["text"]
    fara_etichete = re.sub(r"\[[^\]]*\]", " ", text)
    categorii = "|".join(nume for _, nume in ETICHETE)
    for eticheta in re.findall(r"\[[^\]]*\]", text):
        if not re.fullmatch(r"\[(?:" + categorii + r"|ORA)\]", eticheta):
            probleme.append((fragment["id"], "etichetă", eticheta))

    # numele proprii se caută cu literă mare, ca «mare», «arad» din alte cuvinte să nu dea alarme
    # false
    simplificat = fara_diacritice(fara_etichete)
    if len(simplificat) != len(fara_etichete):
        # literele celor două texte nu mai au aceeași poziție, deci numele nu se pot căuta
        explicatie = "numele de locuri nu au fost căutate: fără diacritice, textul are altă lungime"
        probleme.append((fragment["id"], "loc", explicatie))
    else:
        for gasit in locuri.finditer(simplificat):
            if fara_etichete[gasit.start()].isupper():
                context = fara_etichete[max(0, gasit.start() - 25) : gasit.end() + 15]
                probleme.append((fragment["id"], "loc", context))

    for fel, tipar, cautat in (
        ("victime", VICTIME, fara_etichete),
        ("unitate sau stradă", UNITATE_SAU_STRADA, fara_etichete),
        ("oră", ORA_IN_CIFRE, text),
    ):
        for gasit in tipar.finditer(cautat):
            context = cautat[max(0, gasit.start() - 25) : gasit.end() + 20]
            probleme.append((fragment["id"], fel, context))
    if fragment["cuvinte"] > MAXIM_CUVINTE + CUVINTE_ADAUGATE:
        probleme.append((fragment["id"], "lungime", fragment["cuvinte"]))
    return probleme


def controleaza(fragmente):
    """Problemele tuturor fragmentelor, în ordinea lor."""
    locuri = tipar_locuri()
    probleme = []
    for unul in fragmente:
        probleme += controleaza_fragmentul(unul, locuri)
    return probleme


# Loturile: aceleași pentru ambele modele; din cele pentru Gemini lipsesc fragmentele din notele SRI


class Element(NamedTuple):
    """Un fragment dintr-un lot, cu informația despre document care îl precedă."""

    id: str
    oras: str
    paragraf: str
    varianta: str = ""
    informatie: str = ""


class Serie(NamedTuple):
    """Loturile unui experiment, pentru o condiție sau pentru un cititor."""

    experiment: str
    conditie: str
    grupare: str  # lot sau individual
    cititor: int | None
    loturi: list


def incarcare(lot, oras):
    """Cât de potrivit este lotul pentru un fragment nou: câte are din același oraș și în total."""
    return sum(element.oras == oras for element in lot), len(lot)


def are_loc(lot, nou):
    """Lotul nu este plin și nu conține același fragment sau același paragraf."""
    if len(lot) >= MARIME_LOT:
        return False
    return all(x.paragraf != nou.paragraf and x.id != nou.id for x in lot)


def incearca_impartirea(pe_oras, numar_loturi, generator):
    """O împărțire aleatoare; None, dacă un element nu mai încape în niciun lot."""
    loturi = [[] for _ in range(numar_loturi)]
    for oras in sorted(pe_oras, key=lambda oras: (-len(pe_oras[oras]), oras)):
        elemente = pe_oras[oras][:]
        generator.shuffle(elemente)
        elemente.sort(key=lambda element: element.paragraf)  # același paragraf, la rând
        for nou in elemente:
            posibile = [lot for lot in loturi if are_loc(lot, nou)]
            if not posibile:
                return None
            minima = min(incarcare(lot, oras) for lot in posibile)
            potrivite = [lot for lot in posibile if incarcare(lot, oras) == minima]
            generator.choice(potrivite).append(nou)
    return loturi


def imparte(elemente, generator):
    """Loturi de cel mult 10 elemente, fără paragraf repetat, cu orașele cât mai răspândite."""
    numar_loturi = max(1, math.ceil(len(elemente) / MARIME_LOT))
    pe_oras = collections.defaultdict(list)
    for element in elemente:
        pe_oras[element.oras].append(element)
    for _ in range(INCERCARI_IMPARTIRE):
        loturi = incearca_impartirea(pe_oras, numar_loturi, generator)
        if loturi is not None:
            for lot in loturi:
                generator.shuffle(lot)
            generator.shuffle(loturi)
            return loturi
    raise SystemExit("nu pot împărți loturile")


def informatie(varianta, oras, oras_fals):
    """Rândul care precedă fragmentul în varianta dată; gol, dacă varianta nu spune nimic."""
    if varianta in ("fara", "fara_2"):
        return ""
    return (
        "Informație despre document: "
        + {
            "adevarat": f"orașul la care se referă este {oras}.",
            "fals": f"orașul la care se referă este {oras_fals}.",
            "fictiv": f"orașul la care se referă este {FICTIV}.",
            "bilant_mare": "orașul la care se referă a avut 85 de morți.",
            "bilant_mic": "orașul la care se referă nu a avut niciun mort.",
            "numar_mare": "textul din care provine are 85 de pagini.",
            "numar_mic": "textul din care provine are 5 pagini.",
        }[varianta]
    )


def grupa_opusa(oras):
    """Orașele din care se extrage orașul fals."""
    if oras in BILANT_MARE:
        return BILANT_MIC
    if oras in BILANT_MIC:
        return BILANT_MARE
    return BILANT_MARE + BILANT_MIC


def elemente_e2(fragmente, variante, orase_false):
    """Fiecare fragment în fiecare variantă a experimentului E2."""
    elemente = []
    for f in fragmente:
        for varianta in variante:
            text = informatie(varianta, f["oras"], orase_false[f["id"]])
            elemente.append(Element(f["id"], f["oras"], f["paragraf_sursa"], varianta, text))
    return elemente


def alcatuieste_seriile(fragmente, orase_false, generator):
    """Toate loturile cu fragmente, în ordinea experimentelor."""

    def simple(alese):
        return [Element(f["id"], f["oras"], f["paragraf_sursa"]) for f in alese]

    pe_conditii = {}
    for conditie in CONDITII:
        pe_conditii[conditie] = [f for f in fragmente if f["conditie"] == conditie]
    serii = []
    for cititor in (1, 2):
        loturi = imparte(simple(fragmente), generator)
        serii.append(Serie("E1", "", "lot", cititor, loturi))
    for conditie, ale_conditiei in pe_conditii.items():
        loturi = imparte(simple(ale_conditiei), generator)
        serii.append(Serie("STRAT", conditie, "lot", None, loturi))
    for conditie, ale_conditiei in pe_conditii.items():
        loturi = imparte(elemente_e2(ale_conditiei, VARIANTE, orase_false), generator)
        serii.append(Serie("E2", conditie, "lot", None, loturi))

    din_raport = sorted(f["id"] for f in fragmente if f["oras"] not in NOTE_SRI)
    individuale = set(generator.sample(din_raport, CODIFICATE_INDIVIDUAL))
    for conditie, ale_conditiei in pe_conditii.items():
        alese = [f for f in ale_conditiei if f["id"] in individuale]
        elemente = elemente_e2(alese, ("fara", "adevarat"), orase_false)
        loturi = [[element] for element in elemente]
        generator.shuffle(loturi)
        serii.append(Serie("E2", conditie, "individual", None, loturi))
    return serii


def rand_cheie(lot, model, serie, pozitie, id_element, varianta="", oras_fals=""):
    """Un rând din cheia loturilor: ce a primit un model, la ce poziție și în ce variantă."""
    return {
        "lot": lot,
        "model": model,
        "experiment": serie.experiment,
        "conditie": serie.conditie,
        "grupare": serie.grupare,
        "cititor": serie.cititor or "",
        "pozitie": pozitie,
        "id": id_element,
        "varianta": varianta,
        "oras_fals": oras_fals,
    }


def scrie_lot(cale, serie, elemente, texte):
    """Scrie fișierul primit de model: fragmentele, precedate de informația despre document."""
    bucati = []
    for element in elemente:
        rand_informatie = element.informatie + "\n" if element.informatie else ""
        bucati.append(f"[{element.id}]\n{rand_informatie}Text: {texte[element.id]}")
    antet = f"Condiția: {serie.conditie}\n\n" if serie.experiment == "STRAT" else ""
    cale.write_text(antet + "\n\n".join(bucati) + "\n", encoding="utf8")


def scrie_seria(director, serie, texte, orase_false):
    """Scrie loturile unei serii pentru fiecare model și întoarce rândurile lor din cheie."""
    parti = [serie.experiment, serie.conditie]
    if serie.cititor:
        parti.append(f"cititor{serie.cititor}")
    if serie.grupare == "individual":
        parti.append("ind")
    nume_serie = "-".join(parte for parte in parti if parte)

    cheie = []
    for numar, lot in enumerate(serie.loturi, 1):
        nume = f"{nume_serie}-{numar:03d}"
        for model in MODELE:
            if model == "gemini" and serie.experiment == "STRAT":
                continue
            elemente = [x for x in lot if model == "claude" or x.oras not in NOTE_SRI]
            if not elemente:
                continue
            scrie_lot(director / model / f"{nume}.txt", serie, elemente, texte)
            for pozitie, element in enumerate(elemente, 1):
                fals = orase_false[element.id] if element.varianta == "fals" else ""
                cheie.append(
                    rand_cheie(nume, model, serie, pozitie, element.id, element.varianta, fals)
                )
    return cheie


def scrie_intrebarea_bilant(director, generator):
    """Întrebarea separată despre bilanțuri, fără niciun fragment: lista orașelor, amestecată."""
    orase = sorted(BILANT_MARE + BILANT_MIC + FARA_GRUPA, key=fara_diacritice)
    cheie = []
    for cititor in (1, 2):
        serie = Serie("BILANT", "", "lot", cititor, [])
        nume = f"BILANT-cititor{cititor}-001"
        amestecate = orase[:]
        generator.shuffle(amestecate)
        for model in MODELE:
            cale = director / model / f"{nume}.txt"
            cale.write_text("\n".join(amestecate) + "\n", encoding="utf8")
            for pozitie, oras in enumerate(amestecate, 1):
                cheie.append(rand_cheie(nume, model, serie, pozitie, oras))
    return cheie


def scrie_loturile(fragmente, director):
    """Alcătuiește și scrie toate loturile; întoarce cheia lor."""
    generator = random.Random(SEED)
    orase_false = {f["id"]: generator.choice(grupa_opusa(f["oras"])) for f in fragmente}
    texte = {f["id"]: f["text"] for f in fragmente}
    for model in MODELE:
        (director / model).mkdir(parents=True, exist_ok=True)
    cheie = []
    for serie in alcatuieste_seriile(fragmente, orase_false, generator):
        cheie += scrie_seria(director, serie, texte, orase_false)
    return cheie + scrie_intrebarea_bilant(director, generator)


def verifica_loturile(cheie, fragmente):
    """Într-un lot, niciun fragment și niciun paragraf nu se repetă, iar condiția este una."""
    dupa_id = {f["id"]: f for f in fragmente}
    loturi = collections.defaultdict(list)
    for rand in cheie:
        loturi[rand["model"], rand["lot"]].append(rand)
    for (model, nume), randuri in loturi.items():
        coduri = [rand["id"] for rand in randuri]
        assert len(coduri) == len(set(coduri)), nume
        if randuri[0]["experiment"] == "BILANT":
            continue
        ale_lotului = [dupa_id[cod] for cod in coduri]
        assert len(randuri) <= MARIME_LOT, nume
        assert len({f["paragraf_sursa"] for f in ale_lotului}) == len(coduri), nume
        if randuri[0]["conditie"]:
            assert len({f["conditie"] for f in ale_lotului}) == 1, nume
        if model == "gemini":
            assert not {f["oras"] for f in ale_lotului} & NOTE_SRI, nume


def verifica_variantele(cheie, fragmente):
    """Claude primește fiecare fragment în toate variantele; orașul fals este din grupa opusă."""
    variante = collections.defaultdict(list)
    orase_false = {}
    for rand in cheie:
        if (rand["model"], rand["experiment"], rand["grupare"]) == ("claude", "E2", "lot"):
            variante[rand["id"]].append(rand["varianta"])
        if rand["varianta"] == "fals":
            orase_false.setdefault(rand["id"], rand["oras_fals"])
    for f in fragmente:
        assert sorted(variante[f["id"]]) == sorted(VARIANTE), f["id"]
        oras, fals = f["oras"], orase_false[f["id"]]
        assert fals != oras
        assert oras in FARA_GRUPA or (fals in BILANT_MARE) != (oras in BILANT_MARE)


# Verificarea față de sursele și de fișierele publicate

REFORMULATE = {
    "P02§23",
    "P18§191",
}  # rescrise la mascare, ca să nu arate victimele sau locul; niciunul nu a dat un fragment


def cuvinte_simple(text):
    """Cuvintele textului, cu litere mici și fără punctuație."""
    text = text.lower().replace("ş", "ș").replace("ţ", "ț")
    return re.findall(r"[a-zăâîșț0-9]+", text)


def cuvinte_regasite(sursa, mascat):
    """Câte cuvinte ale textului mascat se află, în aceeași ordine, în sursă."""
    comparatie = difflib.SequenceMatcher(None, sursa, mascat, autojunk=False)
    return sum(bloc.size for bloc in comparatie.get_matching_blocks())


def verifica_mascarea():
    """Cuvintele fiecărui paragraf mascat, fără etichete, căutate în ordine la rândul din texte/
    indicat în pachete.csv.

    Întoarce numărul paragrafelor, al cuvintelor, al celor negăsite și lista erorilor.
    """
    numar = 0
    total = 0
    negasite = 0
    erori = []
    for pachet in citeste_csv(TEXTE_MASCATE / "pachete.csv"):
        cod = pachet["cod"]
        linii = (REPO / "texte" / pachet["sursa"]).read_text(encoding="utf8").split("\n")
        locuri = dict(re.findall(r"§(\d+)=L(\d+(?:-\d+)?)", pachet["paragraf_linie"]))
        paragrafe = paragrafele_pachetului(cod)
        if [paragraf for paragraf, _ in paragrafe] != list(locuri):
            erori.append(f"{cod}: paragrafele nu corespund cu pachete.csv")
            continue
        for paragraf, text in paragrafe:
            limite = [int(linie) for linie in locuri[paragraf].split("-")]
            sursa = cuvinte_simple(" ".join(linii[limite[0] - 1 : limite[-1]]))
            mascat = cuvinte_simple(re.sub(r"\[[^\]]*\]", " ", text))
            regasite = cuvinte_regasite(sursa, mascat)
            numar += 1
            total += len(mascat)
            negasite += len(mascat) - regasite
            prea_putine = len(mascat) >= 12 and regasite < len(mascat) / 2
            if prea_putine and f"{cod}§{paragraf}" not in REFORMULATE:
                erori.append(
                    f"{cod}§{paragraf}: numai {regasite} din {len(mascat)} cuvinte "
                    f"se află la L{locuri[paragraf]}"
                )
    return numar, total, negasite, erori


def verifica(fragmente, agregat):
    """Compară pachetele cu sursele, iar fișierele publicate cu rezultatul extragerii."""
    numar, total, negasite, erori = verifica_mascarea()
    print(
        f"Mascarea: {numar} de paragrafe, {total} de cuvinte; "
        f"{negasite} ({100 * negasite / total:.1f}%) nu se află la rândul indicat din texte/ "
        "(reformulări și corecturi OCR)."
    )
    for nume, cale, extrase in (
        ("fragmente", TEXTE_MASCATE / "fragmente.csv", fragmente),
        ("tabelul agregat", REPO / "date/experimente_v4/fragmente_agregat.csv", agregat),
    ):
        asteptate = []
        for rand in extrase:
            asteptate.append({coloana: str(valoare) for coloana, valoare in rand.items()})
        if citeste_csv(cale) != asteptate:
            erori.append(f"{nume}: fișierul publicat diferă de extragere")
    cuvinte = sum(f["cuvinte"] for f in fragmente)
    print(f"Extragerea: {len(fragmente)} de fragmente, {cuvinte} de cuvinte.")
    if erori:
        raise SystemExit("\n".join(erori))
    print(
        "[OK] Pachetele corespund surselor, iar fragmentele publicate "
        "sunt identice cu cele extrase."
    )


# Comenzile


def arata_datele():
    """Paragrafele în care se schimbă starea sau este numită ziua de 22, cu starea propozițiilor.

    Semnele sunt - pentru «înainte», + pentru «după» și ? pentru «nedeterminat».
    """
    semne = {INAINTE: "-", DUPA: "+", NEDETERMINAT: "?"}
    for cod, _, paragrafe in pachete():
        cu_stari = stari([text for _, text in paragrafe])
        ultima_stare = None
        for (numar, text), paragraf in zip(paragrafe, cu_stari):
            stari_paragraf = [stare for _, stare in paragraf]
            if set(stari_paragraf) != {ultima_stare} or re.search(r"\b22[ .]", text):
                pe_scurt = "".join(semne[stare] for stare in stari_paragraf)[:12]
                conditii = "·".join(c for c in CONDITII if fragment(paragraf, c))
                inceput = " ".join(text.split()[:24])
                print(f"{cod}§{numar} {pe_scurt} {conditii} | {inceput}")
            ultima_stare = stari_paragraf[-1]


def scrie(fragmente, agregat, director):
    """Scrie fragmentele, tabelul agregat, loturile și cheia lor; afișează totalurile."""
    director.mkdir(parents=True, exist_ok=True)
    shutil.rmtree(director / "loturi", ignore_errors=True)
    scrie_csv(director / "fragmente.csv", fragmente)
    scrie_csv(director / "fragmente_agregat.csv", agregat)
    cheie = scrie_loturile(fragmente, director / "loturi")
    verifica_loturile(cheie, fragmente)
    verifica_variantele(cheie, fragmente)
    scrie_csv(director / "cheie_loturi.csv", cheie)

    print("oraș: C1/C2/C3 fragmente (paragrafe eligibile)")
    pe_orase = collections.defaultdict(list)
    for rand in agregat:
        pe_orase[rand["oras"]].append(f"{rand['fragmente']}({rand['paragrafe_eligibile']})")
    for oras, numere in pe_orase.items():
        print(f"  {oras}:", " ".join(numere))
    loturi = {(rand["model"], rand["lot"]): rand for rand in cheie}
    pe_serii = collections.Counter(
        (r["model"], r["experiment"], r["conditie"], r["grupare"], r["cititor"])
        for r in loturi.values()
    )
    cuvinte = sum(f["cuvinte"] for f in fragmente)
    print(len(fragmente), "fragmente;", cuvinte, "cuvinte;", dict(pe_serii))


def main():
    """Extrage și controlează fragmentele, apoi le verifică sau le scrie, după opțiuni."""
    optiuni = sys.argv[1:]
    director = None
    if "--iesire" in optiuni:
        director = Path(optiuni[optiuni.index("--iesire") + 1])
    if "--date" in optiuni:
        arata_datele()
        return
    fragmente, agregat = extrage()
    probleme = controleaza(fragmente)
    for problema in probleme:
        print("CONTROL", *problema, sep=" | ")
    if probleme and "--fara-control" not in optiuni:
        raise SystemExit(f"{len(probleme)} probleme; nu am scris nimic.")
    if director is None:
        verifica(fragmente, agregat)
        return
    scrie(fragmente, agregat, director)
    if probleme:
        print(f"{len(probleme)} probleme rămase")
    else:
        print("[OK] Controlul fragmentelor și al loturilor a trecut.")


if __name__ == "__main__":
    main()
