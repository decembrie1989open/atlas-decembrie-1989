#!/usr/bin/env python3
"""Testele T1–T3 din date/protocol_teste_v4.md. Numai biblioteca standard; seed = 42.

Folosire:
  python3 -B scripturi/teste_v4.py DIR       calculează testele din fișierele CSV aflate în DIR
  python3 -B scripturi/teste_v4.py --proba   verifică funcțiile pe valori cunoscute

Fișierele din DIR:
  t1_coduri.csv    codificator, oras, c1–c4, ant1–ant4, recunoscut, stia_bilantul
                   (coduri: 0/1/2/NC; ant: da/nu/neclar)
  t1_bilant.csv    oras, tip, minim, maxim, principal, populatie
                   (tip: principal/secundar)
  t2_episoade.csv  id, oras, verificare_a, verificare_b, alarma, foc, discutabil, scurt, indiciu
                   (da/nu/NC)
  t3_coduri.csv    caz, cod_1, cod_2
"""

import csv
import math
import random
import re
import statistics
import sys

REPETARI = 20000
SEED = 42

CODURI = ("0", "1", "2")
CONDITII_PRINCIPALE = (1, 2, 3)
FARA_VALOARE = ("", "NA")
MINIM_ORASE = 6  # sub acest număr de orașe nu se calculează corelația


# Funcțiile statistice


def ranguri(valori):
    """Rangurile valorilor, de la 1; valorile egale primesc media rangurilor lor."""
    ordine = sorted(range(len(valori)), key=lambda i: valori[i])
    rezultat = [0] * len(valori)
    inceput = 0
    while inceput < len(ordine):
        sfarsit = inceput
        while sfarsit + 1 < len(ordine) and valori[ordine[sfarsit + 1]] == valori[ordine[inceput]]:
            sfarsit += 1
        for k in range(inceput, sfarsit + 1):
            rezultat[ordine[k]] = (inceput + sfarsit) / 2 + 1
        inceput = sfarsit + 1
    return rezultat


def pearson(x, y):
    """Corelația liniară; None dacă una dintre serii este constantă."""
    media_x, media_y = statistics.fmean(x), statistics.fmean(y)
    variatie_x = sum((a - media_x) ** 2 for a in x)
    variatie_y = sum((b - media_y) ** 2 for b in y)
    if variatie_x == 0 or variatie_y == 0:
        return None
    covariatie = sum((a - media_x) * (b - media_y) for a, b in zip(x, y))
    return covariatie / math.sqrt(variatie_x * variatie_y)


def spearman(x, y):
    """Corelația de rang."""
    return pearson(ranguri(x), ranguri(y))


def permutare(x, y, masura=spearman):
    """Măsura observată și valoarea p bilaterală, prin amestecarea celei de-a doua serii."""
    observat = masura(x, y)
    if observat is None:
        return None, None
    generator = random.Random(SEED)
    amestecat = list(y)
    cel_putin_la_fel = 0
    for _ in range(REPETARI):
        generator.shuffle(amestecat)
        cel_putin_la_fel += abs(masura(x, amestecat)) >= abs(observat) - 1e-12
    return observat, (cel_putin_la_fel + 1) / (REPETARI + 1)


def corelatie_partiala(x, y, control):
    """Corelația de rang dintre x și y, fără partea explicată de variabila de control."""
    r_xy, r_xc, r_yc = spearman(x, y), spearman(x, control), spearman(y, control)
    if None in (r_xy, r_xc, r_yc) or abs(r_xc) == 1 or abs(r_yc) == 1:
        return None
    return (r_xy - r_xc * r_yc) / math.sqrt((1 - r_xc * r_xc) * (1 - r_yc * r_yc))


def alfa(unitati):
    """Alfa Krippendorff, cu distanță ordinală; o unitate este lista codurilor ei, fără NC."""
    unitati = [coduri for coduri in unitati if len(coduri) > 1]
    valori = sorted({cod for coduri in unitati for cod in coduri})
    if len(valori) < 2:
        return None

    coincidente = {(a, b): 0.0 for a in valori for b in valori}
    for coduri in unitati:
        for i, a in enumerate(coduri):
            for j, b in enumerate(coduri):
                if i != j:
                    coincidente[a, b] += 1 / (len(coduri) - 1)
    frecvente = {a: sum(coincidente[a, b] for b in valori) for a in valori}
    total = sum(frecvente.values())

    def distanta(a, b):
        intre = sum(frecvente[v] for v in valori if min(a, b) <= v <= max(a, b))
        return (intre - (frecvente[a] + frecvente[b]) / 2) ** 2

    perechi = [(a, b) for a in valori for b in valori]
    asteptat = sum(frecvente[a] * frecvente[b] * distanta(a, b) for a, b in perechi) / (total - 1)
    if asteptat == 0:
        return None
    return 1 - sum(coincidente[a, b] * distanta(a, b) for a, b in perechi) / asteptat


def fisher(a, b, c, d):
    """Testul exact Fisher, bilateral, pentru tabelul [[a, b], [c, d]]."""
    rand, coloana, total = a + b, a + c, a + b + c + d

    def probabilitate(x):
        favorabile = math.comb(coloana, x) * math.comb(total - coloana, rand - x)
        return favorabile / math.comb(total, rand)

    prag = probabilitate(a) * (1 + 1e-9)
    posibile = range(max(0, rand + coloana - total), min(rand, coloana) + 1)
    return sum(probabilitate(x) for x in posibile if probabilitate(x) <= prag)


def kappa(x, y):
    """Acordul dintre doi codificatori, corectat pentru coincidență (kappa Cohen)."""
    n = len(x)
    observat = sum(a == b for a, b in zip(x, y)) / n
    asteptat = sum((x.count(cod) / n) * (y.count(cod) / n) for cod in set(x) | set(y))
    return None if asteptat == 1 else (observat - asteptat) / (1 - asteptat)


def holm(valori_p):
    """Valorile p corectate pentru teste multiple, după metoda Holm."""
    ordine = sorted(valori_p, key=valori_p.get)
    corectate = {}
    maxim = 0
    for i, test in enumerate(ordine):
        maxim = max(maxim, min(1, (len(ordine) - i) * valori_p[test]))
        corectate[test] = maxim
    return corectate


# Citirea datelor și afișarea


def zecimale(valoare, cifre):
    """Numărul scris cu virgulă zecimală; o linie, dacă nu a putut fi calculat."""
    return "—" if valoare is None else f"{valoare:.{cifre}f}".replace(".", ",")


def f3(valoare):
    """Trei zecimale: corelații, kappa, alfa."""
    return zecimale(valoare, 3)


def f4(valoare):
    """Patru zecimale: valorile p."""
    return zecimale(valoare, 4)


def citeste(director, nume):
    with open(f"{director}/{nume}", encoding="utf8") as fisier:
        return list(csv.DictReader(fisier))


def numere(coduri, conditie, oras):
    """Codurile numerice date de toți codificatorii unei condiții dintr-un oraș."""
    camp = f"c{conditie}"
    return [int(r[camp]) for r in coduri if r["oras"] == oras and r[camp] in CODURI]


def scor(coduri, oras, anterior=False, conditii=CONDITII_PRINCIPALE):
    """Scorul unui oraș: media, pe condiții, a medianelor dintre codificatori.

    Contează numai condițiile codificate de cel puțin doi codificatori și este nevoie de cel puțin
    două asemenea condiții. Cu `anterior`, se folosesc numai codurile despre situația dinaintea
    primului foc.
    """
    mediane = []
    for conditie in conditii:
        folosite = [r for r in coduri if not anterior or r[f"ant{conditie}"] == "da"]
        valori = numere(folosite, conditie, oras)
        if len(valori) >= 2:
            mediane.append(statistics.median(valori))
    return statistics.fmean(mediane) if len(mediane) >= 2 else None


def bilanturi(director):
    return {r["oras"]: r for r in citeste(director, "t1_bilant.csv")}


def corelatie(perechi, functie=spearman):
    """Aplică funcția pe o listă de perechi (scor, morți)."""
    return functie(*map(list, zip(*perechi)))


# T1. Condițiile locale și numărul morților


def fiabilitate_t1(coduri, orase):
    """Acordul dintre codificatori, pentru fiecare dintre cele patru condiții."""
    ale_oraselor = [r for r in coduri if r["oras"] in orase]
    for conditie in range(1, 5):
        acord = alfa([numere(coduri, conditie, oras) for oras in orase])
        nc = sum(r[f"c{conditie}"] == "NC" for r in ale_oraselor)
        print(f"    C{conditie}: {f3(acord)}; coduri NC: {nc} din {len(ale_oraselor)}")


def corelatie_t1(nume, coduri, bilant, orase, coloana="principal", anterior=False):
    """Corelația dintre scorul orașelor și morți; întoarce valoarea p și orașele folosite."""
    cazuri = []
    for oras in orase:
        if bilant[oras][coloana] in FARA_VALOARE:
            continue
        valoare = scor(coduri, oras, anterior)
        if valoare is not None:
            cazuri.append((valoare, float(bilant[oras][coloana]), oras))
    rho, p = None, None
    if len(cazuri) >= MINIM_ORASE:
        rho, p = permutare([c[0] for c in cazuri], [c[1] for c in cazuri])
    print(f"    {nume}: N = {len(cazuri)}; rho = {f3(rho)}; p = {f4(p)}")
    return p, cazuri


def fara_cate_un_oras(cazuri):
    """Între ce limite variază corelația când se elimină, pe rând, câte un oraș."""
    corelatii = []
    for _, _, eliminat in cazuri:
        ramase = [(valoare, morti) for valoare, morti, oras in cazuri if oras != eliminat]
        corelatii.append(corelatie(ramase))
    corelatii = [rho for rho in corelatii if rho is not None]
    if corelatii:
        limite = f"{f3(min(corelatii))} și {f3(max(corelatii))}"
        print(f"    eliminarea pe rând a câte unui oraș: rho între {limite}")


def control_populatie(cazuri, bilant):
    """Corelația parțială, cu populația orașului drept variabilă de control."""
    cu_populatie = [
        (valoare, morti, float(bilant[oras]["populatie"]))
        for valoare, morti, oras in cazuri
        if bilant[oras].get("populatie") not in (None, *FARA_VALOARE)
    ]
    if len(cu_populatie) >= MINIM_ORASE:
        rho = corelatie(cu_populatie, corelatie_partiala)
        print(
            "    corelație parțială, control pentru populație: "
            f"N = {len(cu_populatie)}; rho = {f3(rho)}"
        )


def conditia_4(coduri, bilant, orase):
    """C4 se prezintă separat, deoarece depinde în parte de rezultat."""
    cazuri = []
    for oras in orase:
        valori = numere(coduri, 4, oras)
        if bilant[oras]["principal"] not in FARA_VALOARE and len(valori) >= 2:
            cazuri.append((statistics.median(valori), float(bilant[oras]["principal"])))
    if len(cazuri) >= MINIM_ORASE:
        print(
            "    C4, separat (dependentă în parte de rezultat): "
            f"N = {len(cazuri)}; rho = {f3(corelatie(cazuri))}"
        )


def t1(director):
    """Testul T1, cu analizele de sensibilitate prevăzute în protocol; întoarce valoarea p."""
    coduri = citeste(director, "t1_coduri.csv")
    bilant = bilanturi(director)
    orase = [oras for oras in bilant if bilant[oras]["tip"] == "principal"]
    recunoscute = {r["oras"] for r in coduri if r["recunoscut"] == "da"}

    print("T1. Condițiile locale și numărul morților")
    print("  Fiabilitate (alfa Krippendorff ordinal; prag 0,667)")
    fiabilitate_t1(coduri, orase)
    p, cazuri = corelatie_t1("PRINCIPAL", coduri, bilant, orase)

    print("  Sensibilitate")
    fara_doua = [oras for oras in orase if oras not in ("Sibiu", "Brașov")]
    corelatie_t1("fără Sibiu și Brașov", coduri, bilant, fara_doua)
    corelatie_t1("bilanț minim", coduri, bilant, orase, "minim")
    corelatie_t1("bilanț maxim", coduri, bilant, orase, "maxim")
    corelatie_t1("numai coduri anterioare primului foc", coduri, bilant, orase, anterior=True)
    corelatie_t1(
        f"fără orașele recunoscute ({len(recunoscute & set(orase))})",
        coduri,
        bilant,
        [oras for oras in orase if oras not in recunoscute],
    )
    corelatie_t1("cu Galați și Prahova", coduri, bilant, list(bilant))
    fara_cate_un_oras(cazuri)
    control_populatie(cazuri, bilant)
    conditia_4(coduri, bilant, orase)
    return p


# T2. Posibilitatea verificării și deschiderea focului


def localitate(episod):
    """Orașul episodului; un drum dus-întors dă două episoade din același loc."""
    return re.sub(r" \((la dus|la întors)\)$", "", episod["oras"])


def verificare_comuna(episod):
    """Codul asupra căruia cei doi codificatori sunt de acord; altfel, NC."""
    if episod["verificare_a"] == episod["verificare_b"]:
        return episod["verificare_a"]
    return "NC"


def tabel_t2(nume, episoade, grup):
    """Testul exact pe tabelul grup × foc; întoarce valoarea p, dacă pragul este atins."""

    def numar(valoare, foc):
        return sum(grup(r) == valoare and r["foc"] == foc for r in episoade)

    foc_da, fara_foc_da = numar("da", "da"), numar("da", "nu")
    foc_nu, fara_foc_nu = numar("nu", "da"), numar("nu", "nu")
    total = foc_da + fara_foc_da + foc_nu + fara_foc_nu
    cel_mai_mic_total = min(
        foc_da + fara_foc_da,
        foc_nu + fara_foc_nu,
        foc_da + foc_nu,
        fara_foc_da + fara_foc_nu,
    )
    raport = ((foc_da + 0.5) * (fara_foc_nu + 0.5)) / ((fara_foc_da + 0.5) * (foc_nu + 0.5))
    p = None
    if total >= 10 and cel_mai_mic_total >= 3:
        p = fisher(foc_da, fara_foc_da, foc_nu, fara_foc_nu)
    print(
        f"    {nume}: da → foc {foc_da}, fără foc {fara_foc_da}; "
        f"nu → foc {foc_nu}, fără foc {fara_foc_nu}; "
        f"raportul cotelor (corecție 0,5) = {f3(raport)}; "
        f"p = {'necalculat (prag din protocol)' if p is None else f4(p)}"
    )
    return p


def t2(director):
    """Testul T2, cu analizele de sensibilitate prevăzute în protocol; întoarce valoarea p."""
    episoade = citeste(director, "t2_episoade.csv")
    acord = kappa([r["verificare_a"] for r in episoade], [r["verificare_b"] for r in episoade])
    print("\nT2. Posibilitatea verificării și deschiderea focului")
    print(f"  Episoade: {len(episoade)}; kappa între codificatori: {f3(acord)}")

    def fara(camp):
        return [r for r in episoade if r.get(camp) != "da"]

    p = tabel_t2("PRINCIPAL, verificare", episoade, verificare_comuna)
    tabel_t2("secundar, alarmă anterioară", episoade, lambda r: r["alarma"])
    tabel_t2("fără episoadele discutabile", fara("discutabil"), verificare_comuna)
    tabel_t2("fără textele scurte", fara("scurt"), verificare_comuna)
    tabel_t2("fără textele care par să trădeze deznodământul", fara("indiciu"), verificare_comuna)
    primul_din_oras = {}
    for episod in sorted(episoade, key=lambda r: r["id"]):
        if verificare_comuna(episod) != "NC":
            primul_din_oras.setdefault(localitate(episod), episod)
    tabel_t2("un episod pe oraș", list(primul_din_oras.values()), verificare_comuna)
    return p


# T3. Fiabilitatea codificării deceselor


def interval_kappa(x, y):
    """Intervalul de încredere de 95% al lui kappa, prin reeșantionarea cazurilor (bootstrap)."""
    generator = random.Random(SEED)
    valori = []
    for _ in range(REPETARI):
        alese = [generator.randrange(len(x)) for _ in x]
        valoare = kappa([x[i] for i in alese], [y[i] for i in alese])
        if valoare is not None:
            valori.append(valoare)
    valori.sort()
    return valori[int(0.025 * len(valori))], valori[int(0.975 * len(valori))]


def t3(director):
    """Testul T3: acordul dintre cele două codificări ale deceselor."""
    cazuri = citeste(director, "t3_coduri.csv")
    x = [r["cod_1"] for r in cazuri]
    y = [r["cod_2"] for r in cazuri]
    minim, maxim = interval_kappa(x, y)
    print("\nT3. Fiabilitatea codificării deceselor")
    print(
        f"  N = {len(cazuri)}; acord {sum(a == b for a, b in zip(x, y))}; "
        f"kappa = {f3(kappa(x, y))}; "
        f"interval 95% (bootstrap): {f3(minim)}–{f3(maxim)}; prag 0,60"
    )
    for cod in sorted(set(x) | set(y)):
        print(f"    {cod}: {x.count(cod)} față de {y.count(cod)}")


# Controalele adăugate după rezultat


def scor_fara_recunoastere(coduri, oras):
    """Scorul unui oraș, calculat numai din codurile celor care nu l-au recunoscut."""
    nerecunoscute = [r for r in coduri if r["recunoscut"] == "nu"]
    valori = [numere(nerecunoscute, conditie, oras) for conditie in CONDITII_PRINCIPALE]
    mediane = [statistics.median(v) for v in valori if v]
    return statistics.fmean(mediane) if len(mediane) >= 2 else None


def control_t1(nume, bilant, scor_oras):
    """Repetă corelația T1 cu alt fel de a calcula scorul unui oraș."""
    cazuri = []
    for oras, r in bilant.items():
        if r["tip"] == "principal" and r["principal"] != "NA":
            valoare = scor_oras(oras)
            if valoare is not None:
                cazuri.append((valoare, float(r["principal"])))
    rho, p = corelatie(cazuri, permutare)
    print(f"    T1, {nume}: N = {len(cazuri)}; rho = {f3(rho)}; p = {f4(p)}")


def permutare_in_oras(episoade):
    """Permută deschiderea focului numai între episoadele aceluiași oraș.

    Întoarce numărul episoadelor cu foc deși verificarea era posibilă, numărul așteptat și valoarea
    p. Diferențele dintre orașe nu pot produce astfel asocierea.
    """
    pozitii = {}
    for i, episod in enumerate(episoade):
        pozitii.setdefault(localitate(episod), []).append(i)
    posibila = [verificare_comuna(r) == "da" for r in episoade]
    observat = sum(p and r["foc"] == "da" for p, r in zip(posibila, episoade))

    generator = random.Random(SEED)
    simulate = []
    for _ in range(REPETARI):
        foc = [r["foc"] for r in episoade]
        for ale_orasului in pozitii.values():
            valori = [foc[i] for i in ale_orasului]
            generator.shuffle(valori)
            for i, valoare in zip(ale_orasului, valori):
                foc[i] = valoare
        simulate.append(sum(p and f == "da" for p, f in zip(posibila, foc)))
    asteptat = statistics.fmean(simulate)
    abatere = abs(observat - asteptat) - 1e-9
    cel_putin_la_fel = sum(abs(s - asteptat) >= abatere for s in simulate)
    return observat, asteptat, (cel_putin_la_fel + 1) / (REPETARI + 1)


def dupa_rezultat(director):
    """Controale adăugate după aflarea rezultatului; nu fac parte din protocol."""
    coduri = citeste(director, "t1_coduri.csv")
    bilant = bilanturi(director)
    principale = [r for r in coduri if bilant[r["oras"]]["tip"] == "principal"]
    print("\nCONTROALE ADĂUGATE DUPĂ REZULTAT")
    print(
        "    T1, orașe din Raport recunoscute: "
        f"{sum(r['recunoscut'] == 'da' for r in principale)} din {len(principale)} codificări; "
        "bilanț știut sau bănuit: "
        f"{sum(r['stia_bilantul'] == 'da' for r in coduri)} din {len(coduri)}"
    )
    control_t1(
        "numai codurile celor care nu au recunoscut orașul",
        bilant,
        lambda oras: scor_fara_recunoastere(coduri, oras),
    )
    control_t1("numai C1 și C2", bilant, lambda oras: scor(coduri, oras, conditii=(1, 2)))

    episoade = citeste(director, "t2_episoade.csv")
    cu_concluzie = [r for r in episoade if verificare_comuna(r) != "NC"]
    fara_concluzie = [r for r in episoade if verificare_comuna(r) == "NC"]
    observat, asteptat, p = permutare_in_oras(cu_concluzie)
    print(
        "    T2, permutare numai în interiorul orașului: foc deși verificarea era posibilă "
        f"{observat}, așteptat {f3(asteptat)}; p = {f4(p)}"
    )
    print(
        f"    T2, episoade fără concluzie: {len(fara_concluzie)}, "
        f"dintre care {sum(r['foc'] == 'da' for r in fara_concluzie)} cu foc"
    )


# Proba funcțiilor


def aproape(calculat, cunoscut):
    return abs(calculat - cunoscut) < 1e-9


def proba():
    """Verifică funcțiile statistice pe exemple cu rezultat cunoscut."""
    assert aproape(spearman([1, 2, 3, 4, 5], [5, 6, 7, 8, 7]), 0.8207826816681233)
    assert aproape(fisher(8, 2, 1, 5), 0.03496503496503495)
    assert aproape(fisher(3, 1, 1, 3), 0.4857142857142857)
    prima = ["a"] * 25 + ["b"] * 25
    a_doua = ["a"] * 20 + ["b"] * 5 + ["a"] * 10 + ["b"] * 15
    assert aproape(kappa(prima, a_doua), 0.4)
    assert aproape(alfa([[1, 1], [2, 2], [3, 3]]), 1)
    assert alfa([[1, 3], [3, 1], [1, 3]]) < 0
    assert holm({"a": 0.01, "b": 0.04}) == {"a": 0.02, "b": 0.04}
    generator = random.Random(1)
    for _ in range(6):
        x = [generator.random() for _ in range(12)]
        y = [generator.random() for _ in range(12)]
        assert 0 < permutare(x, y)[1] <= 1
    print("[OK] Funcțiile dau valorile de control.")


def main():
    if sys.argv[1:] == ["--proba"]:
        proba()
        return
    director = sys.argv[1]
    valori_p = {"T1": t1(director), "T2": t2(director)}
    t3(director)
    corectate = holm({test: p for test, p in valori_p.items() if p is not None})
    print("\nCorecția Holm:", {test: f4(corectate[test]) for test in sorted(corectate)})
    dupa_rezultat(director)


if __name__ == "__main__":
    main()
