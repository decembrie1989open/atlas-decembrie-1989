#!/usr/bin/env python3
"""
Audit determinist de integritate și verificare verbatim a ancorelor de linie
pentru repository-ul public Atlasul Decembrie 1989.

Fără dependențe externe (Python 3 standard).

Rulare: python3 scripturi/audit_corpus.py

Verifică:
1. Prezența surselor oficiale publice (.txt) în directorul texte/ și totalurile corpusului.
2. Corespondența verbatim (normalizată NFKD, fragmente >= 12 caractere) a fiecărei
   extracții atomice EX-NN din extractii/ la liniile declarate din texte/<source_id>.txt.
3. Corespondența verbatim a fiecărei ancore `[source_id | ... | Lx–Ly]` din ipoteze/HIP-*.md
   la liniile declarate din texte/<source_id>.txt. O ancoră fără citat este o eroare, dacă nu se
   află în ANCORE_FARA_CITAT.

Nu scrie niciun fișier. Codul de ieșire este 1 dacă un citat nu se află la locul indicat, dacă o
sursă lipsește sau dacă o trimitere nu indică liniile.
"""

import functools
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXTE = ROOT / "texte"
TEXTE_EXTERNE = ROOT / "texte_externe"
EXTRACTII = ROOT / "extractii"
IPOTEZE = ROOT / "ipoteze"

MINIM_CARACTERE = 12  # segmentele mai scurte, după normalizare, nu se caută
TOLERANTA = 5  # linii, înainte și după locul indicat

# Ancorele care nu însoțesc un citat, cu ceea ce indică: (fișa, sursa, primele și ultimele linii)
ANCORE_FARA_CITAT = {
    ("HIP-003", "PRM-1989-wikisource-10-20dec", (107, 148)): (
        "numărătoarea termenilor din cuvântarea televizată, refăcută de analyze_pillar2_pillar3.py"
    ),
}

# Surse neincluse în repository (redistribuire restrânsă): se verifică prin linkul oficial
# (texte/README.md). Dacă au fost descărcate local în texte_externe/, citatele lor sunt verificate
# la fel ca cele interne. Lângă fiecare se află numărul de cuvinte al copiei de lucru (aceeași
# metodă ca pentru texte/: secvențe separate prin spații).
CUVINTE_EXTERNE = {
    # 4 arhive străine cu aparat critic / traduceri editoriale
    "ARH-1989-cwihp-edossier5-romania": 5174,
    "ARH-1998-cwihp-bulletin10-end-cold-war": 7125,
    "ARH-1989-nsarchive-malta-summit": 15229,
    "ARH-1989-uk-fcdo-british-eyes": 4440,
    # Raport cu autori numiți, publicat ulterior comercial (Humanitas 2007)
    "OFF-2006-comisia-tismaneanu-raport": 418830,
    # Traduceri CSM/IER: permisiune de republicare acordată exclusiv pentru baza HUDOC
    "DOS-2009-cedo-agache-tg-secuiesc": 6802,
    "DOS-2009-cedo-sandru-timisoara": 6563,
    "DOS-2011-cedo-asociatia-21-decembrie": 19309,
    # Transcriere corectată după audio de Marius Mioc (blog personal)
    "PRM-1989-teleconferinta-17dec": 2290,
    # Rechizitoriul din 29 iulie 2022: public pe old.mpublic.ro, cu date personale ale victimelor
    # și martorilor
    "OFF-2022-parchet-militar-rechizitoriu": 200764,
}

# Trimiterea unei extracții: `source_id` (locul)
TRIMITERE_EXTRACTIE = re.compile(r"`([A-Z]{3}-\d{4}-[A-Za-z0-9-]+)`\s*\(([^)]+)\)")

# Ancora unei fișe, `[source_id | ... | locul]`, urmată de rândurile citatului (cele cu „>”)
ANCORA_FISA = re.compile(
    r"`\[([A-Z]{3}-\d{4}-[A-Za-z0-9-]+)\s*\|[^|]+\|\s*([^\]]+)\]`[^\n]*\n((?:\s*>.*\n?)+)"
)


# Textele-sursă și compararea lor cu citatele


def normalizeaza(text):
    """Normalizează diacritice (ș/ş, ț/ţ), ghilimele, paranteze explicative și spații."""
    text = text.replace("ş", "ș").replace("Ş", "Ș").replace("ţ", "ț").replace("Ţ", "Ț")
    for semn in ['"', "„", "”", "“", "«", "»", "'", "’", "‘", "`"]:
        text = text.replace(semn, " ")
    text = re.sub(r"\[[^\]]*\]", " ", text)
    text = re.sub(r"\(\.{2,}\)|\.{3,}|…", " ", text)
    text = unicodedata.normalize("NFKD", text)
    text = "".join(caracter for caracter in text if not unicodedata.combining(caracter))
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def citeste(cale):
    return cale.read_text(encoding="utf-8", errors="replace")


def numar_cuvinte(cale):
    return len(citeste(cale).split())


def copie_locala(sursa):
    """Locul în care se află o sursă externă, dacă a fost descărcată."""
    return TEXTE_EXTERNE / f"{sursa}.txt"


def nedescarcata(sursa):
    """Sursa nu este inclusă în repository și nu are nici copie locală."""
    return sursa in CUVINTE_EXTERNE and not copie_locala(sursa).exists()


@functools.cache
def liniile_sursei(sursa):
    """Liniile textului-sursă; None, dacă fișierul lipsește."""
    for cale in (TEXTE / f"{sursa}.txt", copie_locala(sursa)):
        if cale.exists():
            return citeste(cale).split("\n")
    return None


def interval_linii(loc):
    """Prima și ultima linie numite într-o trimitere; None, dacă nu este numită nicio linie."""
    numere = [int(numar) for numar in re.findall(r"L(\d+)", loc)]
    return (min(numere), max(numere)) if numere else None


def cauta_segmentele(linii, interval, citat):
    """Caută segmentele citatului, despărțite de punctele de omisiune, la liniile indicate.

    Întoarce numărul segmentelor căutate și începutul celor negăsite.
    """
    inceput = max(1, interval[0] - TOLERANTA)
    sfarsit = min(len(linii), interval[1] + TOLERANTA)
    fereastra = normalizeaza(" ".join(linii[inceput - 1 : sfarsit]))
    cautate = 0
    negasite = []
    for segment in re.split(
        r"\[\.{2,}\]|\(\.{2,}\)|\[\.\.\.\]|…|\.\.\.|\" / \"|” / „",
        citat,
    ):
        normalizat = normalizeaza(segment)
        if len(normalizat) < MINIM_CARACTERE:
            continue
        cautate += 1
        if normalizat not in fereastra:
            negasite.append(segment.strip()[:80])
    return cautate, negasite


# Extracțiile atomice


def alta_sursa(citat, sursa):
    """Citatul poartă codul altei surse decât cea verificată."""
    cod = re.search(r"\(`([A-Z]{3}-\d{4})`", citat)
    return cod is not None and not sursa.startswith(cod[1])


def verifica_citatele(nume, sursa, loc, citate):
    """Caută citatele unei extracții într-una dintre sursele ei.

    Întoarce numărul citatelor verificate și lista erorilor.
    """
    linii = liniile_sursei(sursa)
    if linii is None:
        return 0, [f"{nume}: lipsește texte/{sursa}.txt"]
    interval = interval_linii(loc)
    if interval is None:
        return 0, [f"{nume}: fără ancore L<num> pentru `{sursa}`"]

    verificate = 0
    erori = []
    for citat in citate:
        if alta_sursa(citat, sursa):
            continue
        fara_trimitere = re.sub(r"\(`[^`]+`[^)]*\)\s*$", "", citat)
        cautate, negasite = cauta_segmentele(linii, interval, fara_trimitere)
        if cautate > 0:
            verificate += 1
        if negasite:
            locul = f"{sursa} L{interval[0]}-L{interval[1]}"
            erori.append(f"{nume} [{locul}]: segment negăsit -> {negasite}")
    return verificate, erori


def extractii():
    """Extracțiile din extractii/, pe rând: numele (fișierul și codul EX-NN) și textul."""
    for cale in sorted(EXTRACTII.glob("*.md")):
        for text in re.split(r"(?=^### EX-\d+)", cale.read_text(encoding="utf-8"), flags=re.M):
            titlu = re.match(r"^### (EX-\d+)", text)
            if titlu:
                yield f"{cale.name} {titlu[1]}", text


def audit_extractii():
    """Întoarce numărul citatelor verificate, al surselor nedescărcate și lista erorilor."""
    verificate = 0
    nedescarcate = 0
    erori = []
    for nume, text in extractii():
        trimiteri = TRIMITERE_EXTRACTIE.findall(text)
        if not trimiteri:
            erori.append(f"{nume}: lipsă referință source_id")
        randuri_citate = re.findall(r"^\s*>\s*(.+)$", text, flags=re.M)
        citate = [rand for rand in randuri_citate if not rand.strip().startswith("*(")]
        for sursa, loc in trimiteri:
            if nedescarcata(sursa):
                nedescarcate += 1
                continue
            verificate_aici, erori_aici = verifica_citatele(nume, sursa, loc, citate)
            verificate += verificate_aici
            erori += erori_aici
    return verificate, nedescarcate, erori


# Ancorele fișelor de ipoteză


def audit_ipoteze():
    """Caută la liniile indicate citatele fișelor de ipoteză.

    Întoarce numărul ancorelor cu citat, al celor fără citat, al celor verificate pe copii locale
    ale surselor externe, al celor cu surse nedescărcate și lista erorilor.
    """
    cu_citat = 0
    fara_citat = 0
    pe_copii_locale = 0
    nedescarcate = 0
    erori = []
    for cale in sorted(IPOTEZE.glob("HIP-*.md")):
        for sursa, loc, citat in ANCORA_FISA.findall(cale.read_text(encoding="utf-8")):
            if nedescarcata(sursa):
                nedescarcate += 1
                continue
            if sursa in CUVINTE_EXTERNE:
                pe_copii_locale += 1
            linii = liniile_sursei(sursa)
            if linii is None:
                erori.append(f"{cale.name}: lipsește texte/{sursa}.txt")
                continue
            interval = interval_linii(loc)
            if interval is None:
                erori.append(f"{cale.name}: ancoră fără linii L<n> pentru `{sursa}`")
                continue
            cautate_in_total = 0
            for pasaj in re.findall(r"\"([^\"]{15,})\"", citat):
                cautate, negasite = cauta_segmentele(linii, interval, pasaj)
                cautate_in_total += cautate
                if negasite:
                    locul = f"{sursa} L{interval[0]}-L{interval[1]}"
                    erori.append(f"{cale.name} [{locul}]: citat neverificat -> {negasite}")
            if cautate_in_total:
                cu_citat += 1
            elif (cale.name[:7], sursa, interval) in ANCORE_FARA_CITAT:
                fara_citat += 1
            else:
                erori.append(f"{cale.name} [{sursa} {loc}]: ancoră fără citat")
    return cu_citat, fara_citat, pe_copii_locale, nedescarcate, erori


# Afișarea


def mii(numar):
    """Numărul scris cu punct între grupele de trei cifre."""
    return f"{numar:,}".replace(",", ".")


def procent(parte, total):
    """Procentul scris cu o zecimală, după virgulă."""
    return f"{100 * parte / total:.1f}%".replace(".", ",")


def raport_verificare(cuvinte_incluse):
    """Verifică extracțiile și fișele, arată totalurile și întoarce lista erorilor."""
    citate, extractii_nedescarcate, erori_extractii = audit_extractii()
    cu_citat, fara_citat, pe_copii_locale, fise_nedescarcate, erori_fise = audit_ipoteze()
    descarcate = sum(copie_locala(sursa).exists() for sursa in CUVINTE_EXTERNE)

    print("=== AUDIT DETERMINIST CORPUS PUBLIC — ATLASUL DECEMBRIE 1989 ===")
    print(
        f"Surse incluse în repository (texte/*.txt): {len(cuvinte_incluse)} fișiere "
        f"({mii(sum(cuvinte_incluse.values()))} cuvinte)"
    )
    print(
        "Surse neincluse (link oficial, redistribuire restrânsă): "
        f"{len(CUVINTE_EXTERNE)} surse | descărcate local în texte_externe/: {descarcate}"
    )
    print(
        f"Extracții verificate verbatim (extractii/): {citate} blocuri "
        f"| Erori: {len(erori_extractii)}"
    )
    print(
        f"Ancore verificate verbatim (ipoteze/HIP-*.md): {cu_citat} ancore cu citat "
        f"| Erori: {len(erori_fise)}"
        f" (din care {pe_copii_locale} pe copii locale ale surselor externe)"
    )
    print(f"Ancore fără citat, declarate în program: {fara_citat}")
    print(
        "Notă: verificarea confirmă că fiecare segment citat (>=12 caractere normalizate) "
        "există în fereastra liniilor indicate (±5);"
    )
    print("      nu verifică interpretarea, contextul omis sau erorile OCR ale textului-sursă.")
    nedescarcate = extractii_nedescarcate + fise_nedescarcate
    if nedescarcate:
        print(f"Note externe neincluse (verificabile prin link oficial): {nedescarcate}")
    return erori_extractii + erori_fise


def raport_corpus(cuvinte_incluse):
    """Totalurile corpusului și ponderea fondului SRI 11408."""
    incluse = sum(cuvinte_incluse.values())
    externe = sum(CUVINTE_EXTERNE.values())
    total = incluse + externe
    fond_sri = sum(
        cuvinte for sursa, cuvinte in cuvinte_incluse.items() if sursa.startswith("PRM-1989-sri-")
    )
    print(
        f"\nTotal corpus: {len(cuvinte_incluse) + len(CUVINTE_EXTERNE)} surse, "
        f"{mii(total)} cuvinte"
        f" = {len(cuvinte_incluse)} incluse ({mii(incluse)})"
        f" + {len(CUVINTE_EXTERNE)} externe ({mii(externe)})"
    )
    print(
        f"Fondul SRI 11408: {mii(fond_sri)} cuvinte ({procent(fond_sri, total)}); "
        f"în afara lui: {procent(total - fond_sri, total)}"
    )
    for sursa, cuvinte in CUVINTE_EXTERNE.items():
        if not copie_locala(sursa).exists():
            continue
        gasite = numar_cuvinte(copie_locala(sursa))
        if gasite != cuvinte:
            print(
                f"Notă: copia locală {sursa} are {gasite} cuvinte, "
                f"față de {cuvinte} în copia de lucru a studiului."
            )


def main():
    """Afișează rapoartele și erorile; codul de ieșire arată dacă verificarea a reușit."""
    cuvinte_incluse = {cale.stem: numar_cuvinte(cale) for cale in sorted(TEXTE.glob("*.txt"))}
    erori = raport_verificare(cuvinte_incluse)
    raport_corpus(cuvinte_incluse)

    if erori:
        print("\n--- ERORI DETECTATE ---")
        for eroare in erori:
            print("  [FAIL]", eroare)
        sys.exit(1)

    print(
        "\n[OK] Toate sursele oficiale și citatele ancorate verbatim au fost verificate cu 0 erori."
    )
    sys.exit(0)


if __name__ == "__main__":
    main()
