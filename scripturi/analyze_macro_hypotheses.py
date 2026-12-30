#!/usr/bin/env python3
"""
Analiză cantitativă transversală pe cele 41 de județe + Municipiul București (Decembrie 1989).
Working Paper v3.8 — Decembrie 1989 · Open Data (Licență MIT).

Testează statistic 4 macro-ipoteze structurale + 5 teste de robustețe/sensibilitate pe date verificate:
  - Morți și răniți post-22 dec. pe județe: Rechizitoriul Parchetului Militar 2019 (L2557–L2570, 853 morți / 2.157 răniți)
  - Morți pre-22 dec. pe județe: Raportul Comisiei Senatoriale 1994 (Părțile III–VII & Opinii separate, 162–163 morți;
    notă: OFF-2019 raportează 153 morți pre-22 la nivel agregat, diferență documentată metodologic)
  - Efective teritoriale DSS la 22.12.1989: Fondul SRI 11408, Vol. 9 pag. 4 (total 5.438 cadre, verificat vizual)
  - Victime cadre DSS: Fondul SRI 11408, Vol. 9 pag. 5 (16 decedați, 9 răniți)
  - Harta arderii la ordin a arhivelor DSS (22 dec.): toate cele 13 volume SRI Fond 11408 (Vol. 2, 3, 13)
  - Definiția operațională `nod_militar_major = 1` (18 jud. prov.): județe cu sediu de comandament de Armată, Divizie,
    Marină Militară, Bază Aeriană majoră, Școală militară de ofițeri sau mare garnizoană MApN cu blindate/rachete AA.
    Secțiunea 5 rulează teste de sensibilitate recodificând Galați, Alba, Tulcea și Suceava și excluzând outlierii Sibiu/Brașov.

Rulare:
    python3 analyze_macro_hypotheses.py
    python3 analyze_macro_hypotheses.py --export-csv dataset_42_judete_1989.csv
"""

import argparse
import csv
import math
import pathlib
import random

# (judet, iso, dss_22dec, pre22_dead, post22_dead, post22_wnd, dss_dead, regiune, frontiera, ardere_ordin_22dec, nod_militar_major, inarmare_buletin)
# Notă: Harghita + Covasna apar cumulat în OFF-2019 (2 morți, 8 răniți) -> alocare 1/1 în baza de calcul (testată 2/0 în Sens. 5).
PROVINCIAL_40 = [
    ("Alba", "RO-AB", 97, 2, 11, 22, 0, "Transilvania", "INT", 0, 0, 0),
    ("Arad", "RO-AR", 133, 0, 19, 35, 0, "Banat-Cris", "HU", 1, 1, 1),
    ("Arges", "RO-AG", 147, 0, 1, 6, 0, "Muntenia-OD", "INT", 1, 0, 0),
    ("Bacau", "RO-BC", 159, 0, 0, 1, 0, "Moldova", "INT", 0, 1, 0),
    ("Bihor", "RO-BH", 173, 0, 1, 2, 0, "Banat-Cris", "HU", 0, 1, 0),
    ("Bistrita-Nasaud", "RO-BN", 73, 0, 0, 0, 0, "Transilvania", "INT", 0, 0, 0),
    ("Botosani", "RO-BT", 79, 0, 0, 0, 0, "Moldova", "URSS", 0, 0, 0),
    ("Brasov", "RO-BV", 194, 0, 68, 147, 2, "Transilvania", "INT", 0, 1, 1),
    ("Braila", "RO-BR", 95, 0, 35, 81, 0, "Muntenia-OD", "INT", 0, 1, 1),
    ("Buzau", "RO-BZ", 86, 0, 26, 57, 0, "Muntenia-OD", "INT", 0, 1, 0),
    ("Caras-Severin", "RO-CS", 130, 1, 16, 49, 0, "Banat-Cris", "YU", 0, 1, 0),
    ("Calarasi", "RO-CL", 72, 0, 0, 0, 0, "Muntenia-OD", "BG", 0, 0, 0),
    (
        "Cluj",
        "RO-CJ",
        236,
        26,
        12,
        35,
        0,
        "Transilvania",
        "INT",
        0,
        1,
        1,
    ),  # 0 Cluj-Napoca, 12-13 Turda
    ("Constanta", "RO-CT", 272, 0, 18, 69, 0, "Muntenia-OD", "BG", 0, 1, 0),
    ("Covasna", "RO-CV", 72, 0, 1, 4, 0, "Transilvania", "INT", 0, 0, 0),
    ("Dambovita", "RO-DB", 88, 0, 10, 30, 0, "Muntenia-OD", "INT", 0, 1, 0),
    ("Dolj", "RO-DJ", 168, 0, 22, 62, 0, "Muntenia-OD", "BG", 0, 1, 0),
    ("Galati", "RO-GL", 147, 0, 2, 2, 0, "Moldova", "URSS", 0, 0, 0),
    ("Giurgiu", "RO-GR", 59, 0, 3, 6, 0, "Muntenia-OD", "BG", 1, 0, 0),
    ("Gorj", "RO-GJ", 83, 0, 0, 0, 0, "Muntenia-OD", "INT", 0, 0, 0),
    ("Harghita", "RO-HR", 85, 0, 1, 4, 1, "Transilvania", "INT", 1, 0, 0),
    ("Hunedoara", "RO-HD", 165, 0, 7, 15, 0, "Transilvania", "INT", 1, 1, 0),
    ("Ialomita", "RO-IL", 64, 0, 6, 18, 1, "Muntenia-OD", "INT", 1, 0, 0),
    ("Iasi", "RO-IS", 162, 0, 1, 1, 0, "Moldova", "URSS", 0, 1, 0),
    ("Maramures", "RO-MM", 120, 0, 0, 0, 0, "Transilvania", "URSS", 0, 0, 0),
    ("Mehedinti", "RO-MH", 97, 0, 1, 0, 0, "Muntenia-OD", "YU", 1, 0, 0),
    ("Mures", "RO-MS", 146, 6, 4, 3, 0, "Transilvania", "INT", 0, 1, 0),
    ("Neamt", "RO-NT", 93, 0, 0, 2, 0, "Moldova", "INT", 0, 0, 0),
    ("Olt", "RO-OT", 79, 0, 0, 0, 0, "Muntenia-OD", "BG", 0, 0, 0),
    ("Prahova", "RO-PH", 190, 0, 0, 1, 0, "Muntenia-OD", "INT", 0, 1, 0),
    ("Satu Mare", "RO-SM", 107, 0, 0, 0, 0, "Banat-Cris", "HU", 0, 0, 0),
    ("Salaj", "RO-SJ", 63, 0, 0, 0, 0, "Transilvania", "INT", 1, 0, 0),
    ("Sibiu", "RO-SB", 143, 6, 86, 241, 2, "Transilvania", "INT", 0, 1, 0),
    ("Suceava", "RO-SV", 145, 0, 0, 0, 0, "Moldova", "URSS", 0, 0, 0),
    ("Teleorman", "RO-TR", 85, 0, 0, 0, 0, "Muntenia-OD", "BG", 0, 0, 0),
    ("Timis", "RO-TM", 250, 75, 19, 79, 0, "Banat-Cris", "YU", 0, 1, 0),
    ("Tulcea", "RO-TL", 78, 0, 0, 0, 0, "Muntenia-OD", "URSS", 0, 0, 0),
    ("Vaslui", "RO-VS", 80, 0, 0, 0, 0, "Moldova", "URSS", 0, 0, 0),
    ("Valcea", "RO-VL", 84, 0, 0, 2, 0, "Muntenia-OD", "INT", 0, 0, 0),
    ("Vrancea", "RO-VN", 69, 0, 3, 2, 0, "Moldova", "INT", 0, 1, 0),
]

# În SRI Vol. 9 pag. 4, Securitatea Mun. București + S.A.I. (Ilfov) apar cumulat (570 cadre teritoriale; separat 5.966 centrale).
CAPITAL_2 = [
    ("Bucuresti", "RO-B", 570, 48, 409, 1079, 10, "Capitala", "INT", 0, 1, 1),
    ("Ilfov", "RO-IF", 0, 0, 71, 102, 0, "Capitala", "INT", 0, 1, 1),
]


def pearson(xs, ys):
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den else 0.0


def rank_arr(arr):
    s = sorted((v, i) for i, v in enumerate(arr))
    r = [0.0] * len(arr)
    i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and s[j + 1][0] == s[i][0]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            r[s[k][1]] = avg
        i = j + 1
    return r


def spearman(xs, ys):
    return pearson(rank_arr(xs), rank_arr(ys))


def perm_test_diff(group_a, group_b, n_perm=20000, seed=42):
    rng = random.Random(seed)
    obs = abs(sum(group_a) / len(group_a) - sum(group_b) / len(group_b))
    pooled = list(group_a) + list(group_b)
    na = len(group_a)
    ge = 0
    for _ in range(n_perm):
        rng.shuffle(pooled)
        da = sum(pooled[:na]) / na
        db = sum(pooled[na:]) / (len(pooled) - na)
        if abs(da - db) >= obs - 1e-12:
            ge += 1
    return (ge + 1) / (n_perm + 1)


def mann_whitney_p(group_a, group_b, n_perm=20000, seed=42):
    rng = random.Random(seed)
    pooled = list(group_a) + list(group_b)
    ranks = rank_arr(pooled)
    na = len(group_a)
    obs = abs(sum(ranks[:na]) / na - sum(ranks[na:]) / (len(pooled) - na))
    ge = 0
    for _ in range(n_perm):
        rng.shuffle(ranks)
        da = sum(ranks[:na]) / na
        db = sum(ranks[na:]) / (len(ranks) - na)
        if abs(da - db) >= obs - 1e-12:
            ge += 1
    return (ge + 1) / (n_perm + 1)


def perm_corr_p(xs, ys, fn, n_perm=20000, seed=42):
    """Valoare p bilaterală prin permutarea lui ys (corelație Pearson sau Spearman)."""
    rng = random.Random(seed)
    obs = abs(fn(xs, ys))
    yy = list(ys)
    ge = 0
    for _ in range(n_perm):
        rng.shuffle(yy)
        if abs(fn(xs, yy)) >= obs - 1e-12:
            ge += 1
    return (ge + 1) / (n_perm + 1)


def holm(pvals):
    """Corecție Holm–Bonferroni; primește dict {eticheta: p}, întoarce dict {eticheta: p_ajustat}."""
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    adj, running = {}, 0.0
    for i, (k, pv) in enumerate(items):
        running = max(running, min(1.0, (m - i) * pv))
        adj[k] = running
    return adj


def fmt_p(pv):
    return "<0,0001" if pv < 0.0001 else f"{pv:.4f}".replace(".", ",")


def export_csv(out_path: pathlib.Path):
    fields = [
        "judet",
        "iso_code",
        "efective_dss_22dec",
        "morti_pre22_dec",
        "morti_post22_dec",
        "raniti_post22_dec",
        "morti_cadre_dss",
        "regiune",
        "frontiera_1989",
        "ardere_arhive_ordin_22dec",
        "nod_militar_major",
        "inarmare_civili_buletin",
        "observatii",
    ]
    notes = {
        "Alba": "Faza 1: 2 cadre de militie ucise la Cugir, 21 dec. (OFF-1994, Partea VII, L12-14)",
        "Sibiu": "Faza 1: 4 morti in municipiul Sibiu si 2 la Cisnadie, 21 dec. (OFF-1994, Partea VI, L44)",
        "Timis": "Faza 1: 73 morti la Timisoara si 2 la Lugoj",
        "Cluj": "0 morti post-22 in mun. Cluj-Napoca; 12-13 morti in Turda (armare pe buletin)",
        "Harghita": "In OFF-2019 Harghita+Covasna apar cumulat (2 morti, 8 raniti); alocat 1/1 (testat 2/0 in sensibilitate)",
        "Covasna": "In OFF-2019 Harghita+Covasna apar cumulat (2 morti, 8 raniti); alocat 1/1 (testat 2/0 in sensibilitate)",
        "Bucuresti": "Efectiv teritorial DSS cumulat Mun. Bucuresti + S.A.I. (570); separat 5.966 cadre centrale DSS (Vol. 9 pag. 3-4)",
        "Ilfov": "Efectiv DSS inclus in cifra cumulata Mun. Bucuresti + S.A.I. (570); 71 morti / 102 raniti in OFF-2019",
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(fields)
        for row in PROVINCIAL_40 + CAPITAL_2:
            w.writerow(list(row) + [notes.get(row[0], "")])
    print(f"[OK] Exported {len(PROVINCIAL_40) + len(CAPITAL_2)} rows to {out_path}")


def run_sensitivity_block(label, rows):
    nod = [x[4] for x in rows if x[10] == 1]
    nonod = [x[4] for x in rows if x[10] == 0]
    urss = [x[4] for x in rows if x[8] == "URSS"]
    non_urss = [x[4] for x in rows if x[8] != "URSS"]
    bul = [x[4] for x in rows if x[11] == 1]
    nobul = [x[4] for x in rows if x[11] == 0]
    dss = [x[2] for x in rows]
    pre = [x[3] for x in rows]
    post = [x[4] for x in rows]
    print(f"  [{label}]")
    print(
        f"    Noduri ({len(nod)} jud.): {sum(nod)}/{sum(post)} ({100 * sum(nod) / sum(post):.1f}%), "
        f"p_mean={perm_test_diff(nod, nonod):.4f}, p_rank={mann_whitney_p(nod, nonod):.4f} | "
        f"URSS p_rank={mann_whitney_p(urss, non_urss):.4f} | "
        f"Buletin p_rank={mann_whitney_p(bul, nobul):.4f} | "
        f"r_DSS={pearson(dss, post):.3f} | r_F1F2={pearson(pre, post):.3f}"
    )


def partial_corr(r_xy, r_xz, r_yz):
    return (r_xy - r_xz * r_yz) / math.sqrt((1 - r_xz**2) * (1 - r_yz**2))


def control_populatie_urbana(rows, label, n_perm=20000, seed=42):
    """Asocierea garnizoană–decese după controlul populației urbane (recensământul din 7 ianuarie 1992).

    Permutările statutului de garnizoană se fac în interiorul cvartilelor de populație urbană."""
    path = pathlib.Path(__file__).resolve().parent.parent / "date" / "populatie_urbana_1992.csv"
    with open(path, encoding="utf-8") as f:
        pop = {r["iso_code"]: int(r["populatie_urbana_1992"]) for r in csv.DictReader(f)}
    y, nod, u = [x[4] for x in rows], [x[10] for x in rows], [pop[x[1]] for x in rows]
    n = len(rows)
    ry, ru = rank_arr(y), rank_arr(u)
    r_un = pearson(ru, ry)

    def partial(z):
        return partial_corr(pearson(ry, z), r_un, pearson(z, ru))

    obs = partial(nod)
    order = sorted(range(n), key=lambda i: u[i])
    strata = [[order[i] for i in range(n) if i * 4 // n == k] for k in range(4)]
    rng = random.Random(seed)
    ge = 0
    for _ in range(n_perm):
        z = list(nod)
        for s in strata:
            v = [nod[i] for i in s]
            rng.shuffle(v)
            for i, w in zip(s, v):
                z[i] = w
        if abs(partial(z)) >= abs(obs) - 1e-12:
            ge += 1
    rata = {}
    for k in (1, 0):
        rata[k] = (
            1e5
            * sum(a for a, b in zip(y, nod) if b == k)
            / sum(a for a, b in zip(u, nod) if b == k)
        )
    print(
        f"  [{label}, N={n}] garnizoană–morți rho={pearson(ry, nod):.3f}; populație–morți rho={r_un:.3f}; "
        f"parțială rho={obs:.3f}, p={fmt_p((ge + 1) / (n_perm + 1))}"
    )
    print(
        f"      morți la 100.000 de locuitori din mediul urban: cu garnizoană majoră {rata[1]:.2f}, fără {rata[0]:.2f}; "
        f"garnizoane pe cvartile de populație: {[sum(nod[i] for i in s) for s in strata]}"
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--export-csv",
        type=pathlib.Path,
        default=None,
        help="Exportă setul de date complet pe 42 de județe în format CSV.",
    )
    args = ap.parse_args()
    if args.export_csv:
        export_csv(args.export_csv)

    dss = [x[2] for x in PROVINCIAL_40]
    pre = [x[3] for x in PROVINCIAL_40]
    post = [x[4] for x in PROVINCIAL_40]

    print("=== 1. VERIFICARE TOTALURI NAȚIONALE ===")
    print(
        f"  Provincie (40 jud.): DSS={sum(dss)}, pre-22={sum(pre)}, post-22={sum(post)}, răniți={sum(x[5] for x in PROVINCIAL_40)}"
    )
    print(
        f"  Național (+Buc/Ilfov): DSS_ter={sum(dss) + 570}, pre-22={sum(pre) + 48}, post-22={sum(post) + 480}, răniți={sum(x[5] for x in PROVINCIAL_40) + 1181}"
    )
    print(
        f"  Județe cu 0 morți post-22 dec.: {sum(1 for x in PROVINCIAL_40 if x[4] == 0)}/40 | <=1 mort: {sum(1 for x in PROVINCIAL_40 if x[4] <= 1)}/40"
    )

    print("\n=== 2. TEST MACRO-IPOTEZA 1 (N = 40 PROVINCIE, 20.000 PERMUTĂRI) ===")
    r_dss, rho_dss = pearson(dss, post), spearman(dss, post)
    print(
        f"  Efectiv DSS (cadre teritoriale: ofițeri, maiștri militari și subofițeri, SRI Vol. 9, p. 4; exclude Trupele de Securitate, USLA, Dir. V) vs. Morți post-22: "
        f"Pearson r={r_dss:.3f} (R²={r_dss**2:.3f}, p_perm={fmt_p(perm_corr_p(dss, post, pearson))}), "
        f"Spearman rho={rho_dss:.3f} (p_perm={fmt_p(perm_corr_p(dss, post, spearman))})"
    )

    urss = [x[4] for x in PROVINCIAL_40 if x[8] == "URSS"]
    non_urss = [x[4] for x in PROVINCIAL_40 if x[8] != "URSS"]
    interior = [x[4] for x in PROVINCIAL_40 if x[8] == "INT"]
    print(
        f"  Frontieră URSS ({len(urss)} jud.): total={sum(urss)}, media={sum(urss) / len(urss):.2f} vs. non-URSS {sum(non_urss) / len(non_urss):.2f} (p_mean={perm_test_diff(urss, non_urss):.4f}, p_rank={mann_whitney_p(urss, non_urss):.4f}) | interior {sum(interior) / len(interior):.2f} (30.0x, p_rank={mann_whitney_p(urss, interior):.4f})"
    )

    mold = [x[4] for x in PROVINCIAL_40 if x[7] == "Moldova"]
    non_mold = [x[4] for x in PROVINCIAL_40 if x[7] != "Moldova"]
    print(
        f"  Moldova ({len(mold)} jud.): total={sum(mold)}, media={sum(mold) / len(mold):.2f} vs. rest {sum(non_mold) / len(non_mold):.2f} (15.3x, p_mean={perm_test_diff(mold, non_mold):.4f}, p_rank={mann_whitney_p(mold, non_mold):.4f})"
    )

    burn = [x[4] for x in PROVINCIAL_40 if x[9] == 1]
    noburn = [x[4] for x in PROVINCIAL_40 if x[9] == 0]
    print(
        f"  Ardere arhive 22 dec. ({len(burn)} jud.): total={sum(burn)}, media={sum(burn) / len(burn):.2f} vs. fără {sum(noburn) / len(noburn):.2f} (p_mean={perm_test_diff(burn, noburn):.4f}, p_rank={mann_whitney_p(burn, noburn):.4f})"
    )

    nod = [x[4] for x in PROVINCIAL_40 if x[10] == 1]
    nonod = [x[4] for x in PROVINCIAL_40 if x[10] == 0]
    print(
        f"  Nod militar major ({len(nod)} jud.): total={sum(nod)} ({100 * sum(nod) / sum(post):.1f}%), media={sum(nod) / len(nod):.2f} vs. non-nod {sum(nonod) / len(nonod):.2f} (p_mean={perm_test_diff(nod, nonod):.4f}, p_rank={mann_whitney_p(nod, nonod):.4f})"
    )

    bul = [x[4] for x in PROVINCIAL_40 if x[11] == 1]
    nobul = [x[4] for x in PROVINCIAL_40 if x[11] == 0]
    print(
        f"  Înarmare civili buletin ({len(bul)} jud.): total={sum(bul)}, media={sum(bul) / len(bul):.2f} vs. rest {sum(nobul) / len(nobul):.2f} (p_mean={perm_test_diff(bul, nobul):.4f}, p_rank={mann_whitney_p(bul, nobul):.4f})"
    )

    print("\n=== 3. TEST MACRO-IPOTEZA 3: CELE DOUĂ REVOLUȚII DECUPLATE ===")
    r_f, rho_f = pearson(pre, post), spearman(pre, post)
    z_pre = [x[4] for x in PROVINCIAL_40 if x[3] == 0]
    print(
        f"  Faza 1 vs. Faza 2 (N=40): Pearson r={r_f:.3f} (R²={r_f**2:.3f}, p_perm={fmt_p(perm_corr_p(pre, post, pearson))}), "
        f"Spearman rho={rho_f:.3f} (p_perm={fmt_p(perm_corr_p(pre, post, spearman))})"
    )
    lpre = [math.log1p(v) for v in pre]
    lpost = [math.log1p(v) for v in post]
    print(
        f"  Faza 1 vs. Faza 2 pe scară log(1+x): r={pearson(lpre, lpost):.3f} (p_perm={fmt_p(perm_corr_p(lpre, lpost, pearson))})"
    )
    print(
        "  Interpretare: ordinea (rangurile) județelor e moderat corelată între faze; ceea ce se decuplează este magnitudinea (ex. Timiș 75->19, Cluj 26->12)."
    )
    print(
        f"  Județe cu 0 morți în F1 ({len(z_pre)} jud.): {sum(z_pre)}/{sum(post)} ({100 * sum(z_pre) / sum(post):.1f}%) din morții F2"
    )
    z1, z0 = (
        [x[4] for x in PROVINCIAL_40 if x[3] == 0 and x[10] == 1],
        [x[4] for x in PROVINCIAL_40 if x[3] == 0 and x[10] == 0],
    )
    print(
        f"    dintre care cu garnizoană majoră {len(z1)} jud.: {sum(z1)}; fără {len(z0)} jud.: {sum(z0)}"
    )

    print(
        "\n=== 3b. ANALIZĂ STRATIFICATĂ ÎN INTERIORUL NODURILOR MILITARE (controlul confuziei cu nod_militar_major) ==="
    )
    in_nod = [x for x in PROVINCIAL_40 if x[10] == 1]
    bul_n = [x[4] for x in in_nod if x[11] == 1]
    nobul_n = [x[4] for x in in_nod if x[11] == 0]
    urss_n = [x[4] for x in in_nod if x[8] == "URSS"]
    nurss_n = [x[4] for x in in_nod if x[8] != "URSS"]
    dss_n = [x[2] for x in in_nod]
    post_n = [x[4] for x in in_nod]
    p_bul_n = mann_whitney_p(bul_n, nobul_n)
    print(
        f"  Distribuire de arme către civili în noduri ({len(bul_n)} vs {len(nobul_n)}): media {sum(bul_n) / len(bul_n):.2f} vs {sum(nobul_n) / len(nobul_n):.2f}, "
        f"p_mean={fmt_p(perm_test_diff(bul_n, nobul_n))}, p_rank={fmt_p(p_bul_n)}"
    )
    print(
        f"  Frontieră URSS în noduri ({len(urss_n)} vs {len(nurss_n)}): p_rank={fmt_p(mann_whitney_p(urss_n, nurss_n))} (N=1 -> neinformativ)"
    )
    print(
        f"  Frontieră URSS: {sum(1 for x in PROVINCIAL_40 if x[8] == 'URSS' and x[10] == 0)}/{sum(1 for x in PROVINCIAL_40 if x[8] == 'URSS')} județe fără nod militar major -> efect confundat"
    )
    print(
        f"  Efectiv DSS vs. morți în noduri (N={len(in_nod)}): Pearson r={pearson(dss_n, post_n):.3f}, Spearman rho={spearman(dss_n, post_n):.3f}"
    )
    pre_n = [x[3] for x in in_nod]
    print(
        f"  F1 vs. F2 în noduri (N={len(in_nod)}): Spearman rho={spearman(pre_n, post_n):.3f}, p_perm={fmt_p(perm_corr_p(pre_n, post_n, spearman))}"
    )
    sib = [tuple(x[:11] + (1,)) if x[0] == "Sibiu" else x for x in PROVINCIAL_40]
    bul_s = [x[4] for x in sib if x[11] == 1]
    nobul_s = [x[4] for x in sib if x[11] == 0]
    print(
        f"  Sensibilitate: Sibiu recodificat distribuire=1 (armare parțială documentată), N=40: p_rank={fmt_p(mann_whitney_p(bul_s, nobul_s))}"
    )
    bul_sn = [x[4] for x in sib if x[10] == 1 and x[11] == 1]
    nobul_sn = [x[4] for x in sib if x[10] == 1 and x[11] == 0]
    print(
        f"  Sensibilitate: aceeași recodificare, numai între garnizoanele majore (N={len(bul_sn) + len(nobul_sn)}): p_rank={fmt_p(mann_whitney_p(bul_sn, nobul_sn))}"
    )

    # Variabila consemnează distribuirea atestată de surse; 0 înseamnă „neconsemnată”, nu „absentă”.
    # Județele cu secțiuni dedicate unor localități în Raportul Senatului (Părțile III, V–VII):
    SECTIUNI_RAPORT = {
        "Alba",
        "Arad",
        "Braila",
        "Brasov",
        "Buzau",
        "Caras-Severin",
        "Cluj",
        "Constanta",
        "Dambovita",
        "Dolj",
        "Hunedoara",
        "Mures",
        "Sibiu",
        "Timis",
    }
    doc = [x for x in PROVINCIAL_40 if x[0] in SECTIUNI_RAPORT]
    assert len(doc) == len(SECTIUNI_RAPORT)
    b1, b0 = [x[4] for x in doc if x[11] == 1], [x[4] for x in doc if x[11] == 0]
    print(
        f"  Numai județele cu secțiuni dedicate în Raportul Senatului (N={len(doc)}; minimum {min(b1 + b0)} morți): {len(b1)} vs {len(b0)}, "
        f"media {sum(b1) / len(b1):.2f} vs {sum(b0) / len(b0):.2f}, p_rank={fmt_p(mann_whitney_p(b1, b0))}; celelalte {40 - len(doc)}: maximum "
        f"{max(x[4] for x in PROVINCIAL_40 if x[0] not in SECTIUNI_RAPORT)} morți"
    )
    for lbl, plus in (("Timiș", {"Timis"}), ("Timiș și Sibiu", {"Timis", "Sibiu"})):
        rec = [(x[4], x[11] == 1 or x[0] in plus, x[10] == 1) for x in PROVINCIAL_40]
        a1, a0 = [v for v, b, _ in rec if b], [v for v, b, _ in rec if not b]
        n1, n0 = [v for v, b, g in rec if b and g], [v for v, b, g in rec if not b and g]
        print(
            f"  Sensibilitate: {lbl} cu distribuire=1: N=40 {sum(a1) / len(a1):.2f} vs {sum(a0) / len(a0):.2f}, p_rank={fmt_p(mann_whitney_p(a1, a0))} | "
            f"în noduri {sum(n1) / len(n1):.2f} vs {sum(n0) / len(n0):.2f}, p_rank={fmt_p(mann_whitney_p(n1, n0))}"
        )
    out_nod = [x for x in PROVINCIAL_40 if x[10] == 0]
    d0, m0 = [x[2] for x in out_nod], [x[4] for x in out_nod]
    print(
        f"  Efectiv DSS vs. morți în afara nodurilor (N={len(out_nod)}): Spearman rho={spearman(d0, m0):.3f} (p_perm={fmt_p(perm_corr_p(d0, m0, spearman))})"
    )
    ponderi, ps = [], []
    for g in in_nod:
        a = [x[4] for x in PROVINCIAL_40 if x[10] == 1 and x[0] != g[0]]
        b = [x[4] for x in PROVINCIAL_40 if x[10] == 0 or x[0] == g[0]]
        ponderi.append(100 * sum(a) / sum(post))
        ps.append(mann_whitney_p(a, b))
    print(
        f"  Fiecare garnizoană recodificată, pe rând, drept 0: pondere {min(ponderi):.1f}–{max(ponderi):.1f}%, p_rank maxim={fmt_p(max(ps))}"
    )

    print(
        "\n=== 3c. TESTE PRIMARE CU CORECȚIE HOLM–BONFERRONI (o singură statistică pe ipoteză, testul pe ranguri) ==="
    )
    prim = {
        "Noduri militare (p_rank)": mann_whitney_p(nod, nonod),
        "Distribuire arme civili, N=40 (p_rank)": mann_whitney_p(bul, nobul),
        "Distribuire arme civili, în noduri (p_rank)": p_bul_n,
        "Frontieră URSS (p_rank)": mann_whitney_p(urss, non_urss),
        "Ardere arhive (p_rank)": mann_whitney_p(burn, noburn),
        "DSS vs. morți (Spearman, p_perm)": perm_corr_p(dss, post, spearman),
        "F1 vs. F2 (Spearman, p_perm)": perm_corr_p(pre, post, spearman),
    }
    adj = holm(prim)
    for k, pv in prim.items():
        verdict = (
            "robust"
            if adj[k] < 0.01
            else ("explorator" if adj[k] < 0.05 else "nesemnificativ după corecție")
        )
        print(f"  {k:45s} p={fmt_p(pv):>8s} | p_Holm={fmt_p(adj[k]):>8s} | {verdict}")

    print("\n=== 4. DISPROPORȚIA REGIONALĂ PER 100 CADRE DSS ===")
    for reg in ("Moldova", "Banat-Cris", "Muntenia-OD", "Transilvania"):
        sub = [x for x in PROVINCIAL_40 if x[7] == reg]
        sd, sp = sum(x[2] for x in sub), sum(x[4] for x in sub)
        print(
            f"  {reg:15s} ({len(sub):2d} jud.): DSS={sd:4d}, post-22={sp:3d}, morți/100_DSS={100 * sp / sd:5.2f}"
        )

    print("\n=== 5. TESTE DE ROBUSTEȚE ȘI SENSIBILITATE (5 SPECIFICAȚII ALTERNATIVE) ===")
    run_sensitivity_block(
        "Sens. 1: Galați recodificat nod_militar=1",
        [tuple(x[:10] + (1,) + x[11:]) if x[0] == "Galati" else x for x in PROVINCIAL_40],
    )
    run_sensitivity_block(
        "Sens. 2: Galați+Alba+Tulcea+Suceava nod=1",
        [
            tuple(x[:10] + (1,) + x[11:]) if x[0] in ("Galati", "Alba", "Tulcea", "Suceava") else x
            for x in PROVINCIAL_40
        ],
    )
    run_sensitivity_block(
        "Sens. 3: Exclus outlier Sibiu (N=39)", [x for x in PROVINCIAL_40 if x[0] != "Sibiu"]
    )
    run_sensitivity_block(
        "Sens. 4: Excluși Sibiu și Brașov (N=38)",
        [x for x in PROVINCIAL_40 if x[0] not in ("Sibiu", "Brasov")],
    )
    run_sensitivity_block(
        "Sens. 5: Harghita=2, Covasna=0",
        [
            tuple(x[:4] + (2,) + x[5:])
            if x[0] == "Harghita"
            else (tuple(x[:4] + (0,) + x[5:]) if x[0] == "Covasna" else x)
            for x in PROVINCIAL_40
        ],
    )

    print("\n=== 6. CONTROL N = 41: CAPITALA (BUCUREȘTI + ILFOV) CA O SINGURĂ UNITATE ===")
    # Capitala: F1 = 48, F2 = 409 + 71 = 480. Efectiv DSS: (a) 570 teritoriale + 5.966 centrale = 6.536 (aparatul DSS
    # prezent în București); (b) doar 570 teritoriale (comparabil strict cu județele). Ambele variante sunt raportate.
    for lbl, cap_dss in (
        ("DSS Capitală = 6.536 (teritorial + central)", 6536),
        ("DSS Capitală = 570 (doar teritorial)", 570),
    ):
        cap = ("Capitala", "RO-B+IF", cap_dss, 48, 480, 1181, 10, "Capitala", "INT", 0, 1, 1)
        rows = PROVINCIAL_40 + [cap]
        d41, pre41, post41 = [x[2] for x in rows], [x[3] for x in rows], [x[4] for x in rows]
        r41 = pearson(d41, post41)
        print(
            f"  [{lbl}] DSS vs. morți: Pearson r={r41:.3f} (R²={r41**2:.3f}), Spearman rho={spearman(d41, post41):.3f}"
        )
    rows = PROVINCIAL_40 + [
        ("Capitala", "RO-B+IF", 6536, 48, 480, 1181, 10, "Capitala", "INT", 0, 1, 1)
    ]
    pre41, post41 = [x[3] for x in rows], [x[4] for x in rows]
    rf41 = pearson(pre41, post41)
    print(
        f"  F1 vs. F2: Pearson r={rf41:.3f} (R²={rf41**2:.3f}), Spearman rho={spearman(pre41, post41):.3f}"
    )
    nod41 = [x[4] for x in rows if x[10] == 1]
    nonod41 = [x[4] for x in rows if x[10] == 0]
    bul41 = [x[4] for x in rows if x[11] == 1]
    nobul41 = [x[4] for x in rows if x[11] == 0]
    urss41 = [x[4] for x in rows if x[8] == "URSS"]
    nurss41 = [x[4] for x in rows if x[8] != "URSS"]
    print(
        f"  Noduri militare: {sum(nod41)}/{sum(post41)} ({100 * sum(nod41) / sum(post41):.1f}%), p_rank={fmt_p(mann_whitney_p(nod41, nonod41))}"
    )
    print(
        f"  Distribuire arme civili: p_rank={fmt_p(mann_whitney_p(bul41, nobul41))} | Frontieră URSS: p_rank={fmt_p(mann_whitney_p(urss41, nurss41))}"
    )
    print(
        "  Interpretare: Pearson pe N=41 e dominat de un singur punct (pârghie); testele pe ranguri sunt stabile."
    )

    print(
        "\n=== 7. CONTROL PRIN POPULAȚIA URBANĂ (RECENSĂMÂNTUL DIN 7 IANUARIE 1992; TEST SUPLIMENTAR, ÎN AFARA FAMILIEI HOLM) ==="
    )
    for lbl, excl in (
        ("Provincie", ()),
        ("Fără Sibiu", ("Sibiu",)),
        ("Fără Sibiu și Brașov", ("Sibiu", "Brasov")),
        ("Fără Sibiu, Brașov și Timiș", ("Sibiu", "Brasov", "Timis")),
    ):
        control_populatie_urbana([x for x in PROVINCIAL_40 if x[0] not in excl], lbl)


if __name__ == "__main__":
    main()
