"""Versiunea scurtă în engleză: pagina en/index.html și PDF-ul, din același text Markdown.

Textul: working-paper/atlas-december-1989-short-en.md.

Rulare:
  python3 -B scripturi/genereaza_engleza.py            scrie pagina
  python3 -B scripturi/genereaza_engleza.py --pdf      scrie pagina și PDF-ul
                                                       (cere Chromium, Noto Serif și Lato)
  python3 -B scripturi/genereaza_engleza.py --proba    nu scrie nimic; eșuează dacă pagina
                                                       diferă de text

Un element Markdown necunoscut oprește generarea, ca textul să nu ajungă pe pagină cu semne de
formatare.
"""

import html
import itertools
import re
import subprocess
import sys
import tempfile
from pathlib import Path

RADACINA = Path(__file__).resolve().parent.parent
TEXT = RADACINA / "working-paper/atlas-december-1989-short-en.md"
PAGINA = RADACINA / "en/index.html"
PDF = RADACINA / "working-paper/atlas-december-1989-short-en.pdf"

FONTURI = (
    "fonts.googleapis.com/css2?family=Inter:wght@400;600;700"
    "&amp;family=JetBrains+Mono"
    "&amp;family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;0,6..72,700;1,6..72,400"
    "&amp;display=swap"
)
PUNCT_DE_LISTA = r"- |\d+\. "


# Formatarea din interiorul unui rând


def ancora(text):
    """Adresa unui titlu în pagină: litere mici și cifre, despărțite prin cratime."""
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"[*`]", "", text).lower()).strip("-")


def fara_marcaje(text):
    return re.sub(r"<[^>]+>", "", text)


def linie(text):
    """Transformă în HTML formatarea din interiorul unui rând.

    Codul și linkurile sunt puse deoparte, ca semnele din ele să nu fie interpretate.
    """
    deoparte = []

    def pune_deoparte(fragment):
        deoparte.append(fragment)
        return f"\x00{len(deoparte) - 1}\x00"

    def cod(gasit):
        return pune_deoparte("<code>" + html.escape(gasit[1], quote=False) + "</code>")

    def legatura(gasit):
        adresa, eticheta = html.escape(gasit[2]), html.escape(gasit[1], quote=False)
        return pune_deoparte(f'<a href="{adresa}" rel="noopener">{eticheta}</a>')

    text = re.sub(r"`([^`]+)`", cod, text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", legatura, text)
    # ghilimele și apostrofuri tipografice
    text = re.sub(r'(^|[\s(\[*—])"', r"\1“", text).replace('"', "”")
    text = re.sub(r"(?<=\w)'|'(?=\d\ds)", "’", text)
    if "'" in text:
        raise ValueError(f"apostrof neinterpretat: {text[:120]}")
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    if "*" in text or re.search(r"\]\(", text):
        raise ValueError(f"semn de formatare neinterpretat: {text[:120]}")
    return re.sub("\x00(\\d+)\x00", lambda gasit: deoparte[int(gasit[1])], text)


# Elementele textului; un bloc este lista rândurilor dintre două rânduri goale


def celule(rand):
    return [celula.strip() for celula in rand.strip().strip("|").split("|")]


def rand_de_tabel(element, texte, numerice):
    """Un rând HTML; coloanele numerice se aliniază la dreapta."""
    rezultat = ""
    for text, numerica in zip(texte, numerice):
        clasa = " class=num" if numerica else ""
        rol = " scope=col" if element == "th" else ""
        rezultat += f"<{element}{clasa}{rol}>{linie(text)}</{element}>"
    return f"<tr>{rezultat}</tr>"


def tabel(randuri):
    """Tabelul: antetul, rândul de aliniere, apoi datele."""
    numerice = [aliniere.endswith(":") for aliniere in celule(randuri[1])]
    date = [celule(rand) for rand in randuri[2:]]
    if any(len(rand) != len(numerice) for rand in date):
        raise ValueError(f"tabel cu rânduri inegale: {randuri[0][:80]}")
    return (
        '<div class="tab" tabindex="0" role="region" aria-label="Table"><table><thead>'
        + rand_de_tabel("th", celule(randuri[0]), numerice)
        + "</thead><tbody>"
        + "".join(rand_de_tabel("td", rand, numerice) for rand in date)
        + "</tbody></table></div>"
    )


def este_citat(bloc):
    return bloc[0].startswith(">")


def citat(blocuri):
    """Blocurile de citat alăturate formează un singur element; cel cu rezumatul are stilul lui."""
    paragrafe = []
    for bloc in blocuri:
        text = "\n".join(re.sub(r"^> ?", "", rand) for rand in bloc)
        paragrafe += re.split(r"\n\s*\n", text)
    clasa = " class=abstract id=abstract" if "ABSTRACT" in paragrafe[0] else ""
    continut = ""
    for paragraf in paragrafe:
        if paragraf.strip():
            continut += f"<p>{linie(paragraf.replace(chr(10), ' '))}</p>"
    return f"<blockquote{clasa}>{continut}</blockquote>"


def ilustratie(numar, legenda, adresa):
    """Figura, cu legenda ei; fișierul imaginii trebuie să existe."""
    if not (TEXT.parent / adresa).exists():
        raise ValueError(f"figura {adresa} nu există")
    return (
        f'<figure id="{ancora(numar)}"><a href="{adresa}">'
        f'<img src="{adresa}" alt="{html.escape(legenda)}" loading="lazy"/></a>'
        f"<figcaption><strong>{numar}.</strong> {linie(legenda)}</figcaption></figure>"
    )


def lista(randuri):
    """Lista cu puncte sau numerotată; fiecare rând trebuie să fie un punct al ei."""
    element = "ul" if randuri[0][0] == "-" else "ol"
    if not all(re.match(PUNCT_DE_LISTA, rand) for rand in randuri):
        raise ValueError(f"listă întreruptă: {randuri[0][:80]}")
    puncte = [linie(re.sub(r"^(?:- |\d+\. )", "", rand)) for rand in randuri]
    return f"<{element}>" + "".join(f"<li>{punct}</li>" for punct in puncte) + f"</{element}>"


def element(bloc):
    """HTML-ul unui bloc care nu este nici titlu, nici citat."""
    primul = bloc[0]
    if figura := re.fullmatch(r"!\[(Figure \d+) — (.+)\]\((\S+)\)", primul):
        return ilustratie(*figura.groups())
    if primul.startswith("|"):
        return tabel(bloc)
    if re.match(PUNCT_DE_LISTA, primul):
        return lista(bloc)
    if primul[0] in "#!<":
        raise ValueError(f"element necunoscut: {primul[:80]}")
    return f"<p>{linie(' '.join(bloc))}</p>"


def corp(md):
    """Întoarce titlul, antetul, corpul și cuprinsul.

    Antetul este lista paragrafelor dintre titlu și primul citat, care este rezumatul. Cuprinsul
    este lista titlurilor: nivelul, ancora și textul fiecăruia.
    """
    blocuri = [bloc.split("\n") for bloc in re.split(r"\n\s*\n", md.strip())]
    titlu = blocuri[0][0]
    assert titlu.startswith("# "), "primul rând trebuie să fie titlul"
    rezumat = next((i for i, bloc in enumerate(blocuri) if este_citat(bloc)), len(blocuri))
    antet = [linie(" ".join(bloc)) for bloc in blocuri[1:rezumat]]

    elemente = []
    cuprins = []
    for sunt_citate, grup in itertools.groupby(blocuri[rezumat:], key=este_citat):
        if sunt_citate:
            elemente.append(citat(grup))
            continue
        for bloc in grup:
            if bloc[0] == "---":
                continue
            if subtitlu := re.match(r"(#{2,3}) (.+)$", bloc[0]):
                nivel, adresa, text = len(subtitlu[1]), ancora(subtitlu[2]), linie(subtitlu[2])
                cuprins.append((nivel, adresa, text))
                elemente.append(f'<h{nivel} id="{adresa}">{text}</h{nivel}>')
                if len(bloc) > 1:
                    raise ValueError(f"text lipit de titlu: {bloc[0]}")
            else:
                elemente.append(element(bloc))

    adrese = [adresa for _, adresa, _ in cuprins]
    if len(adrese) != len(set(adrese)):
        raise ValueError("două titluri au aceeași ancoră")
    return linie(titlu[2:]), antet, "\n".join(elemente), cuprins


# Pagina și PDF-ul


STIL = """
:root{--ink:#16181D;--ink-2:#3B4050;--ox:#1C3557;--rule:#D9D4C8;--paper:#FBFAF7}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:20px}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.68 Newsreader,"Noto Serif",Georgia,serif}
a{color:var(--ox)}a:focus-visible,.tab:focus-visible{outline:2px solid var(--ox);outline-offset:2px}
.top{background:var(--ox);color:#fff;font:600 14px/1.4 Inter,Lato,sans-serif}.top div{max-width:1240px;margin:auto;padding:13px 24px;display:flex;gap:8px 26px;flex-wrap:wrap}.top a{color:#fff}.top span{margin-right:auto}
.head{max-width:1240px;margin:auto;padding:42px 24px 26px;border-bottom:1px solid var(--rule)}
h1{font-size:clamp(27px,3.5vw,40px);line-height:1.2;margin:0 0 18px;max-width:30ch;max-width:min(100%,980px);font-weight:600}.head p{margin:0 0 6px;font:14px/1.6 Inter,Lato,sans-serif;color:var(--ink-2)}
.grid{max-width:1240px;margin:auto;padding:30px 24px 70px;display:grid;grid-template-columns:270px minmax(0,1fr);gap:52px}
.toc{position:sticky;top:20px;align-self:start;max-height:calc(100vh - 40px);overflow:auto;font:13.5px/1.45 Inter,Lato,sans-serif}.toc b{display:block;margin-bottom:9px}.toc a{display:block;padding:4px 0;text-decoration:none;color:var(--ink-2)}.toc a:hover{color:var(--ox);text-decoration:underline}.toc .n3{padding-left:15px;font-size:12.8px}
main{max-width:790px}h2{font-size:27px;line-height:1.25;margin:52px 0 14px;padding-top:18px;border-top:1px solid var(--rule)}h3{font-size:20px;line-height:1.3;margin:32px 0 9px}p{margin:0 0 15px}
blockquote{margin:0 0 20px;padding:4px 0 4px 20px;border-left:3px solid var(--rule);color:var(--ink-2)}.abstract{background:#fff;border:1px solid var(--rule);border-left:4px solid var(--ox);padding:20px 24px 7px;color:var(--ink)}
li{margin-bottom:8px}code{font:.84em "JetBrains Mono","Noto Mono",monospace;overflow-wrap:anywhere}
figure{margin:26px 0}figure img{width:100%;height:auto;display:block;border:1px solid var(--rule);background:#fff}figcaption{margin-top:8px;font:13.5px/1.5 Inter,Lato,sans-serif;color:var(--ink-2)}
.tab{overflow-x:auto;margin:20px 0}table{border-collapse:collapse;width:100%;font:14px/1.5 Inter,Lato,sans-serif;background:#fff}th,td{text-align:left;vertical-align:top;padding:9px 12px;border-bottom:1px solid var(--rule)}thead th{border-bottom:2px solid var(--ox)}.num{text-align:right;font-variant-numeric:tabular-nums}
#references~ul,#sources-cited~ul{font-size:15px;line-height:1.55;padding-left:18px}
@media(max-width:940px){.grid{grid-template-columns:minmax(0,1fr);gap:18px}.toc{position:static;max-height:none}}
@page{size:A4;margin:21mm 20mm 20mm;@bottom-center{content:counter(page);font:8.5pt Lato,sans-serif;color:#4A505E}}
@media print{body{font:10.3pt/1.5 "Noto Serif",Georgia,serif;background:#fff}.top,.toc{display:none}.head{padding:0 0 10pt;max-width:none}h1{font-size:21pt}.head p{font:8.8pt/1.5 Lato,sans-serif}.grid{display:block;padding:12pt 0 0;max-width:none}main{max-width:none}
h2{font-size:15pt;margin:20pt 0 7pt;padding-top:9pt}h3{font-size:11.8pt;margin:13pt 0 4pt}h2,h3{break-after:avoid}p{margin-bottom:7pt;orphans:3;widows:3}figure,tr,.abstract{break-inside:avoid}figure{margin:11pt 0}figure img{max-height:150mm;object-fit:contain;border:0}figcaption{font:8.6pt/1.4 Lato,sans-serif}.tab{overflow:visible;margin:9pt 0}table{font:8.7pt/1.4 Lato,sans-serif}th,td{padding:4pt 6pt}li{margin-bottom:3.5pt}#references~ul,#sources-cited~ul{font-size:8.8pt;line-height:1.42}a{color:inherit;text-decoration:none}}
"""


def fara_nume(md):
    """Pagina de pe site nu numește autorul (hotărârea lui); textul și PDF-ul rămân semnate."""
    antet = re.search(r"(?m)^\*\*Author:\*\* (.+?) *\n\n\*\*About the author:\*\* \1 ", md)
    if not antet:
        raise ValueError("antetul versiunii engleze nu are autorul urmat de prezentarea lui")
    return md.replace(antet[0], "The author ", 1)


def pagina(md, semnata=False):
    """Pagina întreagă; varianta semnată servește numai la tipărirea PDF-ului."""
    if semnata:
        autor = re.search(r"(?m)^\*\*Author:\*\* (.+?) *$", md)[1]
    else:
        autor = "December 1989 · Open Data"
        md = fara_nume(md)
    titlu, antet, continut, cuprins = corp(md)
    rezumat = re.search(r"(?s)class=abstract.*?<p>(.*?)</p>", continut)[1]
    descriere = fara_marcaje(rezumat).replace("ABSTRACT. ", "")
    paragrafe_antet = "\n".join(f"<p>{paragraf}</p>" for paragraf in antet)
    legaturi_cuprins = "".join(
        f'<a class="n{nivel}" href="#{adresa}">{text}</a>' for nivel, adresa, text in cuprins
    )
    versiuni = (
        "<div><span>Atlas December 1989 · short English version</span>"
        f'<a href="../working-paper/{PDF.name}">PDF</a>'
        '<a href="../index.html" lang="ro" hreflang="ro">Versiunea română</a></div>'
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{fara_marcaje(titlu)}</title>
<meta name="description" content="{html.escape(html.unescape(descriere))}"/>
<meta name="author" content="{autor}"/>
<link href="https://{FONTURI}" rel="stylesheet"/>
<style>{STIL}</style>
</head>
<body>
<nav class="top" aria-label="Versions">{versiuni}</nav>
<header class="head"><h1>{titlu}</h1>
{paragrafe_antet}
</header>
<div class="grid">
<nav class="toc" aria-label="Contents"><b>Contents</b>{legaturi_cuprins}</nav>
<main>
{continut}
</main>
</div>
</body>
</html>
"""


def pdf(iesire=PDF):
    """Tipărește PDF-ul din varianta semnată.

    Varianta se scrie temporar lângă pagină, pentru ca imaginile să fie găsite.
    """
    chromium = sorted(
        Path.home().glob(".cache/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell")
    )
    if not chromium:
        raise SystemExit("Chromium nu a fost găsit; PDF-ul nu a fost scris")
    semnata = PAGINA.with_name("semnata.tmp.html")
    semnata.write_text(pagina(TEXT.read_text(encoding="utf8"), True), encoding="utf8")
    try:
        with tempfile.TemporaryDirectory() as profil:
            subprocess.run(
                [
                    str(chromium[-1]),
                    "--no-pdf-header-footer",
                    f"--user-data-dir={profil}",
                    "--virtual-time-budget=9000",
                    f"--print-to-pdf={iesire}",
                    semnata.as_uri(),
                ],
                check=True,
                capture_output=True,
                timeout=90,
            )
    finally:
        semnata.unlink()


def main():
    """Scrie sau verifică pagina engleză; cu --pdf, tipărește și varianta semnată."""
    continut = pagina(TEXT.read_text(encoding="utf8"))
    if "--proba" in sys.argv:
        corespunde = PAGINA.exists() and PAGINA.read_text(encoding="utf8") == continut
        if corespunde:
            print("en/index.html corespunde textului")
        else:
            print("en/index.html diferă de text")
        sys.exit(not corespunde)
    PAGINA.parent.mkdir(exist_ok=True)
    PAGINA.write_text(continut, encoding="utf8")
    print("Scris: en/index.html")
    if "--pdf" in sys.argv:
        pdf()
        print("Scris:", PDF.relative_to(RADACINA))


if __name__ == "__main__":
    main()
