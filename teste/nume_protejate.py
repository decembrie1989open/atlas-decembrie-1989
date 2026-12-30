#!/usr/bin/env python3
"""Caută numele persoanelor protejate în tot ce ar deveni public. Lista rămâne locală; mesajele nu redau numele.
python3 -B teste/nume_protejate.py --commituri <argumente git rev-list>   verifică fiecare commit trimis, inclusiv textele șterse între timp
python3 -B teste/nume_protejate.py --referinta <nume> <obiect>            numele ramurii sau al etichetei și mesajul etichetei"""

import csv, hashlib, html, re, zlib, subprocess, sys, unicodedata
from pathlib import Path

R = Path(__file__).resolve().parent.parent
IMAGINI = {".png", ".jpg", ".jpeg", ".webp", ".ico"}


def lista():
    p = R.parent / "handoff-v3.3/nume-protejate.txt"
    return (
        [l for l in p.read_text(encoding="utf8").split("\n") if l.strip()] if p.exists() else None
    )


def cuvinte(x):
    x = "".join(
        c
        for c in unicodedata.normalize("NFKD", html.unescape(x).casefold())
        if not unicodedata.combining(c)
    )
    return re.sub(r"[\W\d_]+", " ", x).split()


class Cautare:
    def __init__(s, nume):
        s.d = {}
        for i, x in enumerate(sorted(nume), 1):
            c = tuple(cuvinte(x))
            s.d.setdefault(c[0], []).append((c, i))

    def __call__(s, text):
        # și textul brut (atribute, comentarii), și cel fără marcaje (nume despărțite de etichete)
        return sorted(
            {
                i
                for t in {text, re.sub(r"<[^>]*>", " ", text)}
                for w in [cuvinte(t)]
                for k, a in enumerate(w)
                for c, i in s.d.get(a, ())
                if tuple(w[k : k + len(c)]) == c
            }
        )


def toate_codarile(b):
    return " \n ".join(
        [
            b.decode("utf8", "replace"),
            b.decode("latin-1"),
            b.decode("iso8859-2", "replace"),
            *(b[k:].decode(c, "replace") for c in ("utf-16-le", "utf-16-be") for k in (0, 1)),
        ]
    )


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


def imagine(b):
    """Imaginile publicate nu au voie să conțină metadate sau date adăugate; ce nu poate fi citit complet se respinge."""
    if b[:4] == b"\x89PNG":
        i = 8
        t = b""
        while t != b"IEND":
            if i + 12 > len(b):
                raise ValueError("PNG incomplet")
            n = int.from_bytes(b[i : i + 4], "big")
            t = b[i + 4 : i + 8]
            i += 12 + n
            if t not in PNG_ADMISE:
                raise ValueError(f"imagine cu metadate: blocul {t.decode('latin-1')}")
        if i != len(b):
            raise ValueError("date după sfârșitul imaginii")
    elif b[:3] == b"\xff\xd8\xff":
        i = 2
        while True:
            if i + 2 > len(b) or b[i] != 0xFF:
                raise ValueError("JPEG incomplet")
            m, n = b[i + 1], int.from_bytes(b[i + 2 : i + 4], "big")
            if m == 0xD9:
                break
            if (
                m == 0xFE
                or 0xE0 <= m <= 0xEF
                and (m, n, b[i + 4 : i + 9]) not in ((0xE0, 16, b"JFIF\0"), (0xEE, 14, b"Adobe"))
            ):
                raise ValueError(f"imagine cu metadate: segmentul {m:#x}")
            i += 2 + n
            if (
                m == 0xDA
            ):  # datele comprimate, până la următorul marcaj; după fiecare parcurgere urmează alte segmente
                while i + 1 < len(b) and not (
                    b[i] == 0xFF and b[i + 1] not in (0, *range(0xD0, 0xD8))
                ):
                    i += 1
        if b[i + 2 :].strip(b"\0\r\n"):
            raise ValueError("date după sfârșitul imaginii")
    else:
        raise ValueError("format de imagine neverificabil")


def siruri(b):
    """Șirurile PDF, decodate: hexazecimale sau literale, cu secvențe de evitare, în UTF-16 sau pe un octet."""
    E = {b"n": b"\n", b"r": b"\r", b"t": b"\t", b"b": b"\b", b"f": b"\f"}
    r = [
        bytes.fromhex((h + b"0" * (len(h) % 2)).decode())
        for h in (re.sub(rb"\s", b"", x) for x in re.findall(rb"<([0-9A-Fa-f\s]+)>", b))
    ]
    r += [
        re.sub(
            rb"\\([0-7]{1,3}|\r?\n|.)",
            lambda m: bytes([int(m[1], 8) & 255])
            if m[1][:1].isdigit()
            else E.get(m[1], b"" if m[1].strip() == b"" else m[1]),
            x,
            flags=re.S,
        )
        for x in re.findall(rb"\(((?:\\.|[^\\()]|\((?:\\.|[^\\()])*\))*)\)", b, re.S)
    ]
    return " \n ".join(
        x[2:].decode("utf-16-be", "replace") if x[:2] == b"\xfe\xff" else toate_codarile(x)
        for x in r
    )


def obiecte_pdf(b):
    """Tot ce conține PDF-ul în afara pixelilor: obiectele, fluxurile decomprimate, imaginile JPEG. Ce nu poate fi citit se respinge."""
    r = []
    o = []
    u = 0
    for m in re.finditer(rb"stream\r?\n(.*?)endstream", b, re.S):
        cap = b[max(u, b.rfind(b" obj", 0, m.start())) : m.start()]
        o.append(b[u : m.start()])
        u = m.end()
        f = re.findall(rb"/(\w+Decode)\b", cap)
        if not f and b"/Filter" not in cap:
            r.append(m[1])
            continue
        if f == [b"DCTDecode"]:
            imagine(m[1].rstrip(b"\r\n"))
            continue
        if f != [b"FlateDecode"]:
            raise ValueError("PDF cu un flux care nu poate fi citit")
        z = zlib.decompressobj()
        try:
            d = z.decompress(m[1])
        except zlib.error:
            d = None
        if d is None or not z.eof:
            raise ValueError("PDF cu un obiect care nu poate fi citit")
        if re.search(rb"/Subtype\s*/Image\b", cap):
            continue  # pixeli
        (o if b"/ObjStm" in cap else r).append(d)
    o = b"\n".join(o + [b[u:]])
    if re.search(rb"/EmbeddedFile|/Filespec|/Encrypt\b", o):
        raise ValueError("PDF cu fișiere atașate sau criptat")
    return (
        toate_codarile(o)
        + " \n "
        + siruri(o)
        + " \n "
        + " \n ".join(x.decode(c, "replace") for x in r for c in ("utf8", "latin-1"))
    )


def text(nume, octeti):
    x = Path(nume).suffix.lower()
    if octeti[:5] == b"%PDF-" or x == ".pdf":
        brut = obiecte_pdf(octeti)
        for p in (["pdftotext", "-", "-"], ["pdfinfo", "-"], ["pdfinfo", "-meta", "-"]):
            r = subprocess.run(p, input=octeti, capture_output=True)
            if r.returncode:
                raise ValueError("PDF care nu poate fi citit")
            brut += " \n " + r.stdout.decode("utf8", "replace")
        return brut
    if x in IMAGINI:
        imagine(octeti)
        return ""
    return octeti.decode("utf8")


def admise():
    return {
        r["fisier"]: r["sha256"]
        for r in csv.DictReader(open(R / "teste/texte_cu_nume.csv", encoding="utf8"))
    }


def verifica(c, nume, octeti, A, unde=""):
    # excepția este legată de conținutul exact: orice modificare a unui document declarat îl aduce din nou la verificare
    if A.get(nume) == hashlib.sha256(octeti).hexdigest():
        return []
    try:
        g = c(nume + " \n " + text(nume, octeti))
    except (ValueError, OSError) as x:
        return [
            f"{unde}{hash_scurt(nume) if c(nume) else nume}: nu poate fi verificat ({x if type(x) is ValueError else type(x).__name__})"
        ]
    n = f"fișierul cu codul {hash_scurt(nume)}" if c(nume) else nume
    return [f"{unde}{n}: un nume din lista protejată (rândul {i})" for i in g]


def hash_scurt(x):
    return hashlib.sha256(x.encode()).hexdigest()[:8]


def director(c):
    # documentele oficiale deja publicate conțin nume; ele sunt declarate prin suma de control
    A = admise()
    F = [(str(f.relative_to(R)), f) for f in sorted(R.rglob("*")) if f.is_file()]
    return [
        x
        for q, f in F
        if q.split("/")[0] not in (".git", "texte_externe") and "__pycache__" not in q
        for x in verifica(c, q, f.read_bytes(), A)
    ]


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, check=True).stdout


def commituri(c, arg):
    e = []
    A = admise()
    vazut = set()
    for h in git("rev-list", *arg).decode().split():
        u = f"commitul {h[:8]}: "
        e += [
            f"{u}un nume din lista protejată în mesaj sau la autor (rândul {i})"
            for i in c(
                toate_codarile(git("cat-file", "commit", h))
                + " \n "
                + git(
                    "show", "-s", "--encoding=UTF-8", "--format=%an%n%ae%n%cn%n%ce%n%B", h
                ).decode("utf8", "replace")
            )
        ]
        # fiecare fișier adăugat sau modificat, întreg, așa cum era în acel commit
        P = (
            git(
                "diff-tree",
                "-r",
                "-m",
                "--root",
                "-z",
                "--no-commit-id",
                "--no-renames",
                "--diff-filter=d",
                h,
            )
            .decode("utf8", "surrogateescape")
            .split("\0")
        )
        for meta, q in zip(P[::2], P[1::2]):
            mod, b = meta.split()[1], meta.split()[3]
            if (b, q) in vazut or mod == "160000":
                continue
            vazut.add((b, q))
            e += verifica(c, q, git("cat-file", "blob", b), A, u)
    return e


def referinta(c, ref, obj):
    e = [f"numele referinței conține un nume din lista protejată (rândul {i})" for i in c(ref)]
    while git("cat-file", "-t", obj).strip() == b"tag":
        o = git("cat-file", "tag", obj)
        e += [
            f"eticheta {obj[:8]}: un nume din lista protejată (rândul {i})"
            for i in c(toate_codarile(o))
        ]
        obj = o.split(b"\n", 1)[0].split()[1].decode()
    return e


if __name__ == "__main__":
    n = lista()
    if n is None:
        sys.exit(
            "Lipsește lista locală a numelor protejate (handoff-v3.3/nume-protejate.txt); verificarea nu se poate face."
        )
    a = sys.argv[1:]
    c = Cautare(n)
    e = (
        commituri(c, a[1:])
        if a[:1] == ["--commituri"]
        else referinta(c, *a[1:3])
        if a[:1] == ["--referinta"]
        else director(c)
    )
    print("\n".join(e[:20]))
    sys.exit(bool(e))
