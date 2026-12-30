#!/usr/bin/env python3
"""
Audit determinist și calcule reproductibile pentru Ipotezele III–X și Anexele A și E
— Atlasul Decembrie 1989 (Working Paper v3.8).

Fără dependențe externe (doar biblioteca standard Python 3).
Rulează pe fișierele publice din texte/ și date/; textele cu redistribuire restrânsă sunt citite din
texte_externe/ dacă au fost descărcate local (vezi texte/README.md).

Reproduce:
  [AUDITUL SURSELOR]
    1. HIP-003: Inversiunea lexicală din 20 dec. 1989 (Teleconferință vs. Cuvântare).
    2. HIP-010: Martorii T0 sovietici (Aboimov, Moiseev) în Rechizitoriul 2019.
    3. HIP-011 / 007 / 020 / 029: Verificarea aritmetică a erorilor din actele oficiale.
  [ANALIZE TRANSVERSALE]
    4. HIP-027: 7-gram text-reuse inter-instituțional + probabilitatea condiționată p_cond = 1/432.
    5. HIP-022: vezi punctul 14.
    6. HIP-028: Cronologia debutului focului (descriptiv, fără test de semnificație).
    7. HIP-029: Consumul de muniție raportat la victime (descriptiv).
    8. HIP-024: Control negativ arderea arhivelor DSS (N=40 & N=41) + mențiuni naționale SRI Vol. 10.
    9. HIP-027: Extrasul anonimizat din 2019 (control): pasajele comune, pe categorii (date/clasificare_pasaje_senat_rechizitoriu.csv).
   10. HIP-027: Volumul I integral din 2019: Senat–2019, *Sinteza* citată, 2019–2022 (date/clasificare_pasaje_senat_rechizitoriu_2019_integral.csv).
   11. HIP-027: Textul din 2022: relațiile cu extrasul din 2019 și cu Senatul (date/clasificare_pasaje_senat_rechizitoriu_2022.csv).
   12. HIP-027: Trimiterile Raportului Senatului la materialele Parchetului.
   13. HIP-027: Sursele complementare: sinteza militară din 1991, sinteza Parchetelor din 1992, ordonanța din 2010.
   14. HIP-022: O singură numărătoare a celor 26 de actori pentru Senat, 2019 (extras și integral) și 2022 (date/mentiuni_actori_rapoarte.csv).

Punctele 10, 11 și 13 cer texte care nu sunt redistribuite, fiindcă numesc persoane private:
  texte_externe/OFF-2019-parchet-militar-rechizitoriu-integral.txt
  texte_externe/OFF-2022-parchet-militar-rechizitoriu.txt
  texte_externe/complementare/{CAAT-1991,SINT-1992,ORD-2010}.txt
Când un text lipsește, relațiile lui nu se recalculează, iar totalurile sunt citite din CSV-urile din date/ (vezi texte/README.md).
"""

import functools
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
OFF2019I = "OFF-2019-parchet-militar-rechizitoriu-integral"
OFF2022 = "OFF-2022-parchet-militar-rechizitoriu"
COMPLEMENTARE = TEXTE_EXT / "complementare"
# Categoriile fragmentelor comune, atribuite manual. „proza_neatribuita” = nici citat, nici document reprodus, fără sursă indicată.
CATEGORII = ("citat_senat", "document_tert", "sinteza_parchet", "proza_neatribuita")


@functools.lru_cache(maxsize=None)  # aceleași cuvinte revin de milioane de ori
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
    return sum(math.comb(n, i) * (p**i) * ((1 - p) ** (n - i)) for i in range(k, n + 1))


def binom_two_sided(k, n, p):
    p_obs = math.comb(n, k) * (p**k) * ((1 - p) ** (n - k))
    return sum(
        math.comb(n, i) * (p**i) * ((1 - p) ** (n - i))
        for i in range(n + 1)
        if math.comb(n, i) * (p**i) * ((1 - p) ** (n - i)) <= p_obs + 1e-12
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
    print(
        "\n[HIP-003] Audit lexical 20 decembrie 1989 (L90-106 Teleconferință vs. L107-148 Cuvântare):"
    )
    gp_t = gp_s = 0
    for lbl, pat in terms.items():
        ct, cs = len(re.findall(pat, tele)), len(re.findall(pat, speech))
        if lbl in ("gorbaciov", "bush", "malta", "sua", "panama"):
            gp_t += ct
            gp_s += cs
        print(f"  {lbl:12s}: Teleconferință = {ct:2d} | Cuvântare TV = {cs:2d}")
    print(f"  TOTAL mari puteri (Gorbaciov/Bush/Malta/SUA/Panama): {gp_t} -> {gp_s}")

    # 2. HIP-010: Aboimov / Moiseev in OFF-2019
    off19 = norm_ascii(
        (TEXTE / "OFF-2019-parchet-militar-rechizitoriu.txt").read_text(encoding="utf-8")
    )
    print("\n[HIP-010] Verificare martori T0 sovietici în Rechizitoriul 2019:")
    print(
        f"  Aboimov = {len(re.findall(r'aboimov', off19))} | Moiseev (în clar) = {len(re.findall(r'moiseev', off19))}"
        " (notă: convorbirea Moiseev–Gușă apare la L4261, cu numele anonimizat „generalul (…) – Şeful Marelui Stat Major al Armatei URSS”)"
    )

    # 3. HIP-011 / 007 / 020 / 029: Deterministic arithmetic verifications
    print("\n[HIP-011 / 007 / 020 / 029] Verificări aritmetice exacte:")
    print(
        f"  Senat P. IV L657 (național lipit drept București): 107 + 997 = {107 + 997}; 312 + 3040 = {312 + 3040}"
    )
    print(
        f"  Senat Opinii sep. L902 (suspecți, repartiție teritorială): 1146 + 727 = {1146 + 727} vs. 1425 declarat (delta = {1146 + 727 - 1425:+d})"
    )
    print(
        f"    Totalul se verifică pe statut (820 + 580 + 25 = {820 + 580 + 25}) și pe apartenență, cu cei 20 de militari MApN din OFF-2022, p. 248 (253 + 547 + 20 + 605 = {253 + 547 + 20 + 605})"
    )
    print(
        f"  OFF-2019 L2553 (răniți total): 831 + 2157 = {831 + 2157} = total declarat; „890” este numărul celor reținuți (L827–828), trecut în locul răniților (delta = {890 - 831:+d})"
    )
    print(
        f"  Senat P. VII L866 (Turda): 13 morți + 31 răniți = {13 + 31} vs. 34 declarat (delta = {13 + 31 - 34:+d})"
    )
    print(
        f"  Senat P. VIII L124 (altitudini CAAT, 5 benzi): 70 + 12 + 47 + 5 + 8 = {70 + 12 + 47 + 5 + 8}% (vs. 100%)"
    )
    with open(DATE / "dataset_bucuresti_dispozitiv_1989.csv", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    mil_sum = sum(int(r["militari"]) for r in rows)
    tanc_sum = sum(int(r["tancuri"]) for r in rows)
    tab_sum = sum(int(r["tab_uri"]) for r in rows)
    print(
        f"  OFF-2019 București (31 obiective): mil={mil_sum} (decl. 11032), tanc={tanc_sum} (decl. 166), TAB={tab_sum} (decl. 108, delta={tab_sum - 108:+d})"
    )


PERECHI_POZITII = {
    ("T2_SENAT", "T3_PARCHET19"),
    ("T2_SENAT", "T3_PARCHET22"),
    ("T3_PARCHET19", "T3_PARCHET22"),
}


def text_reuse(docs, perechi=None, minim=12):
    """Secvențe comune de 7 cuvinte între grupuri instituționale, înlănțuite în pasaje de cel puțin `minim` cuvinte."""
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
            if wlen >= minim:
                spans.append((wlen, docs[d1]["grp"], docs[d2]["grp"]))
                if (docs[d1]["grp"], docs[d2]["grp"]) in (perechi or PERECHI_POZITII):
                    sr_spans.append((s2, e2, d1, s1, e1, wlen))
    return spans, grp_pair_grams, sr_spans


def run_pillar3():
    print("\n" + "=" * 78)
    print(
        "ANALIZE TRANSVERSALE: TEXTE COMUNE, ACTORI, CRONOLOGIE, MUNIȚIE, ARHIVE (WORKING PAPER v3.8)"
    )
    print("=" * 78)

    # 4. HIP-027: Exact 7-gram diagonal-chaining text-reuse fingerprinting across all 38 public .txt files
    files = sorted(TEXTE.glob("*.txt"))
    # OFF-2022 și volumul integral din 2019 sunt tratate separat (secțiunile 10 și 11): ca texte de sine stătătoare, ar dubla extrasul
    # din 2019, iar totalurile de mai jos nu ar mai fi comparabile cu versiunile anterioare.
    ext_files = (
        [p for p in sorted(TEXTE_EXT.glob("*.txt")) if p.stem not in (OFF2022, OFF2019I)]
        if TEXTE_EXT.exists()
        else []
    )
    print(
        f"\n[HIP-027 · Test A] 7-gram text-reuse fingerprinting ({len(files)} texte publice + {len(ext_files)} texte externe descărcate local):"
    )
    if not any(f.stem.startswith("OFF-2006-") for f in ext_files):
        print(
            "  ATENȚIE: Raportul Tismăneanu (OFF-2006) lipsește din texte_externe/ -> rândul T3_TISM nu poate fi reprodus."
        )
    docs = {}
    for p in files + ext_files:
        did = p.stem
        docs[did] = {
            "grp": inst_group(did),
            "toks": tokenize(p.read_text(encoding="utf-8", errors="replace")),
        }
    total_tokens = sum(len(d["toks"]) for d in docs.values())
    print(f"  Total token-uri normalizate ({len(docs)} texte): {total_tokens:,}")

    spans, grp_pair_grams, sr_spans = text_reuse(docs)

    for ga, gb in [
        ("T2_SENAT", "T3_PARCHET19"),
        ("T1_SRI", "T2_SENAT"),
        ("T1_SRI", "T3_PARCHET19"),
    ]:
        sub = [w for w, g1, g2 in spans if {g1, g2} == {ga, gb}]
        ng = len(grp_pair_grams[(min(ga, gb), max(ga, gb))])
        print(
            f"  {ga:13s} <-> {gb:13s}: 7-grame unice={ng:4d} | pasaje>=12w={len(sub):3d} | cuvinte={sum(sub):4d}"
        )

    tism_sub = [w for w, g1, g2 in spans if "T3_TISM" in (g1, g2)]
    tism_set = set()
    for (g1, g2), gs in grp_pair_grams.items():
        if "T3_TISM" in (g1, g2):
            tism_set |= gs
    print(
        f"  T3_TISM       <-> restul       : 7-grame unice (deduplicate)={len(tism_set):4d} | pasaje>=12w={len(tism_sub):3d} | cuvinte={sum(tism_sub):4d}"
    )

    # Conditional quasi-alphabetical probability for the 14 provincial cities:
    # A(Alba, Arad), B(Brăila, Buzău, Brașov: 3!=6), C(Constanța, Caransebeș, Craiova: 3!=6),
    # {H,L}(Lugoj, Hunedoara: 2!=2), R(Reșița: 1), T(Turda, Tg-Mureș, Târgoviște: 3!=6)
    p_cond = 1.0 / (math.factorial(3) * math.factorial(3) * math.factorial(2) * math.factorial(3))
    print(
        f"  Probabilitate condiționată pe blocuri alfabetice (4 inversiuni identice: B, C, H/L, T): 1 / 432 = {p_cond:.5f}"
    )
    print(
        f"  (Notă metodologică: modelul nul uniform 1/14! = {1 / math.factorial(14):.2e} este RESPINS deoarece lista e cvasi-alfabetică.)"
    )

    # 6. HIP-028: Onset asynchrony & winter solstice darkness test
    print(
        "\n[HIP-028 · Test B] Asincronia debutului focului F2 (N=14 orașe; descriptiv, fără test):"
    )
    cities = [
        (
            "Sibiu",
            12.00,
            215,
            224,
            False,
            True,
        ),  # „aproximativ la orele 1200” (Senat, Partea VI, L49, L96)
        ("București", 18.50, 0, 409, True, True),
        (
            "Timișoara",
            19.00,
            409,
            0,
            True,
            True,
        ),  # „După orele 19,00” (Bălan 2011, p. 89); „odată cu lăsarea întunericului” (Senat, Partea III, L351)
        (
            "Hunedoara",
            20.67,
            293,
            126,
            True,
            True,
        ),  # 20:40 (Senat, Partea VII, L771–772); 18:00 de la L781 privește 23 dec.
        (
            "Buzău",
            None,
            98,
            444,
            None,
            False,
        ),  # surse divergente: OFF-2019 L1408 „în seara” 22 dec. (fără oră) vs. Senat P7 L205 23 dec. ~12:00
        ("Reșița", 22.00, 343, 72, True, True),
        ("Arad", 23.00, 421, 48, True, True),
        (
            "Constanța",
            23.50,
            203,
            608,
            True,
            False,
        ),  # oră convențională; sursa indică numai noaptea de 22/23 dec.
        ("Târgoviște", 24.25, 75, 349, True, True),
        ("Turda", 26.00, 299, 210, True, True),
        ("Brașov", 26.50, 141, 326, True, True),
        (
            "Craiova",
            29.50,
            183,
            255,
            True,
            True,
        ),  # limită superioară: „în jurul orelor 0530” (Senat, Partea VII, L730)
        ("Brăila", 41.00, 173, 521, True, True),
        ("Caransebeș", 70.00, 324, 88, True, False),  # oră convențională; sursa nu o consemnează
    ]
    exact = [c for c in cities if c[5]]
    prov = [c for c in exact if c[0] != "București"]
    rho_buc = spearman([c[1] for c in exact], [c[2] for c in exact])
    rho_buc_prov = spearman([c[1] for c in prov], [c[2] for c in prov])
    rho_tm = spearman([c[1] for c in exact], [c[3] for c in exact])
    dated = [c for c in cities if c[1] is not None]
    n_night = sum(1 for c in dated if c[4])
    print(
        f"  Orașe cu debut datat: {len(dated)} din {len(cities)} (Buzău: surse divergente, nedatat)"
    )
    print(
        f"  Dispersie: circa {41.00 - 12.00:.0f} de ore (Sibiu 22 dec., circa 12:00 -> Brăila 23 dec. 17:00) | București–Brăila: {41.00 - 18.50:.1f} ore | peste două zile până la Caransebeș (oră neconsemnată)"
    )
    cu_ora = [c for c in dated if c[0] != "Constanța"]
    print(
        f"  Față de alarmele TVR (20:30–21:00): înainte {sum(c[1] < 20.5 for c in cu_ora)}, în același interval {sum(20.5 <= c[1] <= 21 for c in cu_ora)}, "
        f"după {sum(c[1] > 21 for c in cu_ora)}, fără oră {len(dated) - len(cu_ora)}"
    )
    print(
        f"  Debut după apus: {n_night}/{len(dated)} orașe datate (DESCRIPTIV; fără test binomial — orașele nu sunt independente,"
    )
    print(
        "    expuse simultan acelorași emisiuni TVR, iar intervalul 12:06–16:45 de după fugă e prea scurt pentru un model uniform pe 24h)"
    )
    print(
        f"  Spearman ore vs. distanță București (N={len(exact)}) = {rho_buc:+.4f} | provincie (N={len(prov)}) = {rho_buc_prov:+.4f} | vs. distanță Timișoara = {rho_tm:+.4f}"
    )

    # 7. HIP-029: Ballistic signature
    print(
        "\n[HIP-029 · Test C] Semnătura balistică (descriptiv; fără etalon extern pentru lupte urbane):"
    )
    print(
        f"  România, 22–30 dec.: ~12.600.000 (MApN; în OFF-2019 L2535–2541: „forţele armate ale României”, 6 zile) / 857 (OFF-2022, p. 123) = {12600000 / 857:,.0f} cartușe/mort"
        "  [numărătorul privește numai MApN, numitorul toți morții]"
    )
    otopeni = (358228 + 14944 + 79653 + 3493 + 4110 + 3788) + (8225 + 2554 + 3146)
    print(
        f"  Otopeni:    {otopeni:,} (Regimentul 321 Mecanizat, fără 867 de cartușe de iluminare; OFF-2022, p. 205) / 48 (p. 113) = {otopeni / 48:,.0f} cartușe/mort"
    )
    print(
        f"  Brașov, noaptea 22/23 dec., centru (CEDO §48): 270.000 MApN + 39.480 GP/civili + 1.079 trupe MI = {270000 + 39480 + 1079:,}"
        f" cartușe / 39 morți = {310559 / 39:,.0f} | MI = {100 * 1079 / 310559:.2f}%"
    )
    print(
        f"  Cluj-Napoca GP: 6 / 40.940 cartușe = {100 * 6 / 40940:.3f}% (Senat P. V L291–295) -> 0 morți post-22"
    )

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
    print(
        f"  Arderea arhivelor (raportată în SRI Vol. 2–3, 12–13) N=40 (8 vs 32), putere statistică redusă -> rezultat neconcludent: medie {sum(b_vals) / len(b_vals):.2f} vs {sum(nb_vals) / len(nb_vals):.2f} | U={u40:.1f}/{umax40} | p_mean={p_mean40:.4f} | p_rank={p_rank40:.4f}"
    )

    # N=41 control (merging Bucuresti+Ilfov as non-burning mega-unit, or checking Ilfov alone)
    vals41 = vals40 + [
        sum(int(r["morti_post22_dec"]) for r in jrows if r["judet"] in ("Bucuresti", "Ilfov"))
    ]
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

    return sr_spans, docs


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
        refs = [
            f"{sid.removeprefix('OFF-1994-comisia-senatoriala-')}:L{lines[sid][a]}-L{lines[sid][b - 1]}"
            for sid, a, b in f["senat"]
        ]
        out.append(
            {
                "off2019_linii": f"L{off[f['s']]}-L{off[f['e'] - 1]}",
                "senat_parte_linii": " | ".join(refs),
                "cuvinte": f["e"] - f["s"],
            }
        )
    return out


def citeste_csv(nume):
    with open(DATE / nume, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def verifica_csv(nume, randuri):
    """Compară rândurile calculate (inclusiv antetul) cu date/<nume>; dacă fișierul lipsește, îl scrie."""
    cale = DATE / nume
    if not cale.exists():
        with open(cale, "w", encoding="utf-8", newline="") as fh:
            csv.writer(fh, lineterminator="\n").writerows(randuri)
    with open(cale, encoding="utf-8", newline="") as fh:
        if list(csv.reader(fh)) != [[str(v) for v in r] for r in randuri]:
            raise SystemExit(f"EROARE: {nume} nu coincide cu textele.")
    print(f"  Verificare: {nume} = text ({len(randuri) - 1} rânduri).")


def verifica_clasificare(nume, calc):
    """Coloanele calculate din texte trebuie să coincidă cu CSV-ul; categoria și justificarea sunt atribuite manual."""
    rows = citeste_csv(nume)
    if [{k: r[k] for k in calc[0]} for r in rows] != calc:
        raise SystemExit(f"EROARE: fragmentele din {nume} nu coincid cu cele calculate din texte.")
    if {r["categorie"] for r in rows} - set(CATEGORII):
        raise SystemExit(f"EROARE: categorie necunoscută în {nume}.")
    print(
        f"  Verificare: {nume} = text ({len(rows)} fragmente). Categoriile sunt atribuite manual."
    )
    return rows


def suma(rows, col="cuvinte"):
    return sum(int(r[col]) for r in rows)


def tipareste_categorii(rows, col22=None):
    for cat in CATEGORII:
        sel = [r for r in rows if r["categorie"] == cat]
        in22 = (
            f" | în 2022: {sum(int(r[col22]) > 0 for r in sel):3d} fragmente, {suma(sel, col22):4d} cuvinte"
            if col22
            else ""
        )
        print(f"    {cat:17s}: {len(sel):3d} fragmente, {suma(sel):4d} cuvinte{in22}")
    print(f"    {'total':17s}: {len(rows):3d} fragmente, {suma(rows):4d} cuvinte")


def run_extras_2019(sr_spans):
    print("\n" + "=" * 78)
    print("CAPITOLUL 12: RECHIZITORIUL DIN 2019, EXTRASUL ANONIMIZAT (CONTROL)")
    print("=" * 78)

    # 9. HIP-027: fragmente distincte din extras și clasificarea lor manuală
    frags = sr_fragments(sr_spans)
    acoperire = len({i for s, e, *_ in sr_spans for i in range(s, e)})
    print("\n[HIP-027 · extras 2019] Pasaje comune cu Raportul Senatului, fără dublă numărare:")
    print(
        f"  Sumă pe perechi de documente: {len(sr_spans)} pasaje, {sum(x[5] for x in sr_spans)} cuvinte"
    )
    print(f"  În textul extrasului: {len(frags)} fragmente distincte, {acoperire} cuvinte")
    rows = verifica_clasificare(
        "clasificare_pasaje_senat_rechizitoriu.csv",
        [{k: str(v) for k, v in f.items()} for f in frags],
    )
    if suma(rows) != acoperire:
        raise SystemExit("EROARE: suma categoriilor din CSV diferă de acoperirea calculată.")
    tipareste_categorii(rows)


# ---------------------------------------------------------------------------
# Rechizitoriile din 5 aprilie 2019 (volumul I integral) și din 29 iulie 2022
# ---------------------------------------------------------------------------


def citeste_paginat(doc_id):
    """Text cu separatoare „=== PAGINA PDF N ===”, fără ele și fără numerele de pagină tipărite: [(linie, pagină, text)]; None dacă lipsește."""
    cale = TEXTE_EXT / f"{doc_id}.txt"
    if not cale.exists():
        return None
    out, pagina = [], 0
    for i, linie in enumerate(cale.read_text(encoding="utf-8").split("\n"), 1):
        m = re.fullmatch(r"=== PAGINA PDF (\d+) ===", linie.strip())
        if m:
            pagina = int(m.group(1))
        elif linie.strip() != str(pagina):
            out.append((i, pagina, linie))
    return out


def unitati(linii):
    """Unitățile lexicale ale unui text paginat, cu linia și pagina fiecăreia."""
    trip = [(tok, ln, pg) for ln, pg, text in linii for tok in tokenize(text)]
    return [x[0] for x in trip], [x[1] for x in trip], [x[2] for x in trip]


def refs_senat(etichete, linii):
    return " | ".join(
        f"{sid.removeprefix('OFF-1994-comisia-senatoriala-')}:L{linii[sid][a]}-L{linii[sid][b - 1]}"
        for sid, a, b in etichete
    )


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
CAP_2019 = [
    ("I-II", 99),
    ("III Timișoara", 603),
    ("IV 21 dec.", 675),
    ("V 22 dec. dimineața", 937),
    ("VI 12:06-16:00", 1038),
    ("VII orașe", 1282),
    ("VIII preluarea puterii", 1917),
    ("IX inducerea în eroare", 1951),
    ("X URSS", 4230),
    ("XI filosovietism", 4312),
    ("XII rețineri", 4338),
    ("XIII teroriști", 4452),
    ("probe, drept, dispozitiv", 4539),
]
CAP_2022 = [
    ("I introducere", 29),
    ("II grupul Iliescu", 1009),
    ("III Timișoara", 1236),
    ("IV 21 dec.", 1569),
    ("V 22 dec. dimineața", 2008),
    ("VI 12:06-16:00", 2273),
    ("VII orașe", 2554),
    ("VIII preluarea puterii", 3156),
    ("IX inducerea în eroare", 3586),
    ("X faptele inculpaților", 3692),
    ("XI consecințe", 5633),
    ("XII cauzalitate", 11552),
    ("XIII mobil", 11758),
    ("XIV alte elemente", 11993),
    ("XV teroriști", 13832),
    ("XVI-XXI probe, drept, dispozitiv", 14600),
]

# Capitolele volumului integral, după linia titlului în textul paginat (pagina PDF în paranteză).
CAP_2019I = [
    ("obiectul cauzei (p. 1)", 1),
    ("I context (p. 5)", 99),
    ("II grupul Iliescu (p. 19)", 480),
    ("III Timișoara (p. 38)", 1024),
    ("IV 21 dec. (p. 52)", 1386),
    ("V 22 dec. dimineața (p. 78)", 2106),
    ("VI 12:06-16:00 (p. 97)", 2648),
    ("VII orașe (p. 109)", 2969),
    ("VIII preluarea puterii (p. 135)", 3646),
    ("IX inducerea în eroare (p. 154)", 4179),
    ("X URSS (p. 413)", 11352),
    ("XI filosovietism (p. 429)", 11808),
    ("XII rețineri (p. 437)", 12016),
    ("XIII teroriști (p. 443)", 12182),
    ("probe, drept, dispozitiv (p. 452)", 12418),
]

# Extrasele din Sinteza Parchetelor Militare (1990–1994), puse între ghilimele în 2019: primele cuvinte normalizate și
# ultimele cuvinte ori, dacă acestea descriu o persoană, lungimea extrasului.
EXTRASE_SINTEZA = [
    (
        "Sibiu",
        "este de mentionat imprejurarea ca desi asupra cladirilor",
        "in randul militarilor aflati in acele cladiri",
    ),
    (
        "București",
        "incidentele ce au urmat in zilele de 22 25",
        "ce executau foc din padurea baneasa",
    ),
    (
        "orașele",
        "situatia din municipiul brasov a fost marcata de multe incidente",
        "populatiei civile si a fortelor militare",
    ),
    (
        "civilul reținut la Brașov",
        "la 24 decembrie 1989 parchetul militar brasov",
        "in apropierea postei din brasov",
    ),
    ("persoane reținute", "in urma apelurilor de la tvr s a prezentat", 548),
    (
        "concluzia despre rețineri",
        "exemplele mentionate nenumarate de altfel",
        "vedeau in ceilalti potential adversari",
    ),
]


def pe_capitole(capitole, linii, acoperite):
    for k, (nume, start) in enumerate(capitole):
        stop = capitole[k + 1][1] if k + 1 < len(capitole) else 10**9
        idx = [i for i, ln in enumerate(linii) if start <= ln < stop]
        com = sum(i in acoperite for i in idx)
        print(
            f"      {nume:34s}: {len(idx):6d} cuvinte, comune {com:6d} ({100 * com / len(idx):5.1f}%)"
        )


def capitole_1_7(capitole, linii, acoperite):
    """Textul comun din capitolele I–VII și din restul actului."""
    a = next(ln for n, ln in capitole if n.startswith("I ") or n == "I-II")
    b = next(ln for n, ln in capitole if n.startswith("VIII"))
    d17 = [i for i, ln in enumerate(linii) if a <= ln < b]
    c17, n17 = sum(i in acoperite for i in d17), len(d17)
    crest, nrest = len(acoperite) - c17, len(linii) - n17
    print(
        f"      I–VII: {c17} din {n17} ({100 * c17 / n17:.1f}%), adică {100 * c17 / len(acoperite):.1f}% din textul comun | restul actului: {crest} din {nrest} ({100 * crest / nrest:.1f}%)"
    )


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


# --- 10. Volumul I integral din 2019 -------------------------------------------------------------------------------------------


def extrase_sinteza(toks):
    """Intervalele extraselor din Sinteza 1990–1994 în textul integral din 2019."""

    def cauta(fraza, de_la=0):
        w = fraza.split()
        return next(i for i in range(de_la, len(toks)) if toks[i : i + len(w)] == w)

    out = []
    for nume, inceput, sfarsit in EXTRASE_SINTEZA:
        s = cauta(inceput)
        out.append(
            (
                nume,
                s,
                s + sfarsit
                if isinstance(sfarsit, int)
                else cauta(sfarsit, s) + len(sfarsit.split()),
            )
        )
    return out


def comune(toks_a, toks_b):
    """Pasajele comune a două texte: (început, sfârșit în B, _, început, sfârșit în A, cuvinte)."""
    _, _, sp = text_reuse(
        {"a": {"grp": "A", "toks": toks_a}, "b": {"grp": "B", "toks": toks_b}}, {("A", "B")}
    )
    return sp


def acoperite(spans, col=0):
    return {i for x in spans for i in range(x[col], x[col + 1])}


def pozitii_in_senat(spans, docs38, eticheta):
    """Pozițiile pasajelor în Raportul Senatului, cu părțile așezate în ordinea lor și Opiniile separate la sfârșit."""
    parti = {d: len(x["toks"]) for d, x in docs38.items() if x["grp"] == "T2_SENAT"}
    tot, baza, poz = sum(parti.values()), 0, []
    for d in sorted(parti, key=lambda x: ("opinii" in x, x)):
        poz += [
            ("Senat 1994", tot, eticheta, baza + s, baza + e, "")
            for s, e, _ in reuneste([(a, b, None) for _, _, x, a, b, _ in spans if x == d])
        ]
        baza += parti[d]
    n = sum(x[4] - x[3] for x in poz)
    print(
        f"  În Raportul Senatului, pasajele comune cu {eticheta} ocupă {n} din {tot} de cuvinte ({100 * n / tot:.2f}%)"
    )
    return poz


def trimiteri_la_parchet(eticheta, spans, loc, rows=None):
    """12. Fragmentele comune aflate în paragrafe în care Raportul Senatului trimite la materialele Parchetului."""
    rx = re.compile(r"sintez\w* procuraturii|raport(?:ul)? procuratur\w*,?[ –-]*pag", re.I)
    sen = {
        sid: (TEXTE / f"{sid}.txt").read_text(encoding="utf-8", errors="replace").split("\n")
        for sid in {x[2] for x in spans}
    }
    lin = {sid: token_lines(sid) for sid in sen}
    fr = reuneste([(s, e, (sid, a)) for s, e, sid, a, *_ in spans])
    hit = [
        k
        for k, (_, _, et) in enumerate(fr)
        if any(rx.search(sen[sid][lin[sid][a] - 1]) for sid, a in et)
    ]
    print(
        f"  Fragmente comune Senat–{eticheta} din paragrafe în care Senatul trimite la Parchet: {len(hit)}, {sum(fr[k][1] - fr[k][0] for k in hit)} cuvinte ({', '.join(loc(fr[k][0]) for k in hit)})"
    )
    if rows:
        pn = [k for k in hit if rows[k]["categorie"] == "proza_neatribuita"]
        print(
            f"    din care proză neatribuită: {len(pn)} ({', '.join(loc(fr[k][0]) + ', ' + rows[k]['senat_parte_linii'] for k in pn)})"
        )


def run_2019_integral(docs38):
    print("\n" + "=" * 78)
    print("CAPITOLUL 12: RECHIZITORIUL DIN 5 APRILIE 2019, VOLUMUL I INTEGRAL (OFF-2019-I)")
    print("=" * 78)
    nume = "clasificare_pasaje_senat_rechizitoriu_2019_integral.csv"
    linii = citeste_paginat(OFF2019I)
    if linii is None:
        print(
            f"\n  texte_externe/{OFF2019I}.txt lipsește: relațiile textuale nu se recalculează; categoriile sunt citite din {nume}."
        )
        tipareste_categorii(citeste_csv(nume), "cuvinte_in_2022")
        return None
    toks, lin, pag = unitati(linii)

    # 10a. Senat–2019, cu textele și pragurile Testului A, volumul integral în locul extrasului
    baza = {k: v for k, v in docs38.items() if k != OFF2019}
    toate, grame, sr = text_reuse(
        {**baza, OFF2019I: {"grp": "T3_PARCHET19", "toks": toks}}, {("T2_SENAT", "T3_PARCHET19")}
    )
    fr = reuneste([(s, e, (sid, a, b)) for s, e, sid, a, b, _ in sr])
    acop = acoperite(sr)
    print("\n[HIP-027 · Senat–2019 integral]")
    print(
        f"  7-grame unice: {len(grame[('T2_SENAT', 'T3_PARCHET19')])} | pasaje: {len(sr)} | cuvinte (sumă pe perechi): {sum(x[5] for x in sr)}"
    )
    print(
        f"  În textul din 2019: {len(fr)} fragmente distincte, {len(acop)} din {len(toks)} cuvinte ({100 * len(acop) / len(toks):.2f}%)"
    )
    poz_senat = pozitii_in_senat(sr, docs38, "Rechizitoriu 2019 integral")
    for g in ("T1_SRI", "T3_TISM", "T2_CSJ99", "T3_CEDO"):
        sub = [w for w, g1, g2 in toate if {g1, g2} == {g, "T3_PARCHET19"}]
        print(
            f"  {g:9s}–2019 (integral): {len(grame[(g, 'T3_PARCHET19')] or grame[('T3_PARCHET19', g)])} 7-grame unice, {len(sub)} pasaje, {sum(sub)} cuvinte"
        )
    print("    Capitolele din 2019, partea comună cu Raportul Senatului:")
    pe_capitole(CAP_2019I, lin, acop)
    capitole_1_7(CAP_2019I, lin, acop)
    rx = re.compile(
        r"raportul(?:ui)? comisiei senatoriale|(?:presedintele|seful|membru al) comisiei senatoriale"
    )
    text = defaultdict(list)
    for _, pg, t in linii:
        text[pg].append(t)
    pagini = [pg for pg, t in text.items() if rx.search(" ".join(norm_ascii(" ".join(t)).split()))]
    print(
        f"  Pagini care citează Raportul sau concluziile membrilor Comisiei: {', '.join(map(str, pagini))}"
    )

    # 10b. Extrasele din Sinteza 1990–1994
    sint = extrase_sinteza(toks)
    print("\n[HIP-027 · Sinteza Parchetelor Militare (1990–1994), citată între ghilimele în 2019]")
    for n, s, e in sint:
        print(
            f"  {n:26s}: p. {pag[s]}–{pag[e - 1]}, {e - s:4d} cuvinte, din care comune cu Raportul Senatului {sum(i in acop for i in range(s, e))}"
        )
    in_s = [i for _, s, e in sint for i in range(s, e)]
    print(
        f"  {'total':26s}: {len(in_s)} cuvinte ({100 * len(in_s) / len(toks):.1f}% din volum), din care comune cu Raportul Senatului {sum(i in acop for i in in_s)}"
    )

    # 10c. 2019 (integral)–2022
    in_extras = acoperite(comune(docs38[OFF2019]["toks"], toks))
    l22 = citeste_paginat(OFF2022)
    if l22 is None:
        print(
            f"\n  texte_externe/{OFF2022}.txt lipsește: relația cu textul din 2022 nu se recalculează."
        )
    else:
        t22, _, p22 = unitati(l22)
        sp = comune(toks, t22)
        ac22, in_22 = acoperite(sp), acoperite(sp, 3)
        print("\n[HIP-027 · 2019 integral–2022]")
        g19, g22 = ({tuple(x[i : i + 7]) for i in range(len(x) - 6)} for x in (toks, t22))
        print(
            f"  7-grame unice: {len(g19 & g22)} | pasaje: {len(sp)} | din 2019 reapar {len(in_22)} din {len(toks)} cuvinte ({100 * len(in_22) / len(toks):.1f}%)"
            f" | în 2022 ocupă {len(ac22)} din {len(t22)} ({100 * len(ac22) / len(t22):.1f}%)"
        )
        print("    Capitolele din 2019, partea regăsită în 2022:")
        pe_capitole(CAP_2019I, lin, in_22)
        for n, s, e in sint:
            pe_pagina = defaultdict(int)
            for i in {i for a, b, _, c, d, _ in sp if c < e and d > s for i in range(a, b)}:
                pe_pagina[p22[i]] += 1
            print(
                f"    Sinteza, {n:26s}: {sum(i in in_22 for i in range(s, e))} din {e - s} cuvinte reluate"
                + (
                    f" (p. {', '.join(f'{k}: {v}' for k, v in sorted(pe_pagina.items()))})"
                    if pe_pagina
                    else ""
                )
            )

    # 10d. Clasificarea manuală și pozițiile pentru Figura 22
    lsen = {sid: token_lines(sid) for sid in {x[2] for x in sr}}
    calc = []
    for s, e, et in fr:
        n = sum(i in in_extras for i in range(s, e))
        rand = {
            "pagina_pdf": str(pag[s]),
            "senat_parte_linii": refs_senat(et, lsen),
            "cuvinte": str(e - s),
            "in_extrasul_2019": "da" if n == e - s else "nu" if n == 0 else "partial",
        }
        if l22 is not None:
            rand["cuvinte_in_2022"] = str(sum(i in in_22 for i in range(s, e)))
        calc.append(rand)
    print("\n[HIP-027 · Senat–2019 integral, pe categorii]")
    rows = verifica_clasificare(nume, calc)
    tipareste_categorii(rows, "cuvinte_in_2022")
    pn = [r for r in rows if r["categorie"] == "proza_neatribuita"]
    parti = defaultdict(lambda: [0, 0])
    for r in pn:
        parti[r["senat_parte_linii"].split(":")[0]][0] += 1
        parti[r["senat_parte_linii"].split(":")[0]][1] += int(r["cuvinte"])
    print(
        f"    Proza neatribuită ({100 * suma(pn) / len(toks):.1f}% din volum): p. {min(int(r['pagina_pdf']) for r in pn)}–{max(int(r['pagina_pdf']) for r in pn)}; pe părți ale Raportului: "
        + "; ".join(f"{k} {a} fragmente, {b} cuvinte" for k, (a, b) in sorted(parti.items()))
    )
    trimiteri_la_parchet("2019 (integral)", sr, lambda i: f"p. {pag[i]}", rows)
    if l22 is not None:
        poz = [
            ("document", "cuvinte_document", "comun_cu", "inceput", "sfarsit", "categorie")
        ] + poz_senat
        poz += [
            ("Rechizitoriu 2019 integral", len(toks), "Senat 1994", s, e, r["categorie"])
            for (s, e, _), r in zip(fr, rows)
        ]
        poz += [
            ("Rechizitoriu 2019 integral", len(toks), "Sinteza 1990-1994", s, e, "citat")
            for _, s, e in sint
        ]
        poz += [
            ("Rechizitoriu 2019 integral", len(toks), "Rechizitoriu 2022", s, e, "")
            for s, e, _ in reuneste([(x[3], x[4], None) for x in sp])
        ]
        poz += [
            ("Rechizitoriu 2022", len(t22), "Rechizitoriu 2019 integral", s, e, "")
            for s, e, _ in reuneste([(x[0], x[1], None) for x in sp])
        ]
        verifica_csv("pozitii_text_comun_2019_integral.csv", poz)
    return linii


# --- 11. Textul din 2022 -------------------------------------------------------------------------------------------------------


def ponderi_text_comun(docs38, sr_spans19, lin19):
    """Cât din fiecare text-țintă ocupă pasajele comune: cuvinte distincte / lungimea textului (Figura 22)."""
    print("  Ponderea textului comun în textul-țintă (cuvinte distincte, fără dublă numărare):")
    ac = acoperite(sr_spans19)
    print(
        f"    Senat -> extrasul din 2019: {len(ac)} din {len(lin19)} ({100 * len(ac) / len(lin19):.2f}%)"
    )
    pe_capitole(CAP_2019, lin19, ac)
    capitole_1_7(CAP_2019, lin19, ac)
    _, _, sp = text_reuse(docs38, {("T2_SENAT", "T1_SRI")})
    poz = pozitii_in_senat(sp, docs38, "SRI")
    for d in sorted({x[2] for x in sp}):
        n, tot = (
            sum(e - s for s, e, _ in reuneste([(a, b, None) for _, _, x, a, b, _ in sp if x == d])),
            len(docs38[d]["toks"]),
        )
        print(
            f"      {d.removeprefix('OFF-1994-comisia-senatoriala-'):34s}: {tot:6d} cuvinte, comune {n:6d} ({100 * n / tot:5.1f}%)"
        )
    return poz


def run_2022(sr_spans19, docs38, linii_integral):
    print("\n" + "=" * 78)
    print("CAPITOLUL 12: RECHIZITORIUL DIN 29 IULIE 2022 (OFF-2022)")
    print("=" * 78)
    nume = "clasificare_pasaje_senat_rechizitoriu_2022.csv"
    linii_2022 = citeste_paginat(OFF2022)
    if linii_2022 is None:
        print(
            f"\n  texte_externe/{OFF2022}.txt lipsește: relațiile textuale nu se recalculează; categoriile sunt citite din {nume}."
        )
        tipareste_categorii(citeste_csv(nume))
        return
    toks22, lin22, pag22 = unitati(linii_2022)
    toks19, lin19 = docs38[OFF2019]["toks"], token_lines(OFF2019)
    d22 = {"grp": "T3_PARCHET22", "toks": toks22}

    # 11a. Extrasul din 2019 (control)–2022
    sp = comune(toks19, toks22)
    ac22, ac19 = acoperite(sp), acoperite(sp, 3)
    print("\n[HIP-027 · extras 2019–2022] Pasaje comune (≥12 cuvinte, fără dublă numărare):")
    print(
        f"  Pasaje: {len(sp)} | din extras reapar {len(ac19)} din {len(toks19)} cuvinte ({100 * len(ac19) / len(toks19):.1f}%) | în 2022 ocupă {len(ac22)} din {len(toks22)} ({100 * len(ac22) / len(toks22):.1f}%)"
    )
    text19 = (TEXTE / f"{OFF2019}.txt").read_text(encoding="utf-8")
    print(
        f"  Semne de omisiune (...) în extras: {len(re.findall(r'[(](?:[.]{2,4}|…)[)]', text19))}"
    )
    print("    Capitolele din extras, partea regăsită în 2022:")
    pe_capitole(CAP_2019, lin19, ac19)
    poz = ponderi_text_comun(docs38, sr_spans19, lin19)
    rows19 = citeste_csv("clasificare_pasaje_senat_rechizitoriu.csv")
    fr19 = reuneste([(s, e, None) for s, e, *_ in sr_spans19])
    poz += [
        ("Rechizitoriu 2019 extras", len(toks19), "Senat 1994", s, e, r["categorie"])
        for (s, e, _), r in zip(fr19, rows19)
    ]
    poz += [
        ("Rechizitoriu 2022", len(toks22), "Rechizitoriu 2019 extras", s, e, "")
        for s, e, _ in reuneste([(x[0], x[1], None) for x in sp])
    ]
    print("  Pasajele comune Senat–extras, regăsite în 2022:")
    for cat in CATEGORII:
        sel = [(s, e) for (s, e, _), r in zip(fr19, rows19) if r["categorie"] == cat]
        ramase = [sum(i in ac19 for i in range(s, e)) for s, e in sel]
        print(
            f"    {cat:17s}: {sum(k > 0 for k in ramase):2d} din {len(sel):2d} fragmente, {sum(ramase):4d} din {sum(e - s for s, e in sel):4d} cuvinte"
        )

    # 11b. Senat–2022: aceleași texte și praguri ca în Testul A, cu OFF-2022 în locul extrasului
    toate22, grame, sr22 = text_reuse(
        {**{k: v for k, v in docs38.items() if k != OFF2019}, OFF2022: d22}
    )
    fr22 = reuneste([(s, e, (sid, a, b)) for s, e, sid, a, b, _ in sr22])
    com22 = acoperite(sr22)
    print("\n[HIP-027 · Senat–2022] Aceleași praguri:")
    print(
        f"  7-grame unice: {len(grame[('T2_SENAT', 'T3_PARCHET22')])} | pasaje: {len(sr22)} | cuvinte (sumă pe perechi): {sum(x[5] for x in sr22)}"
    )
    print(
        f"  În textul din 2022: {len(fr22)} fragmente distincte, {len(com22)} din {len(toks22)} cuvinte ({100 * len(com22) / len(toks22):.2f}%)"
    )
    pozitii_in_senat(sr22, docs38, "Rechizitoriu 2022")
    print("    Capitolele din 2022, partea comună cu Raportul Senatului:")
    pe_capitole(CAP_2022, lin22, com22)
    capitole_1_7(CAP_2022, lin22, com22)
    sri = [w for w, g1, g2 in toate22 if {g1, g2} == {"T1_SRI", "T3_PARCHET22"}]
    print(
        f"  SRI–2022: 7-grame unice {len(grame[('T1_SRI', 'T3_PARCHET22')])} | pasaje {len(sri)} | cuvinte {sum(sri)}"
    )
    verifica_csv(
        "pozitii_text_comun.csv",
        [("document", "cuvinte_document", "comun_cu", "inceput", "sfarsit", "categorie")]
        + poz
        + [("Rechizitoriu 2022", len(toks22), "Senat 1994", s, e, "") for s, e, _ in fr22],
    )

    lsen = {sid: token_lines(sid) for sid in {x[2] for x in sr22}}
    surse = {"in_extrasul_2019": ac22}
    if linii_integral is not None:
        surse["in_2019_integral"] = acoperite(comune(unitati(linii_integral)[0], toks22))
    calc = []
    for s, e, et in fr22:
        rand = {
            "pagina_pdf": str(pag22[s]),
            "off2022_linii": f"L{lin22[s]}-L{lin22[e - 1]}",
            "senat_parte_linii": refs_senat(et, lsen),
            "cuvinte": str(e - s),
        }
        for col, ac in surse.items():
            com = sum(i in ac for i in range(s, e))
            rand[col] = "da" if com == e - s else "nu" if com == 0 else "partial"
        calc.append(rand)
    rows = verifica_clasificare(nume, calc)
    tipareste_categorii(rows)
    noi = [r for r in rows if r["in_2019_integral"] == "nu"]
    print(
        f"    Absente din volumul integral din 2019: {len(noi)} fragmente, {suma(noi)} cuvinte; proză neatribuită: {sum(r['categorie'] == 'proza_neatribuita' for r in noi)}"
    )
    trimiteri_la_parchet("2022", sr22, lambda i: f"p. {pag22[i]}", rows)
    t22 = norm_ascii(" ".join(re.sub(r"\s+", " ", t) for _, _, t in linii_2022))
    print(
        f"  OFF-2022: „Comisia/Comisiei Senatoriale” = {len(re.findall(r'comisi(?:a|ei|ilor) senatorial', t22))}; „Sinteza aspectelor” = {len(re.findall(r'sinteza aspectelor', t22))}"
    )


# --- 12–13. Izvorul comun și sursele complementare -----------------------------------------------------------------------------


def run_izvor_comun():
    """12. Trimiterile Raportului Senatului la materialele Parchetului."""
    sen = {
        p.stem: p.read_text(encoding="utf-8", errors="replace").split("\n")
        for p in sorted(TEXTE.glob("OFF-1994-*.txt"))
    }
    rx_s = re.compile(r"sintez\w* procuraturii", re.I)
    rx_r = re.compile(r"raport(?:ul)? procuratur\w*,?[ –-]*pag", re.I)
    p7 = sen["OFF-1994-comisia-senatoriala-part7-national"]
    n_s, n_r = (sum(len(rx.findall(t)) for v in sen.values() for t in v) for rx in (rx_s, rx_r))
    print(
        "\n[HIP-027 · izvor comun] Trimiteri ale Raportului Senatului la materialele Parchetului:"
    )
    print(
        f"  „Sinteza procuraturii”: {n_s} (din care {sum(len(rx_s.findall(t)) for t in p7)} în Partea VII) | „Raportul Procuraturii, pag.”: {n_r}"
    )
    sect, pag_s = "", []
    for t in p7:
        m = re.match(r"\s*7\.\d+\. .*(?:municipiul|municipiile|județul) (?:şi judeţul )?(.+)", t)
        sect = m.group(1).strip() if m else sect
        pag_s += [
            f"{sect} {x.strip()}"
            for x in re.findall(r"sinteza procuraturii,? pag\.? ?([\d\- şi]+)", t, flags=re.I)
        ]
    print(
        f"  Paginile „Sintezei” indicate în Partea VII, în ordinea secțiunilor: {'; '.join(pag_s)}"
    )


def run_complementare(linii_integral):
    """13. Aceleași praguri, după unificarea grafiei î/â, fiindcă unele texte păstrează ortografia cu „î”."""

    def citeste(cale):
        out, loc = [], ""
        for linie in cale.read_text(encoding="utf-8").split("\n"):
            m = re.fullmatch(r"=== (.+?) ===", linie.strip())
            if m:
                loc = m.group(1)
            else:
                out += [(t, loc) for t in tokenize(re.sub("[îâÎÂ]", "a", linie))]
        return out

    ids = ("CAAT-1991", "SINT-1992", "ORD-2010", "ORD-2015")
    texte = {
        n: citeste(COMPLEMENTARE / f"{n}.txt") for n in ids if (COMPLEMENTARE / f"{n}.txt").exists()
    }
    print("\n[HIP-027 · surse complementare] Pasaje de cel puțin 12 cuvinte, grafia î/â unificată:")
    for n in ids:
        if n not in texte:
            print(
                f"  texte_externe/complementare/{n}.txt lipsește: comparațiile cu acest text nu se recalculează."
            )

    def paginat(linii):
        return [
            (t, f"p. {pg}")
            for _, pg, linie in linii
            for t in tokenize(re.sub("[îâÎÂ]", "a", linie))
        ]

    texte["SENAT-1994"] = [
        (t, f"{p.stem.removeprefix('OFF-1994-comisia-senatoriala-')} L{i}")
        for p in sorted(TEXTE.glob("OFF-1994-*.txt"))
        for i, linie in enumerate(p.read_text(encoding="utf-8", errors="replace").split("\n"), 1)
        for t in tokenize(re.sub("[îâÎÂ]", "a", linie))
    ]
    if linii_integral is not None:
        texte["OFF-2019-I"] = paginat(linii_integral)
        texte["Sinteza"] = [
            x
            for _, s, e in extrase_sinteza(unitati(linii_integral)[0])
            for x in texte["OFF-2019-I"][s:e]
        ]
    linii_2022 = citeste_paginat(OFF2022)
    if linii_2022 is not None:
        texte["OFF-2022"] = paginat(linii_2022)
    poz_1992 = []
    for a, b in (
        ("CAAT-1991", "SENAT-1994"),
        ("SINT-1992", "SENAT-1994"),
        ("SINT-1992", "Sinteza"),
        ("SINT-1992", "OFF-2019-I"),
        ("SINT-1992", "OFF-2022"),
        ("SINT-1992", "CAAT-1991"),
        ("SINT-1992", "ORD-2015"),
        ("Sinteza", "SENAT-1994"),
        ("ORD-2010", "SENAT-1994"),
        ("ORD-2010", "Sinteza"),
    ):
        if a not in texte or b not in texte:
            continue
        ta, tb = texte[a], texte[b]
        sp = sorted(
            (x[3], x[4], x[0], x[5]) for x in comune([t for t, _ in ta], [t for t, _ in tb])
        )
        n = len({i for x in sp for i in range(x[0], x[1])})
        grup = defaultdict(lambda: [0, 0])
        for s, _, s2, w in sp:
            loc = tb[s2][1].rsplit(" L", 1)[0] if b == "SENAT-1994" else ta[s][1]
            grup[loc][0] += 1
            grup[loc][1] += w
        print(
            f"  {a}–{b}: {len(sp)} pasaje, {sum(x[3] for x in sp)} cuvinte; distincte în {a}: {n} din {len(ta)} ({100 * n / len(ta):.1f}%) | "
            + "; ".join(f"{k}: {p}, {w}" for k, (p, w) in grup.items())
        )
        if a == "SINT-1992" and b != "Sinteza":
            for s, e, s2, _ in sp:
                doc, loc = (
                    (f"{b} {tb[s2][1].rsplit(' ', 1)[0]}", tb[s2][1].rsplit(" ", 1)[1])
                    if b == "SENAT-1994"
                    else (b, tb[s2][1])
                )
                poz_1992.append((doc, ta[s][1].removeprefix("p. "), loc, str(e - s)))
    if poz_1992:
        docs = {x[0] for x in poz_1992}
        rows = [
            tuple(r.values())
            for r in citeste_csv("pozitii_text_comun_sinteza1992.csv")
            if r["document"] in docs
        ]
        if sorted(rows) != sorted(poz_1992):
            raise SystemExit(
                f"EROARE: pozitii_text_comun_sinteza1992.csv nu coincide cu textele: {sorted(set(rows) ^ set(poz_1992))}"
            )
        print(
            f"  Verificare: pozitii_text_comun_sinteza1992.csv = text ({len(rows)} rânduri: {', '.join(sorted(docs))})"
        )


# --- 14. Mențiunile actorilor --------------------------------------------------------------------------------------------------

# O singură listă de șabloane pentru toate textele. Omonimele constatate la citirea contextelor sunt excluse prin amprenta
# perechii de cuvinte „nume prenume” sau „prenume nume” (AMPRENTE_OMONIME), ca numele persoanelor private să nu apară în script;
# „lliescu” și „losif” sunt erori de recunoaștere optică în Raportul Senatului. Ofițerii desemnați prin funcție sunt căutați prin
# amprenta numelui („#…”).
SABLOANE_ACTORI = {
    "Ion Iliescu": r"\b[il]liescu\b(?! gr\.)",
    "Gelu Voican Voiculescu": r"\b(?:voican[ -]+voiculesc?u(?: gelu)?|voiculesc?u(?: gelu)?(?:[ -]+voican)?(?: gelu)?|voican(?: gelu)?)\b",
    "gl. Iosif Rus": r"\brus [il]osi[fs]\b|\b[il]osif rus\b|\brus\b(?! [il]osi[fs]\b)",
    "gl. Nicolae Militaru": r"\bmilitaru\b",
    "Emil (Cico) Dumitrescu": r"(?<!col\. )(?<!col\.)\bdumitrescu\b|\bcico\b(?!\)? \(?dumitrescu)(?<!dumitrescu \(cico)(?<!dumitrescu emil \(cico)",
    "gl. Nicolae Eftimescu": r"\beftimescu\b",
    "Silviu Brucan": r"\bbrucan\b",
    "gl. Ion Hortopan": r"\bhortopan\b",
    "gl. Victor Stănculescu": r"\bstanculescu\b",
    "gl. Vasile Milea": r"(?<!doamna )(?<!d-na )(?<!d-na \()(?<!d-nei )\bmilea\b",
    "gl. Iulian Vlad": r"\bvlad\b",
    "Tudor Postelnicu": r"\bpostelnicu\b",
    "Petre Roman": r"\broman petre\b|(?<!cpt\. )(?<!lt\.col\. )(?<!ateneul )(?<!poporului )(?<!stat )\broman\b(?! petre\b)",
    "gl. Ștefan Dinu": r"\bstefan dinu\b|\bdinu stefan\b",
    "gl. Mircea Mocanu": r"\bmocanu\b",
    "gl. Ștefan Gușă": r"\bgusa\b",
    "gl. Mihai Chițac": r"\bchitac\b",
    "gl. Constantin Nuță": r"\bnuta\b",
    "Ion Coman": r"\bion coman\b|\bcoman ioa?n\b|\bgl\. ?coman\b(?! io)|\b(?:care|lui) coman\b(?! io)",
    "comandantul garnizoanei Sibiu": "#4b4a399941392004",
    "Emil Bobu": r"\bbobu\b",
    "șeful de stat-major al USLA": "#49562905f32a2f17",
    "comandantul USLA": "#a65805d1412a01a4",
    "gl. Ilie Ceaușescu": r"\bilie ceausescu\b|\bceausescu ilie\b",
    "Dumitru Mazilu": r"\bmazilu\b",
    "gl. Gheorghe Voinea": r"\bvoinea\b",
}


AMPRENTE_OMONIME = {
    "0234303e23cb2866",
    "0c2c810f22fcc7a7",
    "1a9c948fb40f57c2",
    "1ca6fa5dca0cfb4c",
    "1d08edfba808412c",
    "1d5177dfeb7d80e7",
    "225ea7ec22c96f44",
    "265d770f6304d144",
    "2d129576a0c2be85",
    "316149ba6b224883",
    "33fa1e76f922ccbc",
    "346d2050fa1b8961",
    "3805db0188c1b0e9",
    "421c72f878e3ba8a",
    "47d51da34e4ad558",
    "4d977ad0d508e6c5",
    "6705145b667a36ad",
    "679718960857f24a",
    "6e6aefe3abc1f6bc",
    "71b33075c03c0c3c",
    "7379db3a7bf58795",
    "73baf8fbe73de656",
    "743a408e7a3eac61",
    "797af30a46b6d934",
    "8251ec8e41668e07",
    "87ebd3c533ab00da",
    "907ab9f911159f3a",
    "9335426571d5c554",
    "9866bceede007667",
    "9d03d7556a261f74",
    "9d4460049a9b3dec",
    "a2c19b9e25382755",
    "a2e54e195c18776e",
    "b1e1fdcf10ac6843",
    "b266c11a595a9019",
    "bbb477deb1c773e7",
    "bcd57cda5e4b7ea9",
    "bf189a27ca1db4cf",
    "c540f422a7ef4235",
    "c7736ce650c3e4d5",
    "cb0da713c88ec08f",
    "cc73d9482588cf37",
    "d284d9fee76cddfa",
    "d5c6a6834f00f539",
    "d5e7102e7fa3abe9",
    "dd1e97f00c23d0d5",
    "e21fb1b7cacf809c",
    "e25d894311c9952e",
    "e4b16d6cbe6f90ba",
    "e4f548aa13b88a55",
    "e92eac5c555738f6",
    "eabb9bbe48e78c1a",
    "f8d540f4b919047e",
    "fa67ae938cf52e2a",
    "fb6d0ce27f9c571c",
    "fd1bf76d5e54d95f",
}


def este_omonim(norm, i):
    """Verifică dacă numele de la poziția i, împreună cu cuvântul alăturat, desemnează un omonim cunoscut."""
    dupa = re.match(r"[a-z]+ [a-z]+", norm[i : i + 60])
    inainte = re.search(r"[a-z]+ $", norm[max(0, i - 30) : i])
    nume = re.match(r"[a-z]*", norm[i : i + 40]).group(0)
    perechi = ([dupa.group(0)] if dupa else []) + ([inainte.group(0) + nume] if inainte else [])
    return any(hashlib.sha256(p.encode()).hexdigest()[:16] in AMPRENTE_OMONIME for p in perechi)


def numara_actori(text):
    """{actor: (mențiuni, din care între ghilimele)}; adjectivele „român” și „rus” sunt neutralizate înainte de normalizare."""
    text = re.sub(
        r"\brus\b",
        "r_s",
        re.sub(r"([Rr][Oo][Mm])[âîÂÎ]([Nn])", r"\1_\2", re.sub(r"\s+", " ", text)),
    )
    norm = "".join(
        (norm_ascii(c) or " ")[0] for c in text
    )  # aceeași lungime ca textul, pentru masca ghilimelelor
    masca = masca_ghilimele(text)
    out = {}
    for nume, sablon in SABLOANE_ACTORI.items():
        if sablon.startswith("#"):
            poz = [
                m.start()
                for m in re.finditer(r"\b[a-z]+\b", norm)
                if hashlib.sha256(m.group(0).encode()).hexdigest()[:16] == sablon[1:]
            ]
        else:
            poz = [m.start() for m in re.finditer(sablon, norm)]
        poz = [i for i in poz if not este_omonim(norm, i)]
        out[nume] = (len(poz), sum(masca[i] for i in poz))
    return out


def run_mentiuni(linii_integral):
    """14. Aceleași șabloane pentru Raportul Senatului, 2019 (extras și integral) și 2022."""
    print("\n" + "=" * 78)
    print("CAPITOLUL 13: MENȚIUNILE CELOR 26 DE ACTORI (HIP-022)")
    print("=" * 78)
    rows = citeste_csv("mentiuni_actori_rapoarte.csv")
    if [r["actor"] for r in rows] != list(SABLOANE_ACTORI):
        raise SystemExit("EROARE: lista actorilor din CSV diferă de cea din script.")
    extras = (TEXTE / f"{OFF2019}.txt").read_text(encoding="utf-8")
    texte = {
        "senat_1994": " ".join(
            p.read_text(encoding="utf-8", errors="replace")
            for p in sorted(TEXTE.glob("OFF-1994-*.txt"))
        ),
        "rechizitoriu_2019": extras,
    }
    linii_2022 = citeste_paginat(OFF2022)
    if linii_integral is not None:
        texte["rechizitoriu_2019_integral"] = " ".join(t for _, _, t in linii_integral)
    if linii_2022 is not None:
        texte["rechizitoriu_2022"] = " ".join(t for _, _, t in linii_2022)
    print()
    for col, text in texte.items():
        n = numara_actori(text)
        cit = "din_care_in_citate_" + col.removeprefix("rechizitoriu_")
        dif = [
            (r["actor"], r[col], n[r["actor"]])
            for r in rows
            if int(r[col]) != n[r["actor"]][0] or (cit in r and int(r[cit]) != n[r["actor"]][1])
        ]
        if dif:
            raise SystemExit(
                f"EROARE: coloana {col} din mentiuni_actori_rapoarte.csv diferă de numărătoare: {dif}"
            )
        print(f"  Verificare: {col} = numărătoarea din text")
    for col in ("rechizitoriu_2019_integral", "rechizitoriu_2022"):
        if col not in texte:
            print(f"  {col}: textul lipsește din texte_externe/; valorile sunt citite din CSV.")
    grad = r"(?:[Gg]l\.|[Gg]eneral(?:ul|ului)?)(?:\s*(?:lt|mr|col|bg)\.?|-?\s*(?:locotenent|maior|colonel))?\s*"
    print(
        f"  Grad de general urmat de semnul mascării, în extras: {len(re.findall(grad + r'[(](?:[.]{2,4}|…)[)]', extras))} ocurențe"
    )

    def col(c):
        return [int(r[c]) for r in rows]

    def sel(x, filtru):
        return [a for a, k in zip(x, filtru) if k]

    v = {
        "Senat": col("senat_1994"),
        "2019, extras": col("rechizitoriu_2019"),
        "2019, integral": col("rechizitoriu_2019_integral"),
        "2022": col("rechizitoriu_2022"),
    }
    for an, et in (("2019_integral", "2019, integral"), ("2022", "2022")):
        cit = col(f"din_care_in_citate_{an}")
        v[f"{et}, în citate"], v[f"{et}, text propriu"] = cit, [a - b for a, b in zip(v[et], cit)]
    inc, masc, abs06 = (
        [r[c] == "da" for r in rows]
        for c in ("inculpat", "mascat_in_2019", "absent_din_tismaneanu")
    )
    neinc, nemasc = [not x for x in inc], [not x for x in masc]
    print("\n  Mențiuni pe actor (Senat | 2019 extras | 2019 integral | 2022):")
    for k, r in enumerate(rows):
        print(
            f"    {r['actor']:30s}: "
            + " | ".join(f"{v[e][k]:4d} ({100 * v[e][k] / sum(v[e]):4.1f}%)" for e in list(v)[:4])
        )
    print("  Ponderi:")
    for et, x in v.items():
        i, t, m = sum(sel(x, inc)), sum(x), sum(sel(x, masc))
        print(
            f"    {et:28s}: total {t:4d} | inculpați {i:3d} ({100 * i / t:4.1f}%) | inculpați, fără cei {sum(masc)} mascați {100 * i / (t - m):4.1f}% | cei {sum(masc)}: {m} ({100 * m / t:4.1f}%) | actori fără mențiuni {x.count(0)}"
        )

    def pondere(x):
        return sum(sel(x, inc)) / sum(x)

    print(
        "    Ponderea inculpaților față de Senat: "
        + " | ".join(f"{e} {pondere(v[e]) / pondere(v['Senat']):.2f}x" for e in list(v)[1:4])
    )
    print("  Corelația de rang (Spearman):")
    for a, b in (
        ("Senat", "2019, extras"),
        ("Senat", "2019, integral"),
        ("Senat", "2022"),
        ("2019, integral", "2022"),
        ("2019, extras", "2019, integral"),
        ("Senat", "2019, integral, text propriu"),
        ("Senat", "2022, text propriu"),
    ):
        x, y = v[a], v[b]
        print(
            f"    {a} – {b}: N=26 {spearman(x, y):+.3f} | fără inculpați (N=23) {spearman(sel(x, neinc), sel(y, neinc)):+.3f} | fără cei 7 (N=19) {spearman(sel(x, nemasc), sel(y, nemasc)):+.3f}"
        )
    print(
        "  (Nu se aplică un test de semnificație: mențiunile aceluiași text nu sunt independente.)"
    )
    print(
        f"  Cei {sum(abs06)} actori absenți din OFF-2006: "
        + " | ".join(f"{e} {sum(sel(v[e], abs06))}" for e in list(v)[:4])
    )


if __name__ == "__main__":
    run_pillar2()
    pasaje_2019, documente = run_pillar3()
    run_extras_2019(pasaje_2019)
    integral_2019 = run_2019_integral(documente)
    run_2022(pasaje_2019, documente, integral_2019)
    run_izvor_comun()
    run_complementare(integral_2019)
    run_mentiuni(integral_2019)
