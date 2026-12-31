#!/usr/bin/env python3
"""Transformă trimiterile din textul lucrării în linkuri pentru site.

Sunt recunoscute trimiterile la surse („Partea VII, L160–192”, „OFF-2022, p. 246”), la capitole și
la anexe („capitolul 9”, „Anexa A.2”), la fișele ipotezelor („HIP-018”) și la fișierele
repository-ului. Textul nu se modifică: se adaugă numai elemente <a> și semnul ↗ după linkurile
externe.

Sursa unei trimiteri se stabilește cu regulile din audit_citate.py, inclusiv sursa moștenită („L134”
după „Partea VII, L130”). Adresele surselor care nu sunt în repository se citesc din
date/ATRIBUIRE_SI_SURSE.md și din Anexa C a lucrării.

Modulul nu se rulează singur. Este folosit de genereaza_site.py, prin funcția leaga().
"""

import functools
import html
import importlib.util
import re
import sys
from pathlib import Path

R = Path(__file__).resolve().parent.parent
LP = R / "working-paper/atlas-decembrie-1989-working-paper-v3.md"
ERATA = R / "working-paper/erata-v3.2-v4.2.md"
BLOB = "https://github.com/decembrie1989open/atlas-decembrie-1989/blob/main"


def incarca_audit_citate():
    """Încarcă audit_citate.py fără opțiunile din linia de comandă, pe care le citește la import."""
    argumente, sys.argv = sys.argv, sys.argv[:1]
    descriere = importlib.util.spec_from_file_location(
        "audit_citate", R / "scripturi/audit_citate.py"
    )
    modul = importlib.util.module_from_spec(descriere)
    sys.modules["audit_citate"] = modul
    descriere.loader.exec_module(modul)
    sys.argv = argumente
    return modul


audit = incarca_audit_citate()


# Sursele și adresele lor

# Documentele PDF la care un link poate deschide pagina citată, cu numărul paginilor lor.
PDF_PAGINA = {
    audit.OFF22: "https://old.mpublic.ro/sites/default/files/PDF/rechizitoriu_revolutie.pdf",
    audit.OFF19I: "https://luju.ro/static/files/2021/martie/26/rechizitoriu_Revolutia_1989.pdf",
    "ORD-2015": "https://mpublic.ro/old/presa/2015/ordonanta_clasare_14_10_2015.pdf",
    "ICCJ-2024": "https://luju.ro/static/files/2024/iulie/14/ICCJ_Revolutie.pdf",
    "SINT-1992": (
        "https://www.luju.ro/static/files/2019/decembrie/22/"
        "Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf"
    ),
    "BALAN-2011": (
        "https://www.editura-memorialulrevolutiei1989.ro/wp-content/uploads/2016/05/"
        "Victimele-Revolutiei.pdf"
    ),
}
NR_PAGINI = {
    audit.OFF22: 345,
    audit.OFF19I: 501,
    "ORD-2015": 1075,
    "ICCJ-2024": 145,
    "SINT-1992": 51,
    "BALAN-2011": 173,
}

# Hotărârile CEDO și numărul lor din baza de date HUDOC.
NUMAR_HUDOC = {
    audit.AS21: "123039",
    audit.SANDRU: "123654",
    audit.AGACHE: "123265",
    "DOS-2011-cedo-lapusan-cluj": "103780",
    "DOS-2016-cedo-elena-apostol": "160863",
    "DOS-2016-cedo-ecaterina-mirea": "161984",
}
HUDOC = {
    sursa: f"https://hudoc.echr.coe.int/eng?i=001-{numar}" for sursa, numar in NUMAR_HUDOC.items()
}

# Locul de pe site la care trimite un fragment sau un episod fără adresă proprie.
SURSE_COMPLEMENTARE = "anexe.html#surse-complementare"


def adrese_din_atribuire():
    """Adresele din tabelul de atribuire: {sursa: adresa}."""
    adrese = {}
    tabel = (R / "date/ATRIBUIRE_SI_SURSE.md").read_text(encoding="utf8")
    for rand in tabel.splitlines():
        gasit = re.match(
            r"\| `((?:OFF|DOS|PRM|ARH)-[^`]+)` \| \[[^\]]+\]\(([^)\s]+)\)",
            rand,
        )
        if gasit:
            adrese[gasit[1]] = gasit[2]
    return adrese


def adrese_din_anexa_c():
    """Adresele din tabelul „Surse complementare” al Anexei C.

    Întoarce trei dicționare: sursele citate ca întreg, episoadele ordonanței din 2010, după număr,
    și documentele din dosar, după denumirea lor („Dosar, …”).
    """
    surse, episoade, dosar = {}, {}, {}
    lucrare = LP.read_text(encoding="utf8")
    inceput = lucrare.rindex("### Surse complementare")
    sfarsit = lucrare.index("\n## ", inceput)
    for rand in lucrare[inceput:sfarsit].splitlines():
        celule = [celula.strip() for celula in rand.strip("|").split("|")]
        if len(celule) != 3:
            continue
        linkuri = re.findall(r"\[((?:[^\[\]])+)\]\((https?://[^)\s]+)\)", celule[2])
        cod = celule[0].replace("`", "").replace("*", "")
        if cod.startswith("ORD-2010"):
            for text, link in linkuri:
                if re.fullmatch(r"ep\. \d+", text):
                    episoade[int(text[4:])] = link
        if not linkuri:
            continue
        prima_adresa = linkuri[0][1]
        for inceput_cod, sursa in (
            ("CAAT-1991", "CAAT-1991"),
            ("ICTM-1990", "ICTM-1990"),
            ("Sinteza", "SINTEZA-1994"),
            ("STEN-1989", "STEN-1989"),
        ):
            if cod.startswith(inceput_cod):
                surse[sursa] = prima_adresa
        if cod.startswith("Dosar, "):
            dosar[cod] = prima_adresa
    return surse, episoade, dosar


def adresele_decretelor():
    """Decretele CFSN din tabelul surselor complementare: {numărul: adresa}."""
    rand = re.search(r"(?m)^\| `Decretul CFSN nr\. N/1989` \|.*$", LP.read_text(encoding="utf8"))
    return dict(re.findall(r"\[nr\. (\d+)\]\((https?://[^)\s]+)\)", rand[0]))


_surse_complementare, EPISOADE, DOSAR = adrese_din_anexa_c()
DECRETE = adresele_decretelor()
EXTERNE = adrese_din_atribuire() | _surse_complementare

# Fragmentele Sintezei sunt publicate în locuri diferite: {pagina: adresa}.
SINTEZA = {
    33: EXTERNE["SINTEZA-1994"],
    128: EXTERNE["SINTEZA-1994"],
    304: (
        "https://mariusmioc.wordpress.com/2010/01/28/"
        "diversiunea-radio-electronica-o-opinie-a-parchetului-militar/"
    ),
}

# Textele din repository și numărul rândurilor lor.
LOCALE = {
    fisier.stem: len(fisier.read_text(encoding="utf8").splitlines())
    for fisier in (R / "texte").glob("*.txt")
}
TOATE = set(LOCALE) | set(EXTERNE) | set(PDF_PAGINA)


@functools.lru_cache(maxsize=None)
def randurile_paginilor(sursa):
    """Rândul din textul sursei la care începe fiecare pagină: {pagina: rândul}."""
    text = (R / f"texte/{sursa}.txt").read_text(encoding="utf8")
    randuri = {}
    for numar, rand in enumerate(text.splitlines(), 1):
        if marcaj := re.match(r"=== PAGINA (\d+) ===", rand):
            randuri[int(marcaj[1])] = numar
    return randuri


def adresa(sursa, fel, prima, ultima):
    """Adresa locului citat, de la `prima` la `ultima`; None dacă locul nu există în sursă.

    Felul trimiterii este „L” (rând), „p” (pagină), „§” (paragraf CEDO) sau „ep” (episod).
    """
    if fel == "L" and sursa in LOCALE:
        if ultima > LOCALE[sursa]:
            return None
        sfarsit = f"-L{ultima}" if ultima != prima else ""
        return f"{BLOB}/texte/{sursa}.txt#L{prima}{sfarsit}"
    if fel == "p" and sursa in PDF_PAGINA:
        return f"{PDF_PAGINA[sursa]}#page={prima}" if ultima <= NR_PAGINI[sursa] else None
    if fel == "p" and sursa in LOCALE:
        rand = randurile_paginilor(sursa).get(prima)
        return f"{BLOB}/texte/{sursa}.txt#L{rand}" if rand else None
    if fel == "§":
        return HUDOC.get(sursa)
    if sursa == "SINTEZA-1994":
        return SINTEZA.get(prima, SURSE_COMPLEMENTARE)
    if fel == "ep":
        return EPISOADE.get(prima, SURSE_COMPLEMENTARE)
    return EXTERNE.get(sursa)


def eticheta(href, text):
    """Elementul <a> al site-ului, după felul adresei."""
    adresa_html = html.escape(href)
    if href.startswith("http"):
        clasa = "src-ref" if href.startswith(BLOB) else "src-ext"
        return (
            f'<a class="{clasa}" href="{adresa_html}" target="_blank" rel="noopener">'
            f"{text} &#8599;</a>"
        )
    if href.endswith("#surse-complementare"):
        return f'<a class="src-ref" href="{adresa_html}">{text}</a>'
    if href.endswith(".csv"):
        return f'<a href="{adresa_html}" download>{text}</a>'
    return f'<a href="{adresa_html}">{text}</a>'


# Recunoașterea trimiterilor

# Denumiri din text care stabilesc sursa trimiterilor următoare, pe lângă cele din audit_citate.py.
DENUMIRI = [
    (
        r"[Rr]echizitori\w* (?:\(|din )(?:5 aprilie )?2019",
        {"L": audit.OFF19, "p": audit.OFF19I},
    ),
    (r"[Rr]echizitori\w* (?:\(|din )(?:29 iulie )?2022", {"p": audit.OFF22}),
    (
        r"[Ss]tenograma (?:procesului )?de la Târgoviște",
        {"L": "PRM-1989-proces-targoviste-25dec"},
    ),
]
# Trimiteri a căror sursă moștenită a fost stabilită prin lectură: fragment din text, felul, sursa.
STABILITE = [
    ("citează un studiu militar din 1990", "p", audit.OFF22),
    ("susține printr-o opinie, nu printr-un ordin", "p", audit.OFF22),
    ("necorectată public, potrivit acuzării", "p", audit.OFF22),
    ("sub focul întregului dispozitiv", "p", audit.OFF22),
    ("concluziile membrilor ei sunt citate la", "p", audit.OFF19I),
    ("aparțin unor note ale Securității", "p", audit.OFF19I),
    ("a fost readministrată în 2022", "p", audit.OFF22),
]
DISTANTA_STABILITE = 160  # câte caractere înaintea trimiterii se caută fragmentul

# Felul trimiterii și grupul care îl recunoaște în audit_citate.RX.
FELURI = (("L", "L"), ("p", "p"), ("§", "par"), ("ep", "ep"))

# Etichetele HTML care încheie un bloc de text: în afara lor, o trimitere nu continuă.
BLOC = re.compile(
    r"</?(?:p|li|ul|ol|tr|table|thead|tbody|h[1-6]|div|section|figcaption|blockquote)\b"
)
NR = r"\d+(?:\s?[–-]\s?L?\d+)?"

# Pagini ale unui volum din dosar: „vol. XII Documente, p. 2–17”.
VOLUM_DIN_DOSAR = re.compile(r"(?:\b[Vv]ol\. ?[XVI\d]+|\b[Vv]olumul [XVI]+|Documente)[^();]{0,14}$")
DISTANTA_VOLUM = 25  # câte caractere pot despărți numele volumului SRI de pagina lui
# Pagini ale unei lucrări din bibliografie: „(Marin 2010, p. 12)”.
AUTOR_SI_AN = re.compile(
    r"\b(?!Rechizitoriu)[A-ZĂÂÎȘȚ][\w-]*[a-zăâîșț](?: et al\.)?,? \(?(?:19|20)\d\d, $"
)

FISIER = re.compile(
    r"\b(?:(?:date/)?(?:teste_v4|experimente_v4)/"
    r"|(?:date|scripturi|ipoteze|texte|texte_mascate)/)?"
    r"[\w.-]+\.(?:csv|py|md|geojson)\b"
)


def sursa_numita(gasit):
    """Sursa pe care o numește un fragment găsit cu audit_citate.RX; None dacă nu numește una."""
    grup = gasit.lastgroup
    if grup and grup[0] == "s" and grup[1:].isdigit():
        return audit.NUME[int(grup[1:])][1]
    if gasit["id"]:
        inceput = gasit["id"]
        return next((sursa for sursa in sorted(TOATE) if sursa.startswith(inceput)), inceput)
    if gasit["parte"]:
        return audit.SENAT[gasit["rom"]]
    if gasit["vol"]:
        volum = rf"PRM-1989-sri-fond-11408-vol{gasit['nrvol']}(?:-.*)?"
        return next((sursa for sursa in TOATE if re.fullmatch(volum, sursa)), None)
    return None


def este_alta_lucrare(text, inceput, ultima_numire):
    """Dacă pagina de la poziția `inceput` aparține altei lucrări decât sursei moștenite.

    `ultima_numire` este ultima sursă numită în bloc: (poziția la care se încheie, sursa).
    """
    inainte = text[:inceput]
    volum_sri = (
        ultima_numire is not None
        and ultima_numire[1].startswith("PRM-1989-sri")
        and inceput - ultima_numire[0] < DISTANTA_VOLUM
    )
    if VOLUM_DIN_DOSAR.search(inainte) and not volum_sri:
        return True
    # „(Marin 2010, p. 12)”: pagina este a lucrării citate, nu a sursei moștenite;
    # „(Bălan 2011, p. 93)” numește o sursă din corpus.
    sursa_din_corpus = ultima_numire is not None and re.fullmatch(
        r"[ ,]*(?:(?:19|20)\d\d)?, ", text[ultima_numire[0] : inceput]
    )
    return not sursa_din_corpus and AUTOR_SI_AN.search(inainte) is not None


def capetele_intervalului(text):
    """„L160–192” și „160–92” → (160, 192); un număr singur este și începutul, și sfârșitul."""
    numere = re.match(r"(\d+)(?:\s?[–-]\s?L?(\d+))?", text)
    prima, ultima = int(numere[1]), int(numere[2] or numere[1])
    if ultima < prima:
        cifre_comune = len(str(prima)) - len(str(ultima))
        ultima = int(str(prima)[:cifre_comune] + str(ultima))
    return prima, ultima


def elementele_enumerarii(cuvant, element, text):
    """Elementele unei enumerări: „capitolele 3 și 4”, „Anexele A.2 și E.2”.

    Dă poziția de început, poziția de sfârșit și elementul. Primul link cuprinde și cuvântul din
    fața enumerării.
    """
    enumerare = rf"\b{cuvant}\s+(?=((?:{element})(?:(?:\s?[–-]\s?|, | și | sau )(?:{element}))*))"
    for gasit in re.finditer(enumerare, text):
        for k, parte in enumerate(re.finditer(element, gasit[1])):
            inceput = gasit.start() if k == 0 else gasit.end() + parte.start()
            yield inceput, gasit.end() + parte.end(), parte[0]


def linkuri_fise(text):
    """Linkurile către fișele ipotezelor („HIP-018”)."""
    linkuri = []
    for gasit in re.finditer(r"\bHIP-\d{3}\b", text):
        fisa = next((R / "ipoteze").glob(gasit[0] + "-*.md"), None)
        if fisa:
            linkuri.append((gasit.start(), gasit.end(), f"{BLOB}/ipoteze/{fisa.name}"))
    return linkuri


def calea_fisierului(nume):
    """Calea, în repository, a unui fișier numit în text; șirul gol dacă fișierul nu există."""
    if "/" in nume:
        cai = [nume, f"date/{nume}"]
    else:
        cai = [f"scripturi/{nume}", f"date/{nume}"]
    return next((cale for cale in cai if (R / cale).exists()), "")


def linkuri_fisiere(text):
    """Linkurile către fișierele numite în text; datele CSV se descarcă de pe site."""
    linkuri = []
    for gasit in FISIER.finditer(text):
        cale = calea_fisierului(gasit[0])
        if cale:
            href = cale if cale.endswith(".csv") else f"{BLOB}/{cale}"
            linkuri.append((gasit.start(), gasit.end(), href))
    return linkuri


# Parcurgerea lucrării


class Legator:
    """Parcurge corpul lucrării în ordinea lui și pune linkurile, bloc cu bloc.

    Un bloc este un paragraf, un element de listă, un titlu sau un rând de tabel. Textul blocului se
    adună din fragmentele aflate între etichetele HTML, trimiterile se caută în textul întreg, iar
    linkurile se scriu înapoi în fragmentele din care provin. O sursă numită într-un bloc rămâne
    valabilă și în blocurile următoare, până la numirea alteia de același fel; în erată, numai în
    blocul ei.

    Un link este un tuplu: poziția de început, poziția de sfârșit, adresa.
    """

    def __init__(self, corp, tinte):
        """`tinte` dă adresa fiecărui capitol („8”) și a fiecărei anexe („A.2”)."""
        # Fragmentele cu indice par sunt text, cele cu indice impar sunt etichete sau comentarii.
        self.fragmente = re.split(r"(<[^>]+>)", corp)
        self.tinte = tinte
        self.jurnal = []  # trimiterile fără adresă

        self.capitol = None
        self.fara_surse = False
        self.linkuri_deschise = 0
        self.in_titlu = False

        # Ultima sursă numită pentru fiecare fel de trimitere și blocul în care a fost numită.
        self.sursa = {}
        self.blocul_sursei = {}
        self.numar_bloc = 0
        self.goleste_blocul()

    def goleste_blocul(self):
        """Începe un bloc nou."""
        self.text = ""
        self.segmente = []  # (fragmentul, începutul, sfârșitul în text, dacă poate primi linkuri)
        self.hrefuri = []  # adresele linkurilor existente în bloc
        self.celule = []  # poziția la care începe fiecare celulă a rândului de tabel
        self.antet = False

    def lucreaza(self):
        """Întoarce corpul lucrării, cu linkuri."""
        for i, fragment in enumerate(self.fragmente):
            if fragment.startswith("<!--"):
                self.citeste_comentariul(fragment)
            elif fragment.startswith("<") and i % 2:
                self.citeste_eticheta(fragment)
            elif fragment:
                text = html.unescape(fragment)
                poate_fi_legat = not (self.linkuri_deschise or self.in_titlu)
                inceput = len(self.text)
                self.segmente.append((i, inceput, inceput + len(text), poate_fi_legat))
                self.text += text
        self.incheie_blocul()
        return "".join(self.fragmente)

    def citeste_comentariul(self, comentariu):
        """„<!--capitol C 1-->” anunță capitolul; 1 înseamnă că sursele nu se leagă."""
        capitol = re.match(r"<!--capitol (\S+) (\d)-->", comentariu)
        if capitol:
            self.incheie_blocul()
            self.capitol = capitol[1]
            self.fara_surse = capitol[2] == "1"

    def citeste_eticheta(self, eticheta_html):
        """Ține evidența blocurilor, a titlurilor, a celulelor și a linkurilor existente."""
        if BLOC.match(eticheta_html):
            self.incheie_blocul()
        parti = re.match(r"<(/?)([a-z0-9]+)", eticheta_html)
        inchidere, element = parti[1] == "/", parti[2]
        if element in ("h1", "h2"):
            self.in_titlu = not inchidere
        if element in ("td", "th") and not inchidere:
            self.text += " ¦ "
            self.celule.append(len(self.text) - 1)
            self.antet = element == "th" and 'scope="col"' in eticheta_html
        if element == "a" and inchidere:
            self.linkuri_deschise -= 1
            self.text += f"⟦{len(self.hrefuri) - 1}⟧"  # semnul unui link, căutat de audit_citate.RX
        elif element == "a":
            self.linkuri_deschise += 1
            href = re.search(r'href="([^"]*)"', eticheta_html)[1]
            self.hrefuri.append(html.unescape(href))

    def incheie_blocul(self):
        """Scrie linkurile blocului adunat și începe altul; antetul unui tabel nu are linkuri."""
        if self.text.strip(" ¦\n"):
            self.numar_bloc += 1
            if not self.antet:
                self.scrie_linkurile()
        self.goleste_blocul()

    def in_erata(self):
        """În Anexa D și în erata v3.2–v4.2, numerele capitolelor sunt cele vechi."""
        return self.capitol in ("D", "ER")

    # Scrierea linkurilor

    def linkurile_blocului(self):
        """Linkurile blocului, fără suprapuneri; are întâietate cel care începe primul."""
        linkuri = [] if self.fara_surse else self.linkuri_surse() + self.linkuri_decrete()
        linkuri += self.linkuri_capitole() + linkuri_fise(self.text) + linkuri_fisiere(self.text)
        limita = 0
        if self.in_erata() and len(self.celule) > 1:
            limita = self.celule[1]  # coloana cu textul vechi nu se leagă
        alese = []
        for inceput, sfarsit, href in sorted(linkuri, key=lambda link: (link[0], -link[1])):
            se_suprapune = alese and inceput < alese[-1][1]
            if inceput >= limita and href and not se_suprapune:
                alese.append((inceput, sfarsit, href))
        return alese

    def scrie_linkurile(self):
        """Pune linkurile blocului în fragmentele de text din care provin.

        Un link care ar cuprinde mai multe fragmente, deci și o etichetă HTML, nu se scrie.
        """
        pe_fragment = {}
        for inceput, sfarsit, href in self.linkurile_blocului():
            for i, inceput_segment, sfarsit_segment, poate_fi_legat in self.segmente:
                if poate_fi_legat and inceput_segment <= inceput and sfarsit <= sfarsit_segment:
                    link = (inceput - inceput_segment, sfarsit - inceput_segment, href)
                    pe_fragment.setdefault(i, []).append(link)
        for i, linkuri in pe_fragment.items():
            text = html.unescape(self.fragmente[i])
            rezultat = ""
            pozitie = 0
            for inceput, sfarsit, href in linkuri:
                rezultat += html.escape(text[pozitie:inceput], quote=False)
                rezultat += eticheta(href, html.escape(text[inceput:sfarsit], quote=False))
                pozitie = sfarsit
            self.fragmente[i] = rezultat + html.escape(text[pozitie:], quote=False)

    # Trimiterile la capitole și la anexe

    def linkuri_capitole(self):
        """Linkurile către capitole și anexe, fără cele către capitolul în care se află textul."""
        linkuri = []
        if not self.in_erata():
            for inceput, sfarsit, numar in elementele_enumerarii(
                r"[Cc]apitol(?:ul|ului|ele|elor)", r"\d+(?![\d.])", self.text
            ):
                if numar != self.capitol:
                    linkuri.append((inceput, sfarsit, self.tinta(numar)))
        if self.capitol != "ER":  # în erata v3.2–v4.2, numerele anexelor sunt cele vechi
            for inceput, sfarsit, anexa in elementele_enumerarii(
                r"Anex(?:a|ei|ele|elor)", r"[A-H](?:\.\d+)?\b", self.text
            ):
                if anexa != self.capitol:
                    linkuri.append((inceput, sfarsit, self.tinta(anexa)))
        return linkuri

    def tinta(self, numar):
        """Adresa unui capitol sau a unei anexe; lipsa ei se scrie în jurnal."""
        if numar not in self.tinte:
            self.jurnal.append(f"fără țintă: {numar}, capitolul {self.capitol}: „{self.text[:80]}”")
        return self.tinte.get(numar)

    # Trimiterile la surse

    def linkuri_decrete(self):
        """„Decretul CFSN nr. 3/1989”, „Decretele CFSN nr. 1 și 3/1989”: câte un link pe număr."""
        linkuri = []
        for enumerare in re.finditer(r"Decret(?:ul|ele) CFSN nr\. ([\d, și]+)/1989", self.text):
            for numar in re.finditer(r"\d+", enumerare[1]):
                inceput = enumerare.start(1) + numar.start()
                adresa = DECRETE.get(numar[0])
                if adresa is None:
                    self.jurnal.append(f"decretul CFSN nr. {numar[0]} lipsește din Anexa C")
                linkuri.append((inceput, inceput + len(numar[0]), adresa))
        return linkuri

    def numeste(self, fel, sursa):
        """Reține sursa de la care pornesc trimiterile următoare de acest fel."""
        self.sursa[fel] = sursa
        self.blocul_sursei[fel] = self.numar_bloc

    def linkuri_surse(self):
        """Linkurile trimiterilor la surse, citite de la stânga la dreapta.

        Fiecare fragment găsit fie numește o sursă, fie trimite la un loc din sursa numită înainte.
        """
        linkuri = []
        ultima_numire = None  # în acest bloc: (poziția la care se încheie, sursa)
        denumiri = sorted(
            (gasit.start(), surse)
            for tipar, surse in DENUMIRI
            for gasit in re.finditer(tipar, self.text)
        )
        celule = self.celule[1:]
        surse_prima_coloana = None
        for gasit in audit.RX.finditer(self.text):
            # În tabele, fiecare celulă pornește de la sursa din prima coloană.
            while celule and celule[0] <= gasit.start():
                if surse_prima_coloana is None:
                    surse_prima_coloana = self.sursele_blocului()
                for fel, sursa in surse_prima_coloana.items():
                    self.numeste(fel, sursa)
                celule.pop(0)
            while denumiri and denumiri[0][0] <= gasit.start():
                for fel, sursa in denumiri.pop(0)[1].items():
                    self.numeste(fel, sursa)

            sursa = sursa_numita(gasit)
            if sursa:
                for fel in audit.tip_loc(sursa):
                    self.numeste(fel, sursa)
                ultima_numire = (gasit.end(), sursa)
                if sursa == "DOSAR":
                    linkuri += self.link_dosar(gasit.start())
            elif gasit["link"]:
                self.numeste_din_link(self.hrefuri[int(gasit["nl"])])
            else:
                linkuri += self.linkuri_trimitere(gasit, ultima_numire)
        return linkuri

    def sursele_blocului(self):
        """Sursele numite în blocul curent, după felul trimiterii."""
        return {
            fel: sursa
            for fel, sursa in self.sursa.items()
            if self.blocul_sursei[fel] == self.numar_bloc
        }

    def link_dosar(self, inceput):
        """Linkul unui document din dosar; dintre denumirile potrivite se alege cea mai lungă."""
        potrivite = [cod for cod in DOSAR if self.text[inceput:].startswith(cod)]
        if not potrivite:
            return []
        cod = max(potrivite, key=len)
        return [(inceput, inceput + len(cod), DOSAR[cod])]

    def numeste_din_link(self, href):
        """Un link existent către pagina unui PDF din corpus îl numește drept sursă."""
        pagina = re.search(r"/([^/#]+\.pdf)#page=(\d+)$", href)
        if pagina and pagina[1] in audit.PDF:
            self.numeste("p", audit.PDF[pagina[1]])

    def linkuri_trimitere(self, gasit, ultima_numire):
        """Linkurile unei trimiteri: câte unul pentru fiecare număr sau interval din ea."""
        fel = next(fel for fel, grup in FELURI if gasit[grup])
        if fel not in self.sursa:
            return []
        if fel == "p" and este_alta_lucrare(self.text, gasit.start(), ultima_numire):
            return []
        if self.text[: gasit.start()].endswith("trimiterile de forma "):
            return []
        if self.in_erata() and self.blocul_sursei[fel] != self.numar_bloc:
            return []

        sursa = self.sursa_trimiterii(fel, gasit, ultima_numire)
        linkuri = []
        for k, numar in enumerate(re.finditer(NR, gasit[0])):
            prima, ultima = capetele_intervalului(numar[0])
            sfarsit = gasit.start() + numar.end()
            if k and fel == "p":
                # „p. 129, 113 cuvinte”: al doilea număr nu este o pagină
                urmeaza_cuvinte = re.match(r" (?:de )?cuvinte\b", self.text[sfarsit:])
                if urmeaza_cuvinte or ultima > NR_PAGINI.get(sursa, ultima):
                    break
            href = adresa(sursa, fel, prima, ultima)
            if href:
                inceput = gasit.start() if k == 0 else gasit.start() + numar.start()
                linkuri.append((inceput, sfarsit, href))
            else:
                context = self.text[max(0, gasit.start() - 40) : gasit.end() + 10]
                self.jurnal.append(f"fără adresă: {sursa}, „{context}”")
        return linkuri

    def sursa_trimiterii(self, fel, gasit, ultima_numire):
        """Sursa moștenită sau cea stabilită prin lectură, dacă nu a fost numită alta între timp."""
        inceput = max(0, gasit.start() - DISTANTA_STABILITE)
        if ultima_numire:
            inceput = max(inceput, ultima_numire[0])
        context = self.text[inceput : gasit.end()]
        for fragment, fel_stabilit, sursa in STABILITE:
            if fel_stabilit == fel and fragment in context:
                return sursa
        return self.sursa[fel]


def text_simplu(continut):
    """Textul unui fragment HTML, fără etichete și fără semnul linkurilor externe."""
    return html.unescape(re.sub(r"<[^>]+>", "", continut.replace(" &#8599;</a>", "</a>")))


def leaga(corp, tinte):
    """Întoarce HTML-ul cu linkuri și jurnalul trimiterilor fără adresă.

    Dacă textul nu a rămas identic, generarea se oprește.
    """
    legator = Legator(corp, tinte)
    rezultat = legator.lucreaza()
    if text_simplu(rezultat) != text_simplu(corp):
        raise ValueError("linkurile au modificat textul")
    return rezultat, legator.jurnal
