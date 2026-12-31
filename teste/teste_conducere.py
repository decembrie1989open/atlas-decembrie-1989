"""Testele conducerii: datele Figurii 41, tabelul persoanelor din Anexa G și linkurile lor.

Modulul este încărcat de ruleaza.py; nu se rulează separat. Textele care nu sunt publicate în
repository se verifică numai unde există texte_externe/.
"""

import re
import sys

from comun import ARE_TEXTE_EXTERNE, RADACINA, TEXTUL, citeste, test

sys.path.insert(0, str(RADACINA / "scripturi"))
import audit_citate
import genereaza_figuri

DECRETE = "texte_externe/complementare/CFSN-1989.txt"
MONITORUL = {
    "1": "PRM-1989-monitorul-oficial-nr1-22dec",
    "2": "PRM-1989-monitorul-oficial-nr2-25dec",
}
INCEPUTUL, SFARSITUL = "1989-12-21", "1990-01-01"
# Intervalele pentru care figura nu are bară, explicate în Anexa E.3; restul zilelor sunt acoperite.
GOLURI = {
    ("Conducerea statului", "1989-12-22 12:06", "1989-12-22 16:00"),
    ("Ministrul apărării", "1989-12-22 09:30", "1989-12-22 10:00"),
}
FARA_CONTINUITATE = "Conducerea operațiilor militare"  # numai noaptea de 22 spre 23 decembrie


# Datele figurii


def randurile_conducerii():
    return citeste(genereaza_figuri.CONDUCEREA)


def textul_decretului(numar):
    """Textul unui decret al CFSN, din copia locală."""
    text = (RADACINA / DECRETE).read_text(encoding="utf8")
    gasit = re.search(rf"(?s)=== DECRET {numar} ===\n(.*?)(?==== |\Z)", text)
    return gasit[1] if gasit else ""


def trimiterea(sursa):
    """Documentul și locul numite de o trimitere: „OFF-2022, p. 46”, „Partea IV, L605”."""
    trimise, _ = audit_citate.trimiterile_blocului(sursa, [], {}, set(MONITORUL.values()))
    return trimise[0] if trimise else None


def calea_sursei(nume):
    """Fișierul unei surse; None, dacă nu se află pe acest calculator."""
    for director in ("texte", "texte_externe", "texte_externe/complementare"):
        cale = RADACINA / director / f"{nume}.txt"
        if cale.exists():
            return cale
    return None


def eroarea_fragmentului(sursa, fragment, incarcate):
    """Mesajul unui fragment care nu se află la locul citat; None, dacă se află sau nu se poate
    verifica aici."""
    decret = re.fullmatch(r"Decretul CFSN nr\. (\d+)/1989", sursa)
    if decret:
        if not ARE_TEXTE_EXTERNE:
            return None
        in_decret = audit_citate.norm(fragment) in audit_citate.norm(textul_decretului(decret[1]))
        return None if in_decret else f"{sursa}: nu conține „{fragment}”"
    trimitere = trimiterea(sursa)
    if trimitere is None:
        return f"„{sursa}” nu numește o sursă și un loc"
    if trimitere.sursa not in incarcate:
        cale = calea_sursei(trimitere.sursa)
        if cale is None:
            return f"{trimitere.sursa} lipsește" if ARE_TEXTE_EXTERNE else None
        incarcate[trimitere.sursa] = audit_citate.Sursa(cale)
    gasit = audit_citate.gaseste_la_loc(audit_citate.norm(fragment), trimitere, incarcate)
    return None if gasit else f"{sursa}: nu conține „{fragment}”"


def erori_de_continuitate(functia, randuri):
    """Intervalele unei funcții se succed fără suprapuneri și fără goluri neexplicate."""
    erori = [
        f"{functia}: {rand['de_la']} nu este înainte de {rand['pana_la']}"
        for rand in randuri
        if rand["de_la"] >= rand["pana_la"]
    ]
    if functia == FARA_CONTINUITATE:
        return erori
    capete = [INCEPUTUL] + [rand["pana_la"] for rand in randuri]
    inceputuri = [rand["de_la"] for rand in randuri] + [SFARSITUL]
    for sfarsit, inceput in zip(capete, inceputuri):
        if sfarsit != inceput and (functia, sfarsit, inceput) not in GOLURI:
            erori.append(f"{functia}: între {sfarsit} și {inceput} intervalele nu se leagă")
    return erori


def erori_de_decret(rand):
    """Un interval deschis de un decret începe în ziua în care este datat decretul."""
    zile = []
    for numar in re.findall(r"Decretul CFSN nr\. (\d+)/1989", rand["surse"]):
        datat = re.search(r"DECRET nr\. \d+ din (\d+) decembrie 1989", textul_decretului(numar))
        zile.append(datat and f"1989-12-{datat[1]}")
    if not zile or rand["de_la"] in zile:
        return []
    return [
        f"{rand['functia']}: intervalul începe la {rand['de_la']}, iar decretul este din {zile}"
    ]


@test("Fiecare interval din figura conducerii are în sursă fragmentul pe care se sprijină")
def intervalele_conducerii():
    """Prinde o dată, un titular sau o sursă schimbate fără temei, și un gol neexplicat."""
    incarcate, functii, erori = {}, {}, []
    for rand in randurile_conducerii():
        functii.setdefault(rand["functia"], []).append(rand)
        surse, fragmente = rand["surse"].split(" | "), rand["fragmente"].split(" | ")
        if len(surse) != len(fragmente):
            erori.append(f"{rand['functia']}, {rand['de_la']}: surse și fragmente în număr diferit")
            continue
        for sursa, fragment in zip(surse, fragmente):
            erori.append(eroarea_fragmentului(sursa, fragment, incarcate))
        if ARE_TEXTE_EXTERNE:
            erori += erori_de_decret(rand)
    for functia, randuri in functii.items():
        erori += erori_de_continuitate(functia, randuri)
    return [eroare for eroare in erori if eroare]


# Tabelul persoanelor

ANEXE_FARA_LOC = {"C", "D", "G", "H"}  # surse, erată, tabelul însuși și bibliografia
# Persoanele al căror nume de familie este și alt cuvânt sau alt nume în lucrare.
NUME_INTREG = {
    "Nicolae Ceaușescu": r"(?:Nicolae|N\.) Ceaușescu",
    "Elena Ceaușescu": r"Elena Ceaușescu",
    "Petre Roman": r"Petre Roman",
    "Vasile Ionel": r"Vasile Ionel",
    "Ștefan Dinu": r"Ștefan Dinu",
    "Radu Nicolae": r"Radu Nicolae",
}


def tiparul_numelui(nume):
    familie = re.escape(nume.split()[-1])
    return re.compile(rf"(?<!\w)(?:{NUME_INTREG.get(nume, familie)})(?:ului)?(?!\w)")


def sectiunile_lucrarii():
    """Capitolele și anexele cu textul lor; Anexele A și E, pe secțiuni, cu figura conducerii."""
    sectiuni = {}
    for capitol in re.split(r"(?m)^## ", TEXTUL)[1:]:
        antet = re.match(r"(?:(\d+)\.|Anexa ([A-H])\b)", capitol)
        if not antet or antet[2] in ANEXE_FARA_LOC:
            continue
        if antet[2] in ("A", "E"):
            for sectiune in re.split(r"(?m)^### ", capitol)[1:]:
                sectiuni[sectiune.split()[0]] = sectiune
        else:
            sectiuni[antet[1] or antet[2]] = capitol
    sectiuni["E.3"] += re.sub(r"<[^>]+>", " ", genereaza_figuri.figura("E3"))
    return sectiuni


def locurile_persoanei(nume, sectiuni):
    """„Capitolele 1 și 13; Anexele A.5 și E.1”, după textul lucrării."""
    tipar = tiparul_numelui(nume)
    locuri = [loc for loc, text in sectiuni.items() if tipar.search(text)]
    grupe = []
    for unul, mai_multe, ale_lui in (
        ("capitolul", "capitolele", [loc for loc in locuri if loc.isdigit()]),
        ("Anexa", "Anexele", [loc for loc in locuri if not loc.isdigit()]),
    ):
        if len(ale_lui) == 1:
            grupe.append(f"{unul} {ale_lui[0]}")
        elif ale_lui:
            grupe.append(f"{mai_multe} {', '.join(ale_lui[:-1])} și {ale_lui[-1]}")
    return "; ".join(grupe)


@test("Anexa G cuprinde exact actorii numiți în lucrare și locurile în care sunt numiți")
def tabelul_persoanelor():
    """Prinde o persoană lipsă sau de prisos și un loc rămas în urmă."""
    anexa = re.search(r"(?ms)^## Anexa G — .*?(?=^## )", TEXTUL)[0]
    randuri = {}
    for rand in re.findall(r"(?m)^\| (?!Persoana|---)(.+) \|$", anexa):
        celule = rand.split(" | ")
        randuri[celule[0]] = celule[-1]
    actori = re.findall(
        r'<details class="actor" .*?class="ac-n"><strong>([^<]+)</strong>',
        (RADACINA / "actori.html").read_text(encoding="utf8"),
    )
    if not actori:
        return ["actori.html: niciun nume găsit"]
    sectiuni = sectiunile_lucrarii()
    locuri = {nume: locurile_persoanei(nume, sectiuni) for nume in actori}
    erori = [
        f"{nume}: numit în {loc}, dar absent din Anexa G"
        for nume, loc in locuri.items()
        if loc and nume not in randuri
    ]
    for nume, scrise in randuri.items():
        if locuri.get(nume) != scrise:
            erori.append(f"{nume}: Anexa G indică „{scrise}”, lucrarea „{locuri.get(nume)}”")
    familii = [nume.split()[-1].lower().translate(FARA_DIACRITICE) for nume in randuri]
    if familii != sorted(familii):
        erori.append(f"persoanele nu sunt în ordine alfabetică: {familii}")
    if f"cele {len(randuri)} persoane" not in anexa:
        erori.append(f"textul Anexei G nu indică {len(randuri)} persoane")
    return erori


FARA_DIACRITICE = str.maketrans("ăâîșț", "aaist")


# Linkurile către Monitorul Oficial și către decrete


@test("Trimiterile la Monitorul Oficial și la decrete duc la documentul numit")
def linkurile_actelor_din_1989():
    """Prinde trimiterea care moștenește sursa citată înaintea ei."""
    erori, gasite = [], 0
    for cale in sorted(RADACINA.glob("*.html")):
        pagina = cale.read_text(encoding="utf8")
        for numar, adresa in re.findall(
            r'Monitorul Oficial nr\. (\d)/1989, <a [^>]*href="([^"]+)"', pagina
        ):
            gasite += 1
            if MONITORUL.get(numar, "?") not in adresa:
                erori.append(f"{cale.name}: Monitorul Oficial nr. {numar} duce la {adresa}")
        if cale.name == "actori.html":
            continue  # decretele au acolo forma lor de citare, verificată de generatorul paginii
        for enumerare in re.findall(r"Decret(?:ul|ele) CFSN nr\. (.*?)/1989", pagina):
            numere = re.findall(r"\d+", re.sub(r"<[^>]+>|&#\d+;", " ", enumerare))
            legate = re.findall(r'href="[^"]*DetaliiDocument/\d+"', enumerare)
            gasite += len(numere)
            if len(numere) != len(legate):
                erori.append(f"{cale.name}: decretele {numere}, {len(legate)} linkuri")
    return erori or ([] if gasite else ["nicio trimitere găsită"])
