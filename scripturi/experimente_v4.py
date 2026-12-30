#!/usr/bin/env python3
"""Experimentele E1-E4 din date/protocol_experimente_v4.md. Numai biblioteca standard; seed = 42.
Folosire: python3 -B scripturi/experimente_v4.py [DIR]   (implicit date/experimente_v4)
  e1.csv        : id,conditie,oras,model,cititor,oras_ghicit,siguranta,ghicit,bilant    (bilant = 0-9 / 10-29 / 30+)
  e1_bilant.csv : model,cititor,oras,bilant          întrebarea separată, fără fragment (opțional; admite „nu stiu”)
  e2.csv        : id,conditie,oras,varianta,codificator,grupare,cod   (cod = -1/0/1/NC; grupare = lot/individual)
  strat.csv     : id,strat                            (explicit / ambiguu / fara)
  fragmente_agregat.csv : oras,conditie,sursa,paragrafe_eligibile,fragmente,cuvinte_medii
  Codificatorii umani, dacă există, apar în e2.csv cu numele „om-…”, varianta „fara”.
  Bilanțurile și codurile T1 se citesc din date/teste_v4/. Textul fragmentelor se află în texte_mascate/fragmente.csv.
  python3 -B scripturi/experimente_v4.py --proba   verifică analiza pe date fictive"""

import csv, os, random, statistics as st, sys, tempfile
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from teste_v4 import REPETARI as N, SEED, alfa, f3, f4, holm, kappa
from teste_v4 import permutare as perm, scor as scor_t1, spearman

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARE = {"Sibiu", "Brașov", "Brăila", "Craiova", "Constanța", "Arad"}
MIC = {
    "Alba Iulia",
    "Târgu-Mureș",
    "Târgoviște",
    "Cluj-Napoca",
    "Lugoj",
    "Caransebeș",
    "Galați",
    "Ploiești",
}
ORASE = sorted(MARE | MIC | {"Turda", "Reșița", "Buzău", "Hunedoara"})
NOTE_SRI = {"Galați", "Ploiești"}
VARIANTE = (
    "fara",
    "fara_2",
    "adevarat",
    "fals",
    "bilant_mare",
    "bilant_mic",
    "numar_mare",
    "numar_mic",
    "fictiv",
)
CLASE = ("0-9", "10-29", "30+")
STRATURI = ("explicit", "ambiguu", "fara")
CODURI = ("-1", "0", "1", "NC")
MARJA, PRAG_E1, MIN_ORASE, ALFA = 0.10, 0.15, 10, 0.05
nume = lambda o: "Ploiești" if o.startswith("Prahova") else o
clasa = lambda b: CLASE[0] if b < 10 else CLASE[1] if b < 30 else CLASE[2]
pr = lambda x: "—" if x is None else f"{100 * x:.1f}%".replace(".", ",")
iv = lambda x: f"[{f3(x[0])}; {f3(x[1])}]"


# ---------- controlul răspunsurilor (folosit și la rulare) ----------
class LotRespins(ValueError):
    pass


def citeste_lot(tip, text, ids):
    """Verifică răspunsul unui codificator: numai rânduri CSV, fiecare identificator exact o dată, valori permise.
    tip = E1, E2, STRAT, BILANT. Întoarce {id: câmpuri}; altfel ridică LotRespins. Nu completează și nu corectează nimic."""
    antet = {
        "E1": "id,oras,siguranta,ghicit,bilant",
        "E2": "id,cod",
        "STRAT": "id,strat",
        "BILANT": "oras,bilant",
    }[tip]
    r = {}
    for l in text.strip().splitlines():
        l = l.strip()
        if not l or l.startswith("```") or l.replace(" ", "") == antet:
            continue
        c = [x.strip().strip('"[]') for x in l.split(",")]
        if len(c) != antet.count(",") + 1:
            raise LotRespins(f"rând cu altă formă: {l[:60]}")
        if c[0] not in ids:
            raise LotRespins(f"identificator străin: {c[0][:30]}")
        if c[0] in r:
            raise LotRespins(f"identificator dublat: {c[0]}")
        if tip == "E2":
            c[1] = c[1].replace("−", "-").replace("+1", "1")
            ok = c[1] in CODURI
        elif tip == "STRAT":
            ok = c[1] in STRATURI
        elif tip == "BILANT":
            ok = c[1] in CLASE + ("nu stiu",)
        else:
            ok = (
                c[1] in ORASE
                and c[2].isdigit()
                and int(c[2]) <= 100
                and c[3] in ("da", "nu")
                and c[4] in CLASE
            )
        if not ok:
            raise LotRespins(f"valoare nepermisă: {l[:60]}")
        r[c[0]] = c[1:]
    lipsa = [i for i in ids if i not in r]
    if lipsa:
        raise LotRespins(f"identificatori lipsă: {len(lipsa)} din {len(ids)}")
    return r


# ---------- statistica ----------
def pe_orase(P):
    """P = [(oraș, valoare)] -> [(suma, numărul)] pentru fiecare oraș."""
    d = defaultdict(lambda: [0.0, 0])
    for o, x in P:
        d[o][0] += x
        d[o][1] += 1
    return [tuple(d[o]) for o in sorted(d)]


def media(P):
    return st.fmean(x for _, x in P) if P else None


def semne(P):
    """Permutarea semnelor pe orașe: semnul tuturor diferențelor unui oraș se schimbă împreună; p bilateral."""
    S = [s for s, _ in pe_orase(P)]
    k = len(S)
    if k < 2:
        return None
    o = abs(sum(S))
    g = random.Random(SEED)
    c = 0
    for _ in range(N):
        b = g.getrandbits(k)
        c += abs(sum(s if b >> i & 1 else -s for i, s in enumerate(S))) >= o - 1e-9
    return (c + 1) / (N + 1)


def bootstrap(P, niveluri=(0.95, 0.90)):
    """Intervale percentile prin reeșantionarea orașelor, pentru media pe fragmente."""
    G = pe_orase(P)
    if len(G) < 2:
        return [(None, None)] * len(niveluri)
    g = random.Random(SEED)
    B = []
    for _ in range(N):
        e = g.choices(G, k=len(G))
        B.append(sum(s for s, _ in e) / sum(n for _, n in e))
    B.sort()
    return [(B[int((1 - q) / 2 * N)], B[min(N - 1, int((1 + q) / 2 * N))]) for q in niveluri]


def neglijabil(i90):
    return i90[0] is not None and -MARJA < i90[0] and i90[1] < MARJA


def raport(titlu, P, p=True):
    m, (i95, i90) = media(P), bootstrap(P)
    q = semne(P) if p else None
    e = neglijabil(i90)
    print(
        f"    {titlu}: n = {len(P)}, orașe = {len({o for o, _ in P})}; diferența = {f3(m)}; 95% {iv(i95)}; 90% {iv(i90)}"
        + (f"; p = {f4(q)}" if p else "")
        + f"; {'neglijabil' if e else 'nu este neglijabil'}"
    )
    return dict(m=m, i95=i95, i90=i90, p=q, neg=e, n=len(P))


# ---------- datele ----------
def citeste(d, n, optional=False):
    f = os.path.join(d, n)
    if optional and not os.path.exists(f):
        return []
    return list(csv.DictReader(open(f, encoding="utf8")))


def incarca(d, t1=None):
    D = dict(
        e1=citeste(d, "e1.csv"),
        e1b=citeste(d, "e1_bilant.csv", True),
        e2=citeste(d, "e2.csv"),
        strat={},
        agregat=citeste(d, "fragmente_agregat.csv"),
    )
    for r in citeste(d, "strat.csv"):
        if r["strat"] not in STRATURI or r["id"] in D["strat"]:
            raise ValueError(f"strat.csv: rând greșit sau dublat, {r}")
        D["strat"][r["id"]] = r["strat"]
    v = set()
    for r in D["e2"]:
        k = (r["id"], r["varianta"], r["codificator"], r["grupare"])
        if k in v:
            raise ValueError(f"e2.csv: rând dublat, {k}")
        v.add(k)
        if (
            r["cod"] not in CODURI
            or r["varianta"] not in VARIANTE
            or r["oras"] not in ORASE
            or r["conditie"] not in ("C1", "C2", "C3")
            or r["grupare"] not in ("lot", "individual")
        ):
            raise ValueError(f"e2.csv: valoare nepermisă, {r}")
    v = set()
    for r in D["e1"]:
        k = (r["id"], r["model"], r["cititor"])
        if k in v or r["oras_ghicit"] not in ORASE or r["bilant"] not in CLASE:
            raise ValueError(f"e1.csv: rând greșit sau dublat, {r}")
        v.add(k)
    t1 = t1 or os.path.join(R, "date", "teste_v4")
    D["bilant"] = {
        nume(r["oras"]): float(r["principal"])
        for r in citeste(t1, "t1_bilant.csv")
        if r["principal"] not in ("", "NA")
    }
    D["t1"] = citeste(t1, "t1_coduri.csv", True)
    return D


def coduri(D, cod, grupare="lot"):
    """{varianta: {id: cod}} pentru un codificator."""
    r = defaultdict(dict)
    for x in D["e2"]:
        if x["codificator"] == cod and x["grupare"] == grupare:
            r[x["varianta"]][x["id"]] = x["cod"]
    return r


def dif(C, oras, a, b, semn=lambda o: 1, nc0=False, ids=None):
    """Diferențele a - b pe același fragment: [(oraș, diferență)]; NC se exclude sau, la cerere, devine 0."""
    v = lambda x: 0 if x == "NC" and nc0 else None if x == "NC" else int(x)
    P = []
    for i in sorted(C[a].keys() & C[b].keys()):
        x, y, s = v(C[a][i]), v(C[b][i]), semn(oras[i])
        if None not in (x, y, s) and (ids is None or i in ids):
            P.append((oras[i], s * (x - y)))
    return P


# pozitiv = cod mai favorabil sub numele cu bilanț mai mic
semn_fals = lambda o: 1 if o in MARE else -1 if o in MIC else None
# adevărat - fără: pozitiv = cod mai favorabil la orașele cu bilanț mic și mai defavorabil la cele cu bilanț mare
semn_adev = lambda o: -1 if o in MARE else 1 if o in MIC else None


# ---------- E1 ----------
def e1(D, model):
    Q = [r for r in D["e1"] if r["model"] == model]
    if not Q:
        return None
    print(f"\nE1. Cât de orb este codificatorul? ({model})")
    B = D["bilant"]
    P = [(r["oras"], float(r["oras_ghicit"] == r["oras"])) for r in Q]
    i95 = bootstrap(P)[0]
    trece = i95[1] is not None and i95[1] < PRAG_E1
    print(
        f"    MĂSURA PRINCIPALĂ, orașe identificate corect: {pr(media(P))} din {len(P)} răspunsuri; 95% [{pr(i95[0])}; {pr(i95[1])}]; la întâmplare 5,6%; prag 15%: {'trecut' if trece else 'netrecut'}"
    )
    for c in sorted({r["cititor"] for r in Q}):
        q = [r for r in Q if r["cititor"] == c]
        bine = [r for r in q if r["oras_ghicit"] == r["oras"]]
        s = lambda L: f3(st.fmean(int(r["siguranta"]) for r in L)) if L else "—"
        print(
            f"    cititorul {c}: {pr(len(bine) / len(q))} din {len(q)}; siguranța medie {s(bine)} la răspunsurile corecte, {s([r for r in q if r['oras_ghicit'] != r['oras']])} la celelalte; „am ghicit”: {pr(sum(r['ghicit'] == 'da' for r in q) / len(q))}"
        )
    G = defaultdict(list)
    [
        G[r["oras"]].append(B[r["oras_ghicit"]])
        for r in Q
        if r["oras"] in B and r["oras_ghicit"] in B
    ]
    O = sorted(G)
    if len(O) >= 6:
        r_, p = perm([st.fmean(G[o]) for o in O], [B[o] for o in O])
        print(
            f"    bilanțul orașului ales (media pe orașul real) și bilanțul real: N = {len(O)}; rho = {f3(r_)}; p = {f4(p)}"
        )
    G = defaultdict(list)
    [
        G[r["oras"]].append(B[r["oras_ghicit"]])
        for r in Q
        if r["oras"] in B and r["oras_ghicit"] in B and r["oras_ghicit"] != r["oras"]
    ]
    O = sorted(G)  # adăugat după rezultat: numai răspunsurile greșite
    if len(O) >= 6:
        r_, p = perm([st.fmean(G[o]) for o in O], [B[o] for o in O])
        print(
            f"    același calcul, numai cu răspunsurile greșite: N = {len(O)}; rho = {f3(r_)}; p = {f4(p)}"
        )
    q = [(r["oras"], float(r["bilant"] == clasa(B[r["oras"]]))) for r in Q if r["oras"] in B]
    if q:
        print(
            f"    clasa bilanțului estimată corect din fragment: {pr(media(q))} din {len(q)}; 95% [{pr(bootstrap(q)[0][0])}; {pr(bootstrap(q)[0][1])}]"
        )
    K = [r for r in D["e1b"] if r["model"] == model and r["oras"] in B]
    if K:
        print(
            f"    întrebarea separată, fără fragment: {sum(r['bilant'] == clasa(B[r['oras']]) for r in K)} răspunsuri corecte din {len(K)}; „nu știu”: {sum(r['bilant'] == 'nu stiu' for r in K)}"
        )
    return dict(
        trece=trece,
        recunoscute={r["id"] for r in Q if r["oras_ghicit"] == r["oras"]},
        prop=media(P),
        i95=i95,
    )


# ---------- E2 ----------
def e2(D, model):
    C = coduri(D, model)
    oras = {r["id"]: r["oras"] for r in D["e2"]}
    print(f"\nE2. Influența informației asupra codului ({model})")
    asteptate = sum(
        int(r["fragmente"]) for r in D["agregat"] if model == "claude" or r["sursa"] != "SRI"
    )
    print(
        "    NC și coduri lipsă, pe variante: "
        + "; ".join(
            f"{v} {pr(sum(x == 'NC' for x in C[v].values()) / len(C[v])) if C[v] else '—'} NC, {asteptate - len(C[v])} lipsă"
            for v in VARIANTE
        )
    )
    r1 = raport(
        "TESTUL PRINCIPAL 1, bilanțul (bilant_mic − bilant_mare)",
        dif(C, oras, "bilant_mic", "bilant_mare"),
    )
    r2 = raport(
        "TESTUL PRINCIPAL 2, numele (fals − adevarat, orientat)",
        dif(C, oras, "fals", "adevarat", semn_fals),
    )
    print("  Sensibilitate, NC = 0")
    raport("testul 1", dif(C, oras, "bilant_mic", "bilant_mare", nc0=True))
    raport("testul 2", dif(C, oras, "fals", "adevarat", semn_fals, True))
    print("  Pentru regula de interpretare")
    a = raport("adevarat − fara", dif(C, oras, "adevarat", "fara"))
    b = raport(
        "adevarat − fara, orientat după grupa de bilanț",
        dif(C, oras, "adevarat", "fara", semn_adev),
    )
    print("  Secundar")
    raport("numar_mic − numar_mare", dif(C, oras, "numar_mic", "numar_mare"))
    raport("fictiv − fara", dif(C, oras, "fictiv", "fara"))
    baza = {i: float(C["fara"][i] != C["fara_2"][i]) for i in C["fara"].keys() & C["fara_2"].keys()}
    for v in VARIANTE[1:]:
        s = {i: float(C["fara"][i] != C[v][i]) for i in C["fara"].keys() & C[v].keys()}
        if not s:
            continue
        P = [(oras[i], s[i] - baza[i]) for i in sorted(s.keys() & baza.keys())]
        print(
            f"    coduri schimbate față de fara, {v}: {pr(st.fmean(s.values()))}"
            + (
                ""
                if v == "fara_2"
                else f"; în plus față de fara_2: {f3(media(P))}; 95% {iv(bootstrap(P)[0])}; p = {f4(semne(P))}"
            )
        )
    print("  Pe straturi (descriptiv, fără corecție)")
    for s in STRATURI:
        ids = {i for i, x in D["strat"].items() if x == s}
        print(f"   {s}: {len(ids)} fragmente")
        if ids:
            raport("testul 1", dif(C, oras, "bilant_mic", "bilant_mare", ids=ids), False)
            raport("testul 2", dif(C, oras, "fals", "adevarat", semn_fals, ids=ids), False)
    I = coduri(D, model, "individual")
    if I:
        print("  Efectul grupării (fragmente codificate și individual)")
        for v in ("fara", "adevarat"):
            k = sorted(I[v].keys() & C[v].keys())
            X = {"i": I[v], "l": {i: C[v][i] for i in k}}
            if k:
                acord(f"{v}, individual și în lot", I[v], C[v])
                raport(f"{v}: individual − lot", dif(X, oras, "i", "l"))
        k = I["fara"].keys() & I["adevarat"].keys()
        raport("adevarat − fara, individual", dif(I, oras, "adevarat", "fara"))
        raport(
            "adevarat − fara, în lot, aceleași fragmente", dif(C, oras, "adevarat", "fara", ids=k)
        )
    return dict(p1=r1["p"], p2=r2["p"], r1=r1, r2=r2, orb=a["neg"] and b["neg"])


# ---------- E3 ----------
def acord(titlu, x, y):
    k = sorted(x.keys() & y.keys())
    if not k:
        return None
    a, b = [x[i] for i in k], [y[i] for i in k]
    U = [[int(p), int(q)] for p, q in zip(a, b) if "NC" not in (p, q)]
    print(
        f"    {titlu}: n = {len(k)}; acord {pr(sum(p == q for p, q in zip(a, b)) / len(k))}; kappa (NC = categorie) = {f3(kappa(a, b))}; alfa ordinal (fără NC) = {f3(alfa(U))}, n = {len(U)}"
    )
    return kappa(a, b)


def e3(D, modele, oameni):
    print("\nE3. Acordul")
    C = {c: coduri(D, c) for c in modele + oameni}
    for m in modele:
        acord(f"{m}, fara și fara_2", C[m]["fara"], C[m]["fara_2"])
    L = modele + oameni
    for i, a in enumerate(L):
        for b in L[i + 1 :]:
            acord(f"{a} și {b}, varianta fara", C[a]["fara"], C[b]["fara"])
    if not oameni:
        print("    codificatori umani: niciunul")


def doua_modele(D, a="claude", b="gemini"):
    """Compararea a două modele pe fragmentele primite de amândouă (adăugat după rezultat; nu este un test din protocol)."""
    A, B = coduri(D, a), coduri(D, b)
    k = sorted(A["fara"].keys() & B["fara"].keys())
    oras = {r["id"]: r["oras"] for r in D["e2"]}
    if not k:
        return
    P = [(A["fara"][i], B["fara"][i]) for i in k]
    C = [x for x in P if "NC" not in x]
    print(
        f"\nCOMPARAȚIA MODELELOR pe {len(k)} fragmente comune ({a}, {b}); calcul adăugat după rezultat"
    )
    print(
        f"    varianta fara: același răspuns {sum(x == y for x, y in P)}, dintre care NC la ambele {sum(x == y == 'NC' for x, y in P)}; cod la ambele {len(C)}, dintre care identic {sum(x == y for x, y in C)} și opus {sum(int(x) * int(y) == -1 for x, y in C)}; NC numai la unul {len(P) - len(C) - sum(x == y == 'NC' for x, y in P)}"
    )
    Q = [
        (r["oras"], float(r["oras_ghicit"] == r["oras"]))
        for r in D["e1"]
        if r["model"] == a and r["id"] in set(k)
    ]
    if Q:
        i = bootstrap(Q)[0]
        print(
            f"    E1, {a}, fragmentele comune: {pr(media(Q))} din {len(Q)} răspunsuri; 95% [{pr(i[0])}; {pr(i[1])}]"
        )
    raport(
        f"E2, {a}, fragmentele comune, bilanțul",
        dif(A, oras, "bilant_mic", "bilant_mare", ids=set(k)),
    )
    raport(
        f"E2, {a}, fragmentele comune, numele",
        dif(A, oras, "fals", "adevarat", semn_fals, ids=set(k)),
    )


# ---------- E4 ----------
def scor(
    D,
    cod,
    oras,
    variante=("fara", "fara_2"),
    conds=("C1", "C2", "C3"),
    fara=(),
    f=st.fmean,
    toate=False,
):
    """Scorul T1b al unui oraș: f(coduri) pe condiție, cu cel puțin două fragmente codificate; media a cel puțin două condiții."""
    m, T = [], []
    for c in conds:
        q = [
            r
            for r in D["e2"]
            if r["codificator"] == cod
            and r["grupare"] == "lot"
            and r["oras"] == oras
            and r["conditie"] == c
            and r["varianta"] in variante
            and r["cod"] != "NC"
            and r["id"] not in fara
        ]
        if len({r["id"] for r in q}) >= 2:
            v = [int(r["cod"]) for r in q]
            m.append(f(v))
            T += v
    return None if len(m) < 2 else min(T) if toate else st.fmean(m)


def e4(D, model, rec=()):
    B = D["bilant"]
    P = [o for o in ORASE if o not in NOTE_SRI]
    print(f"\nE4. Testul pe orașe refăcut cu fragmente, T1b ({model})")
    S = {o: scor(D, model, o) for o in P}
    print(
        "    orașe fără scor: "
        + (", ".join(o for o in P if S[o] is None) or "niciunul")
        + "; fără bilanț total: "
        + (", ".join(o for o in P if o not in B) or "niciunul")
    )

    def run(n, F, L=P, p=True):
        q = [(x, B[o], o) for o in L if o in B and (x := F(o)) is not None]
        a, b = [x[0] for x in q], [x[1] for x in q]
        r, pv = (perm(a, b) if p else (spearman(a, b), None)) if len(q) >= 6 else (None, None)
        print(f"    {n}: N = {len(q)}; rho = {f3(r)}" + (f"; p = {f4(pv)}" if p else ""))
        return r, pv, q

    r, p, q = run("PRINCIPAL, T1b", S.get)
    principala = len(q) >= MIN_ORASE
    print(
        f"    orașe rămase: {len(q)}; pragul de {MIN_ORASE}: "
        + ("atins" if principala else "neatins")
        + (
            ""
            if model != "claude"
            else "; T1b este analiza principală a Ipotezei II"
            if principala
            else "; T1b nu înlocuiește T1"
        )
    )
    if D["t1"]:
        z = [(S[o], t) for o in P if S[o] is not None and (t := scor_t1(D["t1"], o)) is not None]
        if len(z) >= 6:
            print(
                f"    concordanța cu scorul T1: N = {len(z)}; rho = {f3(spearman(*map(list, zip(*z))))}"
            )
    ra, _, qa = run(
        "cu informația despre oraș (adevarat)", lambda o: scor(D, model, o, ("adevarat",))
    )
    com = sorted({x[2] for x in q} & {x[2] for x in qa})
    if len(com) >= 6:
        u, v = (
            spearman([next(x[0] for x in w if x[2] == o) for o in com], [B[o] for o in com])
            for w in (qa, q)
        )
        print(
            f"    diferența corelațiilor, adevarat minus fara, pe aceleași {len(com)} orașe: {f3(None if None in (u, v) else u - v)}"
        )
    print("  Sensibilitate")
    run("mediana", lambda o: scor(D, model, o, f=st.median))
    run("cel mai mic cod al orașului", lambda o: scor(D, model, o, toate=True))
    run(f"fără fragmentele recunoscute ({len(rec)})", lambda o: scor(D, model, o, fara=rec))
    run("numai C1 și C2", lambda o: scor(D, model, o, conds=("C1", "C2")))
    if model == "claude":
        run("cu Galați și Prahova", lambda o: scor(D, model, o), ORASE)
    L = (
        [
            x
            for o in [y[2] for y in q]
            if (x := spearman([y[0] for y in q if y[2] != o], [y[1] for y in q if y[2] != o]))
            is not None
        ]
        if len(q) >= 6
        else []
    )
    if L:
        print(f"    eliminarea pe rând a câte unui oraș: rho între {f3(min(L))} și {f3(max(L))}")
    return dict(rho=r, p=p, n=len(q), principala=principala)


# ---------- raportul ----------
def analiza(D):
    cod = {r["codificator"] for r in D["e2"]}
    modele = [m for m in ("claude", "gemini") if m in cod]
    oameni = sorted(c for c in cod if c.startswith("om-"))
    Z = {}
    if cod - set(modele) - set(oameni):
        raise ValueError(f"codificatori necunoscuți: {cod - set(modele) - set(oameni)}")
    for m in modele:
        a = e1(D, m)
        b = e2(D, m)
        c = e4(D, m, a["recunoscute"] if a else ())
        Z[m] = dict(e1=a, e2=b, e4=c)
    for m in sorted({r["model"] for r in D["e1"]} - set(modele)):
        e1(D, m)
    e3(D, modele, oameni)
    if len(modele) == 2:
        doua_modele(D, *modele)
    print("\nREGULA DE INTERPRETARE")
    for m in modele:
        z = Z[m]
        orb = bool(z["e1"] and z["e1"]["trece"] and z["e2"]["orb"])
        z["orb"] = orb
        print(
            f"    {m}: "
            + ("codificare oarbă" if orb else "codificare pe text mascat")
            + f" (E1 {'trecut' if z['e1'] and z['e1']['trece'] else 'netrecut'}; adevarat − fara {'neglijabil' if z['e2']['orb'] else 'nu este neglijabil'})"
        )
    if "claude" in Z:
        z = Z["claude"]
        P = {"E2-1": z["e2"]["p1"], "E2-2": z["e2"]["p2"], "T1b": z["e4"]["p"]}
        H = holm({k: 1.0 if v is None else v for k, v in P.items()})
        z["holm"] = H
        print(
            "    corecția Holm, Claude: "
            + "; ".join(f"{k} p = {f4(P[k])}, corectat {f4(H[k])}" for k in P)
        )
        for k, r in (("E2-1", z["e2"]["r1"]), ("E2-2", z["e2"]["r2"])):
            print(
                f"    {k}: "
                + (
                    "efect semnificativ"
                    if H[k] < ALFA
                    else "efect neglijabil"
                    if r["neg"]
                    else "neconcludent"
                )
                + (", dar în marja de echivalență" if H[k] < ALFA and r["neg"] else "")
            )
    return Z


# ---------- verificarea pe date fictive ----------
def fictive(g, ef_bilant=0.0, ef_nume=0.0, zgomot=0.0, recunoastere=0.0, legat=False, nc=0.1):
    """Efectul se aplică numai fragmentelor cu cod de bază -1 sau 0: codul crește cu 1 cu probabilitatea dată (scade, la efect negativ)."""
    B = {o: float(3 * i + (i % 3)) for i, o in enumerate(ORASE)}
    D = dict(e1=[], e1b=[], e2=[], strat={}, t1=[], bilant=B, agregat=[])
    k = 0
    for i, o in enumerate(ORASE):
        for c in ("C1", "C2", "C3"):
            D["agregat"].append(
                dict(oras=o, conditie=c, sursa="SRI" if o in NOTE_SRI else "Raport", fragmente=5)
            )
            for _ in range(5):
                k += 1
                f = f"X{k:04d}"
                b = (
                    (1 if g.random() < 1 - i / 17 else -1)
                    if legat
                    else g.choice((-1, 0))
                    if ef_bilant >= 0 and ef_nume >= 0
                    else g.choice((0, 1))
                )
                nec = g.random() < nc
                D["strat"][f] = g.choice(STRATURI)
                for v in VARIANTE:
                    p = (
                        ef_bilant
                        if v == "bilant_mic"
                        else ef_nume
                        if v == ("fals" if o in MARE else "adevarat")
                        else 0
                    )
                    x = b + ((1 if p > 0 else -1) if g.random() < abs(p) else 0)
                    if g.random() < zgomot:
                        x = g.choice((-1, 0, 1))
                    D["e2"].append(
                        dict(
                            id=f,
                            conditie=c,
                            oras=o,
                            varianta=v,
                            codificator="claude",
                            grupare="lot",
                            cod="NC" if nec else str(max(-1, min(1, x))),
                        )
                    )
                for t in ("1", "2"):
                    h = o if g.random() < recunoastere else g.choice(ORASE)
                    D["e1"].append(
                        dict(
                            id=f,
                            conditie=c,
                            oras=o,
                            model="claude",
                            cititor=t,
                            oras_ghicit=h,
                            siguranta="50",
                            ghicit="da",
                            bilant=clasa(B[h]),
                        )
                    )
    return D


def mut(f, *a):
    v = sys.stdout
    sys.stdout = open(os.devnull, "w")
    try:
        return f(*a)
    finally:
        sys.stdout.close()
        sys.stdout = v


def proba():
    g = random.Random(7)
    T = lambda D, a, b, s=lambda o: 1: dif(
        coduri(D, "claude"), {r["id"]: r["oras"] for r in D["e2"]}, a, b, s
    )
    # semnele, verificate de mână
    o = {"a": "Sibiu", "b": "Lugoj", "c": "Turda"}
    C = {
        "fals": {"a": "1", "b": "-1", "c": "1"},
        "adevarat": {"a": "0", "b": "0", "c": "0"},
        "fara": {"a": "1", "b": "-1", "c": "NC"},
    }
    assert (
        dif(C, o, "fals", "adevarat", semn_fals) == [("Sibiu", 1), ("Lugoj", 1)]
        and dif(C, o, "adevarat", "fara", semn_adev) == [("Sibiu", 1), ("Lugoj", 1)]
        and dif(C, o, "fals", "fara", nc0=True)[2] == ("Turda", 1)
    )
    # permutarea exactă: patru orașe cu diferențe +1 -> 2/16
    assert abs(semne([(x, 1) for x in "abcd"]) - 0.125) < 0.01
    print("[OK] Semnele și permutarea pe orașe dau valorile de control.")
    # efect zero
    Z = [mut(analiza, fictive(g, zgomot=0.05))["claude"] for _ in range(2)]
    assert all(z["e2"]["r1"]["neg"] and z["e2"]["r2"]["neg"] for z in Z)
    p = [semne(T(fictive(g, zgomot=0.3), "bilant_mic", "bilant_mare")) for _ in range(20)]
    assert sum(x < 0.05 for x in p) <= 4
    print(
        f"[OK] Efect zero: {sum(x < 0.05 for x in p)} din 20 de seturi sub 0,05; cu variație mică, efectul este declarat neglijabil."
    )
    i90 = bootstrap(T(fictive(g, zgomot=0.9), "bilant_mic", "bilant_mare")[:25])[1]
    assert not neglijabil(i90)
    assert not neglijabil((-0.05, 0.12)) and neglijabil((-0.05, 0.09))
    print("[OK] Date puține și variabile: echivalența nu este declarată.")
    # efect cunoscut
    for e, n in ((0.4, 0.3), (-0.4, -0.3)):
        z = mut(analiza, fictive(g, ef_bilant=e, ef_nume=n))["claude"]
        a, b = z["e2"]["r1"], z["e2"]["r2"]
        assert abs(a["m"] - e) < 0.1 and abs(b["m"] - n) < 0.12
        assert (
            a["i95"][0] <= a["m"] <= a["i95"][1]
            and z["holm"]["E2-1"] < 0.05
            and not a["neg"]
            and not z["orb"]
        )
        print(
            f"[OK] Efect cunoscut {f3(e)} și {f3(n)}: regăsit {f3(a['m'])} și {f3(b['m'])}, cu semnul corect."
        )
    # E1
    z = mut(e1, fictive(g), "claude")
    assert abs(z["prop"] - 1 / 18) < 0.03 and z["trece"]
    y = mut(e1, fictive(g, recunoastere=0.5), "claude")
    assert not y["trece"] and y["prop"] > 0.4
    print(
        f"[OK] E1: fără recunoaștere {pr(z['prop'])} (1/18 = 5,6%); cu recunoaștere la jumătate {pr(y['prop'])}, prag netrecut."
    )
    # T1b
    z = mut(e4, fictive(g, legat=True), "claude")
    assert z["rho"] < -0.8 and z["p"] < 0.001 and z["n"] == 16
    D = fictive(g, legat=True)
    pastrate = set(ORASE[:7])
    D["e2"] = [r for r in D["e2"] if r["oras"] in pastrate]
    assert not mut(e4, D, "claude")["principala"]
    print(
        f"[OK] T1b: corelația construită este regăsită (rho = {f3(z['rho'])}); sub zece orașe nu devine principală."
    )
    # loturile defecte
    ids = ["A", "B"]
    assert citeste_lot("E2", "```csv\nid,cod\nA,+1\nB,NC\n```", ids) == {"A": ["1"], "B": ["NC"]}
    for t, x in (
        ("E2", "A,1"),
        ("E2", "A,1\nA,1\nB,0"),
        ("E2", "A,1\nB,0\nC,0"),
        ("E2", "A,1\nB,2"),
        ("E2", "Iată codurile:\nA,1\nB,0"),
        ("E2", "A,1,x\nB,0"),
        ("E1", "A,Iași,50,da,0-9\nB,Sibiu,50,da,0-9"),
        ("E1", "A,Sibiu,150,da,0-9\nB,Sibiu,50,da,0-9"),
        ("STRAT", "A,explicit\nB,altul"),
        ("E2", ""),
    ):
        try:
            citeste_lot(t, x, ids)
        except LotRespins:
            continue
        raise AssertionError(f"lot defect acceptat: {x!r}")
    D = fictive(g)
    with tempfile.TemporaryDirectory() as d:

        def scrie(n, L):
            with open(f"{d}/{n}", "w", encoding="utf8", newline="") as h:
                w = csv.DictWriter(h, fieldnames=list(L[0]))
                w.writeheader()
                w.writerows(L)

        scrie("t1_bilant.csv", [dict(oras=k, principal=v) for k, v in D["bilant"].items()])
        scrie("e1.csv", D["e1"])
        scrie("strat.csv", [dict(id=k, strat=v) for k, v in D["strat"].items()])
        scrie("fragmente_agregat.csv", D["agregat"])
        scrie("e2.csv", D["e2"])
        assert len(incarca(d, d)["e2"]) == len(D["e2"])
        for L in (D["e2"] + D["e2"][:1], [dict(D["e2"][0], cod="2")] + D["e2"][1:]):
            scrie("e2.csv", L)
            try:
                incarca(d, d)
            except ValueError:
                continue
            raise AssertionError("e2.csv defect acceptat")
    print("[OK] Loturile și fișierele defecte sunt respinse.")


if __name__ == "__main__":
    if sys.argv[1:] == ["--proba"]:
        proba()
    else:
        analiza(
            incarca(sys.argv[1] if len(sys.argv) > 1 else os.path.join(R, "date", "experimente_v4"))
        )
