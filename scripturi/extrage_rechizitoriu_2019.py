"""Extrage textul paginat al volumului I integral al rechizitoriului din 2019 (OFF-2019-I).

Folosire (FIȘIER este texte_externe/OFF-2019-parchet-militar-rechizitoriu-integral.txt):
  pdftotext -bbox rechizitoriu_Revolutia_1989.pdf rechizitoriu-2019.bbox
  python3 scripturi/extrage_rechizitoriu_2019.py rechizitoriu-2019.bbox FIȘIER

Rechizitoriul este cel din 5 aprilie 2019. Filigranul publicației (caractere mai înalte de 25 pt)
și numerele de pagină sunt eliminate. Limitele capitolelor din analyze_pillar2_pillar3.py se
raportează la liniile textului obținut astfel. Textul conține date personale și nu se redistribuie.
"""

import html
import re
import sys

INALTIME_MAXIMA = 25  # puncte tipografice; cuvintele mai înalte aparțin filigranului
ABATERE_RAND = 4  # puncte tipografice; sub această distanță verticală, rândul este același

CUVANT = re.compile(
    r'<word xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</word>'
)


def cuvintele_paginii(pagina):
    """Cuvintele paginii, fără filigran: (marginea de jos, marginea din stânga, cuvântul)."""
    cuvinte = []
    for gasit in CUVANT.finditer(pagina):
        stanga, sus, _, jos = map(float, gasit.groups()[:4])
        if jos - sus <= INALTIME_MAXIMA:
            cuvinte.append((jos, stanga, html.unescape(gasit[5])))
    return cuvinte


def randurile_paginii(cuvinte):
    """Rândurile paginii, de sus în jos, cu cuvintele ordonate de la stânga la dreapta."""
    randuri = []  # perechi: marginea de jos a primului cuvânt și cuvintele rândului
    for jos, stanga, cuvant in sorted(cuvinte):
        if randuri and abs(randuri[-1][0] - jos) < ABATERE_RAND:
            randuri[-1][1].append((stanga, cuvant))
        else:
            randuri.append((jos, [(stanga, cuvant)]))
    texte = []
    for _, ale_randului in randuri:
        texte.append(" ".join(cuvant for _, cuvant in sorted(ale_randului)))
    return texte


def fara_numarul_paginii(randuri):
    """Elimină ultimul rând, dacă este alcătuit numai din numărul paginii."""
    if randuri and re.fullmatch(r"\d{1,3}", randuri[-1]):
        return randuri[:-1]
    return randuri


def main(sursa, destinatie):
    """Scrie textul tuturor paginilor, fiecare precedată de numărul ei din fișierul PDF."""
    with open(sursa, encoding="utf-8") as fisier:
        pagini = fisier.read().split("<page ")[1:]
    text = []
    for numar, pagina in enumerate(pagini, 1):
        randuri = fara_numarul_paginii(randurile_paginii(cuvintele_paginii(pagina)))
        text.append(f"=== PAGINA PDF {numar} ===\n" + "\n".join(randuri))
    with open(destinatie, "w", encoding="utf-8") as fisier:
        fisier.write("\n".join(text) + "\n")
    print(f"{destinatie}: {len(text)} pagini")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
