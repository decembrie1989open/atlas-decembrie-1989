"""Ce folosesc toate testele: textul lucrării, citirea datelor și înregistrarea testelor."""

import csv
import re
import subprocess
import sys
from pathlib import Path

import cod

RADACINA = Path(__file__).resolve().parent.parent
REFERINTA = RADACINA / "teste/referinta"
OPTIUNI = set(sys.argv[1:])
CALE_LUCRARE = "working-paper/atlas-decembrie-1989-working-paper-v3.md"

# Textul lucrării, întreg, și despărțit în textul curent (fără Anexa D) și erată. Erata citează
# formulări și cifre vechi, deci se verifică separat.
LUCRAREA = (RADACINA / CALE_LUCRARE).read_text(encoding="utf8")
_inainte, _anexa_d = LUCRAREA.split("\n## Anexa D", 1)
_anexa_d, _dupa = _anexa_d.split("\n## Anexa E", 1)
TEXTUL = _inainte + "\n## Anexa E" + _dupa
ERATA = (RADACINA / "working-paper/erata-v3.2-v4.2.md").read_text(encoding="utf8") + "\n" + _anexa_d

# Textele cu drepturi rezervate nu sunt publice; fără ele, o parte dintre citate nu se verifică.
ARE_TEXTE_EXTERNE = (RADACINA / "texte_externe").exists()

# Rândurile din fișe care citează valoarea veche ca atare.
ISTORIC = re.compile(r"în loc de|publicate în v|[Vv]ersiun")

TESTE = []


def test(nume, grup="baza"):
    """Înregistrează un test. Testul întoarce lista erorilor; None înseamnă că a fost omis.

    Grupul „publicare” rulează numai cu opțiunea --publicare.
    """

    def inregistreaza(functie):
        TESTE.append((nume, grup, functie))
        return functie

    return inregistreaza


def citeste(cale):
    """Rândurile unui fișier CSV din repository."""
    with open(RADACINA / cale, encoding="utf8") as fisier:
        return list(csv.DictReader(fisier))


def git(*argumente):
    return subprocess.run(["git", "-C", str(RADACINA), *argumente], capture_output=True, text=True)


def numar(valoare, zecimale):
    """Numărul scris cu virgulă zecimală, ca în lucrare."""
    return f"{valoare:.{zecimale}f}".replace(".", ",")


def capitole():
    """Numărul capitolului → textul lui."""
    gasite = re.finditer(r"^## (\d+)\. .*?(?=^## |\Z)", TEXTUL, re.M | re.S)
    return {int(capitol[1]): capitol[0] for capitol in gasite}


def tinte_ipoteze():
    """Ipoteza → adresa ei pe site, din generatorul site-ului, după numărul capitolului.

    Un capitol fără adresă lipsește din rezultat; testul numerelor ipotezelor îl numește.
    """
    adrese = cod.valoare(RADACINA / "scripturi/genereaza_site.py", "TINTE")
    titluri = re.findall(r"(?m)^## (\d+)\. Ipoteza ([IVX]+)\.", TEXTUL)
    return {ipoteza: adrese[capitol] for capitol, ipoteza in titluri if capitol in adrese}
