"""Testele de publicare: metadatele, licența, versiunea engleză, PDF-urile și versiunile."""

import html
import json
import re
import subprocess
from fnmatch import fnmatchcase

import cod
import nume_protejate
import suprafete
from comun import (
    CALE_LUCRARE,
    ERATA,
    LUCRAREA,
    OPTIUNI,
    RADACINA,
    TEXTUL,
    citeste,
    git,
    test,
)
from rulari import NUME_GASITE

CALE_ENGLEZA = "working-paper/atlas-december-1989-short-en.md"
PDF_LUCRARE = CALE_LUCRARE.replace(".md", ".pdf")
PDF_ENGLEZA = CALE_ENGLEZA.replace(".md", ".pdf")


def citeste_text(cale):
    """Conținutul unui fișier din repository."""
    return (RADACINA / cale).read_text(encoding="utf8")


def prima_grupa(tipar, text):
    """Prima grupă a tiparului căutat în text; None dacă tiparul nu se găsește."""
    gasit = re.search(tipar, text)
    return gasit[1] if gasit else None


def versiunea_lucrarii():
    return re.search(r"\*\*Working Paper v([\d.]+)", LUCRAREA)[1]


def iesirea(*comanda):
    """Textul scris de un program extern."""
    return subprocess.run(comanda, capture_output=True, text=True).stdout


def text_pdf(cale, *optiuni):
    return iesirea("pdftotext", *optiuni, str(RADACINA / cale), "-")


def pagini_pdf(cale):
    """Numărul de pagini al unui PDF, ca text."""
    return re.search(r"Pages: +(\d+)", iesirea("pdfinfo", str(RADACINA / cale)))[1]


# README și .zenodo.json


def fara_marcaje(text):
    """Textul fără marcajele Markdown și HTML, cu un singur spațiu între cuvinte."""
    text = re.sub(r"[*`_]|<[^>]+>|^> ?", "", html.unescape(text), flags=re.M)
    return re.sub(r"\s+", " ", text).strip()


def titlul_si_sinteza(readme, zenodo):
    """Un titlu sau un paragraf al sintezei schimbat în lucrare, dar nu și în prezentările ei.

    README redă numai primele două paragrafe ale sintezei și ultimul.
    """
    titlu = LUCRAREA.split("\n", 1)[0][2:]
    erori = [
        f"{nume}: titlul nu este cel al lucrării"
        for nume, titlu_redat in (
            ("README", readme.split("\n", 1)[0]),
            (".zenodo.json", zenodo["title"]),
        )
        if titlu not in titlu_redat
    ]

    sinteza = re.search(r"> \*\*SINTEZA STUDIULUI:\*\*.*?(?=\n\n)", LUCRAREA, re.S)[0]
    paragrafe = [
        fara_marcaje(paragraf).replace("SINTEZA STUDIULUI: ", "")
        for paragraf in sinteza.split("\n>\n")
    ]
    descriere = fara_marcaje(zenodo["description"])
    erori += [f".zenodo.json: lipsește „{p[:70]}”" for p in paragrafe if p not in descriere]
    text_readme = fara_marcaje(readme)
    redate = (paragrafe[0], paragrafe[1], paragrafe[-1])
    return erori + [f"README: lipsește „{p[:70]}”" for p in redate if p not in text_readme]


def corecturi_in_erata():
    """Versiunea → numărul corecturilor din tabelele ei."""
    corecturi = {}
    for sectiune in re.finditer(
        r"^### Corecturi introduse în v([\d.]+)\n(.*?)(?=^### |\Z)", ERATA, re.M | re.S
    ):
        randuri = sum(rand.startswith("|") for rand in sectiune[2].split("\n"))
        tabele = len(re.findall(r"^\|[-:| ]+\|$", sectiune[2], re.M))
        # fiecare tabel are și un rând cu titlurile coloanelor, și unul cu linii
        corecturi[sectiune[1]] = randuri - 2 * tabele
    return corecturi


def corecturi_in_readme(readme):
    """Versiunea → numărul corecturilor anunțat în README, cu cifre sau în litere."""
    in_litere = {"una": 1, "două": 2}
    enumerare = readme[readme.index("Erata enumeră") :].split("\n")[0]
    perechi = re.findall(r"(\d+|una|două) (?:introduse )?în v([\d.]+\d)", enumerare)
    return {versiune: in_litere.get(numar) or int(numar) for numar, versiune in perechi}


def anexele_din_readme(readme):
    """O anexă a lucrării care lipsește din lista anexelor din README sau are acolo alt titlu."""
    erori = []
    for titlu in re.findall(r"(?m)^## (Anexa [A-Z] — [^:(\n]+)", LUCRAREA):
        if f"- **{titlu.strip()}" not in readme:
            erori.append(f"README nu enumeră „{titlu.strip()}”")
    return erori


def numarul_corecturilor(readme, anexe):
    """O corectură adăugată în erată fără ca numerele din README și de pe site să fie schimbate."""
    in_erata = corecturi_in_erata()
    in_readme = corecturi_in_readme(readme)
    erori = []
    if in_erata != in_readme:
        erori.append(f"README: corecturi {in_readme}, în erată {in_erata}")
    total = sum(in_erata.values())
    pe_site = set(re.findall(r'data-count="errata">(\d+)<', anexe))
    total_readme = re.findall(r"enumeră cele (\d+) (?:de )?corecturi", readme)
    if total_readme != [str(total)] or pe_site != {str(total)}:
        erori.append(
            f"totalul corecturilor: README {total_readme}, "
            f"anexe.html {sorted(pe_site)}, în erată {total}"
        )
    return erori


def tabelele_din_anexe(anexe):
    """Un număr de abrevieri depășit sau un tabel de corecturi pe care pagina nu îl numără."""
    erori = []
    tabel = anexe[anexe.index('<tbody id="abbr-tbody"') :].split("</tbody>")[0]
    abrevieri = tabel.count("<tr>")
    anuntate = set(re.findall(r'data-count="abbr">(\d+)<', anexe))
    if anuntate != {str(abrevieri)}:
        erori.append(f"anexe.html anunță {sorted(anuntate)} abrevieri; tabelul are {abrevieri}")
    return erori + [
        f"anexe.html: tabelul {identificator} nu intră în numărătoare"
        for identificator in re.findall(r'<tbody id="(errata\d*-tbody)"', anexe)
        if f"#{identificator} tr" not in anexe
    ]


def capitolele_ipotezelor(text, coloana):
    """Ipoteza → capitolele ei, din coloana indicată a primului tabel în care apare ipoteza."""
    capitole = {}
    for rand in text.split("\n"):
        celule = [celula.strip() for celula in rand.split("|")[1:-1]]
        if len(celule) <= coloana:
            continue
        ipoteza = re.fullmatch(r"\*\*([IVX]+(?:\.[ab])?)\*\*", celule[0])
        if ipoteza:
            capitole.setdefault(ipoteza[1], celule[coloana])
    return capitole


def capitolele_din_readme(readme):
    """Un capitol renumerotat în lucrare, dar nu și în tabelul ipotezelor din README."""
    in_lucrare = capitolele_ipotezelor(LUCRAREA, 4)
    in_readme = capitolele_ipotezelor(readme, 3)
    return [
        f"README, Ipoteza {ipoteza}: capitolul {in_readme.get(ipoteza)}, în lucrare {capitol}"
        for ipoteza, capitol in in_lucrare.items()
        if capitol != in_readme.get(ipoteza)
    ]


@test("README și .zenodo.json redau titlul, sinteza și capitolele din lucrare")
def readme_si_zenodo():
    readme = citeste_text("README.md")
    anexe = citeste_text("anexe.html")
    return (
        titlul_si_sinteza(readme, json.loads(citeste_text(".zenodo.json")))
        + numarul_corecturilor(readme, anexe)
        + anexele_din_readme(readme)
        + tabelele_din_anexe(anexe)
        + capitolele_din_readme(readme)
    )


# Licența, citarea și regulile de contribuție


def fisierele_versiunii():
    """Fișierele urmărite de git.

    În cârligele git și în arhive nu există .git: directorul conține exact fișierele versiunii.
    """
    if (RADACINA / ".git").exists():
        urmarite = git("-c", "core.quotePath=false", "ls-files").stdout.split("\n")
        return [cale for cale in urmarite if cale]
    toate = [p.relative_to(RADACINA).as_posix() for p in RADACINA.rglob("*") if p.is_file()]
    return [
        cale for cale in toate if not cale.startswith("texte_externe") and "__pycache__" not in cale
    ]


def se_aplica(tipar, cale):
    """Spune dacă un tipar din LICENSE („figuri/”, „*.html”) cuprinde fișierul."""
    if tipar.endswith("/"):
        return cale.startswith(tipar)
    # pentru fnmatch, „*” cuprinde și „/”; „*.html” privește însă numai paginile din rădăcină
    return fnmatchcase(cale, tipar) and cale.count("/") == tipar.count("/")


def se_aplica_unul(tipare, cale):
    return any(se_aplica(tipar, cale) for tipar in tipare)


def licenta_fisierelor(categorii):
    """Un fișier fără licență sau cu două licențe; un tipar rămas după ștergerea fișierelor lui."""
    fisiere = fisierele_versiunii()
    erori = []
    for cale in fisiere:
        ale_fisierului = [
            categorie for categorie, tipare in categorii.items() if se_aplica_unul(tipare, cale)
        ]
        if not ale_fisierului:
            erori.append(f"LICENSE: {cale} nu intră în nicio categorie")
        elif len(ale_fisierului) > 1:
            erori.append(f"LICENSE: {cale} apare în categoriile {ale_fisierului}")
    for tipare in categorii.values():
        for tipar in tipare:
            if not any(se_aplica(tipar, cale) for cale in fisiere):
                erori.append(f"LICENSE: „{tipar}” nu corespunde niciunui fișier")
    return erori


def valori_citare(citare, camp):
    """Valorile unui câmp din CITATION.cff: ale depozitului și ale lucrării recomandate."""
    valori = re.findall(rf"(?m)^ *{camp}: ([^#\n]+)", citare)
    return [valoare.strip().strip('"') for valoare in valori]


def citarea(versiune):
    """Un titlu, un DOI, o versiune sau o dată din CITATION.cff rămase de la altă versiune."""
    citare = citeste_text("CITATION.cff")
    zenodo = json.loads(citeste_text(".zenodo.json"))
    titlu = re.sub(r" \(Working Paper v[\d.]+\)$", "", zenodo["title"])
    doi = re.search(r"Concept DOI: `([^`]+)`", LUCRAREA)[1]
    erori = []
    for camp, valoare in (("title", titlu), ("doi", doi)):
        gasite = valori_citare(citare, camp)
        if set(gasite) != {valoare}:
            erori.append(f"CITATION.cff: {camp} este {gasite}")

    versiuni, numere = valori_citare(citare, "version"), valori_citare(citare, "number")
    if versiuni != ["v" + versiune] or numere != [f"Working Paper v{versiune}"]:
        erori.append(f"CITATION.cff: versiunea {versiuni}, {numere}; în lucrare v{versiune}")

    data = zenodo["publication_date"]
    date_citare = valori_citare(citare, "date-released")
    an, luna = valori_citare(citare, "year")[0], valori_citare(citare, "month")[0].zfill(2)
    if date_citare != [data] or [an, luna] != data.split("-")[:2]:
        erori.append(f"CITATION.cff: data {date_citare}, în .zenodo.json {data}")
    return erori


def regulile_de_contributie():
    """Un fișier sau o opțiune a testelor numite în CONTRIBUTING.md, dar care nu mai există."""
    reguli = citeste_text("CONTRIBUTING.md")
    numite = set(re.findall(r"\b((?:working-paper|scripturi|teste)/[\w./-]+\.\w+)", reguli))
    legate = set(re.findall(r"\]\((?!http)([^)]+)\)", reguli))
    erori = [
        f"CONTRIBUTING.md: {cale} nu există"
        for cale in numite | legate
        if not (RADACINA / cale).exists()
    ]
    comanda = re.findall(r"(?m)^ +python3 -B teste/ruleaza\.py(.*)$", reguli)[0]
    optiuni_existente = cod.explicatie(RADACINA / "teste/ruleaza.py").split()
    return erori + [
        f"CONTRIBUTING.md: opțiunea {optiune} nu există"
        for optiune in comanda.split()
        if optiune not in optiuni_existente
    ]


@test(
    "Fiecare fișier are o singură licență, "
    "iar citarea și regulile de contribuție corespund lucrării"
)
def licenta_si_citarea():
    licenta = citeste_text("LICENSE")
    categorii = {
        gasit[1]: re.findall(r"`([^`]+)`", gasit[2])
        for gasit in re.finditer(r"(?ms)^(\d)\. [^\n]+\n.*?^   Se aplică: (.*?)\n\n", licenta)
    }
    if sorted(categorii) != ["1", "2", "3", "4"]:
        return [f"LICENSE: categorii găsite {sorted(categorii)}"]
    versiune = versiunea_lucrarii()
    erori = licenta_fisierelor(categorii) + citarea(versiune)
    versiuni_licenta = set(re.findall(r"Working Paper v([\d.]*\d)", licenta))
    if versiuni_licenta != {versiune}:
        erori.append(f"LICENSE: versiunile {versiuni_licenta}, în lucrare v{versiune}")
    return erori + regulile_de_contributie()


# Autorul


def semnaturile(autor):
    """Un document care nu este semnat cu numele din lucrare."""
    erori = []
    for cale, semnatura in (
        (CALE_ENGLEZA, f"**Author:** {autor}\n"),
        ("README.md", f"**Autor:** {autor}  \n"),
        ("LICENSE", f"„{autor}, "),
        ("LICENSE", f"Copyright (c) 2026 {autor} "),
    ):
        if semnatura not in citeste_text(cale):
            erori.append(f"{cale} nu conține „{semnatura.strip()}”")
    return erori


def paginile_nesemnate(prenume, nume):
    """O pagină a site-ului care numește autorul, în text sau în metadate.

    Paginile, inclusiv cea engleză, poartă numele proiectului (hotărârea autorului); lucrarea și
    PDF-urile sunt semnate.
    """
    erori = []
    for pagina in sorted([*RADACINA.glob("*.html"), *RADACINA.glob("en/*.html")]):
        continut = pagina.read_text(encoding="utf8")
        cale = pagina.relative_to(RADACINA)
        if re.search(rf"{prenume}\s+{nume}|{nume},\s+{prenume}", continut):
            erori.append(f"{cale}: pagina conține numele autorului")
        in_romana = pagina.parent == RADACINA
        proiect = "Decembrie 1989 · Open Data" if in_romana else "December 1989 · Open Data"
        autori = re.findall(r'<meta name="author" content="([^"]*)"', continut)
        if autori != [proiect]:
            erori.append(f"{cale}: autorul din metadate este {autori}")
    return erori


def autorul_din_metadate(prenume, nume):
    """Alt autor, sau altă scriere a numelui, în metadatele arhivei și în citarea recomandată."""
    erori = []
    zenodo = [autor["name"] for autor in json.loads(citeste_text(".zenodo.json"))["creators"]]
    if zenodo != [f"{nume}, {prenume}"]:
        erori.append(f".zenodo.json: {zenodo}")
    citare = re.findall(r"family-names: (\S+)\n +given-names: (\S+)", citeste_text("CITATION.cff"))
    if citare != [(nume, prenume)] * 2:
        erori.append(f"CITATION.cff: {citare}")
    return erori


def prezentarea_autorului(autor):
    """O prezentare a autorului mutată din antetul documentului sau al paginii."""
    erori = []
    for cale, antet in (
        (CALE_LUCRARE, f"**Autor:** {autor}  \n**Despre autor:** {autor} "),
        (CALE_ENGLEZA, f"**Author:** {autor}\n\n**About the author:** {autor} "),
    ):
        if antet not in citeste_text(cale):
            erori.append(f"{cale}: prezentarea autorului nu urmează după numele lui")
    antet_englez = citeste_text("en/index.html").split("</header>")[0]
    if "<p>The author has worked " not in antet_englez:
        erori.append("en/index.html: prezentarea autorului nu se află în antetul paginii")
    antet_acasa = citeste_text("index.html").split('id="planse"')[0]
    if not re.search(r'<p class="hero-autor"><!-- [^>]*-->\s*Autorul ', antet_acasa):
        erori.append("index.html: prezentarea autorului nu se află în antetul paginii")
    return erori


@test(
    "Autorul este același în lucrare, în engleză, în metadate și în licență, "
    "iar paginile site-ului nu îl numesc"
)
def autorul():
    antet = re.search(r"(?m)^\*\*Autor:\*\* (\S+) (\S+) *$", LUCRAREA)
    if not antet:
        return ["antetul lucrării nu numește autorul"]
    prenume, nume = antet.groups()
    autor = f"{prenume} {nume}"
    return (
        semnaturile(autor)
        + paginile_nesemnate(prenume, nume)
        + autorul_din_metadate(prenume, nume)
        + prezentarea_autorului(autor)
    )


# Persoanele protejate și lucrările citate


@test("Niciun nume al persoanelor protejate nu apare în fișierele publice")
def persoanele_protejate():
    lista = nume_protejate.lista()
    if lista == []:
        return ["lista locală handoff-v3.3/nume-protejate.txt este goală; nu s-a căutat nimic"]
    if lista is not None:
        return NUME_GASITE
    if "--fara-lista-nume" in OPTIUNI:
        return None
    return [
        "lipsește lista locală handoff-v3.3/nume-protejate.txt; "
        "pe GitHub se folosește --fara-lista-nume"
    ]


@test("Pagina unei lucrări citate nu duce la altă sursă")
def pagina_lucrarii_citate():
    # „Marin 2010, p. 12” și „Marin (2010, p. 12)”: numărul paginii este al lucrării numite;
    # numai Bălan 2011 face parte din corpus
    erori = []
    for pagina in RADACINA.glob("*.html"):
        trimiteri = re.findall(
            r"([A-ZĂÂÎȘȚ][\w-]*[a-zăâîșț]) \(?((?:19|20)\d\d), "
            r'<a class="src-ref" href="([^"]+)"[^>]*>(p\. [^<]*)',
            pagina.read_text(encoding="utf8"),
        )
        for autor, an, adresa, pagini in trimiteri:
            din_corpus = (autor, an) == ("Bălan", "2011")
            if not din_corpus and not adresa.startswith("anexe.html#"):
                erori.append(f"{pagina.name}: „{autor} {an}, {pagini}” duce la {adresa}")
    return erori


# Versiunea engleză

VERDICTE_EN = {
    "Asociere robustă": "Robust association",
    "Exploratorie": "Exploratory",
    "Mecanism plauzibil": "Plausible mechanism",
    "Susținută": "Supported",
    "Descriptivă": "Descriptive",
}

# Condiția din verdictul românesc → formularea care trebuie să apară în cel englez.
CONDITII_EN = {
    "nu este confirmată pe date independente": "not confirmed on independent data",
    "liste de garnizoane stabilite de autor": "list drawn up by the author",
    "nu arată cauza": "does not show the cause",
    "recunoscute de codificatori": "recognised by the coders",
    "Turda rămâne": "Turda case remains",
    "semnalelor radar": "radar signals",
    "direcția incertă": "direction uncertain",
    "stenogramă refăcută": "reconstructed transcript",
    "vol. XII": "vol. XII",
    "cel puțin cinci": "at least five",
    "în limitele corpusului": "within the limits of the corpus",
    "testul inferențial retras": "inferential test was withdrawn",
    "nu dovedește absența atacatorilor": "does not prove the absence of attackers",
}

# Formulările la care textul englez a renunțat și motivul.
RETRASE_EN = [
    (
        r"(?<!\bnot )\bindependent (?:human )?coders\b",
        "codificatorii sunt separați, nu independenți",
    ),
    (
        r"(?<!not )(?<!cannot )\bproves? that\b|\b(?:proved|proven) that\b",
        "un verdict nu este o dovadă",
    ),
    (
        r"(?<!not )\bblind coding\b(?!.{0,60}\bnot\b)",
        "procedeul se numește „coding of masked texts”",
    ),
    (r"\bunmasks?\b|\breveals? the truth\b|\bgroundbreaking\b", "registru academic"),
]

MODEL_EN = r"\b(?:Claude (?:Opus|Fable|Sonnet|Haiku) \d+\.\d+|Gemini \d+ [A-Z][a-z]+)"

# Numerele care nu sunt cifre ale studiului: modele, adrese, coduri, trimiteri, enumerări, versiuni.
FARA_CIFRE_EN = (
    MODEL_EN + r"|\]\([^)]*\)|`[^`]*`|^#+ [\d.]+|\((?:Figure|Section)s? [\d.]+\)"
    r"|\b(?:Figure|Section|Sections) \d+(?:\.\d+)?(?: and \d+)?|\b[A-Z]\d\b|^\d+\. |\[\d\]"
    r"|\b[Vv]ersion \d+\.\d+"
)

# Coloanele tabelului ipotezelor, același în ambele limbi.
COLOANA_VERDICT = 3
COLOANA_CAPITOL = 4


def modele_nenumite(rand):
    """Un model de limbaj numit în engleză, dar nu și în original."""
    return [
        f"modelul „{model}” nu este numit în lucrare: „{rand.strip()[:90]}”"
        for model in re.findall(MODEL_EN, rand)
        if model not in LUCRAREA
    ]


def cifre_straine(rand, cifrele_lucrarii):
    """O cifră din textul englez care nu se află în lucrare; cele de o singură cifră nu se caută."""
    erori = []
    for cifra in re.findall(r"(?<![\w.])\d(?:[\d,.]*\d)?", re.sub(FARA_CIFRE_EN, "", rand)):
        in_romana = cifra.translate(str.maketrans(",.", ".,"))
        if len(cifra) > 1 and in_romana not in cifrele_lucrarii:
            erori.append(f"cifra {cifra} nu se află în lucrare: „{rand.strip()[:90]}”")
    return erori


def tabelul_ipotezelor(text):
    """Ipoteza → celulele rândului ei."""
    tabel = {}
    for rand in re.finditer(r"^\| \*\*([IVX]+)\*\* \|.*$", text, re.M):
        tabel[rand[1]] = [celula.strip() for celula in rand[0].strip("|").split("|")]
    return tabel


def ipoteza_in_engleza(ipoteza, romana, engleza):
    """Un verdict tradus cu altă treaptă a scării, fără o condiție a lui sau cu alt capitol."""
    erori = []
    verdict, verdict_en = romana[COLOANA_VERDICT], engleza[COLOANA_VERDICT]
    asteptate = [en for ro, en in VERDICTE_EN.items() if verdict.startswith(ro)]
    if not asteptate or not verdict_en.startswith(asteptate[0]):
        erori.append(
            f"Ipoteza {ipoteza}: „{verdict[:50]}” în lucrare, „{verdict_en[:50]}” în engleză"
        )
    erori += [
        f"Ipoteza {ipoteza}: condiția „{conditie}” lipsește din verdictul englez"
        for conditie, traducere in CONDITII_EN.items()
        if conditie in verdict and traducere not in verdict_en
    ]
    capitol, capitol_en = romana[COLOANA_CAPITOL], engleza[COLOANA_CAPITOL]
    if capitol != capitol_en:
        erori.append(f"Ipoteza {ipoteza}: capitolul {capitol_en} în engleză, {capitol} în lucrare")
    return erori


def ipotezele_in_engleza(text):
    """Diferențele dintre tabelul ipotezelor din capitolul 1 și cel din textul englez."""
    capitolul_1 = LUCRAREA[LUCRAREA.index("\n## 1. ") : LUCRAREA.index("\n## 2. ")]
    romana, engleza = tabelul_ipotezelor(capitolul_1), tabelul_ipotezelor(text)
    erori = []
    if list(romana) != list(engleza) or len(romana) != 10:
        erori.append(f"ipotezele: {list(romana)} în lucrare, {list(engleza)} în engleză")
    # O condiție absentă din toate verdictele nu ar mai fi căutată în textul englez.
    verdicte = "\n".join(celule[COLOANA_VERDICT] for celule in romana.values())
    erori += [
        f"CONDITII_EN: „{conditie}” nu se află în niciun verdict din capitolul 1"
        for conditie in CONDITII_EN
        if conditie not in verdicte
    ]
    for ipoteza in romana.keys() & engleza.keys():
        erori += ipoteza_in_engleza(ipoteza, romana[ipoteza], engleza[ipoteza])
    return erori


def versiunea_de_baza(engleza):
    """Un text englez rămas la o versiune anterioară a lucrării."""
    tipar = r"Working Paper v([\d.]+\d)"
    in_lucrare, in_engleza = re.search(tipar, LUCRAREA)[1], re.search(tipar, engleza)[1]
    if in_lucrare == in_engleza:
        return []
    return [f"versiunea de bază este v{in_engleza}, lucrarea este v{in_lucrare}"]


def fara_formatare(text):
    """Textul fără marcajele * și `, cu un singur spațiu între cuvinte."""
    return re.sub(r"\s+", " ", re.sub(r"[*`]", "", text))


def citatele_originale(engleza):
    """Un citat românesc din notele textului englez care nu se află în lucrare sau în surse."""
    cai = [*(RADACINA / "texte").glob("*.txt"), *(RADACINA / "texte_mascate").rglob("*")]
    texte = [fara_formatare(cale.read_text(encoding="utf8")) for cale in cai if cale.is_file()]
    surse = fara_formatare(LUCRAREA) + " ".join(texte)
    note = engleza.split("\n## Notes")[1].split("\n## ")[0]
    return [
        f"originalul „{citat[:70]}” nu se află în lucrare sau în surse"
        for citat in re.findall(r"„([^”]+)”", note)
        if fara_formatare(citat).rstrip(".") not in surse
    ]


def bibliografia_engleza(engleza):
    """O lucrare adăugată numai în bibliografia textului englez."""
    bibliografie = engleza.split("\n## References")[1]
    return [
        f"lucrarea {adresa} nu se află în bibliografia română"
        for adresa in re.findall(r"\]\((https?://[^)\s]+)\)", bibliografie)
        if adresa not in LUCRAREA
    ]


def formulari_retrase_en(text):
    """O formulare la care s-a renunțat, revenită în textul englez."""
    return [
        f"{motiv}: „{gasit[0]}”"
        for tipar, motiv in RETRASE_EN
        for gasit in re.finditer(tipar, text)
    ]


def legatura_cu_originalul(engleza):
    """Un număr de pagini diferit de cel de pe site; lipsa linkului către versiunea engleză."""
    acasa = citeste_text("index.html")
    in_engleza = prima_grupa(r"of (\d+) pages, remains the reference", engleza)
    pe_site = prima_grupa(r"PDF, (\d+) p", acasa)
    erori = []
    if in_engleza is None or in_engleza != pe_site:
        erori.append(
            f"versiunea română are {pe_site} pagini pe site, {in_engleza} în textul englez"
        )
    if 'href="en/index.html"' not in acasa:
        erori.append("index.html nu are link către versiunea engleză")
    return erori


@test("Versiunea engleză are cifrele, verdictele, citatele și sursele lucrării")
def versiunea_engleza():
    engleza = citeste_text(CALE_ENGLEZA)
    text = engleza.split("\n## Notes")[0]
    cifrele_lucrarii = set(re.findall(r"\d[\d.,]*\d|\d", LUCRAREA + ERATA))
    erori = []
    for rand in text.split("\n"):
        erori += modele_nenumite(rand) + cifre_straine(rand, cifrele_lucrarii)
    return (
        erori
        + ipotezele_in_engleza(text)
        + versiunea_de_baza(engleza)
        + citatele_originale(engleza)
        + bibliografia_engleza(engleza)
        + formulari_retrase_en(text)
        + legatura_cu_originalul(engleza)
    )


# PDF-urile


@test("Prima pagină a fiecărui PDF numește autorul", "publicare")
def autorul_pe_prima_pagina():
    autor = re.search(r"(?m)^\*\*Autor:\*\* (.+?) *$", LUCRAREA)[1]
    return [
        f"{cale}: prima pagină nu conține „{autor}”"
        for cale in (PDF_LUCRARE, PDF_ENGLEZA)
        if autor not in text_pdf(cale, "-l", "1")
    ]


@test("PDF-ul conține textul actual al lucrării", "publicare")
def textul_pdf():
    gasite = sorted(p.name for p in (RADACINA / "working-paper").glob("*.pdf"))
    asteptate = sorted((RADACINA / cale).name for cale in (PDF_LUCRARE, PDF_ENGLEZA))
    if gasite != asteptate:
        return [f"fișierele PDF din working-paper/ sunt {gasite}, nu {asteptate}"]
    textul_curent = suprafete.suprafete()[0]
    total, lipsa = suprafete.pdf(textul_curent, (RADACINA / PDF_LUCRARE).read_bytes())
    if not lipsa:
        return []
    return [f"{len(lipsa)} din {total} fraze lipsesc din PDF:"] + lipsa


def numai_litere_si_cifre(text):
    """Textul redus la litere și cifre: în PDF, spațiile și despărțirea în silabe sunt altele."""
    return re.sub(r"[^a-z0-9]", "", re.sub(r"<[^>]+>", "", text).lower())


@test("PDF-ul englez conține textul actual", "publicare")
def textul_pdf_englez():
    # numărul paginii, aflat înaintea sfârșitului de pagină, ar întrerupe frazele
    fara_numere = re.sub(r"\n\s*\d+\s*\n?\f", "\n", text_pdf(PDF_ENGLEZA, "-layout"))
    tiparit = numai_litere_si_cifre(fara_numere)

    continut = citeste_text("en/index.html").split("<main>")[1]
    fraze = []
    for paragraf in re.findall(r"<(?:p|li|h[23])\b[^>]*>(.*?)</(?:p|li|h[23])>", continut):
        fraze += re.split(r"(?<=[.!?”]) (?=[A-Z])", re.sub(r"<[^>]+>", "", paragraf))
    fraze = [fraza for fraza in fraze if len(fraza) > 30]
    lipsa = [fraza for fraza in fraze if numai_litere_si_cifre(html.unescape(fraza)) not in tiparit]
    if not lipsa:
        return []
    return [f"{len(lipsa)} din {len(fraze)} fraze lipsesc din PDF-ul englez:"] + lipsa


def linkuri_pdf_englez(nume, continut, pagini):
    """Un link lipsă la PDF-ul englez sau un număr de pagini depășit.

    Linkul se află în subsolul fiecărei pagini, iar pe Acasă și în antet.
    """
    anuntate = re.findall(
        r'<a [^>]*href="working-paper/atlas-december-1989-short-en\.pdf"[^>]*>'
        r"English PDF \((\d+) p\.\)</a>",
        continut,
    )
    asteptate = 2 if nume == "index.html" else 1
    erori = []
    if len(anuntate) != asteptate:
        erori.append(f"{nume}: {len(anuntate)} linkuri directe la PDF-ul englez, nu {asteptate}")
    return erori + [
        f"{nume}: {numar} pagini, PDF-ul englez are {pagini}"
        for numar in anuntate
        if numar != pagini
    ]


@test("Fiecare pagină duce direct la PDF-ul englez, cu numărul lui de pagini", "publicare")
def linkurile_la_pdf_englez():
    pagini = pagini_pdf(PDF_ENGLEZA)
    site = {p.name: p.read_text(encoding="utf8") for p in RADACINA.glob("*.html")}
    erori = []

    # controlul însuși este încercat pe o pagină stricată: fără link, apoi cu alt număr de pagini
    fara_link = site["ghid.html"].replace("English PDF (", "PDF (")
    numar_gresit = site["ghid.html"].replace("English PDF (", "English PDF (9")
    prinde_lipsa = linkuri_pdf_englez("ghid.html", fara_link, pagini)
    prinde_numarul = linkuri_pdf_englez("ghid.html", numar_gresit, pagini)
    if not (prinde_lipsa and prinde_numarul):
        erori.append("controlul nu semnalează un link lipsă sau un număr greșit")

    for nume, continut in site.items():
        erori += linkuri_pdf_englez(nume, continut, pagini)
    return erori


def etichetele_din_linkuri(xml):
    """Un text citat legat de eticheta altei versiuni."""
    versiune = re.search(r"Working Paper v([\d.]+\d)", LUCRAREA)[1]
    etichete = set(re.findall(r"/atlas-decembrie-1989/blob/(v[\d.]+\d)/", xml))
    return [
        f"link către eticheta {eticheta}, lucrarea este v{versiune}"
        for eticheta in sorted(etichete)
        if eticheta != "v" + versiune
    ]


def adresele_din_bibliografie():
    """(autor, an) → adresele lucrărilor lui din acel an, fără partea de după „#”."""
    adrese = {}
    bibliografie = LUCRAREA.split("\n## Anexa H — Bibliografie\n")[1].split("\n## ")[0]
    for rand in bibliografie.split("\n"):
        if not rand.startswith("- "):
            continue
        autori = re.findall(r"[A-ZĂÂÎȘȚ][\w-]*[a-zăâîșț]", rand[2:].split("*")[0])
        ani = re.findall(r"\b(?:19|20)\d\d\b", rand.split("](")[0])
        linkuri = re.findall(r"\]\((https?://[^)\s]+)\)", rand)
        for autor in autori:
            for an in ani:
                ale_autorului = adrese.setdefault((autor, an), set())
                ale_autorului.update(link.split("#")[0] for link in linkuri)
    return adrese


def paginile_citate_in_pdf(xml):
    """O pagină citată după „Autor AAAA” care duce la altă lucrare."""
    adrese = adresele_din_bibliografie()
    # din marcajele PDF-ului rămân numai linkurile; rândurile se unesc
    text = re.sub(r"\s*\n\s*", " ", re.sub(r"<(?!/?a\b)[^>]*>", "", xml))
    erori = []
    for link in re.finditer(r'<a href="(https?://[^"]+)">\s*(p\. ?\d[\d–, ]*|p\.)\s*</a>', text):
        inainte = text[max(0, link.start() - 600) : link.start()]
        inainte = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", inainte))
        lucrare = re.search(
            r"\b([A-ZĂÂÎȘȚ][\w-]*[a-zăâîșț])(?: et al\.)?,? \(?((?:19|20)\d\d), $", inainte
        )
        if not lucrare or lucrare.groups() not in adrese:
            continue
        if link[1].split("#")[0] not in adrese[lucrare.groups()]:
            erori.append(f"„{inainte[-45:]}{link[2]}” duce la {link[1][:80]}")
    return erori


@test("Linkurile din PDF duc la lucrarea citată și la versiunea curentă", "publicare")
def linkurile_din_pdf():
    xml = iesirea("pdftohtml", "-xml", "-stdout", "-i", str(RADACINA / PDF_LUCRARE))
    if "<a href=" not in xml:
        return ["PDF-ul nu are linkuri"]
    return etichetele_din_linkuri(xml) + paginile_citate_in_pdf(xml)


# Site-ul și numerele de versiune


def text_fara_erata(pagina):
    """Textul paginii până la tabelele de erată, care citează legitim formele vechi."""
    curent = re.split(r"<h[1-4][^>]*>[^<]*Erat[ăa]", pagina.read_text(encoding="utf8"))[0]
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", curent))


def afirmatii_retrase(texte):
    """O afirmație retrasă care se mai află pe site, în afara paginii metodologie.html."""
    return [
        f"{retrasa['id']} în {nume}: {retrasa['motiv']}"
        for retrasa in citeste("teste/afirmatii_retrase.csv")
        for nume, text in texte.items()
        if re.search(retrasa["tipar"], text) and nume != "metodologie.html"
    ]


def verdictele_pe_site(texte):
    """Un verdict schimbat în lucrare, dar nu și pe site; se compară primele 60 de caractere."""
    textul_site_ului = " ".join(texte.values())
    return [
        f"verdict absent de pe site: „{verdict[:90]}”"
        for verdict in re.findall(r"> \*\*Verdict:\*\* (.+)", TEXTUL)
        if re.sub(r"[*`]", "", verdict).strip()[:60] not in textul_site_ului
    ]


def variante_gasite(tipar, text):
    """Valorile diferite găsite de un tipar cu mai multe grupe alternative."""
    return [grupa for grupe in set(re.findall(tipar, text)) for grupa in grupe if grupa]


def numarul_de_pagini(nume_pagini):
    """Un număr de pagini al lucrării rămas de la alt PDF, pe site sau în README."""
    pagini = pagini_pdf(PDF_LUCRARE)
    documente = [(nume, citeste_text(nume)) for nume in nume_pagini]
    documente.append(("README", citeste_text("README.md")))
    return [
        f"{nume}: {numar} pagini, PDF-ul are {pagini}"
        for nume, continut in documente
        for numar in variante_gasite(
            r"PDF v[\d.]+ \((\d+) p|[Ll]ucrarea \(PDF, (\d+) |integrală, PDF \((\d+) p", continut
        )
        if numar != pagini
    ]


def versiunea_din_zenodo():
    """Câmpul „version”, dacă există; altfel, versiunea din titlu."""
    zenodo = citeste_text(".zenodo.json")
    din_camp = prima_grupa(r'"version": *"v?([\d.]+)"', zenodo)
    return din_camp or prima_grupa(r'"title": *"[^"]*Working Paper v([\d.]+)', zenodo)


def versiunile(nume_pagini):
    """Un număr de versiune absent sau neactualizat într-unul dintre locurile care îl afișează."""
    # titlul secțiunii, nu ultimul tabel de corecturi: o versiune poate să nu aibă corecturi
    in_anexa_d = re.findall(r"(?m)^### Modificările din versiunile [\d.]+–([\d.]+)$", ERATA)
    gasite = {
        "README": prima_grupa(r"Working Paper v([\d.]+)", citeste_text("README.md")),
        ".zenodo.json": versiunea_din_zenodo(),
        "Anexa D": in_anexa_d[-1] if in_anexa_d else None,
        "lucrarea": versiunea_lucrarii(),
    }
    for nume in nume_pagini:
        in_pagina = variante_gasite(
            r'(?:brand-ver">|<title>[^<]*|og:title" content="[^"]*|</strong> — '
            r'|cite-text"[^>]*>[^<]*)Working Paper v([\d.]*\d)|PDF v([\d.]*\d)',
            citeste_text(nume),
        )
        for versiune in in_pagina or [None]:
            gasite[f"{nume} („{versiune}”)" if versiune else nume] = versiune
    erori = [f"{loc}: versiunea lipsește" for loc, versiune in gasite.items() if not versiune]
    diferite = {versiune.removesuffix(".0") for versiune in gasite.values() if versiune}
    if len(diferite) > 1:
        erori.append(f"versiuni diferite: {gasite}")
    return erori


@test("Site-ul și versiunile corespund lucrării", "publicare")
def site_ul_si_versiunile():
    texte = {pagina.name: text_fara_erata(pagina) for pagina in RADACINA.glob("*.html")}
    return (
        afirmatii_retrase(texte)
        + verdictele_pe_site(texte)
        + numarul_de_pagini(texte)
        + versiunile(texte)
    )
