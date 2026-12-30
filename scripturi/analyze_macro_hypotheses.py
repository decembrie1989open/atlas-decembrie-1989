#!/usr/bin/env python3
"""Analiză cantitativă transversală pe cele 41 de județe + Municipiul București (Decembrie 1989).
Working Paper v3.8 — Decembrie 1989 · Open Data (Licență MIT).

Testează statistic 4 macro-ipoteze structurale + 5 teste de robustețe/sensibilitate. Datele
județelor sunt scrise în acest fișier; populația urbană se citește din
date/populatie_urbana_1992.csv. Rezultatele sunt afișate; numai opțiunea --export-csv scrie un
fișier. Testele sunt bilaterale, prin permutare (20.000 de repetări, seed = 42).

Sursele datelor verificate:
  - Morți și răniți post-22 dec. pe județe: Rechizitoriul Parchetului Militar 2019
    (L2557–L2570, 853 morți / 2.157 răniți)
  - Morți pre-22 dec. pe județe: Raportul Comisiei Senatoriale 1994 (Părțile III–VII & Opinii
    separate, 162–163 morți; notă: OFF-2019 raportează 153 morți pre-22 la nivel agregat,
    diferență documentată metodologic)
  - Efective teritoriale DSS la 22.12.1989: Fondul SRI 11408, Vol. 9 pag. 4 (total 5.438 cadre,
    verificat vizual)
  - Victime cadre DSS: Fondul SRI 11408, Vol. 9 pag. 5 (16 decedați, 9 răniți)
  - Harta arderii la ordin a arhivelor DSS (22 dec.): toate cele 13 volume SRI Fond 11408
    (Vol. 2, 3, 13)
  - Definiția operațională `nod_militar_major = 1` (18 jud. prov.): județe cu sediu de comandament
    de Armată, Divizie, Marină Militară, Bază Aeriană majoră, Școală militară de ofițeri sau mare
    garnizoană MApN cu blindate/rachete AA. Secțiunea 5 rulează teste de sensibilitate recodificând
    Galați, Alba, Tulcea și Suceava și excluzând outlierii Sibiu/Brașov.

Rulare:
    python3 scripturi/analyze_macro_hypotheses.py
    python3 scripturi/analyze_macro_hypotheses.py --export-csv dataset_42_judete_1989.csv
"""

import argparse
import csv
import math
import pathlib
import random
from collections import namedtuple

RADACINA = pathlib.Path(__file__).resolve().parent.parent

REPETARI = 20000
SEED = 42
EROARE_ROTUNJIRE = 1e-12  # două diferențe egale pot diferi la ultima zecimală calculată

PRAG_ROBUST = 0.01
PRAG_EXPLORATOR = 0.05


# Datele județelor

COLOANE = (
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
)
Judet = namedtuple("Judet", COLOANE)  # coloanele sunt explicate în date/DICTIONAR.md

# Notă: Harghita + Covasna apar cumulat în OFF-2019 (2 morți, 8 răniți) -> alocare 1/1 în baza de
# calcul (testată 2/0 în Sens. 5).
PROVINCIE = [
    Judet("Alba", "RO-AB", 97, 2, 11, 22, 0, "Transilvania", "INT", 0, 0, 0),
    Judet("Arad", "RO-AR", 133, 0, 19, 35, 0, "Banat-Cris", "HU", 1, 1, 1),
    Judet("Arges", "RO-AG", 147, 0, 1, 6, 0, "Muntenia-OD", "INT", 1, 0, 0),
    Judet("Bacau", "RO-BC", 159, 0, 0, 1, 0, "Moldova", "INT", 0, 1, 0),
    Judet("Bihor", "RO-BH", 173, 0, 1, 2, 0, "Banat-Cris", "HU", 0, 1, 0),
    Judet("Bistrita-Nasaud", "RO-BN", 73, 0, 0, 0, 0, "Transilvania", "INT", 0, 0, 0),
    Judet("Botosani", "RO-BT", 79, 0, 0, 0, 0, "Moldova", "URSS", 0, 0, 0),
    Judet("Brasov", "RO-BV", 194, 0, 68, 147, 2, "Transilvania", "INT", 0, 1, 1),
    Judet("Braila", "RO-BR", 95, 0, 35, 81, 0, "Muntenia-OD", "INT", 0, 1, 1),
    Judet("Buzau", "RO-BZ", 86, 0, 26, 57, 0, "Muntenia-OD", "INT", 0, 1, 0),
    Judet("Caras-Severin", "RO-CS", 130, 1, 16, 49, 0, "Banat-Cris", "YU", 0, 1, 0),
    Judet("Calarasi", "RO-CL", 72, 0, 0, 0, 0, "Muntenia-OD", "BG", 0, 0, 0),
    # Cluj: 0 Cluj-Napoca, 12-13 Turda
    Judet("Cluj", "RO-CJ", 236, 26, 12, 35, 0, "Transilvania", "INT", 0, 1, 1),
    Judet("Constanta", "RO-CT", 272, 0, 18, 69, 0, "Muntenia-OD", "BG", 0, 1, 0),
    Judet("Covasna", "RO-CV", 72, 0, 1, 4, 0, "Transilvania", "INT", 0, 0, 0),
    Judet("Dambovita", "RO-DB", 88, 0, 10, 30, 0, "Muntenia-OD", "INT", 0, 1, 0),
    Judet("Dolj", "RO-DJ", 168, 0, 22, 62, 0, "Muntenia-OD", "BG", 0, 1, 0),
    Judet("Galati", "RO-GL", 147, 0, 2, 2, 0, "Moldova", "URSS", 0, 0, 0),
    Judet("Giurgiu", "RO-GR", 59, 0, 3, 6, 0, "Muntenia-OD", "BG", 1, 0, 0),
    Judet("Gorj", "RO-GJ", 83, 0, 0, 0, 0, "Muntenia-OD", "INT", 0, 0, 0),
    Judet("Harghita", "RO-HR", 85, 0, 1, 4, 1, "Transilvania", "INT", 1, 0, 0),
    Judet("Hunedoara", "RO-HD", 165, 0, 7, 15, 0, "Transilvania", "INT", 1, 1, 0),
    Judet("Ialomita", "RO-IL", 64, 0, 6, 18, 1, "Muntenia-OD", "INT", 1, 0, 0),
    Judet("Iasi", "RO-IS", 162, 0, 1, 1, 0, "Moldova", "URSS", 0, 1, 0),
    Judet("Maramures", "RO-MM", 120, 0, 0, 0, 0, "Transilvania", "URSS", 0, 0, 0),
    Judet("Mehedinti", "RO-MH", 97, 0, 1, 0, 0, "Muntenia-OD", "YU", 1, 0, 0),
    Judet("Mures", "RO-MS", 146, 6, 4, 3, 0, "Transilvania", "INT", 0, 1, 0),
    Judet("Neamt", "RO-NT", 93, 0, 0, 2, 0, "Moldova", "INT", 0, 0, 0),
    Judet("Olt", "RO-OT", 79, 0, 0, 0, 0, "Muntenia-OD", "BG", 0, 0, 0),
    Judet("Prahova", "RO-PH", 190, 0, 0, 1, 0, "Muntenia-OD", "INT", 0, 1, 0),
    Judet("Satu Mare", "RO-SM", 107, 0, 0, 0, 0, "Banat-Cris", "HU", 0, 0, 0),
    Judet("Salaj", "RO-SJ", 63, 0, 0, 0, 0, "Transilvania", "INT", 1, 0, 0),
    Judet("Sibiu", "RO-SB", 143, 6, 86, 241, 2, "Transilvania", "INT", 0, 1, 0),
    Judet("Suceava", "RO-SV", 145, 0, 0, 0, 0, "Moldova", "URSS", 0, 0, 0),
    Judet("Teleorman", "RO-TR", 85, 0, 0, 0, 0, "Muntenia-OD", "BG", 0, 0, 0),
    Judet("Timis", "RO-TM", 250, 75, 19, 79, 0, "Banat-Cris", "YU", 0, 1, 0),
    Judet("Tulcea", "RO-TL", 78, 0, 0, 0, 0, "Muntenia-OD", "URSS", 0, 0, 0),
    Judet("Vaslui", "RO-VS", 80, 0, 0, 0, 0, "Moldova", "URSS", 0, 0, 0),
    Judet("Valcea", "RO-VL", 84, 0, 0, 2, 0, "Muntenia-OD", "INT", 0, 0, 0),
    Judet("Vrancea", "RO-VN", 69, 0, 3, 2, 0, "Moldova", "INT", 0, 1, 0),
]

# În SRI Vol. 9 pag. 4, Securitatea Mun. București + S.A.I. (Ilfov) apar cumulat (570 cadre
# teritoriale; separat 5.966 centrale).
BUCURESTI_SI_ILFOV = [
    Judet("Bucuresti", "RO-B", 570, 48, 409, 1079, 10, "Capitala", "INT", 0, 1, 1),
    Judet("Ilfov", "RO-IF", 0, 0, 71, 102, 0, "Capitala", "INT", 0, 1, 1),
]

# Capitala ca o singură unitate: F1 = 48, F2 = 409 + 71 = 480. Efectiv DSS: (a) 570 teritoriale +
# 5.966 centrale = 6.536 (aparatul DSS prezent în București); (b) doar 570 teritoriale (comparabil
# strict cu județele). Ambele variante sunt raportate.
CAPITALA = Judet("Capitala", "RO-B+IF", 570, 48, 480, 1181, 10, "Capitala", "INT", 0, 1, 1)
CADRE_CAPITALA_CU_CENTRALA = 6536

# Variabila „inarmare_civili_buletin” consemnează distribuirea atestată de surse; 0 înseamnă
# „neconsemnată”, nu „absentă”. Județele cu secțiuni dedicate unor localități în Raportul Senatului
# (Părțile III, V–VII):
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

OBSERVATII = {
    "Alba": "Faza 1: 2 cadre de militie ucise la Cugir, 21 dec. (OFF-1994, Partea VII, L12-14)",
    "Sibiu": (
        "Faza 1: 4 morti in municipiul Sibiu si 2 la Cisnadie, 21 dec. (OFF-1994, Partea VI, L44)"
    ),
    "Timis": "Faza 1: 73 morti la Timisoara si 2 la Lugoj",
    "Cluj": "0 morti post-22 in mun. Cluj-Napoca; 12-13 morti in Turda (armare pe buletin)",
    "Harghita": (
        "In OFF-2019 Harghita+Covasna apar cumulat (2 morti, 8 raniti); "
        "alocat 1/1 (testat 2/0 in sensibilitate)"
    ),
    "Covasna": (
        "In OFF-2019 Harghita+Covasna apar cumulat (2 morti, 8 raniti); "
        "alocat 1/1 (testat 2/0 in sensibilitate)"
    ),
    "Bucuresti": (
        "Efectiv teritorial DSS cumulat Mun. Bucuresti + S.A.I. (570); "
        "separat 5.966 cadre centrale DSS (Vol. 9 pag. 3-4)"
    ),
    "Ilfov": (
        "Efectiv DSS inclus in cifra cumulata Mun. Bucuresti + S.A.I. (570); "
        "71 morti / 102 raniti in OFF-2019"
    ),
}


# Funcțiile statistice


def media(valori):
    return sum(valori) / len(valori)


def pearson(x, y):
    """Corelația liniară; zero dacă una dintre serii este constantă."""
    media_x, media_y = media(x), media(y)
    covariatie = sum((a - media_x) * (b - media_y) for a, b in zip(x, y))
    variatie_x = sum((a - media_x) ** 2 for a in x)
    variatie_y = sum((b - media_y) ** 2 for b in y)
    numitor = math.sqrt(variatie_x * variatie_y)
    return covariatie / numitor if numitor else 0.0


def ranguri(valori):
    """Rangurile valorilor, de la 1; valorile egale primesc media rangurilor lor."""
    ordine = sorted(range(len(valori)), key=lambda i: valori[i])
    rezultat = [0.0] * len(valori)
    inceput = 0
    while inceput < len(ordine):
        sfarsit = inceput
        while sfarsit + 1 < len(ordine) and valori[ordine[sfarsit + 1]] == valori[ordine[inceput]]:
            sfarsit += 1
        for k in range(inceput, sfarsit + 1):
            rezultat[ordine[k]] = (inceput + sfarsit) / 2.0 + 1.0
        inceput = sfarsit + 1
    return rezultat


def spearman(x, y):
    """Corelația de rang."""
    return pearson(ranguri(x), ranguri(y))


def corelatie_partiala(r_xy, r_xz, r_yz):
    """Corelația dintre x și y, fără partea explicată de variabila de control z."""
    return (r_xy - r_xz * r_yz) / math.sqrt((1 - r_xz**2) * (1 - r_yz**2))


def p_medii(grupa_a, grupa_b):
    """Valoarea p bilaterală a diferenței dintre medii, prin redistribuirea valorilor."""
    generator = random.Random(SEED)
    observat = abs(media(grupa_a) - media(grupa_b))
    toate = [*grupa_a, *grupa_b]
    n = len(grupa_a)
    cel_putin_la_fel = 0
    for _ in range(REPETARI):
        generator.shuffle(toate)
        diferenta = abs(media(toate[:n]) - media(toate[n:]))
        cel_putin_la_fel += diferenta >= observat - EROARE_ROTUNJIRE
    return (cel_putin_la_fel + 1) / (REPETARI + 1)


def p_ranguri(grupa_a, grupa_b):
    """Același test, aplicat rangurilor: un bilanț excepțional nu mai poate decide rezultatul."""
    toate = ranguri([*grupa_a, *grupa_b])
    n = len(grupa_a)
    return p_medii(toate[:n], toate[n:])


def p_corelatie(x, y, masura):
    """Valoarea p bilaterală a unei corelații (Pearson sau Spearman), prin permutarea lui y."""
    generator = random.Random(SEED)
    observat = abs(masura(x, y))
    amestecat = list(y)
    cel_putin_la_fel = 0
    for _ in range(REPETARI):
        generator.shuffle(amestecat)
        cel_putin_la_fel += abs(masura(x, amestecat)) >= observat - EROARE_ROTUNJIRE
    return (cel_putin_la_fel + 1) / (REPETARI + 1)


def holm(valori_p):
    """Corecția Holm–Bonferroni: primește {test: p}, întoarce {test: p corectat}."""
    ordine = sorted(valori_p, key=valori_p.get)
    corectate = {}
    maxim = 0.0
    for i, test in enumerate(ordine):
        maxim = max(maxim, min(1.0, (len(ordine) - i) * valori_p[test]))
        corectate[test] = maxim
    return corectate


# Coloanele și grupele de județe


def cadre(judete):
    return [j.efective_dss_22dec for j in judete]


def morti_faza_1(judete):
    return [j.morti_pre22_dec for j in judete]


def morti(judete):
    """Morții din faza a doua, de după 22 decembrie: variabila explicată a tuturor testelor."""
    return [j.morti_post22_dec for j in judete]


def raniti(judete):
    return [j.raniti_post22_dec for j in judete]


def are_garnizoana(judet):
    return judet.nod_militar_major == 1


def are_arme_distribuite(judet):
    return judet.inarmare_civili_buletin == 1


def are_arhive_arse(judet):
    return judet.ardere_arhive_ordin_22dec == 1


def are_frontiera_urss(judet):
    return judet.frontiera_1989 == "URSS"


def este_in_moldova(judet):
    return judet.regiune == "Moldova"


def cu_garnizoana(judete):
    return [j for j in judete if are_garnizoana(j)]


def fara_garnizoana(judete):
    return [j for j in judete if not are_garnizoana(j)]


def morti_pe_grupe(judete, conditie):
    """Morții din județele care îndeplinesc condiția și morții din celelalte."""
    grupa = [j for j in judete if conditie(j)]
    restul = [j for j in judete if not conditie(j)]
    return morti(grupa), morti(restul)


def recodifica(judete, nume, **valori):
    """Aceleași județe, în aceeași ordine, cu alte valori pentru cele numite."""
    return [j._replace(**valori) if j.judet in nume else j for j in judete]


def fara(judete, nume):
    return [j for j in judete if j.judet not in nume]


# Afișarea


def text_p(p):
    return "<0,0001" if p < 0.0001 else f"{p:.4f}".replace(".", ",")


def procent(parte, intreg):
    return 100 * parte / intreg


def text_medii(grupe):
    """Mediile celor două grupe, una lângă alta."""
    grupa, restul = grupe
    return f"{media(grupa):.2f} vs {media(restul):.2f}"


def text_teste(grupe):
    """Valorile p ale celor două teste: pe medii și pe ranguri."""
    return f"p_mean={p_medii(*grupe):.4f}, p_rank={p_ranguri(*grupe):.4f}"


def text_corelatii(x, y):
    """Corelațiile Pearson și Spearman, fiecare cu valoarea p."""
    r, rho = pearson(x, y), spearman(x, y)
    return (
        f"Pearson r={r:.3f} (R²={r**2:.3f}, p_perm={text_p(p_corelatie(x, y, pearson))}), "
        f"Spearman rho={rho:.3f} (p_perm={text_p(p_corelatie(x, y, spearman))})"
    )


def text_corelatii_fara_p(x, y):
    r = pearson(x, y)
    return f"Pearson r={r:.3f} (R²={r**2:.3f}), Spearman rho={spearman(x, y):.3f}"


# 1. Totalurile


def totaluri_nationale():
    """Totalurile pe provincie și pe țară, pentru confruntarea cu sursele."""
    print("=== 1. VERIFICARE TOTALURI NAȚIONALE ===")
    for nume, judete in (
        ("Provincie (40 jud.): DSS", PROVINCIE),
        ("Național (+Buc/Ilfov): DSS_ter", [*PROVINCIE, CAPITALA]),
    ):
        print(
            f"  {nume}={sum(cadre(judete))}, pre-22={sum(morti_faza_1(judete))}, "
            f"post-22={sum(morti(judete))}, răniți={sum(raniti(judete))}"
        )
    fara_morti = sum(numar == 0 for numar in morti(PROVINCIE))
    cel_mult_unul = sum(numar <= 1 for numar in morti(PROVINCIE))
    print(f"  Județe cu 0 morți post-22 dec.: {fara_morti}/40 | <=1 mort: {cel_mult_unul}/40")


# 2. Asocierea morților de după 22 decembrie cu fiecare factor


def asocieri_in_provincie():
    """Compară morții din județele care au o caracteristică cu morții din celelalte."""
    print("\n=== 2. TEST MACRO-IPOTEZA 1 (N = 40 PROVINCIE, 20.000 PERMUTĂRI) ===")
    print(
        "  Efectiv DSS (cadre teritoriale: ofițeri, maiștri militari și subofițeri, "
        "SRI Vol. 9, p. 4; exclude Trupele de Securitate, USLA, Dir. V) vs. Morți post-22: "
        f"{text_corelatii(cadre(PROVINCIE), morti(PROVINCIE))}"
    )

    urss, restul = morti_pe_grupe(PROVINCIE, are_frontiera_urss)
    interior = morti([j for j in PROVINCIE if j.frontiera_1989 == "INT"])
    print(
        f"  Frontieră URSS ({len(urss)} jud.): total={sum(urss)}, media={media(urss):.2f} "
        f"vs. non-URSS {media(restul):.2f} ({text_teste((urss, restul))}) | "
        f"interior {media(interior):.2f} (30.0x, p_rank={p_ranguri(urss, interior):.4f})"
    )

    moldova, restul = morti_pe_grupe(PROVINCIE, este_in_moldova)
    print(
        f"  Moldova ({len(moldova)} jud.): total={sum(moldova)}, media={media(moldova):.2f} "
        f"vs. rest {media(restul):.2f} (15.3x, {text_teste((moldova, restul))})"
    )

    arse, restul = morti_pe_grupe(PROVINCIE, are_arhive_arse)
    print(
        f"  Ardere arhive 22 dec. ({len(arse)} jud.): total={sum(arse)}, media={media(arse):.2f} "
        f"vs. fără {media(restul):.2f} ({text_teste((arse, restul))})"
    )

    garnizoane, restul = morti_pe_grupe(PROVINCIE, are_garnizoana)
    pondere = procent(sum(garnizoane), sum(morti(PROVINCIE)))
    print(
        f"  Nod militar major ({len(garnizoane)} jud.): total={sum(garnizoane)} ({pondere:.1f}%), "
        f"media={media(garnizoane):.2f} vs. non-nod {media(restul):.2f} "
        f"({text_teste((garnizoane, restul))})"
    )

    arme, restul = morti_pe_grupe(PROVINCIE, are_arme_distribuite)
    print(
        f"  Înarmare civili buletin ({len(arme)} jud.): total={sum(arme)}, "
        f"media={media(arme):.2f} vs. rest {media(restul):.2f} ({text_teste((arme, restul))})"
    )


# 3. Relația dintre cele două faze


def cele_doua_faze():
    """Compară morții de dinainte de 22 decembrie cu cei de după, pe județe."""
    print("\n=== 3. TEST MACRO-IPOTEZA 3: CELE DOUĂ REVOLUȚII DECUPLATE ===")
    faza_1, faza_2 = morti_faza_1(PROVINCIE), morti(PROVINCIE)
    print(f"  Faza 1 vs. Faza 2 (N=40): {text_corelatii(faza_1, faza_2)}")
    log_1 = [math.log1p(numar) for numar in faza_1]
    log_2 = [math.log1p(numar) for numar in faza_2]
    print(
        f"  Faza 1 vs. Faza 2 pe scară log(1+x): r={pearson(log_1, log_2):.3f} "
        f"(p_perm={text_p(p_corelatie(log_1, log_2, pearson))})"
    )
    print(
        "  Interpretare: ordinea (rangurile) județelor e moderat corelată între faze; "
        "ceea ce se decuplează este magnitudinea (ex. Timiș 75->19, Cluj 26->12)."
    )
    fara_faza_1 = [j for j in PROVINCIE if j.morti_pre22_dec == 0]
    total = sum(morti(fara_faza_1))
    print(
        f"  Județe cu 0 morți în F1 ({len(fara_faza_1)} jud.): {total}/{sum(faza_2)} "
        f"({procent(total, sum(faza_2)):.1f}%) din morții F2"
    )
    cu, restul = morti_pe_grupe(fara_faza_1, are_garnizoana)
    print(
        f"    dintre care cu garnizoană majoră {len(cu)} jud.: {sum(cu)}; "
        f"fără {len(restul)} jud.: {sum(restul)}"
    )


# 3b. Aceleași asocieri, numai între județele cu garnizoane


def in_interiorul_garnizoanelor():
    """Verifică dacă o asociere se regăsește și când garnizoana nu mai diferă de la caz la caz."""
    print(
        "\n=== 3b. ANALIZĂ STRATIFICATĂ ÎN INTERIORUL NODURILOR MILITARE "
        "(controlul confuziei cu nod_militar_major) ==="
    )
    noduri = cu_garnizoana(PROVINCIE)
    arme = morti_pe_grupe(noduri, are_arme_distribuite)
    print(
        f"  Distribuire de arme către civili în noduri ({len(arme[0])} vs {len(arme[1])}): "
        f"media {text_medii(arme)}, "
        f"p_mean={text_p(p_medii(*arme))}, p_rank={text_p(p_ranguri(*arme))}"
    )
    urss = morti_pe_grupe(noduri, are_frontiera_urss)
    print(
        f"  Frontieră URSS în noduri ({len(urss[0])} vs {len(urss[1])}): "
        f"p_rank={text_p(p_ranguri(*urss))} (N=1 -> neinformativ)"
    )
    la_urss = [j for j in PROVINCIE if are_frontiera_urss(j)]
    print(
        f"  Frontieră URSS: {len(fara_garnizoana(la_urss))}/{len(la_urss)} județe "
        "fără nod militar major -> efect confundat"
    )
    print(
        f"  Efectiv DSS vs. morți în noduri (N={len(noduri)}): "
        f"Pearson r={pearson(cadre(noduri), morti(noduri)):.3f}, "
        f"Spearman rho={spearman(cadre(noduri), morti(noduri)):.3f}"
    )
    faza_1, faza_2 = morti_faza_1(noduri), morti(noduri)
    print(
        f"  F1 vs. F2 în noduri (N={len(noduri)}): Spearman rho={spearman(faza_1, faza_2):.3f}, "
        f"p_perm={text_p(p_corelatie(faza_1, faza_2, spearman))}"
    )


def sensibilitatea_armelor():
    """Reface testul armelor cu alte codificări și numai pe județele descrise în Raport."""
    cu_sibiu = recodifica(PROVINCIE, {"Sibiu"}, inarmare_civili_buletin=1)
    toate = morti_pe_grupe(cu_sibiu, are_arme_distribuite)
    print(
        "  Sensibilitate: Sibiu recodificat distribuire=1 (armare parțială documentată), "
        f"N=40: p_rank={text_p(p_ranguri(*toate))}"
    )
    noduri = cu_garnizoana(cu_sibiu)
    in_noduri = morti_pe_grupe(noduri, are_arme_distribuite)
    print(
        "  Sensibilitate: aceeași recodificare, numai între garnizoanele majore "
        f"(N={len(noduri)}): p_rank={text_p(p_ranguri(*in_noduri))}"
    )

    descrise = [j for j in PROVINCIE if j.judet in SECTIUNI_RAPORT]
    celelalte = fara(PROVINCIE, SECTIUNI_RAPORT)
    assert len(descrise) == len(SECTIUNI_RAPORT)
    arme = morti_pe_grupe(descrise, are_arme_distribuite)
    print(
        "  Numai județele cu secțiuni dedicate în Raportul Senatului "
        f"(N={len(descrise)}; minimum {min(morti(descrise))} morți): "
        f"{len(arme[0])} vs {len(arme[1])}, media {text_medii(arme)}, "
        f"p_rank={text_p(p_ranguri(*arme))}; "
        f"celelalte {len(celelalte)}: maximum {max(morti(celelalte))} morți"
    )

    for eticheta, nume in (("Timiș", {"Timis"}), ("Timiș și Sibiu", {"Timis", "Sibiu"})):
        judete = recodifica(PROVINCIE, nume, inarmare_civili_buletin=1)
        toate = morti_pe_grupe(judete, are_arme_distribuite)
        in_noduri = morti_pe_grupe(cu_garnizoana(judete), are_arme_distribuite)
        print(
            f"  Sensibilitate: {eticheta} cu distribuire=1: "
            f"N=40 {text_medii(toate)}, p_rank={text_p(p_ranguri(*toate))} | "
            f"în noduri {text_medii(in_noduri)}, p_rank={text_p(p_ranguri(*in_noduri))}"
        )


def cadre_in_afara_garnizoanelor():
    """Corelația dintre efectivele Securității și morți în județele fără garnizoană majoră."""
    judete = fara_garnizoana(PROVINCIE)
    x, y = cadre(judete), morti(judete)
    print(
        f"  Efectiv DSS vs. morți în afara nodurilor (N={len(judete)}): "
        f"Spearman rho={spearman(x, y):.3f} (p_perm={text_p(p_corelatie(x, y, spearman))})"
    )


def fiecare_garnizoana_recodificata():
    """Verifică dacă asocierea depinde de încadrarea unui singur județ."""
    ponderi, valori_p = [], []
    for judet in cu_garnizoana(PROVINCIE):
        judete = recodifica(PROVINCIE, {judet.judet}, nod_militar_major=0)
        garnizoane, restul = morti_pe_grupe(judete, are_garnizoana)
        ponderi.append(procent(sum(garnizoane), sum(morti(judete))))
        valori_p.append(p_ranguri(garnizoane, restul))
    print(
        "  Fiecare garnizoană recodificată, pe rând, drept 0: "
        f"pondere {min(ponderi):.1f}–{max(ponderi):.1f}%, p_rank maxim={text_p(max(valori_p))}"
    )


# 3c. Cele șapte teste principale


def statut(p_corectat):
    """Numele dat rezultatului unui test principal, după valoarea p corectată."""
    if p_corectat < PRAG_ROBUST:
        return "robust"
    if p_corectat < PRAG_EXPLORATOR:
        return "explorator"
    return "nesemnificativ după corecție"


def teste_principale():
    """Cele șapte teste principale, cu valorile p înainte și după corecția Holm–Bonferroni."""
    print(
        "\n=== 3c. TESTE PRIMARE CU CORECȚIE HOLM–BONFERRONI "
        "(o singură statistică pe ipoteză, testul pe ranguri) ==="
    )

    def p_grupe(conditie, judete=PROVINCIE):
        return p_ranguri(*morti_pe_grupe(judete, conditie))

    faza_2 = morti(PROVINCIE)
    valori_p = {
        "Noduri militare (p_rank)": p_grupe(are_garnizoana),
        "Distribuire arme civili, N=40 (p_rank)": p_grupe(are_arme_distribuite),
        "Distribuire arme civili, în noduri (p_rank)": p_grupe(
            are_arme_distribuite, cu_garnizoana(PROVINCIE)
        ),
        "Frontieră URSS (p_rank)": p_grupe(are_frontiera_urss),
        "Ardere arhive (p_rank)": p_grupe(are_arhive_arse),
        "DSS vs. morți (Spearman, p_perm)": p_corelatie(cadre(PROVINCIE), faza_2, spearman),
        "F1 vs. F2 (Spearman, p_perm)": p_corelatie(morti_faza_1(PROVINCIE), faza_2, spearman),
    }
    corectate = holm(valori_p)
    for test, p in valori_p.items():
        print(
            f"  {test:45s} p={text_p(p):>8s} | p_Holm={text_p(corectate[test]):>8s} | "
            f"{statut(corectate[test])}"
        )


# 4. Morții raportați la efectivele Securității, pe regiuni


def raport_pe_regiuni():
    """Morții de după 22 decembrie la 100 de cadre ale Securității, în fiecare regiune."""
    print("\n=== 4. DISPROPORȚIA REGIONALĂ PER 100 CADRE DSS ===")
    for regiune in ("Moldova", "Banat-Cris", "Muntenia-OD", "Transilvania"):
        judete = [j for j in PROVINCIE if j.regiune == regiune]
        total_cadre, total_morti = sum(cadre(judete)), sum(morti(judete))
        print(
            f"  {regiune:15s} ({len(judete):2d} jud.): DSS={total_cadre:4d}, "
            f"post-22={total_morti:3d}, morți/100_DSS={procent(total_morti, total_cadre):5.2f}"
        )


# 5. Variantele de calcul


def varianta(nume, judete):
    """Reface asocierile principale pe o altă codificare sau pe mai puține județe."""
    garnizoane, restul = morti_pe_grupe(judete, are_garnizoana)
    p_urss = p_ranguri(*morti_pe_grupe(judete, are_frontiera_urss))
    p_arme = p_ranguri(*morti_pe_grupe(judete, are_arme_distribuite))
    total = sum(morti(judete))
    print(f"  [{nume}]")
    print(
        f"    Noduri ({len(garnizoane)} jud.): {sum(garnizoane)}/{total} "
        f"({procent(sum(garnizoane), total):.1f}%), "
        f"{text_teste((garnizoane, restul))} | "
        f"URSS p_rank={p_urss:.4f} | "
        f"Buletin p_rank={p_arme:.4f} | "
        f"r_DSS={pearson(cadre(judete), morti(judete)):.3f} | "
        f"r_F1F2={pearson(morti_faza_1(judete), morti(judete)):.3f}"
    )


def variante():
    """Cele cinci variante: altă codificare ori mai puține județe."""
    print("\n=== 5. TESTE DE ROBUSTEȚE ȘI SENSIBILITATE (5 SPECIFICAȚII ALTERNATIVE) ===")
    varianta(
        "Sens. 1: Galați recodificat nod_militar=1",
        recodifica(PROVINCIE, {"Galati"}, nod_militar_major=1),
    )
    varianta(
        "Sens. 2: Galați+Alba+Tulcea+Suceava nod=1",
        recodifica(PROVINCIE, {"Galati", "Alba", "Tulcea", "Suceava"}, nod_militar_major=1),
    )
    varianta("Sens. 3: Exclus outlier Sibiu (N=39)", fara(PROVINCIE, {"Sibiu"}))
    varianta("Sens. 4: Excluși Sibiu și Brașov (N=38)", fara(PROVINCIE, {"Sibiu", "Brasov"}))
    harghita_2 = recodifica(PROVINCIE, {"Harghita"}, morti_post22_dec=2)
    varianta(
        "Sens. 5: Harghita=2, Covasna=0",
        recodifica(harghita_2, {"Covasna"}, morti_post22_dec=0),
    )


# 6. Includerea Capitalei


def cu_capitala():
    """Reface testele cu Bucureștiul și Ilfovul adăugate drept a 41-a unitate."""
    print("\n=== 6. CONTROL N = 41: CAPITALA (BUCUREȘTI + ILFOV) CA O SINGURĂ UNITATE ===")
    for eticheta, efectiv in (
        ("DSS Capitală = 6.536 (teritorial + central)", CADRE_CAPITALA_CU_CENTRALA),
        ("DSS Capitală = 570 (doar teritorial)", CAPITALA.efective_dss_22dec),
    ):
        judete = [*PROVINCIE, CAPITALA._replace(efective_dss_22dec=efectiv)]
        corelatii = text_corelatii_fara_p(cadre(judete), morti(judete))
        print(f"  [{eticheta}] DSS vs. morți: {corelatii}")

    judete = [*PROVINCIE, CAPITALA]
    print(f"  F1 vs. F2: {text_corelatii_fara_p(morti_faza_1(judete), morti(judete))}")
    garnizoane, restul = morti_pe_grupe(judete, are_garnizoana)
    total = sum(morti(judete))
    print(
        f"  Noduri militare: {sum(garnizoane)}/{total} "
        f"({procent(sum(garnizoane), total):.1f}%), p_rank={text_p(p_ranguri(garnizoane, restul))}"
    )
    p_arme = p_ranguri(*morti_pe_grupe(judete, are_arme_distribuite))
    p_urss = p_ranguri(*morti_pe_grupe(judete, are_frontiera_urss))
    print(
        f"  Distribuire arme civili: p_rank={text_p(p_arme)} | "
        f"Frontieră URSS: p_rank={text_p(p_urss)}"
    )
    print(
        "  Interpretare: Pearson pe N=41 e dominat de un singur punct (pârghie); "
        "testele pe ranguri sunt stabile."
    )


# 7. Controlul prin populația urbană


def citeste_populatia():
    """Populația urbană a fiecărui județ, după codul ISO."""
    with open(RADACINA / "date" / "populatie_urbana_1992.csv", encoding="utf-8") as fisier:
        return {r["iso_code"]: int(r["populatie_urbana_1992"]) for r in csv.DictReader(fisier)}


def imparte_in_cvartile(valori):
    """Pozițiile valorilor, în ordine crescătoare, împărțite în patru grupe."""
    cvartile = [[], [], [], []]
    for loc, i in enumerate(sorted(range(len(valori)), key=lambda i: valori[i])):
        cvartile[loc * 4 // len(valori)].append(i)
    return cvartile


def p_in_cvartile(coduri, cvartile, masura):
    """Valoarea p a măsurii, când codurile se redistribuie numai în interiorul unei cvartile."""
    generator = random.Random(SEED)
    observat = abs(masura(coduri))
    cel_putin_la_fel = 0
    for _ in range(REPETARI):
        redistribuite = list(coduri)
        for cvartila in cvartile:
            valori = [coduri[i] for i in cvartila]
            generator.shuffle(valori)
            for i, valoare in zip(cvartila, valori):
                redistribuite[i] = valoare
        cel_putin_la_fel += abs(masura(redistribuite)) >= observat - EROARE_ROTUNJIRE
    return (cel_putin_la_fel + 1) / (REPETARI + 1)


def morti_la_100000(judete, populatie):
    """Morții la 100.000 de locuitori din mediul urban."""
    return 1e5 * sum(morti(judete)) / sum(populatie[j.iso_code] for j in judete)


def control_populatie_urbana(nume, judete, populatie):
    """Asocierea garnizoană–decese după controlul populației urbane.

    Populația este cea de la recensământul din 7 ianuarie 1992. Permutările statutului de garnizoană
    se fac în interiorul cvartilelor de populație urbană.
    """
    garnizoane = [j.nod_militar_major for j in judete]
    locuitori = [populatie[j.iso_code] for j in judete]
    ranguri_morti, ranguri_populatie = ranguri(morti(judete)), ranguri(locuitori)
    r_morti_populatie = pearson(ranguri_populatie, ranguri_morti)
    cvartile = imparte_in_cvartile(locuitori)

    def partiala(coduri):
        r_morti_garnizoane = pearson(ranguri_morti, coduri)
        r_garnizoane_populatie = pearson(coduri, ranguri_populatie)
        return corelatie_partiala(r_morti_garnizoane, r_morti_populatie, r_garnizoane_populatie)

    p = p_in_cvartile(garnizoane, cvartile, partiala)
    garnizoane_pe_cvartile = []
    for cvartila in cvartile:
        garnizoane_pe_cvartile.append(sum(garnizoane[i] for i in cvartila))
    print(
        f"  [{nume}, N={len(judete)}] "
        f"garnizoană–morți rho={pearson(ranguri_morti, garnizoane):.3f}; "
        f"populație–morți rho={r_morti_populatie:.3f}; "
        f"parțială rho={partiala(garnizoane):.3f}, p={text_p(p)}"
    )
    print(
        "      morți la 100.000 de locuitori din mediul urban: "
        f"cu garnizoană majoră {morti_la_100000(cu_garnizoana(judete), populatie):.2f}, "
        f"fără {morti_la_100000(fara_garnizoana(judete), populatie):.2f}; "
        f"garnizoane pe cvartile de populație: {garnizoane_pe_cvartile}"
    )


def controale_populatie():
    """Controlul prin populație, pe provincie și după excluderea Sibiului, Brașovului, Timișului."""
    print(
        "\n=== 7. CONTROL PRIN POPULAȚIA URBANĂ (RECENSĂMÂNTUL DIN 7 IANUARIE 1992; "
        "TEST SUPLIMENTAR, ÎN AFARA FAMILIEI HOLM) ==="
    )
    populatie = citeste_populatia()
    for nume, excluse in (
        ("Provincie", ()),
        ("Fără Sibiu", ("Sibiu",)),
        ("Fără Sibiu și Brașov", ("Sibiu", "Brasov")),
        ("Fără Sibiu, Brașov și Timiș", ("Sibiu", "Brasov", "Timis")),
    ):
        control_populatie_urbana(nume, fara(PROVINCIE, excluse), populatie)


# Exportul datelor și rularea


def exporta_csv(cale):
    """Scrie datele celor 42 de unități, cu observațiile despre cifrele lor."""
    randuri = [*PROVINCIE, *BUCURESTI_SI_ILFOV]
    cale.parent.mkdir(parents=True, exist_ok=True)
    with cale.open("w", newline="", encoding="utf-8") as fisier:
        tabel = csv.writer(fisier)
        tabel.writerow([*COLOANE, "observatii"])
        for judet in randuri:
            tabel.writerow([*judet, OBSERVATII.get(judet.judet, "")])
    print(f"[OK] Exported {len(randuri)} rows to {cale}")


def main():
    """Afișează, pe rând, toate calculele Ipotezei I."""
    optiuni = argparse.ArgumentParser()
    optiuni.add_argument(
        "--export-csv",
        type=pathlib.Path,
        default=None,
        help="Exportă setul de date complet pe 42 de județe în format CSV.",
    )
    cale_export = optiuni.parse_args().export_csv
    if cale_export:
        exporta_csv(cale_export)

    totaluri_nationale()
    asocieri_in_provincie()
    cele_doua_faze()
    in_interiorul_garnizoanelor()
    sensibilitatea_armelor()
    cadre_in_afara_garnizoanelor()
    fiecare_garnizoana_recodificata()
    teste_principale()
    raport_pe_regiuni()
    variante()
    cu_capitala()
    controale_populatie()


if __name__ == "__main__":
    main()
