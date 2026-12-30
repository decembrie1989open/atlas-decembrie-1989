"""Niciun element nu iese din ecran, pe telefon, pe tabletă și pe calculator. Folosit de ruleaza.py la publicare; cere Chromium.
Toate paginile se deschid deodată, în cadre de lățimea cerută, într-o singură pornire a browserului."""

import html, http.server, re, subprocess, sys, tempfile, threading
from pathlib import Path

LATIMI = (360, 390, 820, 1200, 1440)
JS = r"""<script>addEventListener("load",async()=>{await document.fonts.ready;await new Promise(r=>setTimeout(r,300));const O=[];
for(const f of document.querySelectorAll("iframe")){const d=f.contentDocument,W=d.documentElement.clientWidth,taiat=x=>{for(let p=x.parentElement;p&&p!==d.body;p=p.parentElement)if(f.contentWindow.getComputedStyle(p).overflowX!=="visible")return true;return false};
const o=[...d.querySelectorAll("body *")].filter(x=>{const r=x.getBoundingClientRect();return r.width&&r.right>W+1&&!taiat(x)}),u=o.filter(x=>!o.some(y=>y!==x&&x.contains(y)));
O.push(f.title+"\t"+d.querySelectorAll("body *").length+"\t"+d.documentElement.scrollWidth+"\t"+u.slice(0,3).map(x=>x.tagName.toLowerCase()+(x.className&&x.className.baseVal===undefined?"."+x.className:"")+" „"+x.textContent.trim().replace(/\s+/g," ").slice(0,30)+"”, până la "+Math.round(x.getBoundingClientRect().right)).join("; "))}
document.body.innerHTML="<pre id=rez></pre>";document.getElementById("rez").textContent=O.join("\n")})</script>"""


def depasiri(R, chrome):
    R = Path(R)
    P = [p.name for p in sorted(R.glob("*.html"))]
    C = [(p, w) for p in P for w in LATIMI]
    H = (
        '<!doctype html><meta charset="utf-8"><body>'
        + "".join(
            f'<iframe title="{p} {w}" src="{p}" style="border:0;width:{w}px;height:900px"></iframe>'
            for p, w in C
        )
        + JS
        + "</body>"
    ).encode()

    class S(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k):
            super().__init__(*a, directory=str(R), **k)

        def log_message(s, *a):
            pass

        def do_GET(s):
            if s.path != "/__latime":
                return super().do_GET()
            s.send_response(200)
            s.send_header("Content-Type", "text/html; charset=utf-8")
            s.send_header("Content-Length", str(len(H)))
            s.end_headers()
            s.wfile.write(H)

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), S)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
            o = subprocess.run(
                [
                    chrome,
                    "--disable-gpu",
                    "--hide-scrollbars",
                    f"--user-data-dir={d}",
                    "--window-size=1600,1000",
                    "--virtual-time-budget=15000",
                    "--dump-dom",
                    f"http://127.0.0.1:{srv.server_port}/__latime",
                ],
                capture_output=True,
                text=True,
                timeout=60,
            ).stdout
    finally:
        srv.shutdown()
    m = re.search(r'(?s)<pre id="rez">(.*?)</pre>', o)
    L = [l.split("\t") for l in html.unescape(m[1]).split("\n")] if m else []
    if len(L) != len(C):
        return [f"au fost măsurate {len(L)} din {len(C)} combinații de pagină și lățime"]
    e = [f"{t} px: pagina nu s-a încărcat" for t, n, *_ in L if int(n) < 50]
    return e + [
        f"{t} px: pagina are {w} px; {x or 'element neidentificat'}"
        for t, n, w, x in L
        if int(w) > int(t.split()[-1])
    ]


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripturi"))
    import genereaza_figuri

    e = depasiri(
        sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent,
        genereaza_figuri.chrome(),
    )
    print("\n".join(e) or "Nicio depășire.")
    sys.exit(bool(e))
