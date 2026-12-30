"""Versiunea scurtă în engleză: pagina en/index.html și PDF-ul, din același text Markdown.
Rulare:
  python3 -B scripturi/genereaza_engleza.py            scrie pagina
  python3 -B scripturi/genereaza_engleza.py --pdf      scrie pagina și PDF-ul (cere Chromium și fonturile Noto Serif și Lato)
  python3 -B scripturi/genereaza_engleza.py --proba    nu scrie nimic; eșuează dacă pagina diferă de text
Un element Markdown necunoscut oprește generarea, ca textul să nu ajungă pe pagină cu semne de formatare."""

import html, re, subprocess, sys, tempfile
from pathlib import Path

R = Path(__file__).resolve().parent.parent
TEXT = R / "working-paper/atlas-december-1989-short-en.md"
PAGINA = R / "en/index.html"
PDF = R / "working-paper/atlas-december-1989-short-en.pdf"


def ancora(t):
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"[*`]", "", t).lower()).strip("-")


def linie(t):
    """Formatarea din interiorul unui rând; codul și linkurile sunt puse deoparte, ca semnele din ele să nu fie interpretate."""
    P = []

    def pune(x):
        P.append(x)
        return f"\x00{len(P) - 1}\x00"

    t = re.sub(
        r"`([^`]+)`", lambda m: pune("<code>" + html.escape(m[1], quote=False) + "</code>"), t
    )
    t = re.sub(
        r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
        lambda m: pune(
            f'<a href="{html.escape(m[2])}" rel="noopener">{html.escape(m[1], quote=False)}</a>'
        ),
        t,
    )
    t = re.sub(r'(^|[\s(\[*—])"', r"\1“", t).replace('"', "”")
    t = re.sub(r"(?<=\w)'|'(?=\d\ds)", "’", t)  # ghilimele și apostrofuri tipografice
    if "'" in t:
        raise ValueError(f"apostrof neinterpretat: {t[:120]}")
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", t)
    if "*" in t or re.search(r"\]\(", t):
        raise ValueError(f"semn de formatare neinterpretat: {t[:120]}")
    return re.sub("\x00(\\d+)\x00", lambda m: P[int(m[1])], t)


def tabel(L):
    c = lambda l: [x.strip() for x in l.strip().strip("|").split("|")]
    A = ["num" if x.endswith(":") else "" for x in c(L[1])]
    cel = (
        lambda e,
        x,
        a: f"<{e}{' class=num' if a else ''}{' scope=col' if e == 'th' else ''}>{linie(x)}</{e}>"
    )
    R_ = [c(l) for l in L[2:]]
    if any(len(r) != len(A) for r in R_):
        raise ValueError(f"tabel cu rânduri inegale: {L[0][:80]}")
    return (
        '<div class="tab" tabindex="0" role="region" aria-label="Table"><table><thead><tr>'
        + "".join(cel("th", x, a) for x, a in zip(c(L[0]), A))
        + "</tr></thead><tbody>"
        + "".join("<tr>" + "".join(cel("td", x, a) for x, a in zip(r, A)) + "</tr>" for r in R_)
        + "</tbody></table></div>"
    )


def corp(md):
    """Întoarce titlul, antetul, corpul și cuprinsul."""
    B = [b.split("\n") for b in re.split(r"\n\s*\n", md.strip())]
    titlu = B[0][0]
    assert titlu.startswith("# "), "primul rând trebuie să fie titlul"
    o = []
    cap = []
    C = []
    i = 1
    while i < len(B) and not B[i][0].startswith(">"):
        cap.append(linie(" ".join(B[i])))
        i += 1
    while i < len(B):
        b = B[i]
        x = b[0]
        if x == "---":
            pass
        elif x.startswith(">"):
            q = []
            while i < len(B) and B[i][0].startswith(">"):
                q += re.split(r"\n\s*\n", "\n".join(re.sub(r"^> ?", "", l) for l in B[i]))
                i += 1
            i -= 1
            o.append(
                f"<blockquote{' class=abstract id=abstract' if 'ABSTRACT' in q[0] else ''}>"
                + "".join(f"<p>{linie(' '.join(p.split(chr(10))))}</p>" for p in q if p.strip())
                + "</blockquote>"
            )
        elif m := re.match(r"(#{2,3}) (.+)$", x):
            a = ancora(m[2])
            n = len(m[1])
            C.append((n, a, linie(m[2])))
            o.append(f'<h{n} id="{a}">{linie(m[2])}</h{n}>')
            if len(b) > 1:
                raise ValueError(f"text lipit de titlu: {x}")
        elif m := re.fullmatch(r"!\[(Figure \d+) — (.+)\]\((\S+)\)", x):
            if not (TEXT.parent / m[3]).exists():
                raise ValueError(f"figura {m[3]} nu există")
            o.append(
                f'<figure id="{ancora(m[1])}"><a href="{m[3]}"><img src="{m[3]}" alt="{html.escape(m[2])}" loading="lazy"/></a><figcaption><strong>{m[1]}.</strong> {linie(m[2])}</figcaption></figure>'
            )
        elif x.startswith("|"):
            o.append(tabel(b))
        elif re.match(r"- |\d+\. ", x):
            e = "ul" if x[0] == "-" else "ol"
            if not all(re.match(r"- |\d+\. ", l) for l in b):
                raise ValueError(f"listă întreruptă: {x[:80]}")
            o.append(
                f"<{e}>"
                + "".join("<li>" + linie(re.sub(r"^(?:- |\d+\. )", "", l)) + "</li>" for l in b)
                + f"</{e}>"
            )
        elif x[0] in "#!<":
            raise ValueError(f"element necunoscut: {x[:80]}")
        else:
            o.append(f"<p>{linie(' '.join(b))}</p>")
        i += 1
    ids = [a for _, a, _ in C]
    if len(ids) != len(set(ids)):
        raise ValueError("două titluri au aceeași ancoră")
    return linie(titlu[2:]), cap, "\n".join(o), C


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
    m = re.search(r"(?m)^\*\*Author:\*\* (.+?) *\n\n\*\*About the author:\*\* \1 ", md)
    if not m:
        raise ValueError("antetul versiunii engleze nu are autorul urmat de prezentarea lui")
    return md.replace(m[0], "The author ", 1)


def pagina(md, semnata=False):
    autor = (
        re.search(r"(?m)^\*\*Author:\*\* (.+?) *$", md)[1]
        if semnata
        else "December 1989 · Open Data"
    )
    md = md if semnata else fara_nume(md)
    titlu, cap, c, C = corp(md)
    simplu = re.sub(r"<[^>]+>", "", titlu)
    rez = re.sub(r"<[^>]+>", "", re.search(r"(?s)class=abstract.*?<p>(.*?)</p>", c)[1]).replace(
        "ABSTRACT. ", ""
    )
    f = "fonts.googleapis.com/css2?family=Inter:wght@400;600;700&amp;family=JetBrains+Mono&amp;family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;0,6..72,700;1,6..72,400&amp;display=swap"
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{simplu}</title>
<meta name="description" content="{html.escape(html.unescape(rez))}"/>
<meta name="author" content="{autor}"/>
<link href="https://{f}" rel="stylesheet"/>
<style>{STIL}</style>
</head>
<body>
<nav class="top" aria-label="Versions"><div><span>Atlas December 1989 · short English version</span><a href="../working-paper/{PDF.name}">PDF</a><a href="../index.html" lang="ro" hreflang="ro">Versiunea română</a></div></nav>
<header class="head"><h1>{titlu}</h1>
{chr(10).join(f"<p>{x}</p>" for x in cap)}
</header>
<div class="grid">
<nav class="toc" aria-label="Contents"><b>Contents</b>{"".join(f'<a class="n{n}" href="#{a}">{t}</a>' for n, a, t in C)}</nav>
<main>
{c}
</main>
</div>
</body>
</html>
'''


def pdf(iesire=PDF):
    """PDF-ul se tipărește din varianta semnată, scrisă temporar lângă pagină, pentru ca imaginile să fie găsite."""
    ex = sorted(
        Path.home().glob(".cache/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell")
    )
    if not ex:
        raise SystemExit("Chromium nu a fost găsit; PDF-ul nu a fost scris")
    s = PAGINA.with_name("semnata.tmp.html")
    s.write_text(pagina(TEXT.read_text(encoding="utf8"), True), encoding="utf8")
    try:
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(
                [
                    str(ex[-1]),
                    "--no-pdf-header-footer",
                    f"--user-data-dir={d}",
                    "--virtual-time-budget=9000",
                    f"--print-to-pdf={iesire}",
                    s.as_uri(),
                ],
                check=True,
                capture_output=True,
                timeout=90,
            )
    finally:
        s.unlink()


if __name__ == "__main__":
    h = pagina(TEXT.read_text(encoding="utf8"))
    if "--proba" in sys.argv:
        ok = PAGINA.exists() and PAGINA.read_text(encoding="utf8") == h
        print("en/index.html corespunde textului" if ok else "en/index.html diferă de text")
        sys.exit(not ok)
    PAGINA.parent.mkdir(exist_ok=True)
    PAGINA.write_text(h, encoding="utf8")
    print("Scris: en/index.html")
    if "--pdf" in sys.argv:
        pdf()
        print("Scris:", PDF.relative_to(R))
