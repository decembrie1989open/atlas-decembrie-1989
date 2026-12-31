"""Testele site-ului: navigarea, planșele și forma paginilor."""

import html
import re
from html.parser import HTMLParser

import latime
import suprafete
from comun import TEXTUL, CALE_LUCRARE, RADACINA, REFERINTA, LUCRAREA, test, tinte_ipoteze

ACTORI = 30  # numărul fișelor din actori.html
MINIM_PLIABILE = 50  # sub acest număr, testul nu mai recunoaște rândurile pliabile

# Numerele capitolelor sau literele anexelor unei pagini: „Capitolele 8–10”, „Anexele A–F”.
CAPITOLELE_PAGINII = r"(?:Capitol(?:ul|ele)|Anexele) (\d+(?:–\d+)?(?:(?:, | și )\d+)*|[A-H]–[A-H])"
INCEPUTUL_PAGINII = 9000  # caracterele de după meniu în care se află numerele capitolelor


# Citirea paginilor


def text(cale):
    """Conținutul unui fișier din repository."""
    return (RADACINA / cale).read_text(encoding="utf8")


def pagini():
    """Numele paginii → conținutul ei, pentru paginile în română ale site-ului."""
    return {pagina.name: text(pagina.name) for pagina in RADACINA.glob("*.html")}


def fara_etichete(fragment):
    """Textul unui fragment HTML, cu spațiile reduse la câte unul."""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>|&nbsp;", " ", fragment)).strip()


def fara_comentarii(fragment):
    """Textul unui fragment HTML care poate cuprinde comentarii."""
    return re.sub(r"\s+", " ", re.sub(r"<!--.*?-->|<[^>]+>|&nbsp;", " ", fragment)).strip()


def titlul_paginii(pagina):
    """Titlul principal, cu etichetele lui."""
    return re.search(r"(?s)<h1[^>]*>(.*?)</h1>", pagina)[1]


def pagini_din_meniu(pagina):
    """Paginile spre care duce meniul principal, în ordine, fiecare o singură dată."""
    meniu = re.search(r"(?s)<nav\b[^>]*>.*?</nav>", pagina)[0]
    return list(dict.fromkeys(re.findall(r'href="(\w+\.html)"', meniu)))


def elementul(pagina, identificator):
    """Eticheta de deschidere a elementului cu acest id; None dacă nu există."""
    gasit = re.search(rf'<[^>]*\bid="{re.escape(identificator)}"[^>]*>', pagina)
    return gasit and gasit[0]


# Figurile, linkurile și adresele


def figuri_fara_fisier():
    """Imaginile din lucrare care nu au fișier."""
    director = (RADACINA / CALE_LUCRARE).parent
    imagini = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", TEXTUL)
    return [f"figura {cale} lipsește" for cale in imagini if not (director / cale).exists()]


def figuri_citate_gresit():
    """Trimiterile din lucrare la o figură pe care lucrarea nu o cuprinde."""
    existente = set(re.findall(r"!\[Figura (\d+) ", TEXTUL))
    citate = set(re.findall(r"\bFigura ([A-Z]?\d+[A-Z]?)\b", TEXTUL))
    return [f"Figura {numar} este citată, dar nu există" for numar in sorted(citate - existente)]


def linkuri_rupte():
    """Linkurile și imaginile site-ului care duc la un fișier sau la o ancoră inexistentă."""
    continut = pagini()
    ancore = {nume: set(re.findall(r'\bid="([^"]+)"', p)) for nume, p in continut.items()}
    erori = []
    for nume, pagina in continut.items():
        for legatura in re.findall(r'(?:href|src)="([^"]+)"', pagina):
            if re.match(r"\w+:|//", legatura) or "${" in legatura:
                continue  # adresele externe și cele compuse de program în pagină
            adresa, _, ancora = legatura.partition("#")
            fisier = (adresa or nume).split("?")[0]
            if not (RADACINA / fisier).exists():
                erori.append(f"{nume}: {legatura} nu există")
            elif ancora and fisier in ancore and ancora not in ancore[fisier]:
                erori.append(f"{nume}: ancora #{ancora} nu există în {fisier}")
    return erori


@test("Figurile, linkurile interne și ancorele există")
def figuri_si_linkuri():
    return figuri_fara_fisier() + figuri_citate_gresit() + linkuri_rupte()


@test("Adresele publicate în v4.0 duc în continuare la o secțiune")
def adrese_publicate():
    """PDF-urile și citările vechi trimit la aceste adrese.

    O secțiune mutată lasă în urmă un <span id data-moved>, care arată noua ei adresă.
    """
    continut = pagini()
    erori = []
    for adresa in (REFERINTA / "adrese_publicate.txt").read_text(encoding="utf8").split():
        fisier, ancora = adresa.split("#")
        sectiune = elementul(continut.get(fisier, ""), ancora)
        if not sectiune:
            erori.append(f"{adresa}: adresa nu mai există")
            continue
        mutata = re.search(r'data-moved="([^"]+)"', sectiune)
        if mutata:
            fisier_nou, _, ancora_noua = mutata[1].partition("#")
            sectiune_noua = elementul(continut.get(fisier_nou or fisier, ""), ancora_noua)
            if not sectiune_noua or "data-moved" in sectiune_noua:
                erori.append(f"{adresa}: trimite la {mutata[1]}, care nu există sau este mutată")
    return erori


# Planșele


def legendele_planselor():
    """Imaginea → legenda ei, din lucrare, fără figurile explicative.

    Planșa conducerii este redată ca text, deci imaginea ei stă alături de figurile explicative.
    """
    figuri = re.findall(r"!\[(Figura \d[^\]]+)\]\(([^)]+)\)", LUCRAREA)
    return {
        cale.split("../")[-1]: legenda
        for legenda, cale in figuri
        if "/scheme/" not in cale or cale.endswith("/scheme/e3.png")
    }


def lista_mariri():
    """Perechile (imagine, legendă) din assets/site.js, în ordinea în care se măresc planșele."""
    return re.findall(r'src:"(figuri/[^"]+)", cap:"([^"]+)"', text("assets/site.js"))


def erori_lista_mariri(lista, legende):
    """Lista din assets/site.js cuprinde toate planșele, cu legendele din lucrare."""
    erori = [
        f"{imagine}: legenda de pe site nu este cea din lucrare"
        for imagine, legenda in lista
        if legende.get(imagine) != legenda
    ]
    return erori + [
        f"{imagine} lipsește din lista planșelor"
        for imagine in legende
        if imagine not in dict(lista)
    ]


def eroare_ipoteza(plansa, numar, adresa, tinte):
    """Eticheta, enunțul și linkul unei planșe trebuie să se refere la aceeași ipoteză."""
    eticheta = re.search(r'class="car-et">([^<]+)', plansa)[1]
    enunt = re.search(r"enunt ([IVX]+)", plansa)
    if not enunt:
        return []
    ipoteza = enunt[1]
    if eticheta == f"Ipoteza {ipoteza}" and adresa == tinte.get(ipoteza):
        return []
    return [
        f"Figura {numar}: eticheta „{eticheta}”, enunțul Ipotezei {ipoteza} "
        f"și linkul {adresa} nu se potrivesc"
    ]


def erori_plansa(plansa, miniatura, pozitie, imagini_marite, legende, tinte):
    """Imaginea, legenda, mărirea, miniatura, poziția și linkul unei planșe din carusel.

    `pozitie` este textul „1 din 15”; `imagini_marite`, imaginile din assets/site.js.
    """
    imagine = re.search(r'<img src="([^"]+)"', plansa)[1]
    numar = re.search(r"<strong>Figura (\w+)</strong>", plansa)[1]
    mariri = {int(i) for i in re.findall(r"openLightboxByIdx\((\d+)\)", plansa)}
    analiza = re.search(r'<a href="([^"#]+)#([^"]+)">Analiza', plansa)
    erori = []
    if not legende.get(imagine, "").startswith(f"Figura {numar} —"):
        erori.append(f"planșa {pozitie.split()[0]}: imaginea {imagine} are legenda Figurii {numar}")
    if not analiza:
        return erori + [f"Figura {numar}: lipsește legătura „Analiza” către capitol"]
    if {imagini_marite[i] for i in mariri} != {imagine}:
        erori.append(f"Figura {numar}: mărirea deschide altă planșă")
    numar_anuntat, titlu_anuntat, imagine_mica, numar_scris, titlu_scris = miniatura
    aceeasi_imagine = imagine_mica == imagine.rsplit("/", 1)[1]
    aceeasi_figura = numar_anuntat == numar_scris == numar and aceeasi_imagine
    if not aceeasi_figura or titlu_anuntat != titlu_scris:
        erori.append(f"Figura {numar}: miniatura este {miniatura}")
    if f'aria-label="{pozitie}"' not in plansa:
        erori.append(f"Figura {numar}: poziția din carusel este greșită")
    fisier, ancora = analiza.groups()
    erori += eroare_ipoteza(plansa, numar, f"{fisier}#{ancora}", tinte)
    if f'id="{ancora}"' not in text(fisier):
        erori.append(f"Figura {numar}: {fisier}#{ancora} nu există")
    return erori


@test("Caruselul cuprinde toate planșele, cu numărul, legenda, imaginea și ipoteza lor")
def carusel():
    lista, legende, tinte = lista_mariri(), legendele_planselor(), tinte_ipoteze()
    prima_pagina = text("index.html")
    planse = re.findall(r'(?s)<figure class="car-pag".*?</figure>', prima_pagina)
    miniaturi = re.findall(
        r'class="car-mini" aria-label="Figura (\w+), ([^"]+)">'
        r'<img src="figuri/mini/([^"]+)"[^>]*/><span><b>(\w+)</b> ([^<]+)</span>',
        prima_pagina,
    )
    erori = erori_lista_mariri(lista, legende)
    if not len(planse) == len(miniaturi) == len(legende):
        erori.append(
            f"{len(legende)} planșe în lucrare, {len(planse)} în carusel, "
            f"{len(miniaturi)} miniaturi"
        )
    imagini_marite = [imagine for imagine, _ in lista]
    for i, (plansa, miniatura) in enumerate(zip(planse, miniaturi), 1):
        pozitie = f"{i} din {len(planse)}"
        erori += erori_plansa(plansa, miniatura, pozitie, imagini_marite, legende, tinte)
    return erori


# Prima pagină și titlurile

SECTIUNI_PRIMA_PAGINA = [
    "planse",
    "metoda",
    "ipoteze",
    "sinteza",
    "intrebari-metodologice",
    "cuprins",
    "despre",
    "citare",
]


def erori_ordinea_sectiunilor():
    """Secțiunile primei pagini există și stau în ordine, cu ipotezele înaintea rezultatelor."""
    prima_pagina = text("index.html")
    pozitii = [
        prima_pagina.find(f'<section id="{sectiune}"' if sectiune != "planse" else 'id="planse"')
        for sectiune in SECTIUNI_PRIMA_PAGINA
    ]
    if -1 not in pozitii and pozitii == sorted(pozitii):
        return []
    ordinea = [sectiune for _, sectiune in sorted(zip(pozitii, SECTIUNI_PRIMA_PAGINA))]
    return [f"index.html: ordinea secțiunilor {ordinea}, nu {SECTIUNI_PRIMA_PAGINA}"]


def titluri():
    """Perechile (locul, titlul) din lucrare și de pe site."""
    in_lucrare = (
        re.findall(r"(?m)^#{2,4} (.+)$", LUCRAREA)
        + re.findall(r"(?m)^\*\*([^*\n]{4,90}[.?])\*\*", LUCRAREA)  # titlurile de paragraf
        + re.findall(r"!\[Figura \d+ — ([^\]]+)\]", LUCRAREA)
    )
    gasite = [("lucrarea", titlu) for titlu in in_lucrare]
    for nume, pagina in sorted(pagini().items()):
        for titlu in re.findall(r"(?s)<h[2-4][^>]*>(.*?)</h[2-4]>", pagina):
            gasite.append((nume, titlu))
    return gasite


def titlu_fara_numar(titlu):
    """Titlul fără etichete, marcaje Markdown și numărul capitolului, al ipotezei sau al anexei."""
    simplu = html.unescape(re.sub(r"<[^>]+>|[*`]", "", titlu))
    simplu = re.sub(r"\s+", " ", simplu).strip()
    return re.sub(r"^(?:\d+\.|[IVX]+\.|[A-Z]\.\d+)\s*", "", simplu)


@test(
    "Prima pagină prezintă obiectul și ipotezele înaintea rezultatelor, "
    "iar titlurile nu sunt întrebări sau propoziții colocviale"
)
def prima_pagina_si_titlurile():
    erori = erori_ordinea_sectiunilor()
    for locul, titlu in titluri():
        titlu = titlu_fara_numar(titlu)
        interogativ = re.match(r"(?:Ce|Cine|Cum|Cât|Câte|Câți|De ce|De unde|Unde|Când)\b", titlu)
        if titlu.endswith("?") or interogativ:
            erori.append(f"{locul}: „{titlu[:90]}”")
    return erori


# Forma paginilor

# Clasele folosite de scripturi sau ca repere, fără înfățișare proprie.
FARA_STIL = {
    "prev",
    "fisa-id",
    "rel-t",
    "biblio",
    "chip-n",
    "sort-ind",
    "t1",
    "r1",
    "r2",
    "r3",
}


def clase_cu_stil(stil):
    """Numele claselor pomenite într-o foaie de stil."""
    return set(re.findall(r"\.(-?[A-Za-z_][\w-]*)", stil))


@test("Fiecare clasă folosită pe site are un stil")
def clase_fara_stil():
    comune = clase_cu_stil(text("assets/site.css") + text("assets/figuri.css"))
    erori = []
    for nume, pagina in sorted(pagini().items()):
        folosite = set()
        for atribut in re.findall(r'class="([^"${}]*)"', pagina):
            folosite.update(atribut.split())
        ale_paginii = clase_cu_stil(" ".join(re.findall(r"(?s)<style.*?</style>", pagina)))
        for clasa in sorted(folosite - comune - ale_paginii - FARA_STIL):
            if not re.fullmatch(r"fx-[mgce]\d+", clasa):  # clasa proprie a unei figuri, ca reper
                erori.append(f"{nume}: clasa „{clasa}” nu are stil")
    return erori


@test("Niciun element nu iese din ecran, de la 360 la 1440 px", "publicare")
def elemente_in_ecran():
    import genereaza_figuri  # directorul scripturilor este adăugat la cale de suprafete.py

    try:
        chromium = genereaza_figuri.chrome()
    except SystemExit:
        return None  # pe GitHub nu există Chromium
    return latime.depasiri(RADACINA, chromium)


# Fotografiile actorilor

REZERVATE = "Drepturile aparțin titularului"


def fise_actori(pagina):
    """Identificatorul actorului → fișa lui din actori.html."""
    fise = re.finditer(
        r'<details class="actor" id="actor-([a-z-]+)"(.*?)(?=<details class="actor|</section>)',
        pagina,
        re.S,
    )
    return {fisa[1]: fisa[2] for fisa in fise}


def fotografii_fara_pereche(pagina, fotografii):
    """Fotografiile nefolosite și cele care lipsesc din director."""
    folosite = set(re.findall(r"img-actori/([a-z-]+)\.jpg", pagina))
    erori = []
    for nume in sorted(fotografii ^ folosite):
        problema = "nefolosită în actori.html" if nume in fotografii else "lipsește"
        erori.append(f"img-actori/{nume}.jpg: {problema}")
    return erori


def credit_complet(credit):
    """Creditul arată licența liberă ori sursa, regimul juridic și temeiul identificării."""
    if "Wikimedia Commons" in credit and 'rel="noopener license"' in credit:
        return True
    return (
        "Identificare: " in credit
        and "nu intră sub licența CC BY 4.0" in credit
        and 'href="http' in credit
    )


def erori_credite(pagina, fise, fotografii):
    """Fiecare fișă cu fotografie are un credit complet, repetat în lista creditelor."""
    erori = []
    for actor, fisa in fise.items():
        gasit = re.search(r"<figcaption>(.*?)</figcaption>", fisa, re.S)
        credit = gasit[1] if gasit else ""
        if (actor in fotografii) != bool(credit):
            erori.append(f"{actor}: fotografie fără credit sau credit fără fotografie")
            continue
        if not credit:
            continue
        if f"img-actori/{actor}.jpg" not in fisa:
            erori.append(f"{actor}: fișa arată altă fotografie")
        if pagina.count(credit) < 2:
            erori.append(f"{actor}: creditul lipsește din lista „Creditele fotografiilor”")
        if not credit_complet(credit):
            erori.append(f"{actor}: credit fără regim juridic, sursă sau temeiul identificării")
    return erori


def erori_retragere_si_metadate(fise, fotografii):
    """Mențiunea retragerii la cerere, în fișă, și metadatele fișierului.

    Din 27.12.2026 (hotărârea autorului) se publică și imaginile cu drepturi rezervate, dar
    creditul trebuie să spună cum se retrag.
    """
    erori = []
    for nume in fotografii:
        fisa = fise.get(nume, "")
        if REZERVATE in fisa and "se retrage la cererea lui" not in fisa:
            erori.append(
                f"{nume}: imagine cu drepturi rezervate, fără mențiunea retragerii la cerere"
            )
        if b"Exif" in (RADACINA / f"img-actori/{nume}.jpg").read_bytes()[:4000]:
            erori.append(f"{nume}.jpg: a păstrat metadatele fișierului original")
    return erori


def eroare_numarul_rezervatelor(pagina, numar):
    """Numărul imaginilor cu drepturi rezervate este cel anunțat în text."""
    anuntat = re.search(
        r"iar (\d+) au drepturi rezervate și se retrag la cererea titularului", pagina
    )
    if numar == (int(anuntat[1]) if anuntat else 0):
        return []
    in_text = anuntat[1] if anuntat else "niciuna"
    return [f"actori.html: {numar} imagini cu drepturi rezervate, în text {in_text}"]


def erori_arhiva(fise, fotografii):
    """Imaginile cu drepturi rezervate, și numai ele, lipsesc din arhiva versiunii.

    Hotărârea autorului, 27.12.2026.
    """
    rezervate = {nume for nume in fotografii if REZERVATE in fise.get(nume, "")}
    excluse = set(
        re.findall(r"^img-actori/([a-z-]+)\.jpg export-ignore$", text(".gitattributes"), re.M)
    )
    erori = []
    for nume in sorted(rezervate ^ excluse):
        if nume in rezervate:
            problema = "imagine cu drepturi rezervate, care ar intra în arhiva versiunii"
        else:
            problema = "exclusă din arhivă, deși nu are drepturi rezervate"
        erori.append(f"{nume}: {problema}")
    return erori


def erori_mentiuni(exista_rezervate):
    """Licența și prezentările spun că fotografiile au alt regim juridic."""
    erori = []
    if exista_rezervate and "drepturi rezervate" not in text("LICENSE"):
        erori.append("LICENSE: nu pomenește imaginile cu drepturi rezervate")
    return erori + [
        f"{fisier}: nu spune că fotografiile au alt regim juridic"
        for fisier in ("LICENSE", "README.md", ".zenodo.json", "index.html")
        if "img-actori/" not in text(fisier)
    ]


@test("Fiecare fotografie are autor, sursă, regim juridic și temeiul identificării")
def fotografii_actori():
    pagina = text("actori.html")
    fotografii = {imagine.stem for imagine in (RADACINA / "img-actori").glob("*.jpg")}
    fise = fise_actori(pagina)
    rezervate = sum(REZERVATE in fisa for fisa in fise.values())
    erori = []
    if len(fise) != ACTORI:
        erori.append(f"actori.html: {len(fise)} fișe, nu {ACTORI}")
    return (
        erori
        + fotografii_fara_pereche(pagina, fotografii)
        + erori_credite(pagina, fise, fotografii)
        + erori_retragere_si_metadate(fise, fotografii)
        + eroare_numarul_rezervatelor(pagina, rezervate)
        + erori_arhiva(fise, fotografii)
        + erori_mentiuni(rezervate > 0)
    )


# Tabelele

# Elementele HTML fără etichetă de închidere.
FARA_INCHIDERE = {"img", "br", "hr", "meta", "link", "input", "source", "wbr"}


class CautatorDeTabele(HTMLParser):
    """Reține rândurile la care un tabel începe în interiorul unei coloane („spread”)."""

    def __init__(self):
        super().__init__()
        self.deschise = []  # clasele elementelor deschise, din exterior spre interior
        self.randuri = []

    def handle_starttag(self, tag, attrs):
        clase = (dict(attrs).get("class") or "").split()
        in_coloana = any("spread" in clasele_lui for clasele_lui in self.deschise)
        if "table-card" in clase and in_coloana:
            self.randuri.append(self.getpos()[0])
        if tag not in FARA_INCHIDERE:
            self.deschise.append(clase)

    def handle_endtag(self, tag):
        if tag not in FARA_INCHIDERE and self.deschise:
            self.deschise.pop()


@test("Tabelele de pe site nu stau într-o coloană îngustă")
def tabele_in_coloane():
    erori = []
    for nume, pagina in sorted(pagini().items()):
        cautator = CautatorDeTabele()
        cautator.feed(pagina)
        erori += [
            f"{nume}:{rand}: tabel în interiorul unei coloane; se mută după închiderea ei"
            for rand in cautator.randuri
        ]
    return erori


# Cuprinsul primei pagini


def capitolele_si_figurile_lor():
    """Capitolele și anexele lucrării, în ordine, și figurile fiecăruia."""
    capitol = None
    capitole, figuri = [], {}
    for rand in LUCRAREA.split("\n"):
        if titlu := re.match(r"## (?:(\d+)\.|Anexa ([A-H])\b)", rand):
            capitol = titlu[1] or titlu[2]
            capitole.append(capitol)
        elif figura := re.match(r"!\[Figura (\d+) ", rand):
            figuri.setdefault(capitol, set()).add(int(figura[1]))
    return capitole, figuri


def grupuri_din_cuprins(prima_pagina):
    """Pagina → grupul ei din cuprins, ca perechi, în ordinea afișării."""
    inceput = prima_pagina.index('<div class="toc-grid">')
    cuprins = prima_pagina[inceput : prima_pagina.index("</section>", inceput)]
    grupuri = re.split(r'<div class="toc-group[ "]', cuprins)[1:]
    return [(re.search(r'class="toc-group-cta" href="([^"]+)"', grup)[1], grup) for grup in grupuri]


def figuri_indicate(rand):
    """Numerele figurilor din încheierea „(Fig. 3–5)” a unui rând din cuprins."""
    incheiere = re.search(r"\(Fig\. ([\d–, și]+)\)$", rand)
    numere = set()
    for prima, ultima in re.findall(r"(\d+)(?:–(\d+))?", incheiere[1] if incheiere else ""):
        numere.update(range(int(prima), int(ultima or prima) + 1))
    return numere


def randuri_din_cuprins(grup):
    """Rândurile unui grup: adresa, capitolele („7, 20”), textul și figurile indicate."""
    gasite = re.findall(
        r'(?s)<li><a href="([^"]+)"><span class="tl-code">(.*?)</span>\s*<span>(.*?)</span></a>',
        grup,
    )
    randuri = []
    for adresa, capitole, continut in gasite:
        rand = fara_comentarii(continut)
        randuri.append((adresa, fara_comentarii(capitole), rand, figuri_indicate(rand)))
    return randuri


def erori_grup(fisier, grup, figuri):
    """Titlul grupului este cel al paginii, iar rândurile duc la secțiuni și figuri existente."""
    pagina = text(fisier)
    titlu = fara_comentarii(titlul_paginii(pagina))
    titlu_grup = fara_comentarii(re.search(r"(?s)<h3>(.*?)</h3>", grup)[1])
    erori = []
    if not titlu.startswith(titlu_grup):
        erori.append(f"{fisier} este numită „{titlu_grup}”, iar titlul ei este „{titlu}”")
    for adresa, capitole, rand, indicate in randuri_din_cuprins(grup):
        if adresa.split("#")[0] != fisier:
            erori.append(f"{fisier}: rândul „{rand}” duce la {adresa}")
        if "#" in adresa and f'id="{adresa.split("#")[1]}"' not in pagina:
            erori.append(f"{adresa} nu există")
        din_lucrare = set()
        for capitol in capitole.split(", "):
            din_lucrare |= figuri.get(capitol, set())
        if indicate and indicate != din_lucrare:
            erori.append(f"capitolul {capitole}: figurile indicate sunt {sorted(indicate)}")
    return erori


def omisiuni_din_cuprins(grupuri, capitole, figuri):
    """Capitolele, anexele și figurile lucrării care nu apar în cuprins."""
    prezente = {}
    for _, grup in grupuri:
        for _, coduri, _, indicate in randuri_din_cuprins(grup):
            for capitol in coduri.split(", "):
                prezente.setdefault(capitol, set()).update(indicate)
    erori = [
        f"capitolul sau anexa {capitol} lipsește din cuprins"
        for capitol in capitole
        if capitol not in prezente
    ]
    return erori + [
        f"capitolul {capitol}: figurile {sorted(numere)} nu sunt indicate"
        for capitol, numere in figuri.items()
        if capitol in prezente and not numere <= prezente[capitol]
    ]


@test("Cuprinsul primei pagini corespunde meniului, capitolelor și figurilor")
def cuprinsul_primei_pagini():
    prima_pagina = text("index.html")
    grupuri = grupuri_din_cuprins(prima_pagina)
    capitole, figuri = capitolele_si_figurile_lor()
    cerute = pagini_din_meniu(prima_pagina)[1:]  # fără prima pagină
    prezente = [fisier for fisier, _ in grupuri]
    erori = []
    if prezente != cerute:
        erori.append(f"grupurile sunt {prezente}, iar meniul cere {cerute}")
    for fisier, grup in grupuri:
        erori += erori_grup(fisier, grup, figuri)
    return erori + omisiuni_din_cuprins(grupuri, capitole, figuri)


# Linkurile de la sfârșitul paginilor


def erori_meniuri(meniuri):
    """Meniul are aceeași ordine pe toate paginile și le cuprinde pe toate."""
    ordinea = meniuri["index.html"]
    erori = [
        f"{nume}: meniul are altă ordine" for nume, meniu in meniuri.items() if meniu != ordinea
    ]
    if set(meniuri) != set(ordinea):
        erori.append(f"meniul nu cuprinde {sorted(set(meniuri) - set(ordinea))}")
    return erori


def linkuri_de_final(pagina):
    """Linkurile către secțiunea anterioară și următoare: (sensul, adresa, titlul, subtitlul)."""
    benzi = re.findall(r'(?s)<nav class="pager-band".*?</nav>', pagina)
    if len(benzi) != 1:
        return []
    return re.findall(
        r'(?s)<a class="pager-link (prev|next)" href="([^"]+)">.*?class="pager-title">(.*?)</span>'
        r'\s*<span class="pager-sub">(.*?)</span>',
        benzi[0],
    )


def capitolele_anuntate(pagina):
    """Prima mențiune a capitolelor, după meniu, ca potrivire; None dacă lipsește."""
    dupa_meniu = pagina[pagina.index("</nav>") :][:INCEPUTUL_PAGINII]
    return re.search(CAPITOLELE_PAGINII, fara_etichete(dupa_meniu))


def erori_prezentare(nume, linkuri, titluri_pagini, capitole):
    """Titlul și capitolele din fiecare link sunt cele ale paginii spre care duce."""
    erori = []
    for _, tinta, titlu, subtitlu in linkuri:
        titlul_tintei = titluri_pagini.get(tinta)
        if tinta != "index.html" and not (titlul_tintei or "").startswith(fara_etichete(titlu)):
            erori.append(
                f"{nume}: {tinta} este numită „{titlu}”, iar titlul ei este „{titlul_tintei}”"
            )
        in_link = re.search(CAPITOLELE_PAGINII, subtitlu)
        in_pagina = capitole.get(tinta)
        if in_link and (not in_pagina or in_link[1] != in_pagina[1]):
            cuprinde = in_pagina and in_pagina[0]
            erori.append(f"{nume}: {tinta} cuprinde {cuprinde}, nu {in_link[0]}")
    return erori


@test("Linkurile de la sfârșitul paginilor urmează ordinea meniului")
def linkurile_de_la_sfarsit():
    continut = pagini()
    meniuri = {nume: pagini_din_meniu(pagina) for nume, pagina in continut.items()}
    titluri_pagini = {
        nume: fara_etichete(titlul_paginii(pagina)) for nume, pagina in continut.items()
    }
    capitole = {nume: capitolele_anuntate(pagina) for nume, pagina in continut.items()}
    erori = erori_meniuri(meniuri)
    ordinea = meniuri["index.html"]
    for i, nume in enumerate(ordinea):
        linkuri = linkuri_de_final(continut[nume])
        cerute = [("next", ordinea[(i + 1) % len(ordinea)])]
        if i > 0:
            cerute.insert(0, ("prev", ordinea[i - 1]))
        existente = [(sens, tinta) for sens, tinta, _, _ in linkuri]
        if existente != cerute:
            erori.append(f"{nume}: linkurile duc la {existente}, iar meniul cere {cerute}")
        erori += erori_prezentare(nume, linkuri, titluri_pagini, capitole)
    return erori


# Rândurile pliabile


def reguli_titluri_pliabile(stil):
    """Perechile (selector, declarații) privind <summary>, fără comentarii și fără tipărire."""
    stil = re.sub(r"(?s)/\*.*?\*/|@media print \{(?:[^{}]*\{[^{}]*\})*\s*\}", "", stil)
    return [
        (selector.strip(), declaratii)
        for selector, declaratii in re.findall(r"([^{}]+)\{([^{}]*)\}", stil)
        if "summary" in selector and "::" not in selector
    ]


def eroare_semnul_general(stil):
    """Regulile comune dau un semn rândului închis și altul celui deschis."""
    reguli = dict(reguli_titluri_pliabile(stil))
    inchis, deschis = (
        re.search(r'background-image: url\("data:image/svg[^"]+"\)', reguli.get(selector, ""))
        for selector in ("main details > summary", "main details[open] > summary")
    )
    if inchis and deschis and inchis[0] != deschis[0]:
        return []
    return [
        "assets/site.css: lipsește semnul general sau este același la rândul închis "
        "și la cel deschis"
    ]


def reguli_care_sterg_semnul(nume, stil):
    """O regulă proprie nu are voie să șteargă semnul; relațiile dintre actori au săgeata lor."""
    erori = []
    for selector, declaratii in reguli_titluri_pliabile(stil):
        if not re.search(r"(?:^|[;\s])background\s*:|background-image\s*:\s*none", declaratii):
            continue
        are_sageata = selector.endswith("details.rel > summary") and re.search(
            r'\.rel summary::before \{ content: ""', text("actori.html")
        )
        if not are_sageata:
            erori.append(f"{nume}: „{selector}” șterge semnul")
    return erori


def erori_asezare(nume, pagina, pliabile):
    """Rândurile pliabile stau în <main>, unde se aplică stilul comun, și încep cu un titlu."""
    continutul = re.search(r"(?s)<main\b.*</main>", pagina)
    in_continut = len(re.findall(r"<details\b", continutul[0] if continutul else ""))
    cu_titlu = len(re.findall(r"<details\b[^>]*>\s*<summary\b", pagina))
    erori = []
    if pliabile and (in_continut != pliabile or "assets/site.css" not in pagina):
        erori.append(
            f"{nume}: {pliabile - in_continut} rânduri pliabile sunt în afara conținutului "
            "sau pagina nu încarcă stilul comun"
        )
    if cu_titlu != pliabile:
        erori.append(f"{nume}: {pliabile - cu_titlu} rânduri pliabile nu au titlu")
    return erori


@test("Fiecare rând pliabil de pe site are un semn vizibil")
def randuri_pliabile():
    stil_comun = text("assets/site.css")
    erori = eroare_semnul_general(stil_comun)
    erori += reguli_care_sterg_semnul("assets/site.css", stil_comun)
    total = 0
    for nume, pagina in sorted(pagini().items()):
        pliabile = len(re.findall(r"<details\b", pagina))
        total += pliabile
        stilul_paginii = "\n".join(re.findall(r"(?s)<style[^>]*>(.*?)</style>", pagina))
        erori += reguli_care_sterg_semnul(nume, stilul_paginii)
        erori += erori_asezare(nume, pagina, pliabile)
    if total < MINIM_PLIABILE:
        erori.append(f"numai {total} rânduri pliabile")
    return erori


# Textele paginilor

IPOTEZE = "I II III IV V VI VII VIII IX X".split()


@test("Textul introductiv al unei pagini prezintă ipotezele ei")
def textul_introductiv():
    erori = []
    for nume in ("pilon2.html", "pilon3.html"):
        pagina = text(nume)
        prima, ultima = re.search(r"Ipotezele ([IVX]+)–([IVX]+)</span>", pagina).groups()
        ale_paginii = set(IPOTEZE[IPOTEZE.index(prima) : IPOTEZE.index(ultima) + 1])
        introducere = re.search(r'(?s)<p class="page-lead">(.*?)</p>', pagina)[1]
        prezentate = set(re.findall(r"\(([IVX]+)[,)]", introducere))
        if prezentate != ale_paginii:
            erori.append(
                f"{nume}: pagina are {sorted(ale_paginii)}, textul introductiv {sorted(prezentate)}"
            )
    return erori


@test("Descrierea paginii anexelor numește toate anexele redate în pagină")
def anexele_din_descriere():
    """Descrierea este scrisă de mână, deci o anexă nouă poate lipsi din ea."""
    pagina = text("anexe.html")
    redate = set(re.findall(r'<div class="kicker">Anexa ([A-Z])</div>', pagina))
    erori = []
    for atribut in ('name="description"', 'property="og:description"'):
        descriere = re.search(rf'<meta {atribut} content="Anexele ([A-Z, și]+) ale ', pagina)
        numite = set(re.findall(r"[A-Z]", descriere[1])) if descriere else set()
        if numite != redate:
            erori.append(
                f"anexe.html, {atribut}: numește {sorted(numite)}, pagina redă {sorted(redate)}"
            )
    return erori


def note_repetate(nume, pagina):
    """Notele de tabel care apar de mai multe ori pe aceeași pagină."""
    note = [
        re.sub(r"<[^>]+>", "", nota).strip()
        for nota in re.findall(r'<p class="table-note"[^>]*>(.*?)</p>', pagina, re.S)
    ]
    return [
        f"{nume}: nota „{nota[:70]}” apare de {note.count(nota)} ori"
        for nota in sorted(set(note))
        if nota and note.count(nota) > 1
    ]


def note_fara_tabel(nume, pagina):
    """Zonele preluate din lucrare numai ca text, dar care conțin nota unui tabel."""
    zone = re.findall(r"<!-- lucrare: ([^>]*?) -->(.*?)<!-- /lucrare -->", pagina, re.S)
    return [
        f"{nume}: zona „{zona}” are în text o notă fără tabelul ei"
        for zona, continut in zone
        if re.search(r"\| (?:text|intro)\b", zona)
        and "tabele" not in zona
        and 'class="table-note"' in continut
    ]


@test("Nota unui tabel stă sub tabelul ei și apare o singură dată pe pagină")
def notele_tabelelor():
    erori = []
    for nume, pagina in sorted(pagini().items()):
        erori += note_repetate(nume, pagina) + note_fara_tabel(nume, pagina)
    return erori


@test("Textul site-ului este cel din lucrare")
def textul_site_ului():
    lucrarea, erata, celelalte = suprafete.suprafete(figuri=False)
    diferente_admise, *_ = suprafete.admise()
    comparate, erori = suprafete.text_vechi(lucrarea, celelalte, diferente_admise, erata)
    if not erori:
        return []
    return [f"{len(erori)} din {comparate} fraze ale site-ului diferă de lucrare:"] + erori
