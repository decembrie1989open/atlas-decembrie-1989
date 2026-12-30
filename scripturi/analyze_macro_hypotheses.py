#!/usr/bin/env python3
"""Analiză cantitativă transversală pe cele 41 de județe + Municipiul București (Decembrie 1989).
Decembrie 1989 · Open Data (Licență MIT).

Testează statistic 4 macro-ipoteze structurale + 5 teste de robustețe/sensibilitate. Datele
județelor se citesc din date/dataset_42_judete_1989.csv, iar populația urbană, din
date/populatie_urbana_1992.csv. Rezultatele sunt numai afișate. Testele sunt bilaterale, prin
permutare (20.000 de repetări, seed = 42).

Sursele datelor verificate:
  - Morți și răniți post-22 dec. pe județe: Rechizitoriul Parchetului Militar 2019
    (L2557–L2570, 853 morți / 2.157 răniți)
  - Morți pre-22 dec. pe județe: Raportul Comisiei Senatoriale 1994 (Părțile III–VII & Opinii
    separate; suma pe județe: 164 de morți; notă: OFF-2019 raportează 153 morți pre-22 la nivel
    agregat, diferență documentată metodologic)
  - Efective teritoriale DSS la 22.12.1989: Fondul SRI 11408, Vol. 9 pag. 4 (total 5.438 cadre,
    verificat vizual)
  - Victime cadre DSS: Fondul SRI 11408, Vol. 9 pag. 5 (16 decedați, 9 răniți)
  - Harta arderii la ordin a arhivelor DSS (22 dec.): toate cele 13 volume SRI Fond 11408
    (Vol. 2–3, 12–13)
  - Definiția operațională `nod_militar_major = 1` (18 jud. prov.): județe cu sediu de comandament
    de Armată, Divizie, Marină Militară, Bază Aeriană majoră, Școală militară de ofițeri sau mare
    garnizoană MApN cu blindate/rachete AA. Secțiunea 5 rulează teste de sensibilitate recodificând
    Galați, Alba, Tulcea și Suceava și excluzând outlierii Sibiu/Brașov.

Rulare:
    python3 scripturi/analyze_macro_hypotheses.py
"""

import csv
import math
import pathlib
import random
from collections import namedtuple

RADACINA = pathlib.Path(__file__).resolve().parent.parent
DATE_JUDETE = RADACINA / "date/dataset_42_judete_1989.csv"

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

CIFRE = {
    "efective_dss_22dec",
    "morti_pre22_dec",
    "morti_post22_dec",
    "raniti_post22_dec",
    "morti_cadre_dss",
    "ardere_arhive_ordin_22dec",
    "nod_militar_major",
    "inarmare_civili_buletin",
}


def citeste_judetele():
    """Cele 42 de unități, în ordinea din tabel; de ordine depind permutările, deci valorile p."""
    with open(DATE_JUDETE, encoding="utf-8", newline="") as fisier:
        return [
            Judet(*(int(rand[c]) if c in CIFRE else rand[c] for c in COLOANE))
            for rand in csv.DictReader(fisier)
        ]


JUDETE = citeste_judetele()
# În OFF-2019, Harghita și Covasna apar cumulat (2 morți, 8 răniți); tabelul le împarte în mod egal,
# iar varianta 2/0 este testată în secțiunea 5.
PROVINCIE = [judet for judet in JUDETE if judet.regiune != "Capitala"]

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


def nr(valoare, zecimale):
    return f"{valoare:.{zecimale}f}".replace(".", ",")


def text_p(p):
    return "<0,0001" if p < 0.0001 else nr(p, 4)


def procent(parte, intreg):
    return 100 * parte / intreg


def text_medii(grupe):
    """Mediile celor două grupe, una lângă alta."""
    grupa, restul = grupe
    return f"{nr(media(grupa), 2)} vs {nr(media(restul), 2)}"


def text_teste(grupe):
    """Valorile p ale celor două teste: pe medii și pe ranguri."""
    return f"p_mean={text_p(p_medii(*grupe))}, p_rank={text_p(p_ranguri(*grupe))}"


def text_corelatii(x, y):
    """Corelațiile Pearson și Spearman, fiecare cu valoarea p."""
    r, rho = pearson(x, y), spearman(x, y)
    return (
        f"Pearson r={nr(r, 3)} (R²={nr(r**2, 3)}, p_perm={text_p(p_corelatie(x, y, pearson))}), "
        f"Spearman rho={nr(rho, 3)} (p_perm={text_p(p_corelatie(x, y, spearman))})"
    )


def text_corelatii_fara_p(x, y):
    r = pearson(x, y)
    return f"Pearson r={nr(r, 3)} (R²={nr(r**2, 3)}), Spearman rho={nr(spearman(x, y), 3)}"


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
        f"  Frontieră URSS ({len(urss)} jud.): total={sum(urss)}, media={nr(media(urss), 2)} "
        f"vs. non-URSS {nr(media(restul), 2)} ({text_teste((urss, restul))}) | "
        f"interior {nr(media(interior), 2)} ({nr(media(interior) / media(urss), 1)}x, p_rank={text_p(p_ranguri(urss, interior))})"
    )

    moldova, restul = morti_pe_grupe(PROVINCIE, este_in_moldova)
    print(
        f"  Moldova ({len(moldova)} jud.): total={sum(moldova)}, media={nr(media(moldova), 2)} "
        f"vs. rest {nr(media(restul), 2)} ({nr(media(restul) / media(moldova), 1)}x, {text_teste((moldova, restul))})"
    )

    arse, restul = morti_pe_grupe(PROVINCIE, are_arhive_arse)
    print(
        f"  Ardere arhive 22 dec. ({len(arse)} jud.): total={sum(arse)}, media={nr(media(arse), 2)} "
        f"vs. fără {nr(media(restul), 2)} ({text_teste((arse, restul))})"
    )

    garnizoane, restul = morti_pe_grupe(PROVINCIE, are_garnizoana)
    pondere = procent(sum(garnizoane), sum(morti(PROVINCIE)))
    print(
        f"  Nod militar major ({len(garnizoane)} jud.): total={sum(garnizoane)} ({nr(pondere, 1)}%), "
        f"media={nr(media(garnizoane), 2)} vs. non-nod {nr(media(restul), 2)} "
        f"({text_teste((garnizoane, restul))})"
    )

    arme, restul = morti_pe_grupe(PROVINCIE, are_arme_distribuite)
    print(
        f"  Înarmare civili buletin ({len(arme)} jud.): total={sum(arme)}, "
        f"media={nr(media(arme), 2)} vs. rest {nr(media(restul), 2)} ({text_teste((arme, restul))})"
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
        f"  Faza 1 vs. Faza 2 pe scară log(1+x): r={nr(pearson(log_1, log_2), 3)} "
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
        f"({nr(procent(total, sum(faza_2)), 1)}%) din morții F2"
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
        f"Pearson r={nr(pearson(cadre(noduri), morti(noduri)), 3)}, "
        f"Spearman rho={nr(spearman(cadre(noduri), morti(noduri)), 3)}"
    )
    faza_1, faza_2 = morti_faza_1(noduri), morti(noduri)
    print(
        f"  F1 vs. F2 în noduri (N={len(noduri)}): Spearman rho={nr(spearman(faza_1, faza_2), 3)}, "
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
        f"Spearman rho={nr(spearman(x, y), 3)} (p_perm={text_p(p_corelatie(x, y, spearman))})"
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
        f"pondere {nr(min(ponderi), 1)}–{nr(max(ponderi), 1)}%, p_rank maxim={text_p(max(valori_p))}"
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
            f"post-22={total_morti:3d}, morți/100_DSS={nr(procent(total_morti, total_cadre), 2):>5s}"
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
        f"({nr(procent(sum(garnizoane), total), 1)}%), "
        f"{text_teste((garnizoane, restul))} | "
        f"URSS p_rank={text_p(p_urss)} | "
        f"Buletin p_rank={text_p(p_arme)} | "
        f"r_DSS={nr(pearson(cadre(judete), morti(judete)), 3)} | "
        f"r_F1F2={nr(pearson(morti_faza_1(judete), morti(judete)), 3)}"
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
        f"({nr(procent(sum(garnizoane), total), 1)}%), p_rank={text_p(p_ranguri(garnizoane, restul))}"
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
        f"garnizoană–morți rho={nr(pearson(ranguri_morti, garnizoane), 3)}; "
        f"populație–morți rho={nr(r_morti_populatie, 3)}; "
        f"parțială rho={nr(partiala(garnizoane), 3)}, p={text_p(p)}"
    )
    print(
        "      morți la 100.000 de locuitori din mediul urban: "
        f"cu garnizoană majoră {nr(morti_la_100000(cu_garnizoana(judete), populatie), 2)}, "
        f"fără {nr(morti_la_100000(fara_garnizoana(judete), populatie), 2)}; "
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


# Rularea


def main():
    """Afișează, pe rând, toate calculele Ipotezei I."""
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
