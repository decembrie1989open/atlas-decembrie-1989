#!/usr/bin/env python3
"""Caută numele persoanelor protejate în tot ce ar deveni public.

Lista numelor rămâne locală, în handoff-v3.3/nume-protejate.txt, lângă directorul repository-ului.
Mesajele nu redau numele, ci numai rândul lor din lista ordonată alfabetic. Fișierele care nu pot
fi citite în întregime se raportează ca neverificate. Codul de ieșire este 0 numai dacă nu s-a
găsit nimic.

  python3 -B teste/nume_protejate.py
      verifică fișierele din director
  python3 -B teste/nume_protejate.py --commituri <argumente git rev-list>
      verifică fiecare commit trimis, inclusiv textele șterse între timp
  python3 -B teste/nume_protejate.py --referinta <nume> <obiect>
      verifică numele ramurii sau al etichetei și mesajul etichetei
"""

import csv
import hashlib
import html
import re
import subprocess
import sys
import unicodedata
import zlib
from pathlib import Path

RADACINA = Path(__file__).resolve().parent.parent
ERORI_AFISATE = 20
SEPARATOR = " \n "  # între textele alăturate pentru căutare

IMAGINI = {".png", ".jpg", ".jpeg", ".webp", ".ico"}


# Căutarea numelor


def lista():
    """Numele protejate; None dacă lista locală lipsește.

    Un rând fără litere nu este un nume. O listă fără niciun nume este goală, iar apelanții o
    resping: căutarea nu ar găsi nimic, deci ar părea reușită.
    """
    cale = RADACINA.parent / "handoff-v3.3/nume-protejate.txt"
    if not cale.exists():
        return None
    return [rand for rand in cale.read_text(encoding="utf8").split("\n") if cuvinte(rand)]


def cuvinte(text):
    """Cuvintele textului, cu litere mici și fără diacritice; cifrele și semnele le despart."""
    descompus = unicodedata.normalize("NFKD", html.unescape(text).casefold())
    fara_diacritice = "".join(c for c in descompus if not unicodedata.combining(c))
    return re.sub(r"[\W\d_]+", " ", fara_diacritice).split()


def ordinile(sir):
    """Felurile în care poate fi scris un nume: cel din listă și cele cu numele înaintea prenumelui.

    Lista nu arată câte dintre cuvinte sunt prenume, deci se încearcă fiecare despărțire: „A B C”
    este căutat și ca „B C A”, „C A B”; la ele se adaugă ordinea inversă, „C B A”.
    """
    return {sir[i:] + sir[:i] for i in range(len(sir))} | {sir[::-1]}


class Cautare:
    """Caută într-un text toate numele din listă și întoarce rândurile celor găsite."""

    def __init__(self, nume):
        # primul cuvânt → (toate cuvintele numelui, în una dintre ordini, rândul din lista ordonată)
        self.dupa_primul_cuvant = {}
        for rand, persoana in enumerate(sorted(nume), 1):
            for sir in ordinile(tuple(cuvinte(persoana))):
                self.dupa_primul_cuvant.setdefault(sir[0], []).append((sir, rand))

    def __call__(self, text):
        # și textul brut (atribute, comentarii), și cel fără marcaje (nume despărțite de etichete)
        gasite = set()
        for varianta in {text, re.sub(r"<[^>]*>", " ", text)}:
            gasite |= self.randuri_gasite(cuvinte(varianta))
        return sorted(gasite)

    def randuri_gasite(self, cuvintele_textului):
        """Rândurile numelor ale căror cuvinte apar în text unul după altul."""
        gasite = set()
        for i, cuvant in enumerate(cuvintele_textului):
            for sir, rand in self.dupa_primul_cuvant.get(cuvant, ()):
                if tuple(cuvintele_textului[i : i + len(sir)]) == sir:
                    gasite.add(rand)
        return gasite


def toate_codarile(octeti):
    """Textul octeților în fiecare codare posibilă, pentru datele care nu o declară."""
    variante = [
        octeti.decode("utf8", "replace"),
        octeti.decode("latin-1"),
        octeti.decode("iso8859-2", "replace"),
    ]
    for codare in ("utf-16-le", "utf-16-be"):
        for inceput in (0, 1):  # textul poate începe și la un octet impar
            variante.append(octeti[inceput:].decode(codare, "replace"))
    return SEPARATOR.join(variante)


# Imaginile. Cele publicate nu au voie să conțină metadate sau date adăugate; ce nu poate fi citit
# complet se respinge.

PNG_ADMISE = {
    b"IHDR",
    b"PLTE",
    b"IDAT",
    b"IEND",
    b"tRNS",
    b"pHYs",
    b"gAMA",
    b"sRGB",
    b"cHRM",
    b"sBIT",
    b"bKGD",
}

# Marcajele JPEG
JPEG_SFARSIT = 0xD9
JPEG_COMENTARIU = 0xFE
JPEG_PARCURGERE = 0xDA
JPEG_APLICATII = range(0xE0, 0xF0)  # segmentele în care programele scriu metadate
# În datele comprimate, 0xFF urmat de una dintre aceste valori nu începe un segment.
JPEG_FARA_SEGMENT = (0, *range(0xD0, 0xD8))
# Segmentele de aplicație fără metadate: (marcajul, lungimea, începutul)
JPEG_ADMISE = ((0xE0, 16, b"JFIF\0"), (0xEE, 14, b"Adobe"))


def imagine(octeti):
    """Respinge, prin ValueError, metadatele, datele adăugate și alte formate decât PNG și JPEG."""
    if octeti[:4] == b"\x89PNG":
        imagine_png(octeti)
    elif octeti[:3] == b"\xff\xd8\xff":
        imagine_jpeg(octeti)
    else:
        raise ValueError("format de imagine neverificabil")


def imagine_png(octeti):
    """Parcurge blocurile: lungimea (4 octeți), tipul (4), datele și suma de control (4)."""
    pozitie = 8
    tip = b""
    while tip != b"IEND":
        if pozitie + 12 > len(octeti):
            raise ValueError("PNG incomplet")
        lungime = int.from_bytes(octeti[pozitie : pozitie + 4], "big")
        tip = octeti[pozitie + 4 : pozitie + 8]
        pozitie += 12 + lungime
        if tip not in PNG_ADMISE:
            raise ValueError(f"imagine cu metadate: blocul {tip.decode('latin-1')}")
    if pozitie != len(octeti):
        raise ValueError("date după sfârșitul imaginii")


def imagine_jpeg(octeti):
    """Parcurge segmentele: 0xFF, marcajul, lungimea (2 octeți) și datele."""
    pozitie = 2
    while True:
        if pozitie + 2 > len(octeti) or octeti[pozitie] != 0xFF:
            raise ValueError("JPEG incomplet")
        marcaj = octeti[pozitie + 1]
        lungime = int.from_bytes(octeti[pozitie + 2 : pozitie + 4], "big")
        if marcaj == JPEG_SFARSIT:
            break
        segment = (marcaj, lungime, octeti[pozitie + 4 : pozitie + 9])
        de_aplicatie = marcaj in JPEG_APLICATII and segment not in JPEG_ADMISE
        if marcaj == JPEG_COMENTARIU or de_aplicatie:
            raise ValueError(f"imagine cu metadate: segmentul {marcaj:#x}")
        pozitie += 2 + lungime
        if marcaj == JPEG_PARCURGERE:
            pozitie = sfarsitul_parcurgerii(octeti, pozitie)
    if octeti[pozitie + 2 :].strip(b"\0\r\n"):
        raise ValueError("date după sfârșitul imaginii")


def sfarsitul_parcurgerii(octeti, pozitie):
    """Poziția primului marcaj de după datele comprimate; după el pot urma alte segmente."""
    while pozitie + 1 < len(octeti):
        if octeti[pozitie] == 0xFF and octeti[pozitie + 1] not in JPEG_FARA_SEGMENT:
            break
        pozitie += 1
    return pozitie


# PDF-urile

EVITARI_PDF = {b"n": b"\n", b"r": b"\r", b"t": b"\t", b"b": b"\b", b"f": b"\f"}


def fara_evitare(gasit):
    """Octetul scris printr-o secvență de evitare: cod octal, literă sau rând continuat."""
    secventa = gasit[1]
    if secventa[:1].isdigit():
        return bytes([int(secventa, 8) & 255])
    if secventa.strip() == b"":
        return b""
    return EVITARI_PDF.get(secventa, secventa)


def sir_decodat(sir):
    """Textul unui șir PDF: UTF-16, dacă începe cu marca acestei codări; altfel, în orice codare."""
    if sir[:2] == b"\xfe\xff":
        return sir[2:].decode("utf-16-be", "replace")
    return toate_codarile(sir)


def siruri(octeti):
    """Șirurile PDF, decodate: hexazecimale sau literale, cu secvențe de evitare."""
    gasite = []
    for hexazecimal in re.findall(rb"<([0-9A-Fa-f\s]+)>", octeti):
        cifre = re.sub(rb"\s", b"", hexazecimal)
        cifre += b"0" * (len(cifre) % 2)  # ultima cifră poate lipsi dacă este zero
        gasite.append(bytes.fromhex(cifre.decode()))
    literale = re.findall(rb"\(((?:\\.|[^\\()]|\((?:\\.|[^\\()])*\))*)\)", octeti, re.S)
    for literal in literale:
        gasite.append(re.sub(rb"\\([0-7]{1,3}|\r?\n|.)", fara_evitare, literal, flags=re.S))
    return SEPARATOR.join(sir_decodat(sir) for sir in gasite)


def flux_decomprimat(antet, continut):
    """Conținutul unui flux comprimat; None pentru imagini, din care nu rămân decât pixeli."""
    filtre = re.findall(rb"/(\w+Decode)\b", antet)
    if filtre == [b"DCTDecode"]:
        imagine(continut.rstrip(b"\r\n"))
        return None
    if filtre != [b"FlateDecode"]:
        raise ValueError("PDF cu un flux care nu poate fi citit")
    decompresor = zlib.decompressobj()
    try:
        decomprimat = decompresor.decompress(continut)
    except zlib.error:
        decomprimat = None
    if decomprimat is None or not decompresor.eof:
        raise ValueError("PDF cu un obiect care nu poate fi citit")
    if re.search(rb"/Subtype\s*/Image\b", antet):
        return None
    return decomprimat


def obiecte_pdf(octeti):
    """Tot ce conține PDF-ul în afara pixelilor: obiectele, fluxurile decomprimate, imaginile JPEG.

    Ce nu poate fi citit se respinge, prin ValueError.
    """
    obiecte, fluxuri = [], []
    sfarsitul_precedent = 0
    for flux in re.finditer(rb"stream\r?\n(.*?)endstream", octeti, re.S):
        inceputul_obiectului = octeti.rfind(b" obj", 0, flux.start())
        antet = octeti[max(sfarsitul_precedent, inceputul_obiectului) : flux.start()]
        obiecte.append(octeti[sfarsitul_precedent : flux.start()])
        sfarsitul_precedent = flux.end()
        if not re.search(rb"/\w+Decode\b", antet) and b"/Filter" not in antet:
            fluxuri.append(flux[1])
            continue
        decomprimat = flux_decomprimat(antet, flux[1])
        if decomprimat is None:
            continue
        if b"/ObjStm" in antet:  # flux care conține obiecte
            obiecte.append(decomprimat)
        else:
            fluxuri.append(decomprimat)

    obiecte = b"\n".join(obiecte + [octeti[sfarsitul_precedent:]])
    if re.search(rb"/EmbeddedFile|/Filespec|/Encrypt\b", obiecte):
        raise ValueError("PDF cu fișiere atașate sau criptat")
    texte = [toate_codarile(obiecte), siruri(obiecte)]
    for flux in fluxuri:
        texte += [flux.decode("utf8", "replace"), flux.decode("latin-1", "replace")]
    return SEPARATOR.join(texte)


def text_pdf(octeti):
    """Conținutul brut al PDF-ului, textul paginilor și metadatele."""
    texte = [obiecte_pdf(octeti)]
    for comanda in (["pdftotext", "-", "-"], ["pdfinfo", "-"], ["pdfinfo", "-meta", "-"]):
        rulare = subprocess.run(comanda, input=octeti, capture_output=True)
        if rulare.returncode:
            raise ValueError("PDF care nu poate fi citit")
        texte.append(rulare.stdout.decode("utf8", "replace"))
    return SEPARATOR.join(texte)


# Verificarea unui fișier


def text(cale, octeti):
    """Textul în care se caută numele; ValueError dacă fișierul nu poate fi citit în întregime."""
    extensie = Path(cale).suffix.lower()
    if octeti[:5] == b"%PDF-" or extensie == ".pdf":
        return text_pdf(octeti)
    if extensie in IMAGINI:
        imagine(octeti)
        return ""
    return octeti.decode("utf8")


def admise():
    """Calea → suma de control a documentelor oficiale deja publicate, care conțin nume."""
    with open(RADACINA / "teste/texte_cu_nume.csv", encoding="utf8") as fisier:
        return {rand["fisier"]: rand["sha256"] for rand in csv.DictReader(fisier)}


def hash_scurt(cale):
    """Codul afișat în locul unei căi care conține ea însăși un nume."""
    return hashlib.sha256(cale.encode()).hexdigest()[:8]


def verifica(cautare, cale, octeti, sume_admise, loc=""):
    """Mesajele despre numele găsite în calea și în conținutul unui fișier."""
    # excepția este legată de conținutul exact: orice modificare a unui document declarat îl aduce
    # din nou la verificare
    if sume_admise.get(cale) == hashlib.sha256(octeti).hexdigest():
        return []
    try:
        gasite = cautare(cale + SEPARATOR + text(cale, octeti))
    except (ValueError, OSError) as eroare:
        afisat = hash_scurt(cale) if cautare(cale) else cale
        # din erorile de decodare și de citire se redă numai felul lor
        motiv = eroare if type(eroare) is ValueError else type(eroare).__name__
        return [f"{loc}{afisat}: nu poate fi verificat ({motiv})"]
    afisat = f"fișierul cu codul {hash_scurt(cale)}" if cautare(cale) else cale
    return [f"{loc}{afisat}: un nume din lista protejată (rândul {rand})" for rand in gasite]


# Ce se verifică: directorul, commiturile, referința


def director(cautare):
    """Verifică fișierele din director, în afara celor care nu se publică."""
    sume_admise = admise()
    erori = []
    for fisier in sorted(RADACINA.rglob("*")):
        cale = str(fisier.relative_to(RADACINA))
        nepublicat = cale.split("/")[0] in (".git", "texte_externe") or "__pycache__" in cale
        if fisier.is_file() and not nepublicat:
            erori += verifica(cautare, cale, fisier.read_bytes(), sume_admise)
    return erori


def git(*argumente):
    return subprocess.run(["git", *argumente], capture_output=True, check=True).stdout


def textul_commitului(commit):
    """Mesajul, autorul și cel care a făcut commitul: obiectul brut și forma convertită de git."""
    brut = toate_codarile(git("cat-file", "commit", commit))
    formatul = "--format=%an%n%ae%n%cn%n%ce%n%B"
    convertit = git("show", "-s", "--encoding=UTF-8", formatul, commit)
    return brut + SEPARATOR + convertit.decode("utf8", "replace")


def fisierele_commitului(commit):
    """Perechile (obiect, cale) ale fișierelor adăugate sau modificate, față de fiecare părinte."""
    diferente = git(
        "diff-tree",
        "-r",
        "-m",
        "--root",
        "-z",
        "--no-commit-id",
        "--no-renames",
        "--diff-filter=d",
        commit,
    )
    campuri = diferente.decode("utf8", "surrogateescape").split("\0")
    fisiere = []
    for descriere, cale in zip(campuri[::2], campuri[1::2]):
        _, mod, _, obiect, _ = descriere.split()
        if mod != "160000":  # un submodul nu are conținut în acest repository
            fisiere.append((obiect, cale))
    return fisiere


def commituri(cautare, argumente):
    """Verifică fiecare commit: mesajul, autorul și fișierele, întregi, așa cum erau atunci."""
    sume_admise = admise()
    verificate = set()
    erori = []
    for commit in git("rev-list", *argumente).decode().split():
        loc = f"commitul {commit[:8]}: "
        for rand in cautare(textul_commitului(commit)):
            erori.append(f"{loc}un nume din lista protejată în mesaj sau la autor (rândul {rand})")
        for obiect, cale in fisierele_commitului(commit):
            if (obiect, cale) not in verificate:
                verificate.add((obiect, cale))
                octeti = git("cat-file", "blob", obiect)
                erori += verifica(cautare, cale, octeti, sume_admise, loc)
    return erori


def referinta(cautare, nume, obiect):
    """Verifică numele referinței și mesajele etichetelor, până la commitul spre care duc."""
    erori = [
        f"numele referinței conține un nume din lista protejată (rândul {rand})"
        for rand in cautare(nume)
    ]
    while git("cat-file", "-t", obiect).strip() == b"tag":
        eticheta = git("cat-file", "tag", obiect)
        erori += [
            f"eticheta {obiect[:8]}: un nume din lista protejată (rândul {rand})"
            for rand in cautare(toate_codarile(eticheta))
        ]
        # primul rând al etichetei este „object <codul obiectului>”
        obiect = eticheta.split(b"\n", 1)[0].split()[1].decode()
    return erori


def main(argumente):
    """Afișează primele erori și întoarce True dacă există vreuna."""
    nume = lista()
    if nume is None:
        sys.exit(
            "Lipsește lista locală a numelor protejate (handoff-v3.3/nume-protejate.txt); "
            "verificarea nu se poate face."
        )
    if not nume:
        sys.exit("Lista locală a numelor protejate este goală; verificarea nu se poate face.")
    cautare = Cautare(nume)
    if argumente[:1] == ["--commituri"]:
        erori = commituri(cautare, argumente[1:])
    elif argumente[:1] == ["--referinta"]:
        erori = referinta(cautare, *argumente[1:3])
    else:
        erori = director(cautare)
    print("\n".join(erori[:ERORI_AFISATE]))
    return bool(erori)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
