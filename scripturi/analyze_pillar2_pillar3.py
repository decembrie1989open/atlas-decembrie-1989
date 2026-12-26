#!/usr/bin/env python3
"""
Audit determinist și calcule reproductibile pentru Ipotezele III–XI și Anexa A
— Atlasul Decembrie 1989 (Working Paper v3.4).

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
    9. HIP-027: Pasajele Senat–rechizitoriu fără dublă numărare, pe categorii (date/clasificare_pasaje_senat_rechizitoriu.csv).
   10. HIP-022: Ponderea inculpaților fără actorii mascați.
  [RECHIZITORIUL DIN 29 IULIE 2022] (cere texte_externe/OFF-2022-parchet-militar-rechizitoriu.txt)
   11. HIP-027: Relațiile 2019–2022 și Senat–2022 (date/clasificare_pasaje_senat_rechizitoriu_2022.csv).
   12. HIP-022: Numărătoarea celor 26 de actori pe textul din 2022 (date/mentiuni_actori_rapoarte.csv).
"""

import csv
import hashlib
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
OFF2019 = "OFF-2019-parchet-militar-rechizitoriu"
OFF2022 = "OFF-2022-parchet-militar-rechizitoriu"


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
    if doc_id.startswith("OFF-2022-"):
        return "T3_PARCHET22"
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
    print(f"  Senat Opinii sep. L902 (suspecți, repartiție teritorială): 1146 + 727 = {1146 + 727} vs. 1425 declarat (delta = {1146 + 727 - 1425:+d})")
    print(f"    Totalul se verifică pe statut (820 + 580 + 25 = {820 + 580 + 25}) și pe apartenență, cu cei 20 de militari MApN din OFF-2022, p. 248 (253 + 547 + 20 + 605 = {253 + 547 + 20 + 605})")
    print(f"  OFF-2019 L2553 (răniți total): 831 + 2157 = {831 + 2157} = total declarat; „890” este numărul celor reținuți (L827–828), trecut în locul răniților (delta = {890 - 831:+d})")
    print(f"  Senat P. VII L866 (Turda): 13 morți + 31 răniți = {13 + 31} vs. 34 declarat (delta = {13 + 31 - 34:+d})")
    print(f"  Senat P. VIII L124 (altitudini CAAT, 5 benzi): 70 + 12 + 47 + 5 + 8 = {70 + 12 + 47 + 5 + 8}% (vs. 100%)")
    with open(DATE / "dataset_bucuresti_dispozitiv_1989.csv", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    mil_sum = sum(int(r["militari"]) for r in rows)
    tanc_sum = sum(int(r["tancuri"]) for r in rows)
    tab_sum = sum(int(r["tab_uri"]) for r in rows)
    print(f"  OFF-2019 București (31 obiective): mil={mil_sum} (decl. 11032), tanc={tanc_sum} (decl. 166), TAB={tab_sum} (decl. 108, delta={tab_sum - 108:+d})")


PERECHI_POZITII = {("T2_SENAT", "T3_PARCHET19"), ("T2_SENAT", "T3_PARCHET22"), ("T3_PARCHET19", "T3_PARCHET22")}


def text_reuse(docs, perechi=None):
    """Secvențe comune de 7 cuvinte între grupuri instituționale, înlănțuite în pasaje de cel puțin 12 cuvinte."""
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
    sr_spans = []  # pasajele cu rechizitoriul, cu poziții: (început, sfârșit în rechizitoriu, celălalt document, început, sfârșit, cuvinte)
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
                if (docs[d1]["grp"], docs[d2]["grp"]) in (perechi or PERECHI_POZITII):
                    sr_spans.append((s2, e2, d1, s1, e1, wlen))
    return spans, grp_pair_grams, sr_spans


def run_pillar3():
    print("\n" + "=" * 78)
    print("ANALIZE TRANSVERSALE: TEXTE COMUNE, ACTORI, CRONOLOGIE, MUNIȚIE, ARHIVE (WORKING PAPER v3.4)")
    print("=" * 78)

    # 4. HIP-027: Exact 7-gram diagonal-chaining text-reuse fingerprinting across all 38 public .txt files
    files = sorted(TEXTE.glob("*.txt"))
    # OFF-2022 este tratat separat (secțiunea 11), ca totalurile de mai jos să rămână comparabile cu versiunile anterioare.
    ext_files = [p for p in sorted(TEXTE_EXT.glob("*.txt")) if p.stem != OFF2022] if TEXTE_EXT.exists() else []
    print(f"\n[HIP-027 · Test A] 7-gram text-reuse fingerprinting ({len(files)} texte publice + {len(ext_files)} texte externe descărcate local):")
    if not any(f.stem.startswith("OFF-2006-") for f in ext_files):
        print("  ATENȚIE: Raportul Tismăneanu (OFF-2006) lipsește din texte_externe/ -> rândul T3_TISM nu poate fi reprodus.")
    docs = {}
    for p in files + ext_files:
        did = p.stem
        docs[did] = {"grp": inst_group(did), "toks": tokenize(p.read_text(encoding="utf-8", errors="replace"))}
    total_tokens = sum(len(d["toks"]) for d in docs.values())
    print(f"  Total token-uri normalizate ({len(docs)} texte): {total_tokens:,}")

    spans, grp_pair_grams, sr_spans = text_reuse(docs)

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
        ("Caransebeș",  70.00, 324,  88, True,  False),  # oră convențională; sursa nu o consemnează
    ]
    exact = [c for c in cities if c[5]]
    prov = [c for c in exact if c[0] != "București"]
    rho_buc = spearman([c[1] for c in exact], [c[2] for c in exact])
    rho_buc_prov = spearman([c[1] for c in prov], [c[2] for c in prov])
    rho_tm = spearman([c[1] for c in exact], [c[3] for c in exact])
    dated = [c for c in cities if c[1] is not None]
    n_night = sum(1 for c in dated if c[4])
    print(f"  Orașe cu debut datat: {len(dated)} din {len(cities)} (Buzău: surse divergente, nedatat)")
    print(f"  Dispersie: {41.00 - 12.25:.2f} ore (Sibiu 22 dec. 12:15 -> Brăila 23 dec. 17:00) | peste două zile până la Caransebeș (oră neconsemnată)")
    print(f"  Debut după apus: {n_night}/{len(dated)} orașe datate (DESCRIPTIV; fără test binomial — orașele nu sunt independente,")
    print("    expuse simultan acelorași emisiuni TVR, iar intervalul 12:08–16:45 de după fugă e prea scurt pentru un model uniform pe 24h)")
    print(f"  Spearman ore vs. distanță București (N={len(exact)}) = {rho_buc:+.4f} | provincie (N={len(prov)}) = {rho_buc_prov:+.4f} | vs. distanță Timișoara = {rho_tm:+.4f}")

    # 7. HIP-029: Ballistic signature
    print("\n[HIP-029 · Test C] Semnătura balistică (descriptiv; fără etalon extern pentru lupte urbane):")
    print(f"  România, 22–30 dec.: ~12.600.000 (MApN) / 857 (OFF-2022, p. 123) = {12600000 / 857:,.0f} cartușe/mort"
          "  [numărătorul privește numai MApN, numitorul toți morții]")
    otopeni = (358228 + 14944 + 79653 + 3493 + 4110 + 3788) + (8225 + 2554 + 3146)
    print(f"  Otopeni:    {otopeni:,} (Regimentul 321 Mecanizat; OFF-2022, p. 205) / 48 (p. 113) = {otopeni / 48:,.0f} cartușe/mort")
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

    return actors, sr_spans, docs


def token_lines(doc_id: str):
    """Numărul liniei din fișierul sursă pentru fiecare unitate lexicală (aceeași ordine ca în tokenize)."""
    text = (TEXTE / f"{doc_id}.txt").read_text(encoding="utf-8", errors="replace")
    return [i for i, line in enumerate(text.split("\n"), 1) for _ in tokenize(line)]


def sr_fragments(sr_spans):
    """Reunește pasajele care se suprapun în OFF-2019 în fragmente distincte, fără dublă numărare."""
    frags = []
    for s, e, sid, a, b, _ in sorted(sr_spans):
        if frags and s < frags[-1]["e"]:
            frags[-1]["e"] = max(frags[-1]["e"], e)
        else:
            frags.append({"s": s, "e": e, "senat": []})
        frags[-1]["senat"].append((sid, a, b))
    lines = {sid: token_lines(sid) for sid in {x[2] for x in sr_spans}}
    off = token_lines(OFF2019)
    out = []
    for f in frags:
        refs = [f"{sid.removeprefix('OFF-1994-comisia-senatoriala-')}:L{lines[sid][a]}-L{lines[sid][b - 1]}"
                for sid, a, b in f["senat"]]
        out.append({
            "off2019_linii": f"L{off[f['s']]}-L{off[f['e'] - 1]}",
            "senat_parte_linii": " | ".join(refs),
            "cuvinte": f["e"] - f["s"],
        })
    return out


def run_verificari_v33(actors, sr_spans, docs):
    print("\n" + "=" * 78)
    print("CAPITOLELE 10 ȘI 11: DESCOMPUNEREA PASAJELOR COMUNE ȘI EFECTUL ANONIMIZĂRII")
    print("=" * 78)

    # 9. HIP-027: fragmente distincte din rechizitoriu și clasificarea lor manuală
    frags = sr_fragments(sr_spans)
    acoperire = len({i for s, e, *_ in sr_spans for i in range(s, e)})
    print("\n[HIP-027 · Test A, detaliu] Pasaje comune Senat–rechizitoriu, fără dublă numărare:")
    print(f"  Sumă pe perechi de documente: {len(sr_spans)} pasaje, {sum(x[5] for x in sr_spans)} cuvinte")
    print(f"  În textul rechizitoriului:    {len(frags)} fragmente distincte, {acoperire} cuvinte")
    prov = [x for x in sr_spans if "-part5-" in x[2] or "-part7-" in x[2]]
    print(f"  Cu Părțile V și VII:          {len(prov)} pasaje, {sum(x[5] for x in prov)} cuvinte")

    with open(DATE / "clasificare_pasaje_senat_rechizitoriu.csv", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    chei = ("off2019_linii", "senat_parte_linii", "cuvinte")
    if [tuple(r[k] for k in chei) for r in rows] != [tuple(str(f[k]) for k in chei) for f in frags]:
        raise SystemExit("EROARE: fragmentele din CSV nu coincid cu cele calculate din texte.")
    categorii = {"citat_senat": 0, "document_tert": 0, "proza_proprie": 0}
    for r in rows:
        if r["categorie"] not in categorii:
            raise SystemExit(f"EROARE: categorie necunoscută în CSV: {r['categorie']!r}")
        categorii[r["categorie"]] += int(r["cuvinte"])
    if sum(categorii.values()) != acoperire:
        raise SystemExit("EROARE: suma categoriilor din CSV diferă de acoperirea calculată.")
    for cat, n in categorii.items():
        print(f"    {cat:14s}: {sum(r['categorie'] == cat for r in rows):3d} fragmente, {n:4d} cuvinte")
    print(f"  Verificare: CSV = text ({len(rows)} fragmente, {sum(categorii.values())} cuvinte). Categoriile sunt atribuite manual.")

    # 10. HIP-022: ponderea inculpaților fără actorii mascați
    m_sen, m_p19 = (sum(a[i] for a in actors if a[3]) for i in (1, 2))
    n_sen, n_p19 = (sum(a[i] for a in actors if not a[3]) for i in (1, 2))
    i_sen, i_p19 = (sum(a[i] for a in actors if a[4]) for i in (1, 2))
    t_sen = m_sen + n_sen
    print("\n[HIP-022, detaliu] Efectul anonimizării:")
    print(f"  Actori mascați: {sum(a[3] for a in actors)}; mențiuni Senat = {m_sen}/{t_sen} ({100 * m_sen / t_sen:.1f}%), rechizitoriu = {m_p19}")
    print(f"  Ponderea inculpaților fără actorii mascați: {i_sen}/{n_sen} ({100 * i_sen / n_sen:.1f}%) -> {i_p19}/{n_p19}"
          f" ({100 * i_p19 / n_p19:.1f}%) | raport {(i_p19 / n_p19) / (i_sen / n_sen):.2f}x")
    off = (TEXTE / f"{OFF2019}.txt").read_text(encoding="utf-8")
    grad = r"(?:[Gg]l\.|[Gg]eneral(?:ul|ului)?)(?:\s*(?:lt|mr|col|bg)\.?|-?\s*(?:locotenent|maior|colonel))?\s*"
    print(f"  Grad de general urmat de semnul mascării în rechizitoriu: {len(re.findall(grad + r'[(](?:[.]{2,4}|…)[)]', off))} ocurențe")


# ---------------------------------------------------------------------------
# Rechizitoriul din 29 iulie 2022
# ---------------------------------------------------------------------------

def citeste_2022():
    """Textul paginat din 2022, fără separatoarele de pagină și fără numerele de pagină tipărite: [(linie, pagină, text)]."""
    out, pagina = [], 0
    for i, linie in enumerate((TEXTE_EXT / f"{OFF2022}.txt").read_text(encoding="utf-8").split("\n"), 1):
        m = re.fullmatch(r"=== PAGINA PDF (\d+) ===", linie.strip())
        if m:
            pagina = int(m.group(1))
        elif linie.strip() != str(pagina):
            out.append((i, pagina, linie))
    return out


def reuneste(intervale):
    """Intervale (început, sfârșit, etichetă) care se suprapun -> fragmente distincte (început, sfârșit, etichete)."""
    out = []
    for s, e, et in sorted(intervale):
        if out and s < out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
            out[-1][2].append(et)
        else:
            out.append([s, e, [et]])
    return out


# Capitolele textelor, după prima linie a titlului.
CAP_2019 = [("I-II", 99), ("III Timișoara", 603), ("IV 21 dec.", 675), ("V 22 dec. dimineața", 937), ("VI 12:06-16:00", 1038),
            ("VII orașe", 1282), ("VIII preluarea puterii", 1917), ("IX inducerea în eroare", 1951), ("X URSS", 4230),
            ("XI filosovietism", 4312), ("XII rețineri", 4338), ("XIII teroriști", 4452), ("probe, drept, dispozitiv", 4539)]
CAP_2022 = [("I introducere", 29), ("II grupul Iliescu", 1009), ("III Timișoara", 1236), ("IV 21 dec.", 1569), ("V 22 dec. dimineața", 2008),
            ("VI 12:06-16:00", 2273), ("VII orașe", 2554), ("VIII preluarea puterii", 3156), ("IX inducerea în eroare", 3586),
            ("X faptele inculpaților", 3692), ("XI consecințe", 5633), ("XII cauzalitate", 11552), ("XIII mobil", 11758),
            ("XIV alte elemente", 11993), ("XV teroriști", 13832), ("XVI-XXI probe, drept, dispozitiv", 14600)]


def pe_capitole(capitole, linii, acoperite):
    for k, (nume, start) in enumerate(capitole):
        stop = capitole[k + 1][1] if k + 1 < len(capitole) else 10 ** 9
        idx = [i for i, ln in enumerate(linii) if start <= ln < stop]
        com = sum(i in acoperite for i in idx)
        print(f"      {nume:34s}: {len(idx):6d} cuvinte, comune {com:6d} ({100 * com / len(idx):5.1f}%)")


# Numărătoarea pe 2022: fiecare desemnare prin numele de familie este o mențiune ("Voiculescu Voican Gelu" = una singură).
# Omonimele constatate la citirea contextelor sunt excluse explicit. Ofițerul de rang mediu este căutat prin amprenta numelui.
SABLOANE_ACTORI = {
    "Ion Iliescu": r"\biliescu\b",
    "Gelu Voican Voiculescu": r"\b(?:voican voiculesc?u(?: gelu)?|voiculesc?u(?: gelu)?(?: voican)?(?: gelu)?|voican(?: gelu)?)\b",
    "gl. Iosif Rus": r"\brus iosif\b|\biosif rus\b|\b(?:gl|gen|generalu?lu?i?)\.? ?(?:lt\.? )?rus\b(?! iosi)",
    "gl. Nicolae Militaru": r"\bmilitaru\b",
    "Emil (Cico) Dumitrescu": r"\bdumitrescu\b(?! ticu)|\bcico\b(?!\)? \(?dumitrescu)(?<!dumitrescu \(cico)(?<!dumitrescu emil \(cico)",
    "gl. Nicolae Eftimescu": r"\beftimescu\b",
    "Silviu Brucan": r"\bbrucan\b",
    "gl. Ion Hortopan": r"\bhortopan\b",
    "gl. Victor Stănculescu": r"\bstanculescu\b",
    "gl. Vasile Milea": r"\bmilea\b",
    "gl. Iulian Vlad": r"(?<!ovidiu )\bvlad\b(?! marian)",
    "Tudor Postelnicu": r"\bpostelnicu\b",
    "Petre Roman": r"\bpetre roman\b|\broman petre\b|\biliescu si roman\b",
    "gl. Ștefan Dinu": r"\bstefan dinu\b|\bdinu stefan\b",
    "gl. Mircea Mocanu": r"\bmocanu\b",
    "gl. Ștefan Gușă": r"\bgusa\b",
    "gl. Mihai Chițac": r"\bchitac\b",
    "gl. Constantin Nuță": r"\bnuta\b(?! elena)",
    "Ion Coman": r"\bion coman\b|\bcoman ion\b",
    "lt.col. Aurel Dragomir": r"\bdragomir\b(?! constantin| horomnea)",
    "Emil Bobu": r"\bbobu\b",
    "comandantul echipajelor USLA": None,
    "col. Gh. Ardeleanu": r"\bardeleanu\b",
    "gl. Ilie Ceaușescu": r"\bilie ceausescu\b|\bceausescu ilie\b",
    "Dumitru Mazilu": r"\bmazilu\b",
    "gl. Gheorghe Voinea": r"(?<!dan )\bvoinea\b(?! dan)",
}
AMPRENTA_USLA = "49562905f32a2f17"


def pozitii_actor(nume, text):
    sablon = SABLOANE_ACTORI[nume]
    if sablon:
        return [m.start() for m in re.finditer(sablon, text)]
    return [m.start() for m in re.finditer(r"\b[a-z]+\b", text)
            if hashlib.sha256(m.group(0).encode()).hexdigest()[:16] == AMPRENTA_USLA]


def masca_ghilimele(text):
    """1 pentru caracterele aflate între ghilimele. Aproximare: un citat intern închide citatul care îl conține."""
    masca, deschis = bytearray(len(text)), False
    for i, c in enumerate(text):
        if c in '„“”"':
            inainte = text[i - 1] if i else " "
            dupa = text[i + 1] if i + 1 < len(text) else " "
            deschis = c == "„" or (inainte in " (-–—:" and dupa not in " .,;:)!?”")
        masca[i] = deschis
    return masca


def numara_actori(text):
    text = re.sub(r"\s+", " ", text)
    norm = "".join((norm_ascii(c) or " ")[0] for c in text)  # aceeași lungime ca textul, pentru masca ghilimelelor
    masca = masca_ghilimele(text)
    return {n: (len(p), sum(masca[i] for i in p)) for n in SABLOANE_ACTORI for p in [pozitii_actor(n, norm)]}


def run_rechizitoriu_2022(actors, sr_spans19, docs38):
    print("\n" + "=" * 78)
    print("CAPITOLELE 10 ȘI 11: RECHIZITORIUL DIN 29 IULIE 2022 (OFF-2022)")
    print("=" * 78)
    disponibil = (TEXTE_EXT / f"{OFF2022}.txt").exists()
    if disponibil:
        linii_2022 = citeste_2022()
        verifica_pasaje_2022(sr_spans19, docs38, linii_2022)
    else:
        print(f"\n  texte_externe/{OFF2022}.txt lipsește: relațiile textuale nu se recalculează; mențiunile sunt citite din CSV.")
    mentiuni_2022(actors, " ".join(t for _, _, t in linii_2022) if disponibil else None)


def verifica_pozitii(randuri):
    """Pozițiile pasajelor comune, folosite de Figura 8: scrise dacă fișierul lipsește, altfel comparate cu el."""
    cale = DATE / "pozitii_text_comun.csv"
    cap = ["document", "cuvinte_document", "comun_cu", "inceput", "sfarsit", "categorie"]
    if not cale.exists():
        with open(cale, "w", encoding="utf-8", newline="") as fh:
            csv.writer(fh, lineterminator="\n").writerows([cap] + randuri)
    with open(cale, encoding="utf-8", newline="") as fh:
        if list(csv.reader(fh)) != [cap] + [[str(v) for v in r] for r in randuri]:
            raise SystemExit("EROARE: pozitii_text_comun.csv nu coincide cu textele.")
    print(f"  Verificare: pozitii_text_comun.csv = text ({len(randuri)} fragmente).")


def ponderi_text_comun(docs38, sr_spans19, lin19):
    """Cât din fiecare text-țintă ocupă pasajele comune: cuvinte distincte / lungimea textului (Figura 8)."""
    print("  Ponderea textului comun în textul-țintă (cuvinte distincte, fără dublă numărare):")
    ac = {i for s, e, *_ in sr_spans19 for i in range(s, e)}
    print(f"    Senat -> rechizitoriul din 2019: {len(ac)} din {len(lin19)} ({100 * len(ac) / len(lin19):.2f}%)")
    pe_capitole(CAP_2019, lin19, ac)
    _, _, sp = text_reuse(docs38, {("T2_SENAT", "T1_SRI")})
    parti = {d: len(x["toks"]) for d, x in docs38.items() if x["grp"] == "T2_SENAT"}
    acop = defaultdict(set)
    for _, _, d, s, e, _ in sp:
        acop[d].update(range(s, e))
    n, tot = sum(map(len, acop.values())), sum(parti.values())
    # poziții: părțile Raportului sunt așezate în ordinea lor, cu Opiniile separate la sfârșit
    baza, poz = 0, []
    for d in sorted(parti, key=lambda x: ("opinii" in x, x)):
        poz += [("Senat 1994", tot, "SRI", baza + s, baza + e, "") for s, e, _ in reuneste([(s, e, None) for _, _, x, s, e, _ in sp if x == d])]
        baza += parti[d]
    print(f"    SRI -> Raportul Senatului: {n} din {tot} ({100 * n / tot:.2f}%)")
    for d, t in parti.items():
        print(f"      {d.removeprefix('OFF-1994-comisia-senatoriala-'):34s}: {t:6d} cuvinte, comune {len(acop[d]):6d} ({100 * len(acop[d]) / t:5.1f}%)")
    return poz


def verifica_pasaje_2022(sr_spans19, docs38, linii_2022):
    toks22, lin22, pag22 = [], [], []
    for ln, pg, t in linii_2022:
        for tok in tokenize(t):
            toks22.append(tok)
            lin22.append(ln)
            pag22.append(pg)
    toks19, lin19 = docs38[OFF2019]["toks"], token_lines(OFF2019)
    d22 = {"grp": "T3_PARCHET22", "toks": toks22}

    # 11a. 2019–2022
    _, grame, sp = text_reuse({OFF2019: docs38[OFF2019], OFF2022: d22})
    ac22 = {i for s, e, *_ in sp for i in range(s, e)}
    ac19 = {i for _, _, _, s, e, _ in sp for i in range(s, e)}
    print("\n[HIP-027 · 2019–2022] Pasaje comune celor două rechizitorii (≥12 cuvinte, fără dublă numărare):")
    print(f"  7-grame unice comune: {len(grame[('T3_PARCHET19', 'T3_PARCHET22')])} | pasaje: {len(sp)}")
    print(f"  Din extrasul 2019 reapar {len(ac19)} din {len(toks19)} cuvinte ({100 * len(ac19) / len(toks19):.1f}%); fără corespondent: {len(toks19) - len(ac19)}")
    print(f"  În textul din 2022 ele ocupă {len(ac22)} din {len(toks22)} cuvinte ({100 * len(ac22) / len(toks22):.1f}%); fără corespondent: {len(toks22) - len(ac22)}")
    text19 = (TEXTE / f"{OFF2019}.txt").read_text(encoding="utf-8")
    print(f"  Semne de omisiune (...) în extrasul public din 2019: {len(re.findall(r'[(](?:[.]{2,4}|…)[)]', text19))}"
          " (absența din 2019 nu dovedește că pasajul a fost scris ulterior)")
    print("    Capitolele din 2019, partea regăsită în 2022:")
    pe_capitole(CAP_2019, lin19, ac19)
    print("    Capitolele din 2022, partea prezentă în extrasul din 2019:")
    pe_capitole(CAP_2022, lin22, ac22)

    poz = ponderi_text_comun(docs38, sr_spans19, lin19)

    # 11b. Soarta pasajelor comune Senat–2019
    with open(DATE / "clasificare_pasaje_senat_rechizitoriu.csv", encoding="utf-8", newline="") as fh:
        rows19 = list(csv.DictReader(fh))
    fr19 = reuneste([(s, e, None) for s, e, *_ in sr_spans19])
    poz += [("Rechizitoriu 2019", len(toks19), "Senat 1994", s, e, r["categorie"]) for (s, e, _), r in zip(fr19, rows19)]
    poz += [("Rechizitoriu 2022", len(toks22), "Rechizitoriu 2019", s, e, "") for s, e, _ in reuneste([(s, e, None) for s, e, *_ in sp])]
    print("  Pasajele comune Senat–2019, regăsite în 2022:")
    for cat in ("citat_senat", "document_tert", "proza_proprie"):
        sel = [(s, e) for (s, e, _), r in zip(fr19, rows19) if r["categorie"] == cat]
        ramase = [sum(i in ac19 for i in range(s, e)) for s, e in sel]
        print(f"    {cat:14s}: {sum(k > 0 for k in ramase):2d} din {len(sel):2d} fragmente, {sum(ramase):4d} din {sum(e - s for s, e in sel):4d} cuvinte")

    # 11c. Senat–2022: aceleași texte și praguri ca în Testul A, cu OFF-2022 în locul lui OFF-2019
    toate22, grame, sr22 = text_reuse({**{k: v for k, v in docs38.items() if k != OFF2019}, OFF2022: d22})
    fr22 = reuneste([(s, e, (sid, a, b)) for s, e, sid, a, b, _ in sr22])
    print("    Capitolele din 2022, partea comună cu Raportul Senatului:")
    pe_capitole(CAP_2022, lin22, {i for s, e, _ in fr22 for i in range(s, e)})
    verifica_pozitii(poz + [("Rechizitoriu 2022", len(toks22), "Senat 1994", s, e, "") for s, e, _ in fr22])
    prov = [x for x in sr22 if "-part5-" in x[2] or "-part7-" in x[2]]
    print("\n[HIP-027 · Senat–2022] Aceleași praguri, OFF-2022 în locul lui OFF-2019:")
    print(f"  7-grame unice: {len(grame[('T2_SENAT', 'T3_PARCHET22')])} | pasaje: {len(sr22)} | cuvinte (sumă pe perechi): {sum(x[5] for x in sr22)}")
    print(f"  În textul din 2022: {len(fr22)} fragmente distincte, {sum(e - s for s, e, _ in fr22)} din {len(toks22)} cuvinte ({100 * sum(e - s for s, e, _ in fr22) / len(toks22):.2f}%)")
    print(f"  Cu Părțile V și VII: {len(prov)} pasaje, {sum(x[5] for x in prov)} cuvinte")
    sri = [w for w, g1, g2 in toate22 if {g1, g2} == {"T1_SRI", "T3_PARCHET22"}]
    print(f"  SRI–2022: 7-grame unice = {len(grame[('T1_SRI', 'T3_PARCHET22')])} | pasaje: {len(sri)} | cuvinte: {sum(sri)}")

    lsen = {sid: token_lines(sid) for sid in {x[2] for x in sr22}}
    calc = []
    for s, e, et in fr22:
        refs = [f"{sid.removeprefix('OFF-1994-comisia-senatoriala-')}:L{lsen[sid][a]}-L{lsen[sid][b - 1]}" for sid, a, b in et]
        com = sum(i in ac22 for i in range(s, e))
        calc.append({"pagina_pdf": str(pag22[s]), "off2022_linii": f"L{lin22[s]}-L{lin22[e - 1]}",
                     "senat_parte_linii": " | ".join(refs), "cuvinte": str(e - s),
                     "in_extrasul_2019": "da" if com == e - s else "nu" if com == 0 else "partial"})
    cale = DATE / "clasificare_pasaje_senat_rechizitoriu_2022.csv"
    with open(cale, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    if [{k: r[k] for k in calc[0]} for r in rows] != calc:
        raise SystemExit("EROARE: fragmentele din CSV-ul 2022 nu coincid cu cele calculate din texte.")
    for cat in ("citat_senat", "document_tert", "proza_proprie"):
        sel = [r for r in rows if r["categorie"] == cat]
        noi = [r for r in sel if r["in_extrasul_2019"] == "nu"]
        print(f"    {cat:14s}: {len(sel):3d} fragmente, {sum(int(r['cuvinte']) for r in sel):4d} cuvinte"
              f" (absente din extrasul 2019: {len(noi)}, {sum(int(r['cuvinte']) for r in noi)} cuvinte)")
    print(f"  Verificare: CSV = text ({len(rows)} fragmente). Categoriile sunt atribuite manual.")

    # 11d. Izvorul comun: trimiterile Senatului la materialele Parchetului și ale rechizitoriilor la Senat
    sen = {p.stem: p.read_text(encoding="utf-8", errors="replace").split("\n") for p in sorted(TEXTE.glob("OFF-1994-*.txt"))}
    rx_s = re.compile(r"sintez\w* procuraturii", re.I)
    rx_r = re.compile(r"raport(?:ul)? procuratur\w*,?[ –-]*pag", re.I)
    n_s = sum(len(rx_s.findall(t)) for v in sen.values() for t in v)
    n_7 = sum(len(rx_s.findall(t)) for t in sen["OFF-1994-comisia-senatoriala-part7-national"])
    n_r = sum(len(rx_r.findall(t)) for v in sen.values() for t in v)
    print("\n[HIP-027 · izvor comun] Trimiteri ale Raportului Senatului la materialele Parchetului:")
    sect, pag_s = "", []
    for t in sen["OFF-1994-comisia-senatoriala-part7-national"]:
        m = re.match(r"\s*7\.\d+\. .*(?:municipiul|municipiile|județul) (?:şi judeţul )?(.+)", t)
        sect = m.group(1).strip() if m else sect
        pag_s += [f"{sect} {x.strip()}" for x in re.findall(r"sinteza procuraturii,? pag\.? ?([\d\- şi]+)", t, flags=re.I)]
    print(f"  Paginile „Sintezei” indicate în Partea VII, în ordinea secțiunilor: {'; '.join(pag_s)}")
    print(f"  „Sinteza procuraturii”: {n_s} (din care {n_7} în Partea VII) | „Raportul Procuraturii, pag.”: {n_r}")
    for an, calc_fr, lin, cap in (("2019", fr19, lin19, "L"), ("2022", fr22, pag22, "p. ")):
        spans_an = sr_spans19 if an == "2019" else sr22
        lin_s = {sid: token_lines(sid) for sid in {x[2] for x in spans_an}}
        fr = reuneste([(s, e, (sid, a)) for s, e, sid, a, *_ in spans_an])
        hit = [(s, e) for s, e, et in fr if any(rx_s.search(sen[sid][lin_s[sid][a] - 1]) or rx_r.search(sen[sid][lin_s[sid][a] - 1]) for sid, a in et)]
        print(f"  Fragmente comune Senat–{an} din paragrafe în care Senatul trimite la Parchet: {len(hit)}, {sum(e - s for s, e in hit)} cuvinte"
              f" ({', '.join(cap + str(lin[s]) for s, _ in hit)})")
    t22 = norm_ascii(" ".join(re.sub(r"\s+", " ", t) for _, _, t in linii_2022))
    print(f"  OFF-2022: „Comisia/Comisiei Senatoriale” = {len(re.findall(r'comisi(?:a|ei|ilor) senatorial', t22))}; „Sinteza aspectelor” = {len(re.findall(r'sinteza aspectelor', t22))}")


def mentiuni_2022(actors, text22):
    with open(DATE / "mentiuni_actori_rapoarte.csv", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    if [(int(r["senat_1994"]), int(r["rechizitoriu_2019"])) for r in rows] != [(a[1], a[2]) for a in actors]:
        raise SystemExit("EROARE: coloanele Senat și 2019 din CSV diferă de matricea celor 26 de actori.")
    print("\n[HIP-022 · 2022] Mențiunile celor 26 de actori în textul din 2022:")
    if text22 is not None:
        n19 = numara_actori((TEXTE / f"{OFF2019}.txt").read_text(encoding="utf-8"))
        dif = [(a[0], a[2], n19[a[0]][0]) for a in actors if a[2] != n19[a[0]][0]]
        print(f"  Control: aceleași șabloane aplicate extrasului din 2019 redau {26 - len(dif)} din 26 de valori anterioare{': ' + str(dif) if dif else ''}")
        n22 = numara_actori(text22)
        if [(int(r["rechizitoriu_2022"]), int(r["din_care_in_citate_2022"])) for r in rows] != [n22[a[0]] for a in actors]:
            raise SystemExit(f"EROARE: coloana 2022 din CSV diferă de numărătoare: {[n22[a[0]] for a in actors]}")
        grad = r"(?:[Gg]l\.|[Gg]eneral(?:ul|ului)?)(?:\s*(?:lt|mr|col|bg)\.?|-?\s*(?:locotenent|maior|colonel))?\s*"
        print(f"  Grad de general urmat de semnul mascării: {len(re.findall(grad + r'[(](?:[.]{2,4}|…)[)]', text22))} ocurențe")
        print("  Verificare: CSV = numărătoarea din text")
    s, p19 = [a[1] for a in actors], [a[2] for a in actors]
    p22 = [int(r["rechizitoriu_2022"]) for r in rows]
    afara = [n - int(r["din_care_in_citate_2022"]) for n, r in zip(p22, rows)]
    inc = [a[4] for a in actors]
    nemasc = [not a[3] for a in actors]

    def pondere(v, filtru=None):
        filtru = filtru or [True] * len(v)
        num = sum(x for x, i, f in zip(v, inc, filtru) if i and f)
        tot = sum(x for x, f in zip(v, filtru) if f)
        return num, tot, 100 * num / tot

    for a, r, n, q in zip(actors, rows, p22, afara):
        print(f"    {r['actor']:30s}: Senat {a[1]:4d} | 2019 {a[2]:4d} | 2022 {n:4d} ({100 * n / sum(p22):4.1f}%), din care în afara citatelor {q:4d}")
    for et, v, f in (("Senat", s, None), ("2019", p19, None), ("2022", p22, None), ("2022, în afara citatelor", afara, None),
                     ("Senat, fără cei 7 mascați în 2019", s, nemasc), ("2019, fără cei 7", p19, nemasc), ("2022, fără cei 7", p22, nemasc)):
        num, tot, pc = pondere(v, f)
        print(f"  Ponderea inculpaților, {et:34s}: {num}/{tot} ({pc:.1f}%)")
    citate = [n - q for n, q in zip(p22, afara)]
    print(f"  Ponderea inculpaților în citate: {pondere(citate)[0]}/{pondere(citate)[1]} ({pondere(citate)[2]:.1f}%)")
    print(f"  Raport față de Senat: 2019 = {pondere(p19)[2] / pondere(s)[2]:.2f}x | 2022 = {pondere(p22)[2] / pondere(s)[2]:.2f}x")
    masc = [sum(x for x, f in zip(v, nemasc) if not f) for v in (s, p19, p22)]
    print(f"  Cei 7 actori mascați în 2019: Senat {masc[0]} ({100 * masc[0] / sum(s):.1f}%) | 2019 {masc[1]} | 2022 {masc[2]} ({100 * masc[2] / sum(p22):.1f}%)")
    sel = lambda v, f: [x for x, k in zip(v, f) if k]
    neinc = [not i for i in inc]
    print(f"  Spearman Senat–2022: N=26 {spearman(s, p22):+.4f} | fără cei 7 (N=19) {spearman(sel(s, nemasc), sel(p22, nemasc)):+.4f}"
          f" | fără inculpați (N=23) {spearman(sel(s, neinc), sel(p22, neinc)):+.4f} | în afara citatelor {spearman(s, afara):+.4f}")
    print(f"  Spearman Senat–2019, fără inculpați (N=23): {spearman(sel(s, neinc), sel(p19, neinc)):+.4f}")
    print(f"  Spearman 2019–2022: N=26 {spearman(p19, p22):+.4f} | fără cei 7 (N=19) {spearman(sel(p19, nemasc), sel(p22, nemasc)):+.4f}")
    absenti = [r["absent_din_tismaneanu"] == "da" for r in rows]
    print(f"  Cei {sum(absenti)} actori absenți din OFF-2006: Senat {sum(sel(s, absenti))} | 2019 {sum(sel(p19, absenti))} | 2022 {sum(sel(p22, absenti))} ({100 * sum(sel(p22, absenti)) / sum(p22):.1f}%)")


if __name__ == "__main__":
    run_pillar2()
    rezultate = run_pillar3()
    run_verificari_v33(*rezultate)
    run_rechizitoriu_2022(*rezultate)
