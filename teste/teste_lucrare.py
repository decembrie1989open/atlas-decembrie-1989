"""Testele lucrării: ipotezele, trimiterile, figurile și anexele.

Compară textul lucrării cu fișele ipotezelor, cu README, cu paginile site-ului și cu programele.
Modulul este încărcat de ruleaza.py; nu se rulează separat.
"""

import ast
import re
import sys
from pathlib import Path

import cod
from comun import (
    CALE_LUCRARE,
    ERATA,
    LUCRAREA,
    RADACINA,
    TEXTUL,
    capitole,
    citeste,
    git,
    test,
    tinte_ipoteze,
)

IPOTEZE = "I II III IV V VI VII VIII IX X".split()
PAGINILE_IPOTEZELOR = ("pilon1.html", "pilon2.html", "pilon3.html")
PROGRAMUL_FIGURII_3 = "scripturi/generate_macro_figures.py"

# Secțiunea unei anexe, citată în text („A.3”, „E.12”), nu o cotă dintr-un document.
TRIMITERE_LA_ANEXA = r"(?<![\w.`–])[AE]\.\d+\b"


# Funcțiile folosite de mai multe teste


def continut(cale):
    """Textul unui fișier din repository."""
    return (RADACINA / cale).read_text(encoding="utf8")


def text_de_controlat(fisier):
    """Textul unui fișier; la programe, și șirurile lor întregi (vezi cod.text)."""
    return cod.text(fisier) if fisier.suffix == ".py" else fisier.read_text(encoding="utf8")


def fara_erata(fisier, text):
    """Pagina anexelor fără istoric și erată, care păstrează numerele vechi."""
    if fisier != "anexe.html":
        return text
    return text[: text.index('id="anexa-d"')] + text[text.index('id="resurse"') :]


def numere_romane(text):
    return re.findall(r"[IVX]+", text)


def ipotezele_din_titluri():
    """Capitolul, numărul ipotezei și codurile fișelor ei, din titlurile capitolelor."""
    return re.findall(r"(?m)^## (\d+)\. Ipoteza ([IVX]+)\. .*?\((`HIP[^)]*)\)$", TEXTUL)


def ipoteza_fiecarei_fise():
    """Codul fișei → numărul ipotezei în lucrare."""
    ipoteze = {}
    for _, ipoteza, coduri in ipotezele_din_titluri():
        for fisa in re.findall(r"HIP-\d+", coduri):
            ipoteze[fisa] = ipoteza
    return ipoteze


def nereusite(verificate):
    """Mesajele de eroare dintr-o listă care are câte un element pentru fiecare trimitere.

    Elementul este None când trimiterea este corectă. Lungimea listei arată câte trimiteri au fost
    verificate, deci un tipar care nu mai găsește nimic nu trece neobservat.
    """
    return [eroare for eroare in verificate if eroare]


def numerele_capitolelor():
    return [int(numar) for numar in re.findall(r"^## (\d+)\. ", TEXTUL, re.M)]


# Tabelul ipotezelor din capitolul 1


def tabelul_ipotezelor():
    """Rândurile tabelului: ipoteza, enunțul, tipul probei, verdictul, capitolul."""
    ipoteze = []
    for rand in TEXTUL.split("\n"):
        if re.match(r"\| \*\*[IVX]+(\.[ab])?\*\* \|", rand):
            ipoteze.append([coloana.strip() for coloana in rand.strip("|").split("|")])
    return ipoteze[: len(IPOTEZE)]


def inceputul_verdictului(verdict):
    """Partea verdictului din tabel care trebuie să se regăsească la începutul celui din capitol."""
    for despartitor in (";", " în ", " ca ", " pe "):
        verdict = verdict.split(despartitor)[0]
    return verdict.strip(". ")


def erorile_ipotezei(coloane, capitolele):
    """Compară un rând al tabelului cu capitolul ipotezei."""
    if len(coloane) != 5:
        return [f"{coloane[0]}: {len(coloane)} coloane, nu 5"]
    ipoteza, _, tipul_probei, verdict, locul = coloane
    erori = []
    if not tipul_probei.startswith(("Statistică", "Deterministă", "Documentară", "Descriptivă")):
        erori.append(f"{ipoteza}: tip de probă necunoscut „{tipul_probei}”")
    capitolul = capitolele.get(int(locul.split(",")[0]), "")
    verdicte = re.findall(r"> \*\*Verdict:\*\* (.+)", capitolul)
    inceput = inceputul_verdictului(verdict)
    if not any(intreg.startswith(inceput) for intreg in verdicte):
        erori.append(
            f"{ipoteza}: verdictul din tabel („{inceput}”) nu este cel din capitolul {locul}"
        )
    if "poate fi infirmat" not in capitolul and "**Criteriul de infirmare" not in capitolul:
        erori.append(f"{ipoteza}: capitolul {locul} nu arată cum poate fi infirmată")
    return erori


@test("Fiecare ipoteză are tipul probei, verdict și criteriu de infirmare")
def ipotezele_au_proba_verdict_si_criteriu():
    """Prinde un verdict schimbat numai în tabel sau numai în capitol și un rând incomplet."""
    ipoteze = tabelul_ipotezelor()
    capitolele = capitole()
    erori = []
    if len(ipoteze) < len(IPOTEZE):
        erori.append(f"tabelul din capitolul 1 are {len(ipoteze)} ipoteze, nu 10")
    for coloane in ipoteze:
        erori += erorile_ipotezei(coloane, capitolele)
    return erori


@test("Verdictele din fișe sunt cele din lucrare")
def verdictele_din_fise():
    """Prinde o fișă rămasă cu verdictul unei versiuni anterioare."""
    verdicte = {
        verdict.strip().rstrip(".") for verdict in re.findall(r"> \*\*Verdict:\*\* (.+)", TEXTUL)
    }
    erori = []
    for fisa in sorted((RADACINA / "ipoteze").glob("*.md")):
        verdict = re.search(r'^verdict: "(.+)"', fisa.read_text(encoding="utf8"), re.M)
        if verdict and verdict[1].rstrip(".") not in verdicte:
            erori.append(f"{fisa.name[:7]}: „{verdict[1][:110]}”")
    return erori


# Trimiterile și procedeele


@test("Trimiterile interne există")
def trimiterile_interne_exista():
    """Prinde trimiterile la o anexă, la un capitol sau la un fișier redenumit ori eliminat."""
    anexe = set(re.findall(r"^### ([AE]\.\d+)", TEXTUL, re.M))
    anexe_citate = set(re.findall(TRIMITERE_LA_ANEXA, TEXTUL))
    capitole_citate = {int(numar) for numar in re.findall(r"\bcapitolul (\d+)", TEXTUL)}
    fisiere_citate = set(re.findall(r"`((?:date|scripturi|teste)/[\w./-]+\.\w+)`", TEXTUL))
    erori = [f"Anexa {anexa} nu există" for anexa in sorted(anexe_citate - anexe)]
    erori += [
        f"capitolul {capitol} nu există" for capitol in sorted(capitole_citate - set(capitole()))
    ]
    erori += [
        f"fișierul {fisier} nu există"
        for fisier in sorted(fisiere_citate)
        if not (RADACINA / fisier).exists()
    ]
    return erori


@test("Procedeele folosite sunt descrise în metodologie")
def procedeele_sunt_descrise():
    """Prinde un test sau un program adăugat fără să fie descris în partea despre metodă."""
    capitolele = capitole()
    metodologia = "".join(capitolele[numar] for numar in range(3, 7))
    protocoale = continut("date/protocol_teste_v4.md") + continut("date/protocol_experimente_v4.md")
    erori = [
        f"testul {cod_test} din protocol lipsește din capitolele 3–6"
        for cod_test in re.findall(r"^## ([TE]\d\w?)\. ", protocoale, re.M)
        if f"| {cod_test} |" not in metodologia
    ]
    erori += [
        f"scriptul {program.name} lipsește din capitolele 3–6"
        for program in sorted((RADACINA / "scripturi").glob("*.py"))
        if program.name not in metodologia
    ]
    if re.search(r"codificator\w* independen", TEXTUL):
        erori.append("codificatorii sunt modele de limbaj; nu se numesc „independenți”")
    return erori


# Ce trebuie scris întâi și ce urmează: regula și bilanțul nu pot fi potrivite după coduri.
ORDINEA_FISIERELOR = (
    ("date/protocol_repetare_ipoteza1.md", "date/decese_marin_2010.csv"),
    ("date/protocol_teste_v4.md", "date/teste_v4/t3_coduri.csv"),
    ("scripturi/teste_v4.py", "date/teste_v4/t3_coduri.csv"),
    ("date/teste_v4/t1_bilant.csv", "date/teste_v4/t1_coduri.csv"),
    ("date/protocol_teste_v4.md", "date/teste_v4/t2_episoade.csv"),
    ("date/protocol_experimente_v4.md", "date/experimente_v4/e1.csv"),
    ("date/protocol_experimente_v4.md", "date/experimente_v4/e2.csv"),
    ("scripturi/experimente_v4.py", "date/experimente_v4/e1.csv"),
    ("scripturi/experimente_v4.py", "date/experimente_v4/e2.csv"),
)


def commitul_adaugarii(fisier):
    """Commitul în care fișierul apare prima dată; None dacă nu se află în istoric."""
    adaugari = git("log", "--diff-filter=A", "--format=%H", "--", fisier).stdout.split()
    return adaugari[-1] if adaugari else None


def precede(commit, urmatorul):
    """Adevărat numai pentru un commit anterior; același commit nu dovedește ordinea."""
    if commit is None or commit == urmatorul:
        return False
    return git("merge-base", "--is-ancestor", commit, urmatorul).returncode == 0


@test("Protocolul și bilanțul preced codurile")
def protocolul_precede_codurile():
    """Ordinea se citește din istoricul Git, după commitul în care apare fiecare fișier.

    Fără istoric (de exemplu, într-o arhivă descărcată), testul este omis: nu are ce compara.
    """
    if not git("log", "-1", "--format=%H", "--", CALE_LUCRARE).stdout.strip():
        return None
    erori = []
    for primul, al_doilea in ORDINEA_FISIERELOR:
        commit = commitul_adaugarii(al_doilea)
        if commit and not precede(commitul_adaugarii(primul), commit):
            erori.append(f"{al_doilea} nu are înaintea lui {primul}")
    return erori


# Figurile și datele lor


def fisiere_si_figuri(pagina):
    """Perechile (fișier de date, numărul figurii) aflate în același element de listă."""
    perechi = []
    for element in re.findall(r"(?s)<li>(.*?)</li>", pagina):
        figuri = re.findall(r"\(Figura (\d+)\)", element)
        for fisier in re.findall(r'href="date/([\w-]+\.csv)"', element):
            perechi += [(fisier, figura) for figura in figuri]
    return perechi


def definitiile(arbore):
    """Numele fiecărei funcții și constante a programului → nodul care o definește."""
    definitii = {}
    for nod in arbore.body:
        if isinstance(nod, ast.FunctionDef):
            definitii[nod.name] = nod
        elif isinstance(nod, ast.Assign):
            for tinta in nod.targets:
                nume = [parte.id for parte in ast.walk(tinta) if isinstance(parte, ast.Name)]
                definitii.update(dict.fromkeys(nume, nod))
    return definitii


def sirurile_nodului(nod):
    """Șirurile dintr-o funcție sau dintr-o constantă, fără explicația funcției."""
    explicatie = None
    if isinstance(nod, ast.FunctionDef):
        explicatie = ast.get_docstring(nod, clean=False)
    constante = [parte.value for parte in ast.walk(nod) if isinstance(parte, ast.Constant)]
    return {valoare for valoare in constante if isinstance(valoare, str) and valoare != explicatie}


def folosite_de(functie, definitii):
    """Numele tuturor funcțiilor și constantelor de care depinde o funcție, inclusiv ea însăși."""
    folosite = set()
    de_vazut = [functie]
    while de_vazut:
        nume = de_vazut.pop()
        if nume in definitii and nume not in folosite:
            folosite.add(nume)
            nod = definitii[nume]
            de_vazut += [parte.id for parte in ast.walk(nod) if isinstance(parte, ast.Name)]
    return folosite


def fisierele_figurilor():
    """Imaginea → fișierele de date citite de funcția care o desenează, direct sau prin altele.

    Planșele sunt desenate de programele generate_*.py. Se compară funcția, nu programul: același
    program desenează mai multe figuri, din date diferite.
    """
    fisiere = {}
    for program in sorted((RADACINA / "scripturi").glob("generate_*.py")):
        definitii = definitiile(ast.parse(program.read_text(encoding="utf8")))
        siruri = {nume: "\n".join(sirurile_nodului(nod)) for nume, nod in definitii.items()}
        for functie, nod in definitii.items():
            if not isinstance(nod, ast.FunctionDef):
                continue
            for imagine in re.findall(r"[\w-]+\.png", siruri[functie]):
                for nume in folosite_de(functie, definitii):
                    citite = re.findall(r"[\w-]+\.csv", siruri[nume])
                    fisiere.setdefault(imagine, set()).update(citite)
    fisiere.update(fisierele_figurilor_explicative())
    return fisiere


def fisierele_figurilor_explicative():
    """La fel, pentru figurile din genereaza_figuri.py, unde un tabel leagă codul de funcție."""
    sys.path.insert(0, str(RADACINA / "scripturi"))
    import genereaza_figuri

    program = (RADACINA / "scripturi/genereaza_figuri.py").read_text(encoding="utf8")
    definitii = definitiile(ast.parse(program))
    fisiere = {}
    for codul, functie in genereaza_figuri.FIGURI.items():
        citite = set()
        for nume in folosite_de(functie.__name__, definitii):
            citite.update(re.findall(r"[\w-]+\.csv", "\n".join(sirurile_nodului(definitii[nume]))))
        fisiere[f"{codul.lower()}.png"] = citite
    return fisiere


@test("Figura citată lângă un fișier de date este desenată din acel fișier")
def figura_este_desenata_din_fisier():
    """Prinde un număr de figură inexistent sau rămas neschimbat lângă un fișier."""
    imagini = {
        figura: Path(cale).name
        for figura, cale in re.findall(r"!\[Figura (\d+) — [^\]]+\]\(([^)]+)\)", LUCRAREA)
    }
    fisiere = fisierele_figurilor()
    erori = []
    perechi_gasite = 0
    for pagina in sorted(RADACINA.glob("*.html")):
        for fisier, figura in fisiere_si_figuri(pagina.read_text(encoding="utf8")):
            perechi_gasite += 1
            if figura not in imagini:
                erori.append(f"{pagina.name}: {fisier} este trimis la Figura {figura}, inexistentă")
            elif fisier not in fisiere.get(imagini[figura], ()):
                erori.append(
                    f"{pagina.name}: {fisier} este trimis la Figura {figura}, "
                    "desenată din alte date"
                )
    return erori if perechi_gasite else ["nicio pereche fișier–figură nu a fost găsită"]


# Prima literă a codului unei figuri explicative arată pagina pe care stă.
PAGINA_FIGURILOR = {
    "M": "metodologie.html",
    "G": "ghid.html",
    "C": "concluzii.html",
    "E": "bucuresti.html",
}


def fara_etichete(html):
    """Textul unui fragment HTML, cu spațiile reduse la unul singur."""
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))
    return text.replace("\xa0", " ")


def numai_litere_si_cifre(text):
    return re.sub(r"\W", "", text)


def cifre_absente_din_capitol(cod_figura, numar, figura):
    """Orice cifră din figură se află în capitolul ei.

    Sunt exceptate gradațiile axelor și fragmentele de document, citite direct din fișier;
    apelantul le elimină. Trimiterile la liniile surselor se elimină aici.
    """
    # Capitolul sau, pentru o figură din Anexa E, secțiunea ei.
    inceputuri = r"## \d+\. |### E\.\d+ "
    titluri = list(re.finditer(rf"(?m)^(?:{inceputuri})", LUCRAREA))
    locul_figurii = LUCRAREA.index(f"![Figura {numar} —")
    titlul = max((t for t in titluri if t.start() < locul_figurii), key=lambda t: t.start())
    capitol = titlul[0].strip("# .")
    sfarsitul = re.search(
        r"(?m)^###? " if capitol[0] == "E" else r"(?m)^## ", LUCRAREA[titlul.end() :]
    )
    textul_capitolului = LUCRAREA[titlul.start() : titlul.end() + sfarsitul.start()]
    textul_capitolului = re.sub(r"!\[.*?\]\(.*?\)", "", textul_capitolului)
    textul_capitolului = textul_capitolului.replace("–", " ").replace("`", "")
    textul_figurii = re.sub(r"OFF-2019, L[\d–]+|Partea [IVX]+, L\d+", "", fara_etichete(figura))
    cifre = dict.fromkeys(re.findall(r"(?<![\w,.])\d+(?:[.,]\d+)*", textul_figurii))
    return [
        f"Figura {cod_figura}: {cifra} nu se află în capitolul {capitol}"
        for cifra in cifre
        if not re.search(rf"(?<![\d,.]){re.escape(cifra)}(?![\d]|[,.]\d)", textul_capitolului)
    ]


def figura_de_pe_site(cod_figura, numar, figura):
    """Pagina conține figura o singură dată, cu numărul din lucrare, conținutul ei și stilurile."""
    nume_pagina = PAGINA_FIGURILOR[cod_figura[0]]
    pagina = continut(nume_pagina)
    gasite = re.findall(
        rf'(?s)<figure class="fx-fig" id="fig-{cod_figura.lower()}">(.*?)</figure>', pagina
    )
    corespunde = False
    if len(gasite) == 1 and f"<strong>Figura {numar}</strong>" in gasite[0]:
        # Săgețile linkurilor sunt adăugate numai pe site.
        pe_site = fara_etichete(gasite[0]).replace("↗", "").replace("&#8599;", "")
        calculata = numai_litere_si_cifre(fara_etichete(figura))
        corespunde = calculata in numai_litere_si_cifre(pe_site)
    erori = []
    if not corespunde:
        erori.append(f"{nume_pagina}: Figura {cod_figura} lipsește sau diferă de cea calculată")
    if "assets/figuri.css" not in pagina:
        erori.append(f"{nume_pagina}: lipsesc stilurile figurilor")
    return erori


@test("Figurile explicative corespund datelor, lucrării și imaginilor lor")
def figurile_explicative():
    """Compune din nou fiecare figură și o compară cu imaginea, cu capitolul și cu pagina ei."""
    sys.path.insert(0, str(RADACINA / "scripturi"))
    import genereaza_figuri

    try:
        figuri = {codul: genereaza_figuri.figura(codul) for codul in genereaza_figuri.FIGURI}
    except ValueError as eroare:
        return [f"o figură nu se mai poate compune: {eroare}"]
    erori = [mesaj for _, mesaj in genereaza_figuri.probleme()]
    numere = {
        codul.upper(): numar
        for numar, codul in re.findall(
            r"!\[Figura (\d+) — [^\]]+\]\(\.\./figuri/scheme/([mgce]\d+)\.png\)", LUCRAREA
        )
    }
    if list(numere) != list(figuri):
        return erori + [f"figurile din lucrare sunt {list(numere)}"]
    for codul, figura in figuri.items():
        numar = numere[codul]
        erori += cifre_absente_din_capitol(codul, numar, genereaza_figuri.fara_gradatii(figura))
        erori += figura_de_pe_site(codul, numar, figura)
        if re.search(r"<p[\s>]", figura):
            erori.append(f"Figura {codul} conține <p> și ar prelua stilul paginii")
    return erori


# Secțiunile de la începutul părții I și Anexa F

NUMARUL_FISELOR = 29
ETAPELE_DIN_FIGURA_3 = [
    "Corpusul",
    "Ipotezele",
    "Protocolul și codificarea",
    "Verificarea, după tipul probei",
    "Verdictul",
    "Controlul și evaluarea",
]
NUMERALE = {"Două": 2, "două": 2, "trei": 3, "una": 1}


def sectiunea(titlu):
    """Textul unei secțiuni de nivelul 2 sau 3; șirul gol, dacă titlul nu există."""
    gasita = re.search(rf"(?ms)^###? {re.escape(titlu)}$(.*?)(?=^#{{1,3}} |\Z)", TEXTUL)
    return gasita[1] if gasita else ""


def coduri_de_fise(text):
    return re.findall(r"HIP-\d{3}", text)


def tabelul_fata_de_titluri(fise_in_tabel):
    """Tabelul ipotezelor din partea I are fișele din titlurile capitolelor."""
    fise_in_titluri = {
        ipoteza: coduri_de_fise(coduri)
        for ipoteza, coduri in re.findall(
            r"(?m)^## \d+\. Ipoteza ([IVX]+)\. .*?\(((?:`HIP-\d+`(?: \+ )?)+)\)$", TEXTUL
        )
    }
    bucuresti = re.search(r"(?m)^## \d+\. București\..*$", TEXTUL)
    fise_in_titluri["II și III, București"] = coduri_de_fise(bucuresti[0] if bucuresti else "")
    return [
        f"Ipoteza {ipoteza}: tabelul din partea I dă {fise_in_tabel.get(ipoteza)}, "
        f"iar titlul capitolului, {fise_in_titluri.get(ipoteza)}"
        for ipoteza in dict.fromkeys([*fise_in_titluri, *fise_in_tabel])
        if fise_in_tabel.get(ipoteza) != fise_in_titluri.get(ipoteza)
    ]


def impartirea_fiselor(retinute, in_anexa_e, abandonate):
    """Fiecare dintre cele 29 de fișe are un singur loc, iar cele reținute sunt publicate."""
    toate = {f"HIP-{numar:03d}" for numar in range(1, NUMARUL_FISELOR + 1)}
    publicate = {fisier.name[:7] for fisier in (RADACINA / "ipoteze").glob("HIP-*.md")}
    fara_repetari = set(abandonate)
    erori = []
    if (
        len(abandonate) != len(fara_repetari)
        or retinute & in_anexa_e
        or retinute & fara_repetari
        or in_anexa_e & fara_repetari
        or retinute | in_anexa_e | fara_repetari != toate
    ):
        lipsa = sorted(toate - retinute - in_anexa_e - fara_repetari)
        erori.append(
            f"cele 29 de fișe nu sunt împărțite fără rest: {len(retinute)} reținute, "
            f"{sorted(in_anexa_e)} în Anexa E, {len(abandonate)} în Anexa F; lipsesc {lipsa}"
        )
    if publicate != retinute | in_anexa_e:
        diferite = sorted(publicate ^ (retinute | in_anexa_e))
        erori.append(f"directorul ipoteze/ diferă de fișele reținute: {diferite}")
    return erori


def numarul_fiselor(provenienta, retinute, abandonate):
    """Cifrele din frazele despre proveniența ipotezelor sunt cele numărate."""
    erori = []
    for tipar, asteptat in (
        (r"Explorarea a produs (\d+) de ipoteze de lucru", NUMARUL_FISELOR),
        (r"Dintre cele (\d+) de fișe", NUMARUL_FISELOR),
        (r"fișe, (\d+) au fost grupate în cele zece ipoteze", len(retinute)),
        (r"iar (\d+) au fost abandonate", len(abandonate)),
        (r"Cele (\d+) fișe abandonate", len(abandonate)),
    ):
        gasit = re.search(tipar, provenienta)
        if not gasit or int(gasit[1]) != asteptat:
            in_text = gasit and gasit[1]
            erori.append(f"partea I: „{tipar}” ar trebui să dea {asteptat}; în text: {in_text}")
    return erori


def fisa_din_anexa_e(provenienta, in_anexa_e):
    """O singură fișă a rămas în dosarul documentar, la locul anunțat în partea I."""
    if (
        len(in_anexa_e) != 1
        or "una (`HIP-023`) este prezentată în Anexa E.8" not in provenienta
        or not re.search(r"(?m)^### E\.8 .*HIP-023", TEXTUL)
    ):
        return ["fișa rămasă în Anexa E nu mai este una singură, în E.8"]
    return []


def introducerea_anexei_f(anexa_f, abandonate):
    """Introducerea Anexei F anunță numărul fișelor din tabelul ei."""
    numere = re.search(
        r"Anexa enumeră cele (\d+) ipoteze de lucru care nu au fost reținute în lucrare, "
        r"dintre cele (\d+)",
        anexa_f,
    )
    if not numere or (int(numere[1]), int(numere[2])) != (len(abandonate), NUMARUL_FISELOR):
        return ["Anexa F: numărul fișelor din introducere nu este cel din tabel"]
    return []


def motivele_abandonarii(provenienta, abandonate):
    """Motivele din partea I, scrise cu litere, acoperă toate fișele din Anexa F."""
    motive = re.search(r"enumerate în Anexa F\. (.*?A unsprezecea,)", provenienta)
    total = None
    if motive:
        cuvinte = [cuvant.strip(",") for cuvant in motive[1].split()]
        total = sum(NUMERALE.get(cuvant, 0) for cuvant in cuvinte) + 1  # „A unsprezecea”
    if total != len(abandonate):
        return [
            f"partea I: motivele abandonării însumează {total}, "
            f"iar Anexa F are {len(abandonate)} fișe"
        ]
    return []


def ipoteza_din_afara_fiselor(provenienta, anexa_f):
    """Ipoteza examinată ulterior are un singur rând, ultimul din Anexa F, și este anunțată."""
    engleza = continut("working-paper/atlas-december-1989-short-en.md")
    randuri = re.findall(r"(?m)^\| (`HIP-\d{3}`|—) \|(.*)$", anexa_f)
    erori = []
    if (
        [codul for codul, _ in randuri].count("—") != 1
        or randuri[-1][0] != "—"
        or "GRU sau KGB" not in randuri[-1][1]
        or "Nu poate fi verificată" not in randuri[-1][1]
    ):
        erori.append("Anexa F: ipoteza examinată ulterior nu este pe ultimul rând, cu motivul ei")
    if (
        "înscrisă pe ultimul rând" not in anexa_f
        or "o ipoteză din afara celor 29 de fișe" not in provenienta
        or "GRU or KGB" not in engleza
    ):
        erori.append(
            "ipoteza examinată ulterior nu este anunțată în introducerea Anexei F, "
            "în partea I și în versiunea engleză"
        )
    return erori


def partile_cu_proba():
    """Tipul probei → (capitolele, ipotezele), din titlurile părții a II-a."""
    parti = {}
    tip = None
    for rand in TEXTUL.split("\n"):
        if titlu := re.match(r"# Partea a II-a, [abc]\. Probă (\w+)", rand):
            tip = titlu[1]
            parti[tip] = ([], [])
        elif rand.startswith("# "):
            tip = None
        elif tip and (titlu := re.match(r"## (\d+)\. (?:Ipoteza ([IVX]+)\.)?", rand)):
            capitolele, ipotezele = parti[tip]
            capitolele.append(titlu[1])
            if titlu[2]:
                ipotezele.append(titlu[2])
    return parti


def tabelul_tipurilor_de_proba(procedura, parti):
    """Tabelul din partea I dă, pentru fiecare tip de probă, ipotezele și capitolele lui."""
    erori = []
    for tip, (capitolele, ipotezele) in parti.items():
        sfarsit = (
            f"| {ipotezele[0]}–{ipotezele[-1]} (capitolele {capitolele[0]}–{capitolele[-1]}) |"
        )
        randuri = [r for r in procedura.split("\n") if r.startswith(f"| {tip.capitalize()} |")]
        if not randuri or not randuri[0].endswith(sfarsit):
            erori.append(
                f"tabelul tipurilor de probă, rândul „{tip}”: "
                f"ar trebui să se încheie cu „{sfarsit}”"
            )
    if len(parti) != 3:
        erori.append(f"părțile cu probă: {list(parti)}")
    return erori


def figura_etapelor(parti):
    """Figura 3 are aceleași tipuri de probă, protocolul înaintea verificării și verdictul după."""
    textele = cod.siruri(RADACINA / PROGRAMUL_FIGURII_3, "make_fig5")
    etape = [
        titlu
        for etapa, titlu in cod.perechi(RADACINA / PROGRAMUL_FIGURII_3, "make_fig5")
        if etapa.isdigit()
    ]
    erori = []
    for tip, (_, ipotezele) in parti.items():
        eticheta = f"{tip} ({ipotezele[0]}–{ipotezele[-1]})"
        if eticheta not in textele:
            erori.append(f"Figura 3 nu conține „{eticheta}”")
    subtitlu = f"{NUMARUL_FISELOR} de fișe de lucru, zece ipoteze"
    if etape != ETAPELE_DIN_FIGURA_3 or subtitlu not in textele.split("\n"):
        erori.append(f"Figura 3: etapele sunt {etape}")
    return erori


def exemplul_ipotezei_iii(procedura):
    """Cifrele exemplului sunt cele din date, iar numărul omisiunilor, cel din capitolul 10."""
    episoade = citeste("date/teste_v4/t2_episoade.csv")
    cu_concluzie = [
        r
        for r in episoade
        if r["verificare_a"] == r["verificare_b"] and r["verificare_a"] in ("da", "nu")
    ]

    def foc_din_total(verificare):
        focuri = [r["foc"] for r in cu_concluzie if r["verificare_a"] == verificare]
        return f"{focuri.count('da')} din {len(focuri)}"

    cu_foc = sum(r["foc"] == "da" for r in episoade)
    erori = [
        f"exemplul Ipotezei III: „{fraza}” nu se află în secțiune"
        for fraza in (
            f"{len(episoade)} întâlniri: {cu_foc} cu foc și {len(episoade) - cu_foc} fără foc",
            f"La {len(cu_concluzie)} de întâlniri, ambele au dat același răspuns",
            f"în {foc_din_total('da')} de întâlniri când verificarea era posibilă "
            f"și în {foc_din_total('nu')} când nu era",
        )
        if fraza not in procedura
    ]
    in_capitol = re.search(r"ca sursele să fi omis (\d+) întâlniri fără foc", TEXTUL)
    in_exemplu = re.search(r"Dacă sursele ar fi omis (\d+) întâlniri fără foc", procedura)
    if not (in_capitol and in_exemplu and in_capitol[1] == in_exemplu[1]):
        erori.append("exemplul Ipotezei III: numărul omisiunilor diferă de cel din capitolul 10")
    return erori


@test(
    "Secțiunile de la începutul părții I: fișele fiecărei ipoteze, cele 29 de fișe de lucru, "
    "tipurile de probă și cifrele exemplului"
)
def sectiunile_partii_intai():
    """Partea I repetă cifre și coduri din restul lucrării; prinde locul rămas neschimbat."""
    procedura = sectiunea("Procedura de verificare a ipotezelor")
    provenienta = sectiunea("Proveniența ipotezelor")
    anexa_f = sectiunea("Anexa F — Ipotezele de lucru care nu au fost reținute")
    if not (procedura and provenienta and anexa_f):
        return [
            "lipsește una dintre secțiunile „Procedura de verificare a ipotezelor”, "
            "„Proveniența ipotezelor” sau Anexa F"
        ]
    fise_in_tabel = {
        ipoteza: coduri_de_fise(coduri)
        for ipoteza, coduri in re.findall(
            r"(?m)^\| ([IVX][^|]*?) \| ((?:`HIP-\d+`(?:, )?)+) \|", provenienta
        )
    }
    retinute = {fisa for fise in fise_in_tabel.values() for fisa in fise}
    titlurile_anexei_e = " ".join(re.findall(r"(?m)^### E\.\d+ .*$", TEXTUL))
    in_anexa_e = set(coduri_de_fise(titlurile_anexei_e))
    abandonate = re.findall(r"(?m)^\| `(HIP-\d{3})` \|", anexa_f)
    parti = partile_cu_proba()
    return (
        tabelul_fata_de_titluri(fise_in_tabel)
        + impartirea_fiselor(retinute, in_anexa_e, abandonate)
        + numarul_fiselor(provenienta, retinute, abandonate)
        + fisa_din_anexa_e(provenienta, in_anexa_e)
        + introducerea_anexei_f(anexa_f, abandonate)
        + motivele_abandonarii(provenienta, abandonate)
        + ipoteza_din_afara_fiselor(provenienta, anexa_f)
        + tabelul_tipurilor_de_proba(procedura, parti)
        + figura_etapelor(parti)
        + exemplul_ipotezei_iii(procedura)
    )


# Nota de la Figura 23 și schema etapelor


@test("Ofițerii desemnați prin funcție sunt anunțați lângă Figura 23, în lucrare și pe planșă")
def ofiterii_desemnati_prin_functie():
    """Prinde o notă care nu mai corespunde listei din program."""
    sabloane = cod.valoare(RADACINA / "scripturi/analyze_pillar2_pillar3.py", "SABLOANE_ACTORI")
    # Numele acestor ofițeri nu este scris în program, ci numai amprenta lui.
    ofiteri = [
        ofiter
        for ofiter, sablon in sabloane.items()
        if isinstance(sablon, str) and re.fullmatch("#[0-9a-f]{16}", sablon)
    ]
    nota = re.search(r"!\[Figura 23 [^\n]+\n\n([^\n]*desemnați prin funcție[^\n]*)", TEXTUL)
    erori = []
    if not nota:
        erori.append("Figura 23: lipsește nota despre ofițerii desemnați prin funcție")
    else:
        erori += [
            f"nota de la Figura 23 nu îl indică pe {ofiter}"
            for ofiter in ofiteri
            if ofiter not in nota[1]
        ]
        if len(ofiteri) != 3 or " trei ofițeri" not in nota[1]:
            erori.append(
                f"nota de la Figura 23: în script sunt {len(ofiteri)} ofițeri "
                "desemnați prin funcție"
            )
    plansa = cod.siruri(RADACINA / "scripturi/generate_pillar3_figures.py")
    if "desemnat prin funcție" not in plansa:
        erori.append("planșa 23 nu precizează desemnarea prin funcție")
    return erori


@test("Etapele verificării statistice: schema are șase etape în două faze, în lucrare și pe site")
def etapele_verificarii_statistice():
    """Cifrele exemplului sunt verificate la secțiunile de la începutul părții I."""
    tabelul = re.search(
        r"(?ms)^\| Etapa \| Conținutul \| Aplicarea la Ipoteza III \| Exemplu \|\n.*?\n\n", TEXTUL
    )
    # Un rând al tabelului este o etapă numerotată sau titlul unei faze.
    randuri_asteptate = [
        ("", "Protocolul"),
        ("1", ""),
        ("2", ""),
        ("3", ""),
        ("4", ""),
        ("", "Codificarea"),
        ("5", ""),
        ("6", ""),
    ]
    erori = []
    if not tabelul or re.findall(r"(?m)^\| (?:(\d)\. |\*\*(\w+))", tabelul[0]) != randuri_asteptate:
        erori.append("etapele nu sunt 1–4 în protocol și 5–6 după el")
    schema = re.search(
        r'(?s)<div class="table-card etape">.*?</table>', continut("metodologie.html")
    )
    if not schema or len(re.findall(r'class="et-nr"', schema[0])) != 6:
        erori.append("metodologie.html: schema etapelor lipsește sau nu are șase etape")
    return erori


@test("Criteriile de reținere a unei ipoteze: patru, cu exemple dintre fișele abandonate")
def criteriile_de_retinere():
    """Prinde un criteriu pierdut și un exemplu de ipoteză „nereținută” care a fost reținută."""
    tabelul = re.search(
        r"(?ms)^\| Criteriul \| Condiția \| Aplicarea la Ipoteza III \| Ipoteză nereținută \|\n.*?\n\n",
        TEXTUL,
    )
    if not tabelul:
        return ["lipsește tabelul criteriilor"]
    randuri = re.findall(r"(?m)^\| (\d)\. .*\| ([^|]+) \|$", tabelul[0])
    erori = []
    if [numar for numar, _ in randuri] != ["1", "2", "3", "4"]:
        erori.append(f"criteriile din tabel sunt {[numar for numar, _ in randuri]}, nu 1–4")
    anexa_f = TEXTUL.split("\n## Anexa F", 1)[1].split("\n## ")[0]
    abandonate = re.findall(r"(?m)^\| `(HIP-\d{3})` \|", anexa_f)
    for numar, exemplu in randuri:
        for fisa in coduri_de_fise(exemplu):
            if fisa not in abandonate:
                erori.append(f"criteriul {numar}: {fisa} nu este printre fișele din Anexa F")
    schema = re.search(
        r'(?s)<div class="table-card etape criterii">.*?</table>', continut("metodologie.html")
    )
    if not schema or len(re.findall(r'class="et-nr"', schema[0])) != 4:
        erori.append("metodologie.html: schema criteriilor lipsește sau nu are patru criterii")
    return erori


# Numerele ipotezelor


def ordinea_ipotezelor(readme):
    """Capitolele, tabelele și secțiunile din README urmează ordinea ipotezelor."""
    in_lucrare = ipotezele_din_titluri()
    ipoteza_fisei = ipoteza_fiecarei_fise()
    dupa_capitol = sorted(in_lucrare, key=lambda rand: int(rand[0]))
    erori = []
    if [ipoteza for _, ipoteza, _ in in_lucrare] != IPOTEZE or in_lucrare != dupa_capitol:
        ordinea = [(capitol, ipoteza) for capitol, ipoteza, _ in in_lucrare]
        erori.append(f"ordinea din lucrare: {ordinea}")
    for unde, text in (("capitolul 1", TEXTUL), ("README.md", readme)):
        tabelul = re.findall(r"(?m)^\| \*\*([IVX]+)\*\* \|.*$", text)
        if tabelul != IPOTEZE:
            erori.append(f"{unde}: tabelul ipotezelor are ordinea {tabelul}")
    for rand in re.findall(r"(?m)^\| \*\*[IVX]+\*\* \|.*$", readme):
        ipoteza = re.match(r"\| \*\*([IVX]+)", rand)[1]
        erori += [
            f"README.md: {fisa} apare la Ipoteza {ipoteza}; în lucrare, {ipoteza_fisei[fisa]}"
            for fisa in re.findall(r"\[(HIP-\d+)\]", rand)
            if fisa in ipoteza_fisei and ipoteza_fisei[fisa] != ipoteza
        ]
    if re.findall(r"(?m)^### Ipoteza ([IVX]+)\.", readme) != IPOTEZE:
        erori.append("README.md: secțiunile ipotezelor nu sunt în ordine")
    return erori


def numerele_vechi():
    """Ipoteza → numărul ei din v3.3–v4.2, din tabelul capitolului 1."""
    tabelul = re.search(
        r"\| Numărul actual \|(.+)\|\n.*\n\| \*\*Numărul din v3\.3–v4\.2\*\* \|(.+)\|", TEXTUL
    )
    if not tabelul:
        return {}
    actuale, vechi = tabelul[1].split("|"), tabelul[2].split("|")
    return {actual.strip(): vechiul.strip() for actual, vechiul in zip(actuale, vechi)}


def ipoteze_fara_adresa(adrese):
    """Un capitol de ipoteză absent din constanta TINTE nu ar avea nicio adresă pe site."""
    return [
        f"capitolul {capitol} (Ipoteza {ipoteza}) nu are adresă în TINTE, din "
        "scripturi/genereaza_site.py"
        for capitol, ipoteza, _ in ipotezele_din_titluri()
        if ipoteza not in adrese
    ]


def corespondenta_numerelor_vechi(vechi):
    """Capitolul 1 și Anexa D dau aceeași corespondență, cu fișele și capitolele actuale."""
    capitolul = {ipoteza: capitol for capitol, ipoteza, _ in ipotezele_din_titluri()}
    ipoteza_fisei = ipoteza_fiecarei_fise()
    in_anexa_d = {
        ipoteza: (vechiul, fise, capitol)
        for ipoteza, vechiul, fise, capitol in re.findall(
            r"(?m)^\| ([IVX]+) \| ([IVX]+) \| [^|]+ \| ([^|]+) \| (\d+) \|$", ERATA
        )
    }
    erori = []
    if list(vechi) != IPOTEZE or sorted(vechi.values()) != sorted(IPOTEZE):
        erori.append(f"capitolul 1: corespondența este {vechi}")
    if vechi != {ipoteza: rand[0] for ipoteza, rand in in_anexa_d.items()}:
        erori.append("Anexa D și capitolul 1 dau corespondențe diferite")
    for ipoteza, (_, fise, capitol) in in_anexa_d.items():
        ipotezele_fiselor = {ipoteza_fisei.get(fisa) for fisa in re.findall(r"HIP-\d+", fise)}
        if capitolul.get(ipoteza) != capitol or ipotezele_fiselor != {ipoteza}:
            erori.append(f"Anexa D: Ipoteza {ipoteza}: {fise}, capitolul {capitol}")
    return erori


def notele_din_protocoale(vechi):
    """Protocoalele scrise cu numerele vechi au o notă cu numerele actuale."""
    schimbate = {actual: vechiul for actual, vechiul in vechi.items() if actual != vechiul}
    erori = []
    for protocol in sorted((RADACINA / "date").glob("protocol_*.md")):
        text = protocol.read_text(encoding="utf8")
        # Un singur protocol a fost scris după renumerotare.
        if protocol.name == "protocol_repetare_ipoteza1.md" and (
            "Protocolul folosește numerele actuale ale ipotezelor (de la versiunea 4.3)" in text
        ):
            continue
        nota = re.search(
            r"Ipotezele ([IVX, și]+) din acest text sunt Ipotezele ([IVX, și]+);", text
        )
        if not nota or dict(zip(numere_romane(nota[2]), numere_romane(nota[1]))) != schimbate:
            erori.append(
                f"{protocol.name}: nota despre numerele ipotezelor lipsește sau este greșită"
            )
    return erori


def texte_cu_ipoteze(readme):
    """Numele fișierului → textul în care se caută trimiterile la ipoteze."""
    texte = {"lucrarea": TEXTUL, "README.md": readme}
    for director, tipar in (("ipoteze", "*.md"), ("scripturi", "*.py"), (".", "*.html")):
        for fisier in (RADACINA / director).glob(tipar):
            texte[fisier.name] = text_de_controlat(fisier)
    texte["ATRIBUIRE"] = continut("date/ATRIBUIRE_SI_SURSE.md")
    return texte


def trimiteri_la_ipoteze(fisier, text, adrese):
    """Verifică fiecare „Ipoteza N” aflată lângă un cod HIP și fiecare link spre o ipoteză."""
    text = fara_erata(fisier, text)
    ipoteza_fisei = ipoteza_fiecarei_fise()
    perechi = re.findall(r"Ipotez(?:a|ei) ([IVX]+)\b[^\n.;()<>]{0,12}(HIP-\d+)", text)
    perechi += [
        (ipoteza, fisa)
        for fisa, ipoteza in re.findall(r"(HIP-\d+)`?[,)·; ]{1,3}Ipoteza ([IVX]+)\b", text)
    ]
    verificate = []
    for ipoteza, fisa in perechi:
        eroare = None
        if fisa in ipoteza_fisei and ipoteza_fisei[fisa] != ipoteza:
            eroare = f"{fisier}: Ipoteza {ipoteza}, {fisa}; în lucrare, {ipoteza_fisei[fisa]}"
        verificate.append(eroare)
    for adresa, ipoteza in re.findall(
        r'<a [^>]*href="([^"]+)"[^>]*>(?:Ipoteza )?([IVX]+)(?: &#8594;)?</a>', text
    ):
        eroare = None
        corecta = adrese.get(ipoteza)
        # Pe pagina ipotezei, adresa poate fi scrisă fără numele paginii.
        if corecta and adresa not in (corecta, "#" + corecta.split("#")[1]):
            eroare = f"{fisier}: linkul „{ipoteza}” duce la {adresa}; ar trebui {corecta}"
        verificate.append(eroare)
    return verificate


def ipoteza_din_antetul_fisei(texte):
    """Verifică ipoteza numită în primele rânduri ale fiecărei fișe.

    Fișele care nu dau numele capitolului unei ipoteze, cum este cea despre București, se omit.
    """
    ipoteza_fisei = ipoteza_fiecarei_fise()
    verificate = []
    for fisier in sorted((RADACINA / "ipoteze").glob("HIP-*.md")):
        fisa = fisier.name[:7]
        if fisa not in ipoteza_fisei:
            continue
        antetul = "\n".join(texte[fisier.name].split("\n")[:12])
        gasita = re.search(r"(?:Ipotez(?:a|ei)|\*\*Ipoteza:\*\*) ([IVX]+)\b", antetul)
        eroare = None
        if not gasita or gasita[1] != ipoteza_fisei[fisa]:
            eroare = (
                f"{fisier.name}: câmpul „Ipoteza” este {gasita and gasita[1]}; "
                f"în lucrare, {ipoteza_fisei[fisa]}"
            )
        verificate.append(eroare)
    return verificate


def sectiuni_si_butoane(pagina, text, adrese):
    """Verifică numărul și capitolul fiecărei secțiuni a paginii și butoanele de la început."""
    capitolul = {ipoteza: capitol for capitol, ipoteza, _ in ipotezele_din_titluri()}
    verificate = []
    for sectiune, capitol, ipoteza in re.findall(
        r'(?s)<section id="(hip-\d+)" class="band[^>]*>.*?Capitolul (\d+) .*?'
        r'<span class="roman">([IVX]+)\.',
        text,
    ):
        eroare = None
        if adrese.get(ipoteza) != f"{pagina}#{sectiune}" or capitolul[ipoteza] != capitol:
            eroare = f"{pagina}: secțiunea {sectiune} este Ipoteza {ipoteza}, capitolul {capitol}"
        verificate.append(eroare)
    for sectiune, ipoteza in re.findall(
        r'class="jump-pill" href="#(hip-\d+)"><span class="jp-num">([IVX]+)<', text
    ):
        eroare = None
        if adrese.get(ipoteza) != f"{pagina}#{sectiune}":
            eroare = f"{pagina}: butonul {ipoteza} duce la {sectiune}"
        verificate.append(eroare)
    return verificate


def ordinea_de_pe_site(texte):
    """Cuprinsul, butoanele și secțiunile fiecărei pagini urmează ordinea lucrării."""
    liste = []
    for cuprins in re.findall(r'(?s)<ul class="toc-list">.*?</ul>', texte["index.html"]):
        # Cuprinsul are și liste fără capitole numerotate, cum este cea a anexelor.
        if re.search(r'tl-code">(?:<!--.*?-->)?\d', cuprins):
            capitolele = re.findall(r'class="tl-code">(?:<!--.*?-->)?(\d+)', cuprins)
            liste.append(("index.html, cuprins", [int(capitol) for capitol in capitolele]))
    for pagina in PAGINILE_IPOTEZELOR:
        for element, tipar in (
            ("butoane", r'class="jp-num">([IVX]+)<'),
            ("secțiuni", r'<span class="roman">([IVX]+)\.'),
        ):
            pozitii = [IPOTEZE.index(numar) for numar in re.findall(tipar, texte[pagina])]
            liste.append((f"{pagina}, {element}", pozitii))
    return [
        f"{unde}: ordinea este {ordinea}"
        for unde, ordinea in liste
        if not ordinea or ordinea != sorted(ordinea)
    ]


def lista_din_anexa_a():
    """Lista de la începutul Anexei A corespunde titlurilor secțiunilor."""
    dupa_titluri = {}
    for sectiune, ipotezele in re.findall(
        r"(?m)^### ([AE]\.\d+) \(Ipotez(?:a|ele) ([IVX, și]+)\)", TEXTUL
    ):
        for ipoteza in numere_romane(ipotezele):
            dupa_titluri.setdefault(ipoteza, []).append(sectiune)
    din_lista = {
        ipoteza: re.findall(r"[AE]\.\d+", sectiuni)
        for ipoteza, sectiuni in re.findall(
            r"Ipoteza ([IVX]+) – ([AE\d., și]+?)(?=[;]|\. E\.1 )", TEXTUL
        )
    }
    if dupa_titluri != din_lista:
        return [f"Anexa A: lista este {din_lista}, titlurile dau {dupa_titluri}"]
    return []


def pagina_din_v42(numar):
    """Pagina pe care se afla o ipoteză când avea numărul vechi."""
    if numar <= 3:
        return "pilon1.html"
    if numar <= 6:
        return "pilon2.html"
    return "pilon3.html"


def adresele_vechi_ale_ipotezelor(vechi, texte, adrese):
    """O adresă publicată cu numărul vechi duce la ipoteza pe care o desemna."""
    erori = []
    for ipoteza, vechiul in vechi.items():
        numar = IPOTEZE.index(vechiul) + 1
        pagina = pagina_din_v42(numar)
        mutata = re.search(rf'id="ipoteza-{numar}" data-moved="([^"]+)"', texte[pagina])
        duce_la = None
        if mutata:
            duce_la = mutata[1] if ".html" in mutata[1] else pagina + mutata[1]
        if duce_la != adrese.get(ipoteza):
            erori.append(
                f"{pagina}#ipoteza-{numar} duce la {duce_la}; ar trebui {adrese.get(ipoteza)}"
            )
    return erori


@test("Ipotezele sunt numerotate în ordinea capitolelor, cu același cod HIP peste tot")
def numerele_ipotezelor():
    """Prinde un număr rămas din versiunile în care ipoteza avea alt loc."""
    readme = continut("README.md")
    vechi = numerele_vechi()
    erori = ordinea_ipotezelor(readme)
    erori += corespondenta_numerelor_vechi(vechi)
    erori += notele_din_protocoale(vechi)

    texte = texte_cu_ipoteze(readme)
    adrese = tinte_ipoteze()
    erori += ipoteze_fara_adresa(adrese)
    verificate = []
    for fisier, text in texte.items():
        verificate += trimiteri_la_ipoteze(fisier, text, adrese)
    verificate += ipoteza_din_antetul_fisei(texte)
    for pagina in PAGINILE_IPOTEZELOR:
        verificate += sectiuni_si_butoane(pagina, texte[pagina], adrese)
    erori += nereusite(verificate)

    erori += ordinea_de_pe_site(texte)
    erori += lista_din_anexa_a()
    erori += adresele_vechi_ale_ipotezelor(vechi, texte, adrese)
    if len(verificate) < 60:
        erori.append(f"numai {len(verificate)} trimiteri verificate")
    return erori


# Numerele figurilor

# Felurile în care o imagine este numită prin numărul figurii.
FIGURA_APOI_IMAGINEA = (
    r"\bFig(?:ura|\.) (\d+)\s*->\s*(\w+\.png)",
    r"!\[Figura (\d+) — [^\]]+\]\([^)]*?(\w+\.png)\)",
    r'aria-label="(?:Mărește )?Figura (\d+)[^"]*">\s*<img src="[^"]*?(\w+\.png)"',
)
IMAGINEA_APOI_FIGURA = (
    r'src:\s*"[^"]*?(\w+\.png)",(?:\s*alt: "[^"]*",)?\s*cap:\s*"(?:<strong>)?Figura (\d+)'
)


def figurile_lucrarii():
    """Numărul, legenda, fișierul și locul (capitolul sau secțiunea anexei) fiecărei figuri."""
    figuri = []
    locul = ""
    for rand in LUCRAREA.split("\n"):
        if titlu := re.match(r"## (?:(\d+)\.|Anexa)|### ([AE]\.\d+)", rand):
            locul = titlu[1] or titlu[2] or ""
        if figura := re.match(r"!\[(?:Figura (\w+) — )?([^\]]+)\]\((?:\.\./)?([^)]+)\)", rand):
            figuri.append((figura[1], figura[2], figura[3], locul))
    return figuri


def figurile_fara_numar_vechi():
    """Figurile noi din v4.3, enumerate într-o frază a Anexei D, cu intervale („7–11”)."""
    noi = []
    for enumerare in re.findall(r"(?m)Figurile ([\d, –și]+) sunt noi\.", ERATA):
        for prima, ultima in re.findall(r"(\d+)(?:–(\d+))?", enumerare):
            noi += [str(numar) for numar in range(int(prima), int(ultima or prima) + 1)]
    return noi


def corespondenta_figurilor(seria, locul_figurii):
    """Anexa D dă fiecărei figuri un singur număr vechi sau o declară nouă, la locul ei actual."""
    titlu = "### Corespondența figurilor"
    randuri = []
    if titlu in ERATA:
        randuri = re.findall(
            r"(?m)^\| (\d+) \| ([MGC]?\d+[AB]?) \| [^|]+ \| (?:Anexa )?((?:[AE]\.)?\d+) \|$",
            ERATA.split(titlu)[1].split("\n### ")[0],
        )
    actuale = [actual for actual, _, _ in randuri]
    vechi = [vechiul for _, vechiul, _ in randuri]
    noi = figurile_fara_numar_vechi()
    erori = []
    if (
        sorted(actuale + noi, key=int) != seria
        or actuale != sorted(actuale, key=int)
        or len(set(vechi)) != len(vechi)
    ):
        erori.append(f"Anexa D: corespondența figurilor este {randuri}, iar cele noi sunt {noi}")
    erori += [
        f"Anexa D: Figura {actual} este în {locul_figurii.get(actual)}, nu în {locul}"
        for actual, _, locul in randuri
        if locul_figurii.get(actual) != locul
    ]
    return erori


def texte_cu_figuri():
    """Calea fișierului → textul în care se caută trimiterile la figuri."""
    texte = {"lucrarea": TEXTUL}
    for tipar in (
        "*.html",
        "README.md",
        "ipoteze/*.md",
        "scripturi/*.py",
        "assets/site.js",
        "date/ATRIBUIRE_SI_SURSE.md",
    ):
        for fisier in RADACINA.glob(tipar):
            texte[str(fisier.relative_to(RADACINA))] = text_de_controlat(fisier)
    return texte


def numerotarea_veche(fisier, text):
    """Un număr vechi („Figura M2”, „Figura 2A”) este admis numai în erată."""
    return [
        f"{fisier}: numerotare veche, „{figura}”"
        for figura in re.findall(r"\bFig(?:ura|urile|\.) (?:[MGC]\d|\d+[AB])\b", text)
    ]


def trimiteri_la_figuri(fisier, text, figuri):
    """Verifică numărul fiecărei figuri citate: există și corespunde imaginii, legendei și locului.

    Un număr rămas dintr-o versiune anterioară poate exista, dar aparține altei figuri.
    """
    numarul_imaginii = {cale.split("/")[-1]: numar for numar, _, cale, _ in figuri}
    legenda_figurii = {numar: legenda for numar, legenda, _, _ in figuri}
    locul_figurii = {numar: locul for numar, _, _, locul in figuri}
    verificate = []
    for numar in re.findall(r"\bFig(?:ura|\.) (\d+)\b", text):
        exista = numar in locul_figurii
        verificate.append(None if exista else f"{fisier}: Figura {numar} nu există")

    perechi = []
    for tipar in FIGURA_APOI_IMAGINEA:
        perechi += re.findall(tipar, text)
    perechi += [(numar, imagine) for imagine, numar in re.findall(IMAGINEA_APOI_FIGURA, text)]
    for numar, imagine in perechi:
        eroare = None
        corect = numarul_imaginii.get(imagine)
        if corect != numar:
            eroare = f"{fisier}: {imagine} este numită Figura {numar}; în lucrare, {corect}"
        verificate.append(eroare)

    for numar, legenda in re.findall(
        r'Figura (\d+)(?:</strong>)? — ([^<"\]\n]{12,}?)(?=\.?[<"\]\n])', text
    ):
        eroare = None
        inceput = legenda.rstrip(".").replace("&nbsp;", " ")
        # În afara lucrării, legenda poate fi scurtată la sfârșit.
        if numar in legenda_figurii and not (
            legenda_figurii[numar].replace("`", "").startswith(inceput)
        ):
            eroare = f"{fisier}: legenda Figurii {numar} este „{legenda[:60]}”"
        verificate.append(eroare)

    for locul, numar in re.findall(r"(?:capitolul|Anexa) ((?:[AE]\.)?\d+), Figura (\d+)", text):
        eroare = None
        corect = locul_figurii.get(numar)
        if corect != locul:
            eroare = f"{fisier}: Figura {numar} este în {corect}, nu în {locul}"
        verificate.append(eroare)
    return verificate


def figurile_din_cuprins(texte, locul_figurii):
    """Verifică „(Fig. N)” din cuprinsul primei pagini și din butoane, după capitolul liniei."""
    adrese = cod.valoare(RADACINA / "scripturi/genereaza_site.py", "TINTE")
    capitolul_adresei = {adresa: capitol for capitol, adresa in adrese.items() if capitol.isdigit()}
    verificate = []
    for pagina in ("index.html", *PAGINILE_IPOTEZELOR):
        for adresa, enumerare in re.findall(
            r'href="([\w.]*#[\w-]+)"><span class="(?:tl-code|jp-num)">.*?\(Fig\. ([^)]+)\)',
            texte[pagina],
        ):
            numere = re.findall(r"\d+", enumerare)
            locul = locul_figurii.get(numere[0])
            capitol = capitolul_adresei.get(pagina + adresa if adresa[0] == "#" else adresa)
            if adresa == "anexe.html#anexele-a-e":
                # Un singur rând pentru cele două anexe: o figură din A, apoi una din E.
                anexe = [locul_figurii.get(numar, "")[:1] for numar in numere]
                capitol = locul if anexe == ["A", "E"] else None
            eroare = None
            if locul != capitol or any(numar not in locul_figurii for numar in numere):
                eroare = f"{pagina}: {adresa}, capitolul {capitol}: Fig. {enumerare}"
            verificate.append(eroare)
    return verificate


def ordinea_planselor(texte):
    """Planșele se răsfoiesc în ordinea numerelor."""
    prima_pagina = texte["index.html"]
    ordini = (
        ("assets/site.js", re.findall(r'cap:"Figura (\d+)', texte["assets/site.js"])),
        (
            "index.html, planșe",
            re.findall(r'class="car-leg">.*?<strong>Figura (\d+)', prima_pagina),
        ),
        (
            "index.html, miniaturi",
            re.findall(r'class="car-mini" aria-label="Figura (\d+)', prima_pagina),
        ),
        # În README, numai primele două: celelalte urmează secțiunile ipotezelor.
        ("README.md", re.findall(r"(?m)^!\[Figura (\d+)", texte["README.md"])[:2]),
    )
    return [
        f"{unde}: ordinea planșelor este {numere}"
        for unde, numere in ordini
        if numere != sorted(numere, key=int)
    ]


@test("Figurile formează o singură serie, în ordinea apariției, cu același număr peste tot")
def numerele_figurilor():
    """Prinde un număr rămas din versiunile în care figura avea alt loc."""
    figuri = figurile_lucrarii()
    numere = [numar for numar, _, _, _ in figuri]
    seria = [str(numar) for numar in range(1, len(figuri) + 1)]
    locul_figurii = {numar: locul for numar, _, _, locul in figuri}
    erori = []
    if numere != seria:
        erori.append(f"ordinea din lucrare: {numere}")
    erori += corespondenta_figurilor(seria, locul_figurii)

    texte = texte_cu_figuri()
    trimiteri_verificate = 0
    for fisier, text in texte.items():
        text = fara_erata(fisier, text)
        verificate = trimiteri_la_figuri(fisier, text, figuri)
        trimiteri_verificate += len(verificate)
        erori += numerotarea_veche(fisier, text) + nereusite(verificate)
    verificate = figurile_din_cuprins(texte, locul_figurii)
    trimiteri_verificate += len(verificate)
    erori += nereusite(verificate)

    erori += ordinea_planselor(texte)
    if trimiteri_verificate < 150:
        erori.append(f"numai {trimiteri_verificate} trimiteri verificate")
    return erori


# Anexele A și E

# Trimiteri voite la secțiunea altei ipoteze: capitolul 18 trimite la anchetele incomplete.
TRIMITERI_LA_ALTA_IPOTEZA = {("X", "E.10")}


def sectiunile_din_titluri():
    """Perechile (secțiunea, ipotezele ei), în ordinea din lucrare.

    Este o listă, nu un dicționar, pentru ca un titlu dublat să rămână vizibil.
    """
    sectiuni = []
    for sectiune, obiectul in re.findall(r"(?m)^### ([AE]\.\d+) \(([^)]*)\)", TEXTUL):
        ipoteze = []
        if obiectul.startswith("Ipotez"):
            ipoteze = re.findall(r"\b[IVX]+\b", obiectul)
        sectiuni.append((sectiune, ipoteze))
    return sectiuni


def ordinea_sectiunilor(in_ordine):
    """Secțiunile fiecărei anexe sunt numerotate fără goluri și urmează ordinea ipotezelor."""
    erori = []
    for anexa in "AE":
        numere = []
        pozitii = []
        for sectiune, ipotezele in in_ordine:
            if sectiune[0] == anexa:
                numere.append(sectiune)
                # O secțiune comună stă la ultima dintre ipotezele ei.
                pozitii.append(max(map(IPOTEZE.index, ipotezele), default=-1))
        if numere != [f"{anexa}.{numar}" for numar in range(1, len(numere) + 1)]:
            erori.append(f"Anexa {anexa}: secțiunile sunt {numere}")
        if pozitii != sorted(pozitii):
            erori.append(f"Anexa {anexa} nu urmează ordinea ipotezelor: {pozitii}")
    return erori


def trimiterile_din_capitole(sectiuni):
    """O secțiune citată într-un capitol ține de ipoteza lui; un număr vechi ar duce la alta."""
    erori = []
    for ipoteza, capitolul in re.findall(
        r"(?ms)^## \d+\. Ipoteza ([IVX]+)\. .*?\n(.*?)(?=^#{1,2} )", TEXTUL
    ):
        erori += [
            f"Ipoteza {ipoteza}: trimite la {sectiune}, care ține de {sectiuni.get(sectiune)}"
            for sectiune in re.findall(TRIMITERE_LA_ANEXA, capitolul)
            if ipoteza not in sectiuni.get(sectiune, [])
            and (ipoteza, sectiune) not in TRIMITERI_LA_ALTA_IPOTEZA
        ]
    return erori


def trimiterile_din_fise(sectiuni):
    """Erorile și numărul trimiterilor la anexe din fișe; prima ține de ipoteza fișei."""
    ipoteza_fisei = ipoteza_fiecarei_fise()
    erori = []
    trimiteri = 0
    for fisier in sorted((RADACINA / "ipoteze").glob("*.md")):
        fisa = fisier.name[:7]
        citate = re.findall(TRIMITERE_LA_ANEXA, fisier.read_text(encoding="utf8"))
        trimiteri += len(citate)
        erori += [f"{fisa}: Anexa {anexa} nu există" for anexa in set(citate) - set(sectiuni)]
        if fisa in ipoteza_fisei and citate:
            ipoteza = ipoteza_fisei[fisa]
            if ipoteza not in sectiuni.get(citate[0], []):
                erori.append(
                    f"{fisa} (Ipoteza {ipoteza}): prima trimitere este la {citate[0]}, "
                    f"care ține de {sectiuni.get(citate[0])}"
                )
    return erori, trimiteri


def anexele_de_pe_site(pagini, sectiuni):
    """Erorile și locurile secțiunilor pe site: {secțiunea: [(pagina, ancora)]}.

    Fiecare secțiune apare o singură dată, cu eticheta anexei ei: „metoda” pentru Anexa A și
    „dosar” pentru Anexa E.
    """
    erori = []
    locuri = {}
    for pagina, text in pagini.items():
        for clasa, eticheta, codul, sectiune in re.findall(
            r'<details class="annex (\w+)" id="(metoda|dosar)-([ae]\d+)"[^>]*>\s*'
            r"<summary>Anexa <!-- lucrare: ([AE]\.\d+) \|",
            text,
        ):
            ancora = f"{eticheta}-{codul}"
            locuri.setdefault(sectiune, []).append((pagina, ancora))
            if (
                clasa != eticheta
                or (eticheta == "metoda") != (sectiune[0] == "A")
                or sectiune.replace(".", "").lower() != codul
            ):
                erori.append(f"{pagina}: {ancora} are eticheta {clasa} și textul {sectiune}")
        # Istoricul și erata păstrează numerele vechi.
        actual = re.sub(r"(?s)<!-- lucrare: (?:ER|D) \|.*?<!-- /lucrare -->", "", text)
        citate = set(re.findall(r"Anex(?:a|ei) ([AE]\.\d+)\b", actual))
        erori += [f"{pagina}: Anexa {anexa} nu există" for anexa in citate - set(sectiuni)]
    for sectiune in sectiuni:
        aparitii = len(locuri.get(sectiune, []))
        if aparitii != 1:
            erori.append(f"{sectiune}: pe site apare de {aparitii} ori")
    return erori, locuri


def corespondenta_anexelor(sectiuni):
    """Erorile tabelului din Anexa D și corespondența lui: {secțiunea veche: [cele actuale]}."""
    textul = ERATA.split("### Corespondența anexelor")[1].split("\n### ")[0]
    actuale = {
        veche: re.findall(r"[AE]\.\d+", noile)
        for veche, noile in re.findall(r"(?m)^\| (A\.\d+) \| ([^|]+) \|", textul)
    }
    erori = []
    vechi = sorted(actuale, key=lambda sectiune: int(sectiune[2:]))
    if vechi != [f"A.{numar}" for numar in range(1, 15)]:
        erori.append(f"Anexa D: corespondența anexelor cuprinde {list(actuale)}")
    preluate = {sectiune for noile in actuale.values() for sectiune in noile}
    noi = set(sectiuni) - preluate
    anuntate = re.search(r"Secțiunile (.+?) sunt noi", textul)[1]
    if noi != set(re.findall(r"[AE]\.\d+", anuntate)):
        erori.append(f"Anexa D: secțiunile noi {sorted(noi)} nu sunt anunțate")
    return erori, actuale


def adresele_vechi_ale_anexelor(pagini, actuale, locuri):
    """Verifică dacă o adresă publicată cu numărul vechi duce la conținutul mutat."""
    verificate = []
    for pagina, text in pagini.items():
        for codul, alta_pagina, ancora in re.findall(
            r'<span id="anexa-(a\d+)" data-moved="([^"#]*)#([^"]+)"', text
        ):
            noile = actuale.get("A." + codul[1:])
            admise = []
            for sectiune in noile or []:
                admise += locuri.get(sectiune, [])
            destinatie = (alta_pagina or pagina, ancora)
            eroare = None
            if destinatie not in admise:
                eroare = f"{pagina}#anexa-{codul} duce la {'#'.join(destinatie)}, nu la {noile}"
            verificate.append(eroare)
    return verificate


def numarul_corecturilor():
    """Anexa D anunță atâtea corecturi câte rânduri au tabelele versiunilor 3.2–4.2."""
    anuntat = re.search(r"Cele (\d+) de corecturi introduse în versiunile 3\.2–4\.2", ERATA)
    corecturi = ERATA.split("### Corecturi introduse în v4.3")[0]
    corecturi = corecturi[corecturi.index("### Corecturi introduse în v3.2") :]
    corecturi = corecturi.split("\n## ")[0].split("\n### Coresp")[0]
    randuri = sum(rand.startswith("|") for rand in corecturi.split("\n"))
    tabele = len(re.findall(r"(?m)^\|[-:| ]+\|$", corecturi))
    numarate = randuri - 2 * tabele  # antetul și linia de sub el
    if not anuntat or int(anuntat[1]) != numarate:
        return [
            f"Anexa D anunță {anuntat and anuntat[1]} corecturi până la v4.2; "
            f"fișierul cuprinde {numarate}"
        ]
    return []


@test(
    "Anexele A și E: fiecare secțiune are un singur loc, în ordinea ipotezelor, iar trimiterile "
    "vechi duc la conținutul lor"
)
def sectiunile_anexelor():
    """Prinde o secțiune mutată sau renumerotată, citată încă după vechiul ei număr."""
    in_ordine = sectiunile_din_titluri()
    sectiuni = dict(in_ordine)
    pagini = {pagina.name: pagina.read_text(encoding="utf8") for pagina in RADACINA.glob("*.html")}

    erori = ordinea_sectiunilor(in_ordine) + trimiterile_din_capitole(sectiuni)
    erori_in_fise, trimiteri_din_fise = trimiterile_din_fise(sectiuni)
    erori_pe_site, locuri = anexele_de_pe_site(pagini, sectiuni)
    erori_in_anexa_d, actuale = corespondenta_anexelor(sectiuni)
    adrese_verificate = adresele_vechi_ale_anexelor(pagini, actuale, locuri)
    erori += erori_in_fise + erori_pe_site + erori_in_anexa_d + nereusite(adrese_verificate)
    erori += numarul_corecturilor()
    trimiteri_verificate = trimiteri_din_fise + len(adrese_verificate)
    if trimiteri_verificate <= 40:
        erori.append(f"numai {trimiteri_verificate} trimiteri verificate")
    return erori


# Capitolele


@test("Capitolele sunt în ordine")
def capitolele_in_ordine():
    """Prinde un capitol mutat fără să fie renumerotat și un număr folosit de două ori."""
    numere = numerele_capitolelor()
    return [] if numere == sorted(set(numere)) else [f"ordinea capitolelor: {numere}"]


@test("Numerotarea capitolelor nu are goluri", "publicare")
def capitolele_fara_goluri():
    """Un gol este admis cât timp se lucrează, nu și la publicare."""
    numere = numerele_capitolelor()
    if numere == list(range(1, len(numere) + 1)):
        return []
    lipsa = sorted(set(range(1, max(numere) + 1)) - set(numere))
    return [f"lipsesc capitolele {lipsa}"]
