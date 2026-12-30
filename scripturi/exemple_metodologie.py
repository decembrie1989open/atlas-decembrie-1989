"""Exemplele de calcul din secțiunea „Procedeele de calcul și scripturile” (capitolul 4).
Decembrie 1989 · Open Data (Licență MIT).

Fiecare procedeu statistic este aplicat pe un exemplu redus, care poate fi refăcut cu creionul pe
hârtie. Exemplele servesc explicației și nu constituie probe; rezultatele lucrării sunt calculate de
celelalte scripturi.

Datele se citesc din date/dataset_42_judete_1989.csv, date/populatie_urbana_1992.csv,
date/teste_v4/t3_coduri.csv și din două documente aflate în texte/. Rezultatele sunt afișate;
niciun fișier nu este scris.

Rulare:
    python3 scripturi/exemple_metodologie.py
"""

import csv
import itertools
import math
import pathlib
import re

from analyze_macro_hypotheses import (
    citeste_populatia,
    corelatie_partiala,
    holm,
    media,
    p_corelatie,
    p_medii,
    p_ranguri,
    pearson,
    procent,
    ranguri,
    spearman,
)
from analyze_pillar2_pillar3 import cu_mii, tokenize

RADACINA = pathlib.Path(__file__).resolve().parent.parent
CINCI = ["Braila", "Buzau", "Ialomita", "Galati", "Tulcea"]
IMPARTIRI = 20001  # cele 20.000 de împărțiri aleatorii și împărțirea reală


# Datele


def citeste():
    """Cele 40 de județe din provincie, după nume, cu coloanele folosite în exemple."""
    populatie = citeste_populatia()
    judete = {}
    with open(RADACINA / "date/dataset_42_judete_1989.csv", encoding="utf-8") as fisier:
        for r in csv.DictReader(fisier):
            if r["judet"] in ("Bucuresti", "Ilfov"):
                continue
            judete[r["judet"]] = {
                "garnizoana": int(r["nod_militar_major"]),
                "faza1": int(r["morti_pre22_dec"]),
                "morti": int(r["morti_post22_dec"]),
                "cadre": int(r["efective_dss_22dec"]),
                "arme": int(r["inarmare_civili_buletin"]),
                "arhive": int(r["ardere_arhive_ordin_22dec"]),
                "urss": int(r["frontiera_1989"] == "URSS"),
                "pop": populatie[r["iso_code"]],
            }
    return judete


def valori(judete, camp):
    return [judet[camp] for judet in judete]


def morti_pe_grupe(judete, camp):
    """Morții din județele care au caracteristica și morții din celelalte."""
    cu = [judet["morti"] for judet in judete if judet[camp]]
    fara = [judet["morti"] for judet in judete if not judet[camp]]
    return cu, fara


def cu_garnizoana(judete):
    return [judet for judet in judete if judet["garnizoana"]]


def nr(valoare, zecimale=2):
    """Numărul în notația românească: virgulă pentru zecimale, punct pentru mii."""
    text = f"{valoare:,.{zecimale}f}"
    return text.replace(",", " ").replace(".", ",").replace(" ", ".")


def locuri(numere):
    """Locul în ordine descrescătoare; valorile egale primesc media locurilor."""
    return ranguri([-numar for numar in numere])


# Procedeele, în ordinea din capitolul 4


def permutare(judete):
    """Toate împărțirile celor cinci județe în două grupe și locul împărțirii reale între ele."""
    print("\n[1] TESTUL PRIN PERMUTARE")
    reala = {nume for nume in CINCI if judete[nume]["garnizoana"]}
    impartiri = []
    for pereche in itertools.combinations(CINCI, len(reala)):
        media_perechii = media([judete[nume]["morti"] for nume in pereche])
        media_celorlalte = media([judete[nume]["morti"] for nume in CINCI if nume not in pereche])
        diferenta = abs(media_perechii - media_celorlalte)
        impartiri.append((diferenta, media_perechii, media_celorlalte, pereche))

    for diferenta, media_perechii, media_celorlalte, pereche in sorted(impartiri, reverse=True):
        semn = "  <- împărțirea reală" if set(pereche) == reala else ""
        print(
            f"  {' + '.join(pereche):22s} {nr(media_perechii):>6s} {nr(media_celorlalte):>6s}  "
            f"diferența {nr(diferenta):>6s}{semn}"
        )
    observat = next(impartire[0] for impartire in impartiri if set(impartire[3]) == reala)
    cel_putin_la_fel = sum(impartire[0] >= observat - 1e-12 for impartire in impartiri)
    print(f"  p = {cel_putin_la_fel} / {len(impartiri)} = {nr(cel_putin_la_fel / len(impartiri))}")

    cu, fara = morti_pe_grupe(judete.values(), "garnizoana")
    p = p_medii(cu, fara)
    print(
        f"  Toate județele: {len(cu)} din {len(judete)}, "
        f"{math.comb(len(judete), len(cu)):,} de împărțiri; "
        f"medii {nr(media(cu))} și {nr(media(fara))}, diferența {nr(media(cu) - media(fara))}; "
        f"p = ({round(p * IMPARTIRI) - 1} + 1) / 20.001 = {nr(p, 4)}"
    )


def locuri_medii(judete, locul):
    """Media locurilor pentru județele cu garnizoană majoră și pentru celelalte."""
    cu = [locul[nume] for nume in locul if judete[nume]["garnizoana"]]
    fara = [locul[nume] for nume in locul if not judete[nume]["garnizoana"]]
    return media(cu), media(fara)


def locurile_judetelor(judete):
    """Înlocuirea numărului de morți cu locul județului și efectul ei asupra unei valori extreme."""
    print("\n[2] RANGURILE")
    locul = dict(zip(CINCI, locuri([judete[nume]["morti"] for nume in CINCI])))
    for nume in CINCI:
        print(f"  {nume:9s} {judete[nume]['morti']:3d} morți  locul {locul[nume]:g}")
    cu, fara = locuri_medii(judete, locul)
    print(f"  Locul mediu: {nr(cu)} cu garnizoană, {nr(fara)} fără")
    media_ipotetica = (350 + judete["Buzau"]["morti"]) / 2
    print(f"  Brăila cu 350 de morți: media grupului {nr(media_ipotetica)}, locurile neschimbate")

    locul = dict(zip(judete, locuri(valori(judete.values(), "morti"))))
    cu, fara = locuri_medii(judete, locul)
    print(
        f"  Provincia: Arad {nr(locul['Arad'], 1)}, Timiș {nr(locul['Timis'], 1)}; "
        f"locul mediu {nr(cu, 1)} și {nr(fara, 1)}"
    )


def corelatie(judete):
    """Corelația de rang, cu formula din text și cu funcția scriptului; efectul unui caz atipic."""
    print("\n[3] CORELAȚIA")
    cele_cinci = [judete[nume] for nume in CINCI]
    cadre, morti = valori(cele_cinci, "cadre"), valori(cele_cinci, "morti")
    suma = 0
    perechi = zip(CINCI, locuri(cadre), locuri(morti))
    for nume, loc_cadre, loc_morti in sorted(perechi, key=lambda pereche: pereche[1]):
        patrat = (loc_cadre - loc_morti) ** 2
        suma += patrat
        print(
            f"  {nume:9s} cadre {judete[nume]['cadre']:3d} (locul {loc_cadre:g})  "
            f"morți {judete[nume]['morti']:2d} (locul {loc_morti:g})  "
            f"diferența {abs(loc_cadre - loc_morti):g}, pătratul {patrat:g}"
        )
    n = len(CINCI)
    rho = 1 - 6 * suma / (n * (n * n - 1))
    print(
        f"  ρ = 1 - 6 × {suma:g} / ({n} × ({n}² - 1)) = {nr(rho)}  "
        f"(scriptul: {nr(spearman(cadre, morti))})"
    )

    fara_galati = [judete[nume] for nume in CINCI if nume != "Galati"]
    x, y = valori(fara_galati, "cadre"), valori(fara_galati, "morti")
    print(
        f"  r = {nr(pearson(cadre, morti))}; "
        f"fără Galați, r = {nr(pearson(x, y))}, ρ = {nr(spearman(x, y))}"
    )
    provincia = list(judete.values())
    for eticheta, grupa in (
        ("provincie", provincia),
        ("garnizoane majore", cu_garnizoana(provincia)),
    ):
        x, y = valori(grupa, "cadre"), valori(grupa, "morti")
        print(
            f"  {eticheta}, N = {len(grupa)}: r = {nr(pearson(x, y), 3)}, "
            f"ρ = {nr(spearman(x, y), 3)}, p = {nr(p_corelatie(x, y, spearman), 4)}"
        )


def teste_multiple(judete):
    """Cele șapte teste principale, ordonate după p, cu factorul și valoarea corectată."""
    print("\n[4] CORECȚIA HOLM-BONFERRONI")
    print(f"  0,95^7 = {nr(0.95**7, 3)}; 1 - 0,95^7 = {nr(1 - 0.95**7, 3)}")
    provincia = list(judete.values())
    garnizoane = cu_garnizoana(provincia)
    morti = valori(provincia, "morti")
    valori_p = {
        "Garnizoane majore": p_ranguri(*morti_pe_grupe(provincia, "garnizoana")),
        "Arme la civili": p_ranguri(*morti_pe_grupe(provincia, "arme")),
        "Arme la civili, între garnizoane": p_ranguri(*morti_pe_grupe(garnizoane, "arme")),
        "Fazele 1 și 2": p_corelatie(valori(provincia, "faza1"), morti, spearman),
        "Cadre de Securitate": p_corelatie(valori(provincia, "cadre"), morti, spearman),
        "Frontiera cu URSS": p_ranguri(*morti_pe_grupe(provincia, "urss")),
        "Distrugerea arhivelor": p_ranguri(*morti_pe_grupe(provincia, "arhive")),
    }
    corectate = holm(valori_p)
    for i, test in enumerate(sorted(valori_p, key=valori_p.get)):
        p, factor = valori_p[test], len(valori_p) - i
        fata_de_prag = "sub" if corectate[test] < 0.05 else "peste"
        print(
            f"  {test:34s} {nr(p, 4)} × {factor} = {nr(p * factor, 4)}  "
            f"corectat {nr(corectate[test], 4)}  {fata_de_prag} 0,05"
        )


def populatie(judete):
    """Comparația în grupe de zece județe cu populații apropiate, rata și corelația parțială."""
    print("\n[5] CONTROLUL PRIN POPULAȚIA URBANĂ")
    ordonate = sorted(judete.values(), key=lambda judet: judet["pop"])
    for i in range(4):
        grupa = ordonate[i * 10 : i * 10 + 10]
        parti = []
        for eticheta, morti in zip(("cu garnizoană", "fără"), morti_pe_grupe(grupa, "garnizoana")):
            parti.append(
                f"{eticheta} {len(morti)} județe, {sum(morti)} morți, media {nr(media(morti))}"
            )
        print(f"  Grupul {i + 1} ({grupa[0]['pop']:,}-{grupa[-1]['pop']:,}): {'; '.join(parti)}")

    for garnizoana, eticheta in ((1, "cu garnizoană"), (0, "fără")):
        grupa = [judet for judet in ordonate if judet["garnizoana"] == garnizoana]
        morti, locuitori = sum(valori(grupa, "morti")), sum(valori(grupa, "pop"))
        print(
            f"  {eticheta}: {morti} / {cu_mii(locuitori)} × 100.000 = {nr(1e5 * morti / locuitori)}"
        )

    garnizoane = valori(ordonate, "garnizoana")
    ranguri_morti = ranguri(valori(ordonate, "morti"))
    ranguri_populatie = ranguri(valori(ordonate, "pop"))
    garnizoane_morti = pearson(garnizoane, ranguri_morti)
    populatie_morti = pearson(ranguri_populatie, ranguri_morti)
    garnizoane_populatie = pearson(garnizoane, ranguri_populatie)
    partiala = corelatie_partiala(garnizoane_morti, populatie_morti, garnizoane_populatie)
    print(
        f"  Corelația parțială: ({nr(garnizoane_morti, 3)} - "
        f"{nr(populatie_morti, 3)} × {nr(garnizoane_populatie, 3)}) / "
        f"√[(1 - {nr(populatie_morti, 3)}²) × (1 - {nr(garnizoane_populatie, 3)}²)] = "
        f"{nr(partiala, 3)}"
    )


def variante(judete):
    """Ponderea județelor cu garnizoane majore în totalul morților, în patru variante."""
    print("\n[6] VARIANTELE DE CODIFICARE")
    cu, fara = morti_pe_grupe(judete.values(), "garnizoana")
    garnizoane, total = sum(cu), sum(cu) + sum(fara)
    sibiu, brasov = judete["Sibiu"]["morti"], judete["Brasov"]["morti"]
    galati = judete["Galati"]["morti"]
    for eticheta, parte, intreg in (
        ("Codificarea de bază", garnizoane, total),
        ("Cu Galațiul inclus", garnizoane + galati, total),
        ("Fără Sibiu", garnizoane - sibiu, total - sibiu),
        ("Fără Sibiu și Brașov", garnizoane - sibiu - brasov, total - sibiu - brasov),
    ):
        print(f"  {eticheta:22s} {parte} / {intreg} = {nr(procent(parte, intreg), 1)}%")
    pondere = procent(sibiu + brasov, total)
    print(f"  Sibiu + Brașov: {sibiu + brasov} / {total} = {nr(pondere, 1)}%")


def neconcludent(judete):
    """Un test cu prea puține cazuri: aruncarea monedei și distrugerea arhivelor."""
    print("\n[7] REZULTATUL NECONCLUDENT")
    for n in (3, 6):
        print(f"  {n} aruncări cu același rezultat: 2 / {2**n} = {nr(2 / 2**n, 3)}")
    cu, fara = morti_pe_grupe(judete.values(), "arhive")
    print(
        f"  Arhive: {sum(cu)} / {len(cu)} = {nr(media(cu))}; "
        f"{sum(fara)} / {len(fara)} = {nr(media(fara))}; "
        f"diferența {nr(media(fara) - media(cu))}; "
        f"p_mean = {nr(p_medii(cu, fara), 4)}, p_rank = {nr(p_ranguri(cu, fara), 4)}"
    )


def cuvintele_randurilor(fisier, primul, ultimul):
    """Cuvintele aflate între două rânduri ale unui document, inclusiv."""
    text = (RADACINA / "texte" / fisier).read_text(encoding="utf-8")
    return tokenize(" ".join(text.split("\n")[primul - 1 : ultimul]))


def cel_mai_lung_pasaj(cuvinte, alt_text):
    """Cel mai lung șir de cuvinte consecutive care se află și în celălalt text."""
    comune = []
    for lungime in range(1, len(cuvinte) + 1):
        for i in range(len(cuvinte) - lungime + 1):
            pasaj = cuvinte[i : i + lungime]
            if re.search(r"\b" + " ".join(pasaj) + r"\b", " ".join(alt_text)):
                comune.append(pasaj)
    return max(comune, key=len)


def texte():
    """Secvențele de șapte cuvinte ale unui pasaj comun și ordinile posibile ale orașelor."""
    print("\n[8] COMPARAREA TEXTELOR")
    rechizitoriu = cuvintele_randurilor("OFF-2019-parchet-militar-rechizitoriu.txt", 754, 755)
    raport = cuvintele_randurilor("OFF-1994-comisia-senatoriala-part4-bucuresti.txt", 189, 189)
    pasaj = cel_mai_lung_pasaj(rechizitoriu, raport)
    secvente = len(pasaj) - 6
    print(
        f"  Pasaj comun: {' '.join(pasaj)} "
        f"({len(pasaj)} cuvinte, {len(pasaj)} - 7 + 1 = {secvente} secvențe)"
    )
    for i in range(secvente):
        print(f"    {i + 1}-{i + 7}: {' '.join(pasaj[i : i + 7])}")
    ordini = itertools.permutations(("Turda", "Târgu-Mureș", "Târgoviște"))
    print("  Ordinile a trei orașe: " + "; ".join(", ".join(ordine) for ordine in ordini))
    print(f"  3! × 3! × 2! × 3! = {6 * 6 * 2 * 6}; 1 / 432 = {nr(1 / 432, 4)}")


def acord():
    """Kappa pentru cele două codificări ale deceselor; testul Fisher pe șase întâlniri fictive."""
    print("\n[9] ACORDUL ÎNTRE CODIFICATORI ȘI TESTUL EXACT FISHER")
    with open(RADACINA / "date" / "teste_v4" / "t3_coduri.csv", encoding="utf-8") as fisier:
        cazuri = list(csv.DictReader(fisier))
    prima = [caz["cod_1"] for caz in cazuri]
    a_doua = [caz["cod_2"] for caz in cazuri]
    n = len(cazuri)
    observat = sum(x == y for x, y in zip(prima, a_doua)) / n
    asteptat = 0
    for cod in sorted(set(prima) | set(a_doua), key=lambda cod: (-prima.count(cod), cod)):
        din_intamplare = prima.count(cod) * a_doua.count(cod) / n**2
        asteptat += din_intamplare
        print(f"  {cod:32s} {prima.count(cod):3d} {a_doua.count(cod):3d}   {nr(din_intamplare, 3)}")
    kappa = (observat - asteptat) / (1 - asteptat)
    print(f"  Acord observat {nr(observat, 3)}; așteptat {nr(asteptat, 3)}; kappa = {nr(kappa, 3)}")
    alegeri = math.comb(6, 3)
    print(f"  Fisher, șase întâlniri: 2 / {alegeri} = {nr(2 / alegeri)}")


def main():
    judete = citeste()
    print("EXEMPLELE DE CALCUL DIN CAPITOLUL 4")
    permutare(judete)
    locurile_judetelor(judete)
    corelatie(judete)
    teste_multiple(judete)
    populatie(judete)
    variante(judete)
    neconcludent(judete)
    texte()
    acord()


if __name__ == "__main__":
    main()
