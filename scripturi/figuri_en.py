"""Figurile versiunii scurte în engleză: aceleași figuri și cifre, cu textele traduse.

Figurile provin din genereaza_figuri.py, iar harta, din generate_macro_figures.py. Programul nu se
rulează singur: genereaza_figuri.py cheamă figura() și harta() și scrie imaginile din
figuri/scheme-en/.

Un text fără traducere oprește generarea, astfel încât o figură schimbată în română nu poate
rămâne netradusă.
"""

import re

# Figurile care apar în versiunea scurtă
CHEI = ("M8", "M1", "M2", "M3", "M4", "M5", "C2")

# T cuprinde traducerile: textul din figura românească, urmat de cel din figura engleză. Numele este
# folosit și de genereaza_figuri.py, pentru amprenta hărții.
T = {
    # M8. Corpusul
    "Cele 43 de surse, după momentul redactării": "The 43 sources, by time of writing",
    "Decembrie 1989": "December 1989",
    "stenograme, telegrame, primele două numere ale Monitorului Oficial": (
        "transcripts, telegrams, the first two issues of the Official Gazette"
    ),
    "cuvinte": "words",
    "cele 13 volume ale fondului SRI": "the 13 volumes of the SRI file",
    "Raportul Senatului și o sentință a Curții Supreme de Justiție": (
        "the Senate Report and one judgment of the Supreme Court of Justice"
    ),
    "un raport, șase hotărâri CEDO, două rechizitorii și o mărturie": (
        "one report, six ECtHR judgments, two indictments and one testimony"
    ),
    "Incluse în repository: 33 de texte, 714.376 de cuvinte": (
        "Included in the repository: 33 texts, 714,376 words"
    ),
    "Indicate prin link: 10 surse, 686.526 de cuvinte": (
        "Indicated by link: 10 sources, 686,526 words"
    ),
    # M1. Testul prin permutare
    (
        "Dacă cele 18 garnizoane ar fi împărțite la întâmplare între cele 40 de județe, ce "
        "diferență ar apărea între medii?"
    ): (
        "If the 18 garrisons were assigned at random to the 40 counties, what difference between "
        "the means would appear?"
    ),
    "Diferența reală: 18,10": "Real difference: 18.10",
    "o singură împărțire din 20.000 a produs o diferență cel puțin egală": (
        "one random assignment in 20,000 produced a difference at least as large"
    ),
    (
        "Orizontal: diferența dintre media județelor cu garnizoane majore și media celorlalte, în "
        "morți pe județ. Vertical: numărul împărțirilor."
    ): (
        "Horizontal: difference between the mean of counties with major garrisons and the mean of "
        "the others, in deaths per county. Vertical: number of assignments."
    ),
    # M2. Pasajul comun a două documente
    "Același pasaj despre Craiova, în două documente oficiale": (
        "The same passage about Craiova in two official documents (in Romanian)"
    ),
    "Raportul Senatului": "Senate Report",
    "Partea VII, L712": "Part VII, L712",
    "Rechizitoriul din 2019, fără indicarea sursei": "2019 indictment, source not indicated",
    "Marcat": "Marked",
    ": șirurile identice de cel puțin șapte cuvinte.": (
        ": identical sequences of at least seven words."
    ),
    "Nemarcat: diferențele dintre cele două texte.": (
        "Unmarked: what differs between the two texts."
    ),
    # M3. Etapele codificării
    "Informațiile disponibile în fiecare etapă a codificării pe text mascat": (
        "Information available at each stage of the coding of masked texts"
    ),
    "Pregătirea textelor": "Preparation of the texts",
    "Cunoaște": "Has access to",
    "Documentul întreg, cu nume și deznodământ.": "The whole document, with names and outcome.",
    "Nu face": "Does not",
    "Nu codifică.": "Does not code.",
    "Predă": "Hands over",
    "Textul mascat: etichete în locul numelor, fără victime și deznodământ.": (
        "The masked text: labels instead of names, without victims or outcome."
    ),
    "Codificarea, separat de fiecare codificator": "Coding, separately by each coder",
    "Textul mascat și regula de codificare.": "The masked text and the coding rule.",
    "Nu cunoaște": "No access to",
    "Ipoteza, numărul morților din document și codurile celorlalți.": (
        "The hypothesis, the death toll in the document and the codes of the others."
    ),
    "Limita": "Limit",
    "Orașul poate fi recunoscut: cititorii de control au recunoscut 15 dintre cele 16.": (
        "The city may be recognised: the control readers recognised 15 of the 16."
    ),
    "Calculul": "Computation",
    "Codurile, alături de bilanțul fixat dinainte.": (
        "The codes, next to the death toll fixed beforehand."
    ),
    "Nu corectează dezacordurile înaintea calculării acordului.": (
        "Does not correct disagreements before agreement is computed."
    ),
    "Publică": "Publishes",
    "Acordul inițial și rezultatul, favorabil sau nu.": (
        "The initial agreement and the result, favourable or not."
    ),
    # M4 și M5. Experimentele cu modele de limbaj
    "Frecvența identificării orașului într-un fragment fără nume": (
        "Frequency of city identification in a fragment without names"
    ),
    "la întâmplare: 5,6%": "by chance: 5.6%",
    "pragul: 15%": "threshold: 15%",
    "Claude Opus 5.6": "Claude Opus 5.6",
    "Gemini 4 Hydrogen": "Gemini 4 Hydrogen",
    "interval de 95%: 18,7–29,1%": "95% interval: 18.7–29.1%",
    "interval de 95%: 7,5–21,7%": "95% interval: 7.5–21.7%",
    (
        "Punctul arată proporția măsurată, iar linia, intervalul de 95%. Pentru ca procedura să "
        "fie numită oarbă, întreaga linie trebuia să se afle la stânga pragului."
    ): (
        "The dot shows the measured share, the line its 95% interval. For the procedure to be "
        "called blind, the whole line had to lie to the left of the threshold."
    ),
    "Modificarea codului sub influența unei informații exterioare textului": (
        "Change in the code under the influence of information external to the text"
    ),
    "Numărul morților: bilanț mic față de bilanț mare": "Number of deaths: low against high toll",
    "neglijabil": "negligible",
    "neconcludent": "inconclusive",
    "Numele orașului: fals față de adevărat": "Name of the city: false against true",
    "Un număr fără legătură cu tema: mic față de mare": "An unrelated number: low against high",
    (
        "Orizontal: diferența medie dintre coduri, pe scara de la −1 la 1. Linia arată intervalul "
        "de 90%. Fâșia verde este zona stabilită dinainte drept neglijabilă, între −0,10 și "
        "+0,10; un efect este neglijabil numai dacă întreaga linie se află în ea."
    ): (
        "Horizontal: mean difference between codes, on the scale from −1 to 1. The line shows the "
        "90% interval. The green band is the zone defined in advance as negligible, between −0.10 "
        "and +0.10; an effect is negligible only if the whole line lies within it."
    ),
    # C2. Ipotezele
    "Tipul probei și verdictul fiecărei ipoteze": (
        "Type of evidence and verdict for each hypothesis"
    ),
    "Verdictul": "Verdict",
    "Deterministă": "Deterministic",
    "calcul pe text": "computation on text",
    "Statistică": "Statistical",
    "test": "test",
    "Documentară": "Documentary",
    "lectura surselor": "reading of sources",
    "Descriptivă": "Descriptive",
    "datare": "dating",
    "Susținută": "Supported",
    "se verifică direct în documente": "verified directly in the documents",
    "Raportul și rechizitoriile au pasaje comune": "The Report and the indictments share passages",
    "Rechizitoriile numesc mai ales inculpații": "The indictments name mainly the defendants",
    "Cuvântul terorist lipsește din stenograma publicată": (
        "The word “terrorist” is absent from the published transcript"
    ),
    "condiționată de vol. XII": "conditional on vol. XII",
    "Bilanțurile oficiale conțin neconcordanțe": "Official tolls contain inconsistencies",
    "Documentele din corpus nu conțin o decizie prealabilă de intervenție sovietică": (
        "The documents in the corpus contain no prior decision on Soviet intervention"
    ),
    "în limitele corpusului": "within the limits of the corpus",
    "Documentele descriu un foc în mare măsură necontrolat": (
        "The documents describe largely uncontrolled fire"
    ),
    "Asociere robustă": "Robust association",
    "neconfirmată pe date independente": "not confirmed on independent data",
    "relație statistică, fără implicație cauzală": "statistical relation, no causal claim",
    "În date, decesele sunt asociate cu garnizoanele majore": (
        "In the data, deaths are associated with major garrisons"
    ),
    "Mecanism plauzibil": "Plausible mechanism",
    "etape atestate, frecvență necunoscută": "steps attested, frequency unknown",
    "Lipsa legăturilor și alarmele au amplificat incidentele": (
        "Missing links and alarms amplified the incidents"
    ),
    "și un test statistic": "and a statistical test",
    "Exploratorie": "Exploratory",
    "din puține cazuri, alese după cunoașterea rezultatului": (
        "from few cases, chosen once the result was known"
    ),
    "Patru condiții locale explică parțial diferențele dintre orașe": (
        "Four local conditions partly explain the differences between cities"
    ),
    "ordonare de date, fără test": "ordering of data, no test",
    "Documentele datează primele focuri la ore diferite": (
        "The documents date the first shots at different hours"
    ),
    # Harta Ipotezei I
    "Marea": "Black",
    "Neagră": "Sea",
    "URSS": "USSR",
    "București (409) și Ilfov (71): 480 de morți": "Bucharest (409) and Ilfov (71): 480 deaths",
    "neincluse în testele pe provincie (N = 40)": "not included in the provincial tests (N = 40)",
    "Morți, 22–27 dec.": "Deaths, 22–27 Dec.",
    "județ la frontiera cu URSS": "county bordering the USSR",
    "* arme distribuite civililor, potrivit surselor (4 județe din provincie)": (
        "* weapons given to civilians, according to the sources (4 provincial counties)"
    ),
    "Cadre de Securitate și morți": "Securitate staff and deaths",
    "cadre teritoriale": "county staff",
    "morți după 22 dec.": "deaths after 22 Dec.",
    "Efective mari, cel mult un mort": "Large staff, at most one death",
    "Peste 25 de morți": "More than 25 deaths",
    "° garnizoană majoră": "° major garrison",
    "Corelația cadre–morți": "Correlation staff–deaths",
    "provincie (40 de județe)": "provinces (40 counties)",
    "garnizoane majore (18)": "major garrisons (18)",
}


def cifre(text):
    """Trece numerele la notația engleză: punct pentru zecimale, virgulă pentru mii."""
    schimbate = str.maketrans(".,", ",.")
    return re.sub(r"\d+(?:[.,]\d+)+", lambda gasit: gasit[0].translate(schimbate), text)


def tradu(text):
    """Traducerea unui text, cu spațiile de la capete păstrate.

    Numerele, codurile și trimiterile la linii nu au nevoie de traducere; la ele se schimbă numai
    notația numerelor.
    """
    cheie = re.sub(r"\s+", " ", text.replace("\xa0", " ")).strip()
    if cheie in T:
        return text.replace(text.strip(), T[cheie]) if text.strip() else text
    are_litere = re.search(r"[A-Za-zăâîșțĂÂÎȘȚ]", cheie)
    if are_litere and not re.fullmatch(r"\(T\d\)|[IVX]+|OFF-2019, L[\d–]+|&[a-z]+;", cheie):
        raise ValueError(f"figuri_en: text fără traducere: „{cheie}”")
    return cifre(text)


def figura(cheie):
    """HTML-ul figurii, cu textele traduse; fragmentele de document (fx-src) rămân în română."""
    import genereaza_figuri  # aici, nu la început: cele două module se cheamă unul pe altul

    rezultat = []
    adancime = 0  # în fragmentul de document: câte elemente <div> sunt deschise
    for parte in re.split(r"(<[^>]+>)", genereaza_figuri.figura(cheie)):
        if parte.startswith("<"):
            if adancime and re.match(r"</?div\b", parte):
                adancime += -1 if parte.startswith("</") else 1
            elif re.match(r'<div class="[^"]*\bfx-src\b', parte):
                adancime = 1
            rezultat.append(parte)
        else:
            rezultat.append(parte if adancime else tradu(parte))
    return "".join(rezultat)


def ramane_netradus(text):
    """Prescurtările și numele județelor, cu numărul morților, și simbolurile r și ρ."""
    tipar = r"[A-Z]{1,2}\*?(?: \d+)?|r|ρ|[A-ZȘȚ][a-zăâîșț]+°?"
    return re.fullmatch(tipar, text) and text not in T


def harta(cale):
    """Harta Ipotezei I, desenată cu aceeași funcție ca Figura 18.

    Se înlocuiesc, pe durata desenării, numai funcția care scrie textele și cea care scrie fișierul.
    """
    import generate_macro_figures as planse  # cere Pillow, deci se încarcă numai la desenare

    txt, finish_canvas = planse.txt, planse.finish_canvas

    def txt_tradus(desen, x, y, text, *restul, **optiuni):
        text = str(text)
        if not ramane_netradus(text):
            text = tradu(text)
        return txt(desen, x, y, text, *restul, **optiuni)

    def scrie_la_cale(imagine, _):
        finish_canvas(imagine, cale)

    planse.txt, planse.finish_canvas = txt_tradus, scrie_la_cale
    try:
        planse.make_fig1()
    finally:
        planse.txt, planse.finish_canvas = txt, finish_canvas
