#!/usr/bin/env python3
"""
Audit determinist și calcule reproductibile pentru Partea I, Partea a II-a și Anexe
— Atlasul Decembrie 1989 (Working Paper v3.2).

Fără dependențe externe (doar biblioteca standard Python 3).
Rulează pe fișierele publice din texte/ și date/; textele cu redistribuire restrânsă
(Raportul Tismăneanu, 3 traduceri CEDO CSM/IER, transcrierea M. Mioc) sunt citite din
texte_externe/ dacă au fost descărcate local (vezi texte/README.md).

Reproduce:
  [AUDITUL SURSELOR]
    1. HIP-003: Inversiunea lexicală din 20 dec. 1989 (Teleconferință vs. Cuvântare).
    2. HIP-010: Martorii T0 sovietici (Aboimov, Moiseev) în Rechizitoriul 2019.
    3. HIP-011 / 007 / 020 / 029: Verificarea aritmetică a erorilor din actele oficiale.
  [ANALIZE TRANSVERSALE]
    4. HIP-027: 7-gram text-reuse inter-instituțional + probabilitatea condiționată p_cond = 1/432.
    5. HIP-022: Matricea celor 26 actori-cheie (Senat 1994 vs. Parchet 2019) + sensibilitate GDPR.
    6. HIP-028: Cronologia debutului focului (descriptiv, fără test de semnificație).
    7. HIP-029: Consumul de muniție raportat la victime (descriptiv).
    8. HIP-024: Control negativ arderea arhivelor DSS (N=40 & N=41) + mențiuni naționale SRI Vol. 10.
"""

import csv
import math
import pathlib
import random
import re
import unicodedata
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXTE = ROOT / "texte"
# Texte cu redistribuire restrânsă (Raportul Tismăneanu, 3 traduceri CEDO CSM/IER, transcrierea M. Mioc):
# nu sunt incluse în repository; se descarcă local din sursa oficială (vezi texte/README.md) în texte_externe/.
TEXTE_EXT = ROOT / "texte_externe"
DATE = ROOT / "date"


def norm_ascii(s: str) -> str:
    s = s.replace("ş", "ș").replace("Ş", "Ș").replace("ţ", "ț").replace("Ţ", "Ț")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.lower()


def tokenize(s: str):
    word_rx = re.compile(r"[A-Za-zĂÂÎȘȚăâîșțşţ0-9]+")
    return [norm_ascii(m.group(0)) for m in word_rx.finditer(s) if norm_ascii(m.group(0))]


def midranks(vals):
    idx_vals = sorted(enumerate(vals), key=lambda x: x[1])
    ranks = [0.0] * len(vals)
    i = 0
    while i < len(idx_vals):
        j = i
        while j + 1 < len(idx_vals) and idx_vals[j + 1][1] == idx_vals[i][1]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[idx_vals[k][0]] = avg
        i = j + 1
    return ranks


def spearman(xs, ys):
    rx, ry = midranks(xs), midranks(ys)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den if den else 0.0


def mann_whitney_u(vals, mask):
    a = [v for v, m in zip(vals, mask) if m]
    b = [v for v, m in zip(vals, mask) if not m]
    u = 0.0
    for x in a:
        for y in b:
            if x > y:
                u += 1.0
            elif x == y:
                u += 0.5
    return u, len(a) * len(b)


def perm_test_bilateral(vals, mask, n_iter=20000, seed=42):
    rng = random.Random(seed)
    n1 = sum(mask)
    a = [v for v, m in zip(vals, mask) if m]
    b = [v for v, m in zip(vals, mask) if not m]
    obs = abs(sum(a) / len(a) - sum(b) / len(b))
    pool = list(vals)
    ge = 0
    for _ in range(n_iter):
        rng.shuffle(pool)
        diff = abs(sum(pool[:n1]) / n1 - sum(pool[n1:]) / (len(pool) - n1))
        if diff >= obs - 1e-12:
            ge += 1
    return (ge + 1) / (n_iter + 1)


def binom_one_sided_ge(k, n, p):
    return sum(math.comb(n, i) * (p ** i) * ((1 - p) ** (n - i)) for i in range(k, n + 1))


def binom_two_sided(k, n, p):
    p_obs = math.comb(n, k) * (p ** k) * ((1 - p) ** (n - k))
    return sum(
        math.comb(n, i) * (p ** i) * ((1 - p) ** (n - i))
        for i in range(n + 1)
        if math.comb(n, i) * (p ** i) * ((1 - p) ** (n - i)) <= p_obs + 1e-12
    )


def inst_group(doc_id: str) -> str:
    if doc_id.startswith("PRM-1989-sri-"):
        return "T1_SRI"
    if doc_id.startswith("PRM-"):
        return "T0_PRM"
    if doc_id.startswith("OFF-1994-"):
        return "T2_SENAT"
    if doc_id.startswith("OFF-2006-"):
        return "T3_TISM"
    if doc_id.startswith("OFF-2019-"):
        return "T3_PARCHET19"
    if doc_id.startswith("DOS-1999-"):
        return "T2_CSJ99"
    if doc_id.startswith("DOS-"):
        return "T3_CEDO"
    return "OTHER"


def run_pillar2():
    print("=" * 78)
    print("AUDITUL SURSELOR — VERIFICARE LEXICAL ȘI ARITMETIC (SURSE NON-SRI)")
    print("=" * 78)

    # 1. HIP-003: 20 dec. teleconferinta (L90-106) vs. cuvantare (L107-148)
    f20 = (TEXTE / "PRM-1989-wikisource-10-20dec.txt").read_text(encoding="utf-8").split("\n")
    tele = norm_ascii("\n".join(f20[89:106]))
    speech = norm_ascii("\n".join(f20[106:148]))
    terms = {
        "gorbaciov": r"\bgorbaciov\w*",
        "bush": r"\bbush\b",
        "malta": r"\bmalta\b",
        "sua": r"\bsua\b|statele unite",
        "panama": r"\bpanama\b",
        "terorist*": r"\bterorist\w*",
        "fascist*": r"\bfascist\w*",
        "huligan*": r"\bhuligan\w*",
    }
    print("\n[HIP-003] Audit lexical 20 decembrie 1989 (L90-106 Teleconferință vs. L107-148 Cuvântare):")
    gp_t = gp_s = 0
    for lbl, pat in terms.items():
        ct, cs = len(re.findall(pat, tele)), len(re.findall(pat, speech))
        if lbl in ("gorbaciov", "bush", "malta", "sua", "panama"):
            gp_t += ct
            gp_s += cs
        print(f"  {lbl:12s}: Teleconferință = {ct:2d} | Cuvântare TV = {cs:2d}")
    print(f"  TOTAL mari puteri (Gorbaciov/Bush/Malta/SUA/Panama): {gp_t} -> {gp_s}")

    # 2. HIP-010: Aboimov / Moiseev in OFF-2019
    off19 = norm_ascii((TEXTE / "OFF-2019-parchet-militar-rechizitoriu.txt").read_text(encoding="utf-8"))
    print("\n[HIP-010] Verificare martori T0 sovietici în Rechizitoriul 2019:")
    print(f"  Aboimov = {len(re.findall(r'aboimov', off19))} | Moiseev (în clar) = {len(re.findall(r'moiseev', off19))}"
          " (notă: convorbirea Moiseev–Gușă apare la L4261, cu numele anonimizat „generalul (…) – Şeful Marelui Stat Major al Armatei URSS”)")

    # 3. HIP-011 / 007 / 020 / 029: Deterministic arithmetic verifications
    print("\n[HIP-011 / 007 / 020 / 029] Verificări aritmetice exacte:")
    print(f"  Senat P. IV L657 (național lipit drept București): 107 + 997 = {107 + 997}; 312 + 3040 = {312 + 3040}")
    print(f"  Senat Opinii sep. L927 (suspecți): 1146 + 727 = {1146 + 727} vs. 1425 declarat (delta = {1146 + 727 - 1425:+d})")
    print(f"  OFF-2019 L2553 (răniți total): 890 + 2157 = {890 + 2157} vs. 2988 declarat (delta = {890 + 2157 - 2988:+d})")
    print(f"  Senat P. VII L866 (Turda): 13 morți + 31 răniți = {13 + 31} vs. 34 declarat (delta = {13 + 31 - 34:+d})")
    print(f"  Senat P. VIII L124 (altitudini CAAT, 5 benzi): 70 + 12 + 47 + 5 + 8 = {70 + 12 + 47 + 5 + 8}% (vs. 100%)")
    with open(DATE / "dataset_bucuresti_dispozitiv_1989.csv", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    mil_sum = sum(int(r["militari"]) for r in rows)
    tanc_sum = sum(int(r["tancuri"]) for r in rows)
    tab_sum = sum(int(r["tab_uri"]) for r in rows)
    print(f"  OFF-2019 București (31 obiective): mil={mil_sum} (decl. 11032), tanc={tanc_sum} (decl. 166), TAB={tab_sum} (decl. 108, delta={tab_sum - 108:+d})")


def run_pillar3():
    print("\n" + "=" * 78)
    print("ANALIZE TRANSVERSALE: TEXTE COMUNE, ACTORI, CRONOLOGIE, MUNIȚIE, ARHIVE (WORKING PAPER v3.2)")
    print("=" * 78)

    # 4. HIP-027: Exact 7-gram diagonal-chaining text-reuse fingerprinting across all 38 public .txt files
    files = sorted(TEXTE.glob("*.txt"))
    ext_files = sorted(TEXTE_EXT.glob("*.txt")) if TEXTE_EXT.exists() else []
    print(f"\n[HIP-027 · Test A] 7-gram text-reuse fingerprinting ({len(files)} texte publice + {len(ext_files)} texte externe descărcate local):")
    if not any(f.stem.startswith("OFF-2006-") for f in ext_files):
        print("  ATENȚIE: Raportul Tismăneanu (OFF-2006) lipsește din texte_externe/ -> rândul T3_TISM nu poate fi reprodus.")
    docs = {}
    for p in files + ext_files:
        did = p.stem
        docs[did] = {"grp": inst_group(did), "toks": tokenize(p.read_text(encoding="utf-8", errors="replace"))}
    total_tokens = sum(len(d["toks"]) for d in docs.values())
    print(f"  Total token-uri normalizate ({len(docs)} texte): {total_tokens:,}")

    N = 7
    inv = defaultdict(list)
    for did, d in docs.items():
        toks = d["toks"]
        for i in range(len(toks) - N + 1):
            inv[tuple(toks[i : i + N])].append((did, i))

    pair_hits = defaultdict(list)
    grp_pair_grams = defaultdict(set)
    for g, occs in inv.items():
        if len(occs) < 2 or len(occs) > 15:
            continue
        grps = {docs[did]["grp"] for did, _ in occs}
        if len(grps) < 2:
            continue
        for a in range(len(occs)):
            d1, p1 = occs[a]
            g1 = docs[d1]["grp"]
            for b in range(a + 1, len(occs)):
                d2, p2 = occs[b]
                g2 = docs[d2]["grp"]
                if g1 == g2:
                    continue
                if d1 < d2:
                    pair_hits[(d1, d2)].append((p1, p2))
                else:
                    pair_hits[(d2, d1)].append((p2, p1))
                grp_pair_grams[(min(g1, g2), max(g1, g2))].add(g)

    spans = []
    for (d1, d2), pts in pair_hits.items():
        pts.sort()
        chains = []
        for p1, p2 in pts:
            extended = False
            for ch in reversed(chains[-12:]):
                lp1, lp2 = ch[-1]
                dp1, dp2 = p1 - lp1, p2 - lp2
                if 0 < dp1 <= N + 4 and 0 < dp2 <= N + 4 and abs(dp1 - dp2) <= 3:
                    ch.append((p1, p2))
                    extended = True
                    break
            if not extended:
                chains.append([(p1, p2)])
        for ch in chains:
            s1, e1 = ch[0][0], ch[-1][0] + N
            s2, e2 = ch[0][1], ch[-1][1] + N
            wlen = min(e1 - s1, e2 - s2)
            if wlen >= 12:
                spans.append((wlen, docs[d1]["grp"], docs[d2]["grp"]))

    for ga, gb in [("T2_SENAT", "T3_PARCHET19"), ("T1_SRI", "T2_SENAT"), ("T1_SRI", "T3_PARCHET19")]:
        sub = [w for w, g1, g2 in spans if {g1, g2} == {ga, gb}]
        ng = len(grp_pair_grams[(min(ga, gb), max(ga, gb))])
        print(f"  {ga:13s} <-> {gb:13s}: 7-grame unice={ng:4d} | pasaje>=12w={len(sub):3d} | cuvinte={sum(sub):4d}")

    tism_sub = [w for w, g1, g2 in spans if "T3_TISM" in (g1, g2)]
    tism_set = set()
    for (g1, g2), gs in grp_pair_grams.items():
        if "T3_TISM" in (g1, g2):
            tism_set |= gs
    print(f"  T3_TISM       <-> restul       : 7-grame unice (deduplicate)={len(tism_set):4d} | pasaje>=12w={len(tism_sub):3d} | cuvinte={sum(tism_sub):4d}")

    # Conditional quasi-alphabetical probability for the 14 provincial cities:
    # A(Alba, Arad), B(Brăila, Buzău, Brașov: 3!=6), C(Constanța, Caransebeș, Craiova: 3!=6),
    # {H,L}(Lugoj, Hunedoara: 2!=2), R(Reșița: 1), T(Turda, Tg-Mureș, Târgoviște: 3!=6)
    p_cond = 1.0 / (math.factorial(3) * math.factorial(3) * math.factorial(2) * math.factorial(3))
    print(f"  Probabilitate condiționată pe blocuri alfabetice (4 inversiuni identice: B, C, H/L, T): 1 / 432 = {p_cond:.5f}")
    print(f"  (Notă metodologică: modelul nul uniform 1/14! = {1/math.factorial(14):.2e} este RESPINS deoarece lista e cvasi-alfabetică.)")

    # 5. HIP-022: 26-actor matrix + GDPR sensitivity
    print("\n[HIP-022] Matricea celor 26 actori-cheie & sensibilitate anonimizare GDPR:")
    actors = [
        ("Ion Iliescu", 107, 132, False, True),
        ("Gelu Voican Voiculescu", 38, 34, False, True),
        ("gl. Iosif Rus", 13, 24, False, True),
        ("gl. Nicolae Militaru", 69, 38, False, False),
        ("Emil (Cico) Dumitrescu", 9, 22, False, False),
        ("gl. Nicolae Eftimescu", 22, 19, False, False),
        ("Silviu Brucan", 32, 19, False, False),
        ("gl. Ion Hortopan", 29, 10, False, False),
        ("gl. Victor Stănculescu", 96, 0, True, False),
        ("gl. Vasile Milea", 232, 20, False, False),
        ("gl. Iulian Vlad", 86, 16, False, False),
        ("Tudor Postelnicu", 41, 15, False, False),
        ("Petre Roman", 22, 19, False, False),
        ("gl. Ștefan Dinu", 6, 3, False, False),
        ("gl. Mircea Mocanu", 4, 2, False, False),
        ("gl. Ștefan Gușă", 160, 2, True, False),
        ("gl. Mihai Chițac", 30, 0, True, False),
        ("gl. Constantin Nuță", 83, 0, False, False),
        ("Ion Coman", 48, 0, False, False),
        ("lt.col. Aurel Dragomir", 37, 0, True, False),
        ("Emil Bobu", 36, 0, False, False),
        ("comandantul echipajelor USLA", 36, 0, False, False),
        ("col. Gh. Ardeleanu", 29, 0, True, False),
        ("gl. Ilie Ceaușescu", 24, 0, True, False),
        ("Dumitru Mazilu", 21, 0, False, False),
        ("gl. Gheorghe Voinea", 16, 0, True, False),  # L4881 = procurorul Dan Voinea, nu gl. Gh. Voinea
    ]
    tot_sen = sum(a[1] for a in actors)
    tot_p19 = sum(a[2] for a in actors)
    liv_sen = sum(a[1] for a in actors if a[4])
    liv_p19 = sum(a[2] for a in actors if a[4])
    rho_all = spearman([a[1] for a in actors], [a[2] for a in actors])
    unm = [a for a in actors if not a[3]]
    rho_unm = spearman([a[1] for a in unm], [a[2] for a in unm])
    pos = [a for a in unm if a[2] > 0]
    rho_pos = spearman([a[1] for a in pos], [a[2] for a in pos])
    print(f"  Pondere 3 inculpați vii: Senat = {liv_sen}/{tot_sen} ({100*liv_sen/tot_sen:.1f}%) -> Parchet = {liv_p19}/{tot_p19} ({100*liv_p19/tot_p19:.1f}%) | raport {(liv_p19/tot_p19)/(liv_sen/tot_sen):.2f}x")
    print(f"  Spearman rho (toți N=26):                     {rho_all:+.4f}")
    print(f"  Sensibilitate 1 (excl. 7 mascați GDPR, N=19): {rho_unm:+.4f}")
    print(f"  Sensibilitate 2 (doar nemascați >0, N=14):    {rho_pos:+.4f}")
    print("  (Notă metodologică: nu raportăm chi2/p pe frecvențe de token-uri din cauza autocorelării intra-document.)")

    # 6. HIP-028: Onset asynchrony & winter solstice darkness test
    print("\n[HIP-028 · Test B] Asincronia debutului focului F2 (N=14 orașe) & test binomial exact:")
    cities = [
        ("Sibiu",       12.25, 215, 224, False, True),
        ("Hunedoara",   18.00, 293, 126, True,  True),
        ("Timișoara",   18.25, 409,   0, True,  True),
        ("București",   18.50,   0, 409, True,  True),
        ("Buzău",       None,   98, 444, None,  False),  # surse divergente: OFF-2019 L1408 „în seara” 22 dec. (fără oră) vs. Senat P7 L205 23 dec. ~12:00
        ("Reșița",      22.00, 343,  72, True,  True),
        ("Arad",        23.00, 421,  48, True,  True),
        ("Constanța",   23.50, 203, 608, True,  False),
        ("Târgoviște",  24.25,  75, 349, True,  True),
        ("Turda",       26.00, 299, 210, True,  True),
        ("Brașov",      26.50, 141, 326, True,  True),
        ("Craiova",     29.50, 183, 255, True,  True),
        ("Brăila",      41.00, 173, 521, True,  True),
        ("Caransebeș",  70.00, 324,  88, True,  False),
    ]
    exact = [c for c in cities if c[5]]
    prov = [c for c in exact if c[0] != "București"]
    rho_buc = spearman([c[1] for c in exact], [c[2] for c in exact])
    rho_buc_prov = spearman([c[1] for c in prov], [c[2] for c in prov])
    rho_tm = spearman([c[1] for c in exact], [c[3] for c in exact])
    dated = [c for c in cities if c[1] is not None]
    n_night = sum(1 for c in dated if c[4])
    print(f"  Orașe cu debut datat: {len(dated)} din {len(cities)} (Buzău: surse divergente, nedatat)")
    print(f"  Dispersie: {41.00 - 12.25:.2f} ore (Sibiu 22 dec. 12:15 -> Brăila 23 dec. 17:00) | {70.00 - 12.25:.2f} ore incl. Caransebeș")
    print(f"  Debut după apus: {n_night}/{len(dated)} orașe datate (DESCRIPTIV; fără test binomial — orașele nu sunt independente,")
    print("    expuse simultan acelorași emisiuni TVR, iar intervalul 12:08–16:45 de după fugă e prea scurt pentru un model uniform pe 24h)")
    print(f"  Spearman ore vs. distanță București (N={len(exact)}) = {rho_buc:+.4f} | provincie (N={len(prov)}) = {rho_buc_prov:+.4f} | vs. distanță Timișoara = {rho_tm:+.4f}")

    # 7. HIP-029: Ballistic signature
    print("\n[HIP-029 · Test C] Semnătura balistică (descriptiv; fără etalon extern pentru lupte urbane):")
    print(f"  România F2: ~12.600.000 / 853 (OFF-2019 L2552) = {12600000 / 853:,.0f} cartușe/mort"
          f" | cu 862 (OFF-2019 L3267, L4639) = {12600000 / 862:,.0f}  [numărătorul acoperă 16–27 dec., numitorul doar F2]")
    print(f"  Otopeni:    ~500.000 / 48 (OFF-2019 L4528–4538, L3867–3873) = {500000 / 48:,.0f} cartușe/mort")
    print(f"  Brașov, noaptea 22/23 dec., centru (CEDO §48): 270.000 MApN + 39.480 GP/civili + 1.079 trupe MI = {270000 + 39480 + 1079:,}"
          f" cartușe / 39 morți = {310559 / 39:,.0f} | MI = {100 * 1079 / 310559:.2f}%")
    print(f"  Cluj-Napoca GP: 6 / 40.940 cartușe = {100 * 6 / 40940:.3f}% (Senat P. V L291–295) -> 0 morți post-22")

    # 8. HIP-024: Negative controls (Archive burning & Vol. 10 Counterintelligence)
    print("\n[HIP-024] Dublu control negativ (arderea arhivelor DSS & Contraspionaj Vol. 10):")
    with open(DATE / "dataset_42_judete_1989.csv", encoding="utf-8") as fh:
        jrows = list(csv.DictReader(fh))
    prov = [r for r in jrows if r["judet"] not in ("Bucuresti", "Ilfov")]
    vals40 = [int(r["morti_post22_dec"]) for r in prov]
    mask40 = [int(r["ardere_arhive_ordin_22dec"]) == 1 for r in prov]
    u40, umax40 = mann_whitney_u(vals40, mask40)
    b_vals = [v for v, m in zip(vals40, mask40) if m]
    nb_vals = [v for v, m in zip(vals40, mask40) if not m]
    # Aceeași ordine a eșantionului ca în analyze_macro_hypotheses.py (grupul A + grupul B), pentru valori p identice
    ordered = b_vals + nb_vals
    omask = [True] * len(b_vals) + [False] * len(nb_vals)
    p_mean40 = perm_test_bilateral(ordered, omask)
    p_rank40 = perm_test_bilateral(midranks(ordered), omask)
    print(f"  Arderea arhivelor (raportată în SRI Vol. 2–3, 12–13) N=40 (8 vs 32), putere statistică redusă -> rezultat neconcludent: medie {sum(b_vals)/len(b_vals):.2f} vs {sum(nb_vals)/len(nb_vals):.2f} | U={u40:.1f}/{umax40} | p_mean={p_mean40:.4f} | p_rank={p_rank40:.4f}")

    # N=41 control (merging Bucuresti+Ilfov as non-burning mega-unit, or checking Ilfov alone)
    vals41 = vals40 + [sum(int(r["morti_post22_dec"]) for r in jrows if r["judet"] in ("Bucuresti", "Ilfov"))]
    mask41 = mask40 + [False]
    p_rank41 = perm_test_bilateral(midranks(vals41), mask41)
    print(f"  Control N=41 (+ București+Ilfov): p_rank={p_rank41:.4f}")

    # Vol. 10 counterintelligence nationality counts
    v10 = norm_ascii((TEXTE / "PRM-1989-sri-fond-11408-vol10.txt").read_text(encoding="utf-8"))
    nats = {
        "german (RFG/RDG)": r"\bgerman\w*|\brfg\b|\brdg\b",
        "francez": r"\bfrancez\w*",
        "american/SUA": r"\bamerican\w*|\bsua\b",
        "turc": r"\bturc\w*",
        "sovietic/URSS": r"\bsovietic\w*|\burss\b",
    }
    print("  SRI Vol. 10 (Direcția a III-a Contraspionaj, 1–17 dec. 1989) mențiuni:")
    for lbl, pat in nats.items():
        print(f"    {lbl:15s}: {len(re.findall(pat, v10)):2d}")


if __name__ == "__main__":
    run_pillar2()
    run_pillar3()
