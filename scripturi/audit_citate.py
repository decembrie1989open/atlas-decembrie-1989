#!/usr/bin/env python3
"""
Controlul citatelor „…” din lucrare (fără Anexa D) și din paginile HTML (fără tabelele de erată).

Fără dependențe externe (Python 3 standard).

Rulare: python3 scripturi/audit_citate.py [--detalii] [--fara-externe] [--radacina DIRECTOR]

  --detalii       arată starea fiecărui citat
  --fara-externe  arată ce poate verifica un cititor care are numai repository-ul
  --radacina      verifică altă copie a repository-ului

1. Citatul este împărțit la punctele de omisiune și la intervențiile dintre paranteze drepte. Se
   compară segmentele de cel puțin 12 caractere, fără diacritice, punctuație și spații. Marcajele
   de pagină și de episod nu intră în textul comparat.
2. Locul indicat este dat de trimiterile din aceeași propoziție; în lipsa lor, de trimiterea cea
   mai apropiată, dinainte sau de după citat, din același paragraf. O trimitere fără sursă, de
   forma (L655) sau (p. 311), moștenește ultima sursă de același fel numită în text. În HTML,
   linkul dă fișierul și liniile exacte ori PDF-ul și pagina.
3. Toleranța este de 5 linii și de o pagină. Pentru CEDO se folosește și paragraful (§), pentru
   ordonanța din 2010, episodul.
4. Citatele care nu provin din surse și cele care nu pot fi controlate pe text sunt declarate în
   date/citate_exceptii.csv. O declarație cu forma din sursă (variantă OCR, traducere) este ea
   însăși verificată la locul indicat. Declarațiile rămase nefolosite sunt semnalate.
5. Citatele mai scurte de 12 caractere sunt căutate numai la locul indicat și sunt numărate
   separat.

Cod de ieșire 1 dacă un citat nu este găsit, este găsit în afara locului indicat sau nu are
trimitere, dacă textul unui link nu corespunde adresei lui ori dacă lista de excepții conține
intrări nefolosite.

Regulile de recunoaștere a surselor (RX, NUME, SENAT, PDF, tip_loc) sunt folosite și de legaturi.py.
"""

import bisect
import csv
import html
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if "--radacina" in sys.argv:
    ROOT = Path(sys.argv[sys.argv.index("--radacina") + 1]).resolve()
LUCRARE = "working-paper/atlas-decembrie-1989-working-paper-v3.md"
PAGINI = (
    "index.html",
    "concluzii.html",
    "pilon1.html",
    "pilon2.html",
    "pilon3.html",
    "bucuresti.html",
    "metodologie.html",
    "ghid.html",
    "anexe.html",
)

MINIM_CARACTERE = 12  # după normalizare; un citat mai scurt se caută numai la locul indicat
TOLERANTA_LINII = 5
TOLERANTA_PAGINI = 1

# Stările unui citat și denumirile lor din tabelul afișat.
STARI = {
    "confirmat": "confirmate",
    "repetat": "repetate",
    "exceptie": "declarate",
    "indisponibil": "fără text",
    "fara_loc": "fără loc",
    "alt_loc": "alt loc",
    "negasit": "negăsite",
}
PROBLEME = {
    "negasit": "NEGĂSIT",
    "alt_loc": "ÎN AFARA LOCULUI INDICAT",
    "fara_loc": "FĂRĂ TRIMITERE",
}


# Sursele și felul în care sunt numite în text

SENAT = {
    numar: f"OFF-1994-comisia-senatoriala-{parte}"
    for numar, parte in {
        "I": "part1",
        "II": "part2-media",
        "III": "part3-timisoara",
        "IV": "part4-bucuresti",
        "V": "part5-cluj",
        "VI": "part6-sibiu",
        "VII": "part7-national",
        "VIII": "part8-extern",
    }.items()
}
OPINII = "OFF-1994-comisia-senatoriala-opinii-separate"
OFF19 = "OFF-2019-parchet-militar-rechizitoriu"
OFF19I = "OFF-2019-parchet-militar-rechizitoriu-integral"
OFF22 = "OFF-2022-parchet-militar-rechizitoriu"
AS21 = "DOS-2011-cedo-asociatia-21-decembrie"
SANDRU = "DOS-2009-cedo-sandru-timisoara"
AGACHE = "DOS-2009-cedo-agache-tg-secuiesc"

# Sursele care nu se află în repository.
EXTERNE = [
    "OFF-2006-comisia-tismaneanu-raport",
    OFF19I,
    OFF22,
    AS21,
    SANDRU,
    AGACHE,
    "PRM-1989-teleconferinta-17dec",
    "ARH-1989-cwihp-edossier5-romania",
    "ARH-1989-nsarchive-malta-summit",
    "ARH-1989-uk-fcdo-british-eyes",
    "ARH-1998-cwihp-bulletin10-end-cold-war",
    "ORD-2010",
    "ORD-2015",
    "SINT-1992",
    "BALAN-2011",
    "ICCJ-2024",
    "CAAT-1991",
    "ICTM-1990",
    "SINTEZA-1994",
    "STEN-1989",
]

# Transcrieri făcute de autor după scanări: confirmă numai concordanța cu transcrierea, nu cu
# documentul.
TRANSCRIERI = {"CAAT-1991", "SINT-1992", "ICTM-1990", "DOSAR", "SINTEZA-1994"}

# Publicații fără pagini sau linii: locul indicat este documentul întreg.
FARA_PAGINI = {"STEN-1989"}

# Cum este numită fiecare sursă în text.
NUME = [
    (r"OFF-2019-I\b", OFF19I),
    (r"OFF-2019\b(?!-)", OFF19),
    (r"OFF-2022\b(?!-)", OFF22),
    (r"OFF-2006\b(?!-)", "OFF-2006-comisia-tismaneanu-raport"),
    (r"ORD-2010", "ORD-2010"),
    (r"ORD-2015", "ORD-2015"),
    (r"SINT-1992", "SINT-1992"),
    (r"ÎCCJ-2024", "ICCJ-2024"),
    (r"CAAT-1991", "CAAT-1991"),
    (r"ICTM-1990", "ICTM-1990"),
    (r"STEN-1989", "STEN-1989"),
    (r"Dosar, ", "DOSAR"),
    (r"Bălan\b", "BALAN-2011"),
    (r"ARH-1998\b(?!-)", "ARH-1998-cwihp-bulletin10-end-cold-war"),
    (r"Opini\w+ separat\w*", OPINII),
    (r"\bSinteza(?: Parchetelor)?\b(?! acțiunilor)", "SINTEZA-1994"),
    (r"Șandru", SANDRU),
    (r"„21 Decembrie 1989”", AS21),
    (r"Agache", AGACHE),
    (r"Lăpușan", "DOS-2011-cedo-lapusan-cluj"),
    (r"Mirea\b", "DOS-2016-cedo-ecaterina-mirea"),
    (r"Apostol\b", "DOS-2016-cedo-elena-apostol"),
    (r"CPEx", "PRM-1989-cpex-17dec"),
    (r"Monitorul Oficial nr\. 1/1989", "PRM-1989-monitorul-oficial-nr1-22dec"),
    (r"Monitorul Oficial nr\. 2/1989", "PRM-1989-monitorul-oficial-nr2-25dec"),
    (r"nr\. 9/1999|DOS-1999\b(?!-)", "DOS-1999-csj-sentinta9-timisoara"),
]
PDF = {
    "rechizitoriu_revolutie.pdf": OFF22,
    "rechizitoriu_Revolutia_1989.pdf": OFF19I,
    "ICCJ_Revolutie.pdf": "ICCJ-2024",
    "Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf": "SINT-1992",
    "Victimele-Revolutiei.pdf": "BALAN-2011",
    "ordonanta_clasare_14_10_2015.pdf": "ORD-2015",
}

# Tot ce poate numi o sursă sau un loc. Grupurile s0, s1… urmează ordinea din NUME; id este codul
# întreg al unei surse, parte și vol sunt părțile Raportului Senatului și volumele fondului SRI;
# L, p, par și ep sunt linia, pagina, paragraful și episodul; ⟦n⟧ este al n-lea link al textului.
INTERVAL = r"(\d+)(?:\s?[–-]\s?L?(\d+))?"
RX = re.compile(
    "|".join(
        [f"(?P<s{i}>{denumire})" for i, (denumire, _) in enumerate(NUME)]
        + [
            r"(?P<id>\b(?:OFF|ARH|DOS|PRM)-\d{4}-[A-Za-z0-9-]*[A-Za-z0-9])",
            r"(?P<parte>\b(?:Partea|Părții|Părțile|P\.) (?:a )?"
            r"(?P<rom>VIII|VII|VI|V|IV|III|II|I)\b(?:-a)?)",
            r"(?P<vol>\bVol\. ?(?P<nrvol>1[0-3]|[1-9])\b)",
            rf"(?P<L>\bL ?{INTERVAL})",
            rf"(?P<p>\bp\. ?{INTERVAL}(?P<rest>(?:(?:, | și ){INTERVAL}"
            r"(?![\d.:]| (?:de|decembrie|ianuarie|morți|răniți)\b))*))",
            rf"(?P<par>§ ?{INTERVAL})",
            rf"(?P<ep>\bep\. ?{INTERVAL}(?P<repi>(?:, \d+)*))",
            r"(?P<link>⟦(?P<nl>\d+)⟧)",
        ]
    )
)

# Etichetele HTML care încep un paragraf nou.
BLOCURI = (
    "p|li|ul|ol|tr|table|thead|tbody|h[1-6]|div|section|article|header|footer|main|nav|figure|"
    "figcaption|details|summary|blockquote|dl|dt|dd|svg|text|button|aside|caption"
)


def norm(text):
    """Textul redus la litere mici, fără diacritice, și cifre."""
    descompus = unicodedata.normalize("NFKD", text.lower())
    return "".join(c for c in descompus if c.isascii() and c.isalnum())


def segmente(citat):
    """Segmentele dintre punctele de omisiune și intervențiile editoriale."""
    bucati = re.split(r"\[[^\]]*\]|\((?:…|\.{3})\)|…|\.{3}", citat)
    return [bucata for bucata in bucati if bucata and norm(bucata)]


def segmente_normalizate(citat):
    return [norm(segment) for segment in segmente(citat)]


# Textele-sursă


def este_numarul_paginii(linie, pagina):
    """Linia cuprinde numai un număr egal cu al paginii curente sau diferit cu cel mult 1."""
    numar = re.fullmatch(r"\s*[-–]?\s*(\d+)\s*[-–]?\s*", linie)
    return bool(numar) and pagina is not None and abs(int(numar[1]) - pagina) <= 1


def paragrafe_numerotate(linii):
    """Linia la care începe fiecare paragraf numerotat (§).

    Numerotarea crește cu cel mult 3 de la un paragraf la altul; alte numere de la începutul unei
    linii nu sunt paragrafe.
    """
    paragrafe = {}
    for numar_linie, linie in enumerate(linii, 1):
        inceput = re.match(r"\s*(\d+)\. ", linie)
        if inceput and 0 < int(inceput[1]) - max(paragrafe, default=0) <= 3:
            paragrafe[int(inceput[1])] = numar_linie
    return paragrafe


class Sursa:
    """Un text-sursă, normalizat într-un singur șir, cu linia și pagina fiecărui pasaj."""

    def __init__(self, cale):
        """Citește fișierul și reține unde începe fiecare linie și pe ce pagină se află."""
        self.linii = cale.read_text(encoding="utf-8", errors="replace").split("\n")
        self.inceputuri = []  # poziția la care începe fiecare linie în textul normalizat
        self.pagini = []  # pagina sau episodul fiecărei linii
        normalizate = []
        pozitie = 0
        pagina = None
        for linie in self.linii:
            marcaj = re.fullmatch(r"\s*=== (?:PAGINA PDF|PAGINA|p\.|ep\.) (\d+) ===\s*", linie)
            if marcaj:
                pagina = int(marcaj[1])
            fara_text = marcaj or este_numarul_paginii(linie, pagina)
            normalizata = "" if fara_text else norm(linie)
            self.inceputuri.append(pozitie)
            self.pagini.append(pagina)
            normalizate.append(normalizata)
            pozitie += len(normalizata)
        self.text = "".join(normalizate)
        self.paragrafe = paragrafe_numerotate(self.linii)

    def linie(self, pozitie):
        """Linia (de la 1) în care se află caracterul de la poziția dată din textul normalizat."""
        return bisect.bisect_right(self.inceputuri, pozitie)

    def aparitii(self, segment):
        """Prima și ultima linie a fiecărei apariții a segmentului."""
        i = self.text.find(segment)
        while i >= 0:
            yield self.linie(i), self.linie(i + len(segment) - 1)
            i = self.text.find(segment, i + 1)

    def in_loc(self, prima, ultima, loc):
        """Pasajul dintre cele două linii se află la locul indicat, cu toleranța admisă."""
        fel, de_la, pana_la = loc
        if fel == "tot":
            return True
        if fel == "§":
            if de_la not in self.paragrafe:
                return False
            urmatoare = [linie for numar, linie in self.paragrafe.items() if numar > pana_la]
            de_la = self.paragrafe[de_la]
            pana_la = min(urmatoare, default=len(self.linii))
        if fel in ("L", "§"):
            return prima >= de_la - TOLERANTA_LINII and ultima <= pana_la + TOLERANTA_LINII
        toleranta = 0 if fel == "ep" else TOLERANTA_PAGINI
        prima_pagina, ultima_pagina = self.pagini[prima - 1], self.pagini[ultima - 1]
        return (
            prima_pagina is not None
            and prima_pagina >= de_la - toleranta
            and ultima_pagina <= pana_la + toleranta
        )

    def descrie(self, prima, ultima):
        """Locul unui pasaj, scris pentru raport: liniile și pagina."""
        descriere = f"L{prima}"
        if ultima != prima:
            descriere += f"–{ultima}"
        pagina = self.pagini[prima - 1]
        if pagina is not None:
            descriere += f" (p./ep. {pagina})"
        return descriere


def incarca_surse():
    """Textele-sursă disponibile, după numele fișierului."""
    directoare = ["texte"]
    if "--fara-externe" not in sys.argv:
        directoare += ["texte_externe", "texte_externe/complementare"]
    surse = {}
    for director in directoare:
        for cale in sorted((ROOT / director).glob("*.txt")):
            surse[cale.stem] = Sursa(cale)
    return surse


# Documentele verificate. Un document este o listă de blocuri (linia, textul, linkurile): paragrafe
# sau rânduri de tabel. În text, fiecare link este înlocuit cu ⟦n⟧, poziția adresei lui în listă.


def fara_erata(text):
    """Lucrarea fără Anexa D; rândurile rămân goale, ca numerele liniilor să nu se schimbe."""
    inceput, sfarsit = text.index("\n## Anexa D"), text.index("\n## Anexa E")
    return text[:inceput] + "\n" * text.count("\n", inceput, sfarsit) + text[sfarsit:]


def fara_marcaje_md(rand):
    """Textul unui rând Markdown, fără marcaje, și adresele linkurilor lui."""
    linkuri = []

    def marcheaza_link(gasit):
        linkuri.append(gasit[2])
        return f"{gasit[1]}⟦{len(linkuri) - 1}⟧"

    text = re.sub(r"\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)\)", marcheaza_link, rand)
    text = re.sub(r"!(?=\S)", "", text)
    return re.sub(r"[*`]", "", text), linkuri


def blocuri_md(text):
    """Blocurile unui fișier Markdown, în care un rând este un paragraf sau un rând de tabel."""
    blocuri = []
    for numar, rand in enumerate(fara_erata(text).split("\n"), 1):
        vizibil, linkuri = fara_marcaje_md(rand)
        if vizibil.strip():
            blocuri.append((numar, vizibil, linkuri))
    return blocuri


def randuri_goale(gasit):
    """Înlocuiește un fragment eliminat, ca numerele liniilor să nu se schimbe."""
    return "\n" * gasit[0].count("\n")


def blocuri_html(text):
    """Blocurile textului vizibil al unei pagini HTML; tabelele de erată sunt excluse."""
    for ascuns in (
        r"<!--.*?-->",
        r"<(script|style|head|noscript)\b.*?</\1>",
        r"<tbody id=\"errata.*?</tbody>",
    ):
        text = re.sub(ascuns, randuri_goale, text, flags=re.S)
    linkuri = []  # ale întregii pagini, comune tuturor blocurilor

    def marcheaza_link(gasit):
        linkuri.append(html.unescape(gasit[1]))
        return f"{gasit[2]}⟦{len(linkuri) - 1}⟧"

    text = re.sub(
        r"<a\b[^>]*?href=\"([^\"]*)\"[^>]*>(.*?)</a>",
        marcheaza_link,
        text,
        flags=re.S,
    )
    text = re.sub(rf"</?(?:{BLOCURI})\b[^>]*>", "\x00", text)
    text = re.sub(r"</t[dh]>", " | ", text)
    text = html.unescape(re.sub(r"<[^>]*>", "", text))

    blocuri = []
    numar = 1
    for bloc in text.split("\x00"):
        vizibil = re.sub(r"\s+", " ", bloc).strip()
        if vizibil:
            spatiu_initial = bloc[: len(bloc) - len(bloc.lstrip())]
            blocuri.append((numar + spatiu_initial.count("\n"), vizibil, linkuri))
        numar += bloc.count("\n")
    return blocuri


def citate(text):
    """Pozițiile citatelor „…” și dacă au rămas ghilimele neînchise.

    Ghilimelele deschise în interiorul unui citat îl continuă.
    """
    pozitii = []
    deschise = []
    for i, caracter in enumerate(text):
        if caracter == "„":
            deschise.append(i)
        elif caracter == "”" and deschise:
            inceput = deschise.pop()
            if not deschise:
                pozitii.append((inceput, i + 1))
    return pozitii, bool(deschise)


# Trimiterile


@dataclass
class Trimitere:
    poz: int  # poziția în textul blocului
    sursa: str
    locuri: list  # (felul, de la, până la); felul este L, p, §, ep sau tot
    exact: bool = False  # locul este luat din adresa unui link


def intervale(gasit, grup, rest=None):
    """Intervalele unei trimiteri: „p. 163, 251–252” → [(163, 163), (251, 252)]."""
    continuare = (gasit[rest] or "") if rest else ""
    inceput = gasit[grup][: len(gasit[grup]) - len(continuare)]
    rezultat = []
    for prima, ultima in re.findall(INTERVAL, inceput)[:1] + re.findall(INTERVAL, continuare):
        de_la, pana_la = int(prima), int(ultima or prima)
        if pana_la < de_la:  # forma prescurtată: 1043–47
            prefix = str(de_la)[: len(str(de_la)) - len(str(pana_la))]
            pana_la = int(prefix + str(pana_la))
        rezultat.append((de_la, pana_la))
    return rezultat


def tip_loc(sursa):
    """Felul de trimitere pe care îl admite o sursă."""
    if sursa == "ORD-2010":
        return {"ep"}
    if sursa in FARA_PAGINI:
        return set()
    if sursa.startswith("DOS-20"):
        return {"L", "§"}
    if sursa.startswith("PRM-1989-sri"):
        return {"L", "p"}
    if sursa in (OFF22, OFF19I, "ORD-2015", "BALAN-2011", "ICCJ-2024") or sursa in TRANSCRIERI:
        return {"p"}
    return {"L"}


def sursa_numita(gasit, toate_sursele):
    """Sursa numită de o potrivire a lui RX; None, dacă potrivirea arată numai un loc.

    Volumele fondului SRI sunt publicate în texte/; lipsa unuia numit în text oprește programul.
    """
    fel = gasit.lastgroup
    if fel and fel[0] == "s" and fel[1:].isdigit():
        return NUME[int(fel[1:])][1]
    if gasit["id"]:
        cod = gasit["id"]
        return next((sursa for sursa in sorted(toate_sursele) if sursa.startswith(cod)), cod)
    if gasit["parte"]:
        return SENAT[gasit["rom"]]
    if gasit["vol"]:
        volum = rf"PRM-1989-sri-fond-11408-vol{gasit['nrvol']}(?:-.*)?"
        numita = next((sursa for sursa in toate_sursele if re.fullmatch(volum, sursa)), None)
        if numita is None:
            context = gasit.string[max(0, gasit.start() - 40) : gasit.end() + 20].strip()
            sys.exit(
                f"[EROARE] Vol. {gasit['nrvol']} al fondului SRI este numit în text („{context}”), "
                f"dar PRM-1989-sri-fond-11408-vol{gasit['nrvol']}*.txt lipsește din texte/."
            )
        return numita
    return None


def loc_indicat(gasit):
    """Felul locului (linie, pagină, paragraf, episod) și intervalele lui."""
    return next(
        (fel, intervale(gasit, grup, rest))
        for fel, grup, rest in (
            ("L", "L", None),
            ("p", "p", "rest"),
            ("§", "par", None),
            ("ep", "ep", "repi"),
        )
        if gasit[grup]
    )


def trimitere_din_adresa(pozitie, adresa):
    """Trimiterea dată de linkul către liniile unui text sau către pagina unui PDF; altfel, None."""
    linii = re.search(r"/texte/([^/#]+)\.txt#L(\d+)(?:-L?(\d+))?$", adresa)
    if linii:
        sursa, prima, ultima = linii.groups()
        return Trimitere(pozitie, sursa, [("L", int(prima), int(ultima or prima))], exact=True)
    pagina = re.search(r"/([^/#]+\.pdf)#page=(\d+)$", adresa)
    if pagina and pagina[1] in PDF:
        numar = int(pagina[2])
        return Trimitere(pozitie, PDF[pagina[1]], [("p", numar, numar)], exact=True)
    return None


def scrisa_in_link(text, anterioare, din_adresa):
    """Trimiterea din textul linkului („L160–192”, „p. 25”), aflată chiar înaintea adresei lui."""
    if not anterioare or anterioare[-1].exact:
        return None
    ultima = anterioare[-1]
    if re.search(r"[;()⟧]", text[ultima.poz : din_adresa.poz]):
        return None
    return ultima if ultima.locuri[0][0] == din_adresa.locuri[0][0] else None


def aceeasi_trimitere(scrisa, din_adresa):
    """Liniile trebuie să fie aceleași; pagina din adresă, una dintre paginile scrise."""
    fel, de_la, pana_la = din_adresa.locuri[0]
    if fel == "L":
        return scrisa.locuri[0][1:] == (de_la, pana_la)
    return any(prima <= de_la <= ultima for _, prima, ultima in scrisa.locuri)


def trimiterile_blocului(text, linkuri, mostenite, toate_sursele):
    """Trimiterile unui bloc și linkurile al căror text nu corespunde adresei.

    `mostenite` ține ultima sursă numită pentru fiecare fel de loc și trece de la un bloc la altul.
    """
    trimise = []
    nepotriviri = []
    for gasit in RX.finditer(text):
        sursa = sursa_numita(gasit, toate_sursele)
        if sursa:
            for fel in tip_loc(sursa):
                mostenite[fel] = sursa
            if sursa in FARA_PAGINI:
                trimise.append(Trimitere(gasit.start(), sursa, [("tot", 0, 0)]))
        elif gasit["link"]:
            adresa = linkuri[int(gasit["nl"])]
            din_adresa = trimitere_din_adresa(gasit.start(), adresa)
            if din_adresa is None:
                continue
            fel = din_adresa.locuri[0][0]
            scrisa = scrisa_in_link(text, trimise, din_adresa)
            if scrisa:
                if not aceeasi_trimitere(scrisa, din_adresa):
                    nepotriviri.append(f"{scrisa.locuri} ≠ {adresa.rsplit('/', 1)[-1]}")
                if fel == "p":
                    din_adresa.locuri = scrisa.locuri
                trimise.pop()
            trimise.append(din_adresa)
            mostenite[fel] = din_adresa.sursa
        else:
            fel, limite = loc_indicat(gasit)
            if fel in mostenite:
                locuri = [(fel, de_la, pana_la) for de_la, pana_la in limite]
                trimise.append(Trimitere(gasit.start(), mostenite[fel], locuri))
    return trimise, nepotriviri


def propozitie(text, inceput, sfarsit):
    """Limitele propoziției care conține citatul; rândurile de tabel se iau întregi."""
    if text.lstrip().startswith("|") or " | " in text:
        return 0, len(text)
    sfarsituri = re.finditer(
        r"(?<![ (][A-Za-z])(?<!\b[Aa]rt)(?<!\bgl)(?<!\bnr)[.!?]”?\)?\s+(?=[A-ZĂÂÎȘȚ„*])",
        text,
    )
    limite = [0, *(gasit.end() for gasit in sfarsituri), len(text)]
    return max(x for x in limite if x <= inceput), min(x for x in limite if x >= sfarsit)


def trimiteri_vecine(text, inceput, sfarsit, trimise):
    """Trimiterile care arată locul unui citat.

    Au întâietate cele din paranteza lipită de citat, apoi cele din aceeași propoziție; în lipsa
    lor, prima de după citat și ultima dinaintea lui.
    """
    afara = [t for t in trimise if not inceput <= t.poz < sfarsit]
    paranteza = re.match(
        r"[\s,;.⟦⟧\d]*(\([^()]*(?:\([^()]*\)[^()]*)*\))",
        text[sfarsit:],
    )
    if paranteza:
        de_la, pana_la = sfarsit + paranteza.start(1), sfarsit + paranteza.end(1)
        lipite = [t for t in afara if de_la <= t.poz < pana_la]
        if lipite:
            return lipite
    de_la, pana_la = propozitie(text, inceput, sfarsit)
    in_propozitie = [t for t in afara if de_la <= t.poz < pana_la]
    if in_propozitie:
        return in_propozitie
    dupa = [t for t in afara if t.poz >= sfarsit]
    inainte = [t for t in afara if t.poz < inceput]
    return dupa[:1] + inainte[-1:]


def descrie_trimiterile(trimise):
    """Sursele și locurile indicate, scrise pentru raport."""
    descrieri = []
    for trimitere in trimise:
        locuri = []
        for fel, de_la, pana_la in trimitere.locuri:
            locuri.append(f"{fel} {de_la}" + (f"–{pana_la}" if pana_la != de_la else ""))
        descrieri.append(f"{trimitere.sursa} {', '.join(locuri)}")
    return "; ".join(descrieri)


# Verificarea


def gaseste_la_loc(segment, trimitere, surse):
    """Liniile primei apariții a segmentului la locul indicat; None, dacă nu se află acolo."""
    if trimitere.sursa not in surse:
        return None
    sursa = surse[trimitere.sursa]
    for prima, ultima in sursa.aparitii(segment):
        if any(sursa.in_loc(prima, ultima, loc) for loc in trimitere.locuri):
            return prima, ultima
    return None


def controleaza(cautate, trimise, surse):
    """Toate segmentele trebuie să se afle la locurile indicate.

    Întoarce: dacă citatul este confirmat, sursa, locul și sursele care lipsesc local.
    """
    sursa, loc = None, None
    gasite = 0
    for segment in cautate:
        for trimitere in trimise:
            linii = gaseste_la_loc(segment, trimitere, surse)
            if linii:
                sursa = trimitere.sursa
                loc = surse[sursa].descrie(*linii)
                gasite += 1
                break
    confirmat = bool(cautate) and gasite == len(cautate)
    lipsa = sorted({t.sursa for t in trimise if t.sursa not in surse})
    return confirmat, sursa, loc, lipsa


def cauta_in_toate(cautate, surse, intai):
    """Sursele care conțin toate segmentele, cele indicate fiind primele."""
    gasite = []
    for nume in [*intai, *(nume for nume in surse if nume not in intai)]:
        if nume in surse:
            aparitii = [next(surse[nume].aparitii(segment), None) for segment in cautate]
            if all(aparitii):
                gasite.append((nume, surse[nume].descrie(*aparitii[0])))
    return gasite


def incarca_exceptii():
    """Declarațiile din citate_exceptii.csv, după textul normalizat al citatului."""
    exceptii = defaultdict(list)
    cale = ROOT / "date/citate_exceptii.csv"
    if cale.exists():
        with cale.open(encoding="utf-8") as fisier:
            for declaratie in csv.DictReader(fisier):
                declaratie["folosita"] = False
                exceptii[norm(declaratie["text"])].append(declaratie)
    return exceptii


def stabileste_starea(rezultat, vecine, declaratii, surse):
    """Completează rezultatul unui citat: starea lui, sursa și locul în care a fost găsit."""
    declarat = next((d for d in declaratii if not d["forma_in_sursa"]), None)
    if declarat:
        declarat["folosita"] = True
        rezultat.update(stare="exceptie", motiv=declarat["categorie"])
        return

    cautate = segmente_normalizate(rezultat["citat"])
    if not rezultat["scurt"]:
        cautate = [segment for segment in cautate if len(segment) >= MINIM_CARACTERE]
    confirmat, sursa, loc, lipsa = controleaza(cautate, vecine, surse)
    if not confirmat:
        for declaratie in declaratii:
            forma = segmente_normalizate(declaratie["forma_in_sursa"])
            confirmat, sursa, loc, lipsa_formei = controleaza(forma, vecine, surse)
            lipsa = lipsa or lipsa_formei
            if confirmat or lipsa:
                declaratie["folosita"] = True
                rezultat["varianta"] = declaratie["categorie"]
                break

    if confirmat:
        rezultat.update(stare="confirmat", sursa=sursa, loc=loc)
        return
    if lipsa:
        rezultat.update(stare="indisponibil", sursa=", ".join(lipsa))
        return
    rezultat["gasit"] = []
    if not rezultat["scurt"]:
        rezultat["gasit"] = cauta_in_toate(cautate, surse, [t.sursa for t in vecine])[:3]
    if not vecine:
        rezultat["stare"] = "fara_loc"
    elif rezultat["gasit"]:
        rezultat["stare"] = "alt_loc"
    else:
        rezultat["stare"] = "negasit"


def verifica_document(nume, blocuri, surse, exceptii):
    """Rezultatul fiecărui citat din document și linkurile sau ghilimelele greșite."""
    toate_sursele = list(surse) + [sursa for sursa in EXTERNE if sursa not in surse]
    mostenite = {}
    rezultate = []
    linkuri_gresite = []
    ghilimele_gresite = []
    for linie, text, linkuri in blocuri:
        trimise, nepotriviri = trimiterile_blocului(text, linkuri, mostenite, toate_sursele)
        linkuri_gresite += [(nume, linie, nepotrivire) for nepotrivire in nepotriviri]
        pozitii, neinchise = citate(text)
        if neinchise:
            ghilimele_gresite.append((nume, linie, "ghilimele deschise și neînchise"))
        for inceput, sfarsit in pozitii:
            citat = re.sub(r"⟦\d+⟧", "", text[inceput + 1 : sfarsit - 1])
            lungimi = [len(segment) for segment in segmente_normalizate(citat)]
            vecine = trimiteri_vecine(text, inceput, sfarsit, trimise)
            rezultat = {
                "doc": nume,
                "linie": linie,
                "citat": citat,
                "scurt": all(lungime < MINIM_CARACTERE for lungime in lungimi),
                "sursa": None,
                "loc": None,
                "indicat": descrie_trimiterile(vecine),
            }
            declaratii = [d for d in exceptii.get(norm(citat), []) if d["document"] in ("", nume)]
            stabileste_starea(rezultat, vecine, declaratii, surse)
            rezultate.append(rezultat)
    return rezultate, linkuri_gresite + ghilimele_gresite


def accepta_repetarile(rezultate):
    """Schimbă starea citatelor fără trimitere în paragraf, dacă apar și în alt loc.

    Un asemenea citat este acceptat numai dacă textul lui este confirmat la altă apariție.
    """
    controlate = [
        (norm(r["citat"]), r) for r in rezultate if r["stare"] in ("confirmat", "indisponibil")
    ]
    for rezultat in rezultate:
        if rezultat["stare"] != "fara_loc":
            continue
        citat = norm(rezultat["citat"])
        for text, controlat in controlate:
            if citat == text or (citat in text and not rezultat["scurt"]):
                confirmat = controlat["stare"] == "confirmat"
                rezultat.update(
                    stare="repetat" if confirmat else "indisponibil",
                    sursa=controlat["sursa"],
                    loc=controlat["loc"],
                )
                break


# Raportul


def in_randul(rezultat, rand):
    """Rezultatul se numără într-un rând al tabelului: un document, paginile HTML sau totalul."""
    if rand == "total":
        return True
    if rand == "pagini HTML":
        return rezultat["doc"] != "lucrare"
    return rezultat["doc"] == rand


def afiseaza_tabelul(documente, rezultate):
    """Numărul citatelor din fiecare document, după stare."""
    antet = "".join(f"{eticheta:>12s}" for eticheta in STARI.values())
    print(f"\n{'document':18s}{'citate':>8s}{antet}")
    for rand in [*documente, "pagini HTML", "total"]:
        numar = Counter(r["stare"] for r in rezultate if in_randul(r, rand))
        pe_stari = "".join(f"{numar[stare]:12d}" for stare in STARI)
        print(f"{rand:18s}{sum(numar.values()):8d}{pe_stari}")


def afiseaza_totalurile(rezultate):
    """Citatele confirmate după transcrieri, cele declarate și cele rămase necontrolate."""
    confirmate = [r for r in rezultate if r["stare"] in ("confirmat", "repetat")]
    print(
        f"\nDintre cele {len(confirmate)} confirmate sau repetate: "
        f"{sum(r['sursa'] in TRANSCRIERI for r in confirmate)} "
        "numai după transcrierea de lucru a unei scanări; "
        f"{sum(r['scurt'] for r in confirmate)} sub {MINIM_CARACTERE} caractere; "
        f"{sum('varianta' in r for r in confirmate)} prin forma din sursă declarată în listă."
    )
    motive = Counter(r["motiv"] for r in rezultate if r["stare"] == "exceptie")
    print(
        "Declarate în date/citate_exceptii.csv: "
        + "; ".join(f"{motiv}: {numar}" for motiv, numar in sorted(motive.items()))
    )
    fara_text = [r for r in rezultate if r["stare"] == "indisponibil"]
    if fara_text:
        pe_surse = Counter(sursa for r in fara_text for sursa in r["sursa"].split(", "))
        print(
            f"Necontrolate: {len(fara_text)} citate, deoarece textul-sursă nu se află în "
            "texte_externe/ (vezi texte/README.md). Pe surse, un citat putând "
            "trimite la mai multe: "
            + "; ".join(f"{sursa}: {numar}" for sursa, numar in pe_surse.most_common())
        )


def afiseaza_detaliile(rezultate):
    """Câte un rând pentru fiecare citat: locul din document, starea și locul din sursă."""
    for r in rezultate:
        stare = r["stare"]
        if "motiv" in r:
            stare += ", " + r["motiv"]
        print(
            f"  {r['doc']}:{r['linie']} [{stare}] „{r['citat'][:70]}” "
            f"{r['sursa'] or ''} {r['loc'] or ''}"
        )


def afiseaza_problemele(probleme, linkuri, nefolosite):
    """Citatele neconfirmate, linkurile greșite și declarațiile fără obiect."""
    for r in probleme:
        gasit = ""
        if r.get("gasit"):
            gasit = " | găsit: " + "; ".join(f"{sursa} {loc}" for sursa, loc in r["gasit"])
        print(
            f"  [{PROBLEME[r['stare']]}] {r['doc']}:{r['linie']} „{r['citat'][:110]}” "
            f"| indicat: {r['indicat'] or '—'}{gasit}"
        )
    for document, linie, nepotrivire in linkuri:
        print(f"  [LINK] {document}:{linie} {nepotrivire}")
    for declaratie in nefolosite:
        print(f"  [EXCEPȚIE NEFOLOSITĂ] „{declaratie['text'][:90]}”")


def main():
    """Verifică lucrarea și paginile, afișează raportul și întoarce codul 1 la orice problemă."""
    surse = incarca_surse()
    exceptii = incarca_exceptii()
    documente = {"lucrare": blocuri_md((ROOT / LUCRARE).read_text(encoding="utf-8"))}
    for pagina in PAGINI:
        documente[pagina] = blocuri_html((ROOT / pagina).read_text(encoding="utf-8"))

    rezultate = []
    linkuri = []
    for nume, blocuri in documente.items():
        ale_documentului, gresite = verifica_document(nume, blocuri, surse, exceptii)
        rezultate += ale_documentului
        linkuri += gresite
    accepta_repetarile(rezultate)

    print("=== CONTROLUL CITATELOR DIN LUCRARE ȘI DIN PAGINILE HTML ===")
    lipsa = [sursa for sursa in EXTERNE if sursa not in surse]
    print(
        f"Texte-sursă disponibile: {len(surse)}"
        + (f"; lipsesc local {len(lipsa)}" if lipsa else "")
    )
    afiseaza_tabelul(documente, rezultate)
    afiseaza_totalurile(rezultate)
    if "--detalii" in sys.argv:
        afiseaza_detaliile(rezultate)

    probleme = [r for r in rezultate if r["stare"] in PROBLEME]
    nefolosite = []
    for declaratii in exceptii.values():
        nefolosite += [d for d in declaratii if not d["folosita"]]
    afiseaza_problemele(probleme, linkuri, nefolosite)
    if probleme or linkuri or nefolosite:
        print(
            f"\n[EROARE] {len(probleme)} citate, {len(linkuri)} linkuri, "
            f"{len(nefolosite)} excepții nefolosite."
        )
        sys.exit(1)
    print(
        "\n[OK] Fiecare citat controlat se află în sursa și la locul indicate. "
        "Interpretarea, contextul omis și exactitatea transcrierilor nu sunt verificate."
    )


if __name__ == "__main__":
    main()
