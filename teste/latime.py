"""Niciun element nu iese din ecran, pe telefon, pe tabletă și pe calculator.

Folosit de ruleaza.py la publicare; cere Chromium. Toate paginile se deschid deodată, în cadre de
lățimea cerută, într-o singură pornire a browserului.
  python3 -B teste/latime.py [DIRECTOR]   verifică paginile din DIRECTOR sau pe cele din repository
"""

import html
import http.server
import re
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

LATIMI = (360, 390, 820, 1200, 1440)
ADRESA = "/__latime"  # pagina de măsurare; nu există pe disc
MINIM_ELEMENTE = 50  # o pagină cu mai puține elemente nu s-a încărcat

# Pentru fiecare cadru scrie un rând: titlul lui, numărul elementelor, lățimea conținutului și
# primele trei elemente care depășesc marginea din dreapta. Un element dintr-o zonă care își taie
# sau își derulează conținutul nu iese din ecran. Dintre elementele cuprinse unul în altul se
# numește cel interior.
PROGRAM = r"""<script>
addEventListener("load", async () => {
  await document.fonts.ready;
  await new Promise(gata => setTimeout(gata, 300));
  const randuri = [];
  for (const cadru of document.querySelectorAll("iframe")) {
    const pagina = cadru.contentDocument;
    const latime = pagina.documentElement.clientWidth;
    const elemente = [...pagina.querySelectorAll("body *")];
    const esteTaiat = element => {
      for (let p = element.parentElement; p && p !== pagina.body; p = p.parentElement) {
        if (cadru.contentWindow.getComputedStyle(p).overflowX !== "visible") return true;
      }
      return false;
    };
    const iesite = elemente.filter(element => {
      const cutie = element.getBoundingClientRect();
      return cutie.width && cutie.right > latime + 1 && !esteTaiat(element);
    });
    const interioare = iesite.filter(
      element => !iesite.some(altul => altul !== element && element.contains(altul))
    );
    const descriere = element => {
      const areClasa = element.className && element.className.baseVal === undefined;
      const clasa = areClasa ? "." + element.className : "";
      const text = element.textContent.trim().replace(/\s+/g, " ").slice(0, 30);
      const margine = Math.round(element.getBoundingClientRect().right);
      return `${element.tagName.toLowerCase()}${clasa} „${text}”, până la ${margine}`;
    };
    randuri.push([
      cadru.title,
      elemente.length,
      pagina.documentElement.scrollWidth,
      interioare.slice(0, 3).map(descriere).join("; "),
    ].join("\t"));
  }
  document.body.innerHTML = "<pre id=rez></pre>";
  document.getElementById("rez").textContent = randuri.join("\n");
})
</script>"""


def pagina_de_masurare(combinatii):
    """Pagina care deschide fiecare combinație (pagină, lățime) într-un cadru propriu."""
    cadre = [
        f'<iframe title="{pagina} {latime}" src="{pagina}" '
        f'style="border:0;width:{latime}px;height:900px"></iframe>'
        for pagina, latime in combinatii
    ]
    continut = '<!doctype html><meta charset="utf-8"><body>' + "".join(cadre) + PROGRAM + "</body>"
    return continut.encode()


def porneste_serverul(director, pagina):
    """Un server local pentru fișierele din director și pentru pagina de măsurare."""

    class Raspuns(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *argumente, **optiuni):
            super().__init__(*argumente, directory=str(director), **optiuni)

        def log_message(self, *argumente):
            pass

        def do_GET(self):
            if self.path != ADRESA:
                return super().do_GET()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(pagina)))
            self.end_headers()
            self.wfile.write(pagina)

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Raspuns)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def deschide(chrome, adresa):
    """Conținutul paginii, după ce programul din ea a rulat în Chromium."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profil:
        comanda = [
            chrome,
            "--disable-gpu",
            "--hide-scrollbars",
            f"--user-data-dir={profil}",
            "--window-size=1600,1000",
            "--virtual-time-budget=15000",
            "--dump-dom",
            adresa,
        ]
        return subprocess.run(comanda, capture_output=True, text=True, timeout=60).stdout


def erori_masurate(continut, asteptate):
    """Citește rezultatul scris de PROGRAM: paginile neîncărcate și cele mai late decât ecranul."""
    rezultat = re.search(r'(?s)<pre id="rez">(.*?)</pre>', continut)
    randuri = []
    if rezultat:
        randuri = [rand.split("\t") for rand in html.unescape(rezultat[1]).split("\n")]
    if len(randuri) != asteptate:
        return [f"au fost măsurate {len(randuri)} din {asteptate} combinații de pagină și lățime"]
    neincarcate = [
        f"{titlu} px: pagina nu s-a încărcat"
        for titlu, elemente, *_ in randuri
        if int(elemente) < MINIM_ELEMENTE
    ]
    prea_late = [
        f"{titlu} px: pagina are {latime} px; {iesite or 'element neidentificat'}"
        for titlu, _, latime, iesite in randuri
        if int(latime) > int(titlu.split()[-1])
    ]
    return neincarcate + prea_late


def depasiri(director, chrome):
    """Paginile din director mai late decât ecranul, cu lățimea lui și cu elementele care ies."""
    director = Path(director)
    pagini = [pagina.name for pagina in sorted(director.glob("*.html"))]
    combinatii = [(pagina, latime) for pagina in pagini for latime in LATIMI]
    server = porneste_serverul(director, pagina_de_masurare(combinatii))
    try:
        continut = deschide(chrome, f"http://127.0.0.1:{server.server_port}{ADRESA}")
    finally:
        server.shutdown()
    return erori_masurate(continut, len(combinatii))


def main():
    radacina = Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(radacina / "scripturi"))
    import genereaza_figuri

    director = sys.argv[1] if len(sys.argv) > 1 else radacina
    erori = depasiri(director, genereaza_figuri.chrome())
    print("\n".join(erori) or "Nicio depășire.")
    return erori


if __name__ == "__main__":
    sys.exit(bool(main()))
