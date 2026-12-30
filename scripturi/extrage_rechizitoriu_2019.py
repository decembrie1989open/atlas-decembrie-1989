"""Extrage textul paginat al volumului I integral al rechizitoriului din 5 aprilie 2019 (OFF-2019-I).

    pdftotext -bbox rechizitoriu_Revolutia_1989.pdf rechizitoriu-2019.bbox
    python3 scripturi/extrage_rechizitoriu_2019.py rechizitoriu-2019.bbox texte_externe/OFF-2019-parchet-militar-rechizitoriu-integral.txt

Filigranul publicației (caractere mai înalte de 25 pt) și numerele de pagină sunt eliminate. Limitele capitolelor din
analyze_pillar2_pillar3.py se raportează la liniile textului obținut astfel. Textul conține date personale și nu se redistribuie.
"""

import html
import re
import sys

CUVANT = re.compile(
    r'<word xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</word>'
)


def main(sursa, destinatie):
    with open(sursa, encoding="utf-8") as f:
        pagini = f.read().split("<page ")[1:]
    text = []
    for n, pagina in enumerate(pagini, 1):
        cuvinte = []
        for m in CUVANT.finditer(pagina):
            x0, y0, _, y1 = map(float, m.groups()[:4])
            if y1 - y0 <= 25:
                cuvinte.append((y1, x0, html.unescape(m[5])))
        linii = []
        for y, x, c in sorted(cuvinte):
            if linii and abs(linii[-1][0] - y) < 4:
                linii[-1][1].append((x, c))
            else:
                linii.append([y, [(x, c)]])
        randuri = [" ".join(c for _, c in sorted(l[1])) for l in linii]
        if randuri and re.fullmatch(r"\d{1,3}", randuri[-1]):
            randuri.pop()
        text.append(f"=== PAGINA PDF {n} ===\n" + "\n".join(randuri))
    with open(destinatie, "w", encoding="utf-8") as f:
        f.write("\n".join(text) + "\n")
    print(f"{destinatie}: {len(text)} pagini")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
