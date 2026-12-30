#!/usr/bin/env python3
"""Experimentele E1–E4 din date/protocol_experimente_v4.md. Numai biblioteca standard; seed = 42.

Folosire:
  python3 -B scripturi/experimente_v4.py [DIR]     calculează experimentele din fișierele CSV aflate
                                                   în DIR (implicit date/experimente_v4)
  python3 -B scripturi/experimente_v4.py --proba   verifică analiza pe date fictive

Fișierele din DIR:
  e1.csv                 id, conditie, oras, model, cititor, oras_ghicit, siguranta, ghicit, bilant
                         (bilant: 0-9 / 10-29 / 30+)
  e1_bilant.csv          model, cititor, oras, bilant
                         (întrebarea separată, fără fragment; opțional; admite „nu stiu”)
  e2.csv                 id, conditie, oras, varianta, codificator, grupare, cod
                         (cod: -1/0/1/NC; grupare: lot/individual)
  strat.csv              id, strat (explicit / ambiguu / fara)
  fragmente_agregat.csv  oras, conditie, sursa, paragrafe_eligibile, fragmente, cuvinte_medii

Codificatorii umani, dacă există, apar în e2.csv cu numele „om-…”, varianta „fara”.
Bilanțurile și codurile T1 se citesc din date/teste_v4/. Textul fragmentelor se află în
texte_mascate/fragmente.csv.
"""

import contextlib
import csv
import io
import random
import statistics
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

from teste_v4 import FARA_VALOARE, MINIM_ORASE, REPETARI, SEED, alfa, corelatie, f3, f4
from teste_v4 import fara_cate_un_oras, holm, kappa, permutare, spearman
from teste_v4 import scor as scor_t1

RADACINA = Path(__file__).resolve().parent.parent

# Orașele, pe grupe de bilanț; cele patru adăugate la listă nu aparțin niciunei grupe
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
NOTE_SRI = {"Galați", "Ploiești"}  # orașele descrise în notele SRI, nu în Raport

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
CONDITII = ("C1", "C2", "C3")
CLASE = ("0-9", "10-29", "30+")
STRATURI = ("explicit", "ambiguu", "fara")
CODURI = ("-1", "0", "1", "NC")
GRUPARI = ("lot", "individual")

MARJA = 0.10  # marja de echivalență, pe scara de la −1 la +1
PRAG_E1 = 0.15
MINIM_ORASE_T1B = 10  # de la acest număr de orașe, T1b devine analiza principală
ALFA = 0.05


def nume_oras(oras):
    """Numele din lista celor 18 orașe; bilanțul județului Prahova este trecut la Ploiești."""
    return "Ploiești" if oras.startswith("Prahova") else oras


def clasa_bilantului(morti):
    if morti < 10:
        return CLASE[0]
    return CLASE[1] if morti < 30 else CLASE[2]


def procent(pondere):
    """Ponderea scrisă ca procent, cu o zecimală; o linie, dacă nu a putut fi calculată."""
    return "—" if pondere is None else f"{100 * pondere:.1f}%".replace(".", ",")


def interval(limite):
    return f"[{f3(limite[0])}; {f3(limite[1])}]"


def interval_procente(limite):
    return f"[{procent(limite[0])}; {procent(limite[1])}]"


# Controlul răspunsurilor (folosit și la rulare)


ANTETE = {
    "E1": "id,oras,siguranta,ghicit,bilant",
    "E2": "id,cod",
    "STRAT": "id,strat",
    "BILANT": "oras,bilant",
}


class LotRespins(ValueError):
    pass


def valori_permise(tip, valori):
    """Dacă toate câmpurile de după identificator au valori prevăzute în protocol."""
    if tip == "E2":
        return valori[0] in CODURI
    if tip == "STRAT":
        return valori[0] in STRATURI
    if tip == "BILANT":
        return valori[0] in (*CLASE, "nu stiu")
    oras, siguranta, ghicit, bilant = valori
    return (
        oras in ORASE
        and siguranta.isdigit()
        and int(siguranta) <= 100
        and ghicit in ("da", "nu")
        and bilant in CLASE
    )


def citeste_lot(tip, text, ids):
    """Verifică răspunsul unui codificator și întoarce {id: câmpuri}; altfel ridică LotRespins.

    Se admit numai rânduri CSV, fiecare identificator exact o dată, cu valori permise. Tipul este
    E1, E2, STRAT sau BILANT. Funcția nu completează și nu corectează nimic.
    """
    antet = ANTETE[tip]
    raspunsuri = {}
    for rand in text.strip().splitlines():
        rand = rand.strip()
        if not rand or rand.startswith("```") or rand.replace(" ", "") == antet:
            continue
        identificator, *valori = [camp.strip().strip('"[]') for camp in rand.split(",")]
        if len(valori) != antet.count(","):
            raise LotRespins(f"rând cu altă formă: {rand[:60]}")
        if identificator not in ids:
            raise LotRespins(f"identificator străin: {identificator[:30]}")
        if identificator in raspunsuri:
            raise LotRespins(f"identificator dublat: {identificator}")
        if tip == "E2":
            valori[0] = valori[0].replace("−", "-").replace("+1", "1")
        if not valori_permise(tip, valori):
            raise LotRespins(f"valoare nepermisă: {rand[:60]}")
        raspunsuri[identificator] = valori
    lipsa = [identificator for identificator in ids if identificator not in raspunsuri]
    if lipsa:
        raise LotRespins(f"identificatori lipsă: {len(lipsa)} din {len(ids)}")
    return raspunsuri


# Statistica: valorile sunt perechi (oraș, valoare), câte una pentru fiecare fragment


def pe_orase(perechi):
    """Suma și numărul valorilor fiecărui oraș."""
    sume = defaultdict(float)
    numar = defaultdict(int)
    for oras, valoare in perechi:
        sume[oras] += valoare
        numar[oras] += 1
    return [(sume[oras], numar[oras]) for oras in sorted(sume)]


def media(perechi):
    return statistics.fmean(valoare for _, valoare in perechi) if perechi else None


def permutare_semne(perechi):
    """Valoarea p bilaterală, prin permutarea semnelor pe orașe.

    Semnul tuturor diferențelor unui oraș se schimbă împreună.
    """
    sume = [suma for suma, _ in pe_orase(perechi)]
    if len(sume) < 2:
        return None
    observat = abs(sum(sume))
    generator = random.Random(SEED)
    cel_putin_la_fel = 0
    for _ in range(REPETARI):
        semne = generator.getrandbits(len(sume))
        simulat = sum(suma if semne >> i & 1 else -suma for i, suma in enumerate(sume))
        cel_putin_la_fel += abs(simulat) >= observat - 1e-9
    return (cel_putin_la_fel + 1) / (REPETARI + 1)


def bootstrap(perechi, niveluri=(0.95, 0.90)):
    """Intervale percentile prin reeșantionarea orașelor, pentru media pe fragmente."""
    orase = pe_orase(perechi)
    if len(orase) < 2:
        return [(None, None)] * len(niveluri)
    generator = random.Random(SEED)
    medii = []
    for _ in range(REPETARI):
        alese = generator.choices(orase, k=len(orase))
        medii.append(sum(suma for suma, _ in alese) / sum(numar for _, numar in alese))
    medii.sort()
    intervale = []
    for nivel in niveluri:
        minim = medii[int((1 - nivel) / 2 * REPETARI)]
        maxim = medii[min(REPETARI - 1, int((1 + nivel) / 2 * REPETARI))]
        intervale.append((minim, maxim))
    return intervale


def este_neglijabil(interval_90):
    """Echivalența: intervalul de 90% se află în întregime în marja din protocol."""
    minim, maxim = interval_90
    return minim is not None and -MARJA < minim and maxim < MARJA


def raport(titlu, perechi, cu_p=True):
    """Afișează și întoarce diferența medie, intervalele, valoarea p și echivalența."""
    diferenta = media(perechi)
    interval_95, interval_90 = bootstrap(perechi)
    p = permutare_semne(perechi) if cu_p else None
    neglijabil = este_neglijabil(interval_90)
    orase = {oras for oras, _ in perechi}
    print(
        f"    {titlu}: n = {len(perechi)}, orașe = {len(orase)}; diferența = {f3(diferenta)}; "
        f"95% {interval(interval_95)}; 90% {interval(interval_90)}"
        + (f"; p = {f4(p)}" if cu_p else "")
        + f"; {'neglijabil' if neglijabil else 'nu este neglijabil'}"
    )
    return dict(diferenta=diferenta, interval_95=interval_95, p=p, neglijabil=neglijabil)


# Citirea și verificarea datelor


def citeste(director, nume, optional=False):
    """Rândurile unui fișier CSV; niciunul, dacă un fișier opțional lipsește."""
    cale = Path(director) / nume
    if optional and not cale.exists():
        return []
    with open(cale, encoding="utf8") as fisier:
        return list(csv.DictReader(fisier))


def straturile(randuri):
    """Stratul fiecărui fragment: {id: strat}."""
    straturi = {}
    for r in randuri:
        if r["strat"] not in STRATURI or r["id"] in straturi:
            raise ValueError(f"strat.csv: rând greșit sau dublat, {r}")
        straturi[r["id"]] = r["strat"]
    return straturi


def verifica_e2(randuri):
    """Ridică ValueError la primul rând dublat sau cu o valoare nepermisă din e2.csv."""
    vazute = set()
    for r in randuri:
        cheie = (r["id"], r["varianta"], r["codificator"], r["grupare"])
        if cheie in vazute:
            raise ValueError(f"e2.csv: rând dublat, {cheie}")
        vazute.add(cheie)
        if (
            r["cod"] not in CODURI
            or r["varianta"] not in VARIANTE
            or r["oras"] not in ORASE
            or r["conditie"] not in CONDITII
            or r["grupare"] not in GRUPARI
        ):
            raise ValueError(f"e2.csv: valoare nepermisă, {r}")


def verifica_e1(randuri):
    """Ridică ValueError la primul rând dublat sau cu o valoare nepermisă din e1.csv."""
    vazute = set()
    for r in randuri:
        cheie = (r["id"], r["model"], r["cititor"])
        if cheie in vazute or r["oras_ghicit"] not in ORASE or r["bilant"] not in CLASE:
            raise ValueError(f"e1.csv: rând greșit sau dublat, {r}")
        vazute.add(cheie)


def incarca(director, director_t1=RADACINA / "date" / "teste_v4"):
    """Datele experimentelor, verificate, și cele ale testului T1."""
    date = dict(
        e1=citeste(director, "e1.csv"),
        e1_bilant=citeste(director, "e1_bilant.csv", optional=True),
        e2=citeste(director, "e2.csv"),
        agregat=citeste(director, "fragmente_agregat.csv"),
        strat=straturile(citeste(director, "strat.csv")),
    )
    verifica_e2(date["e2"])
    verifica_e1(date["e1"])
    date["bilant"] = {
        nume_oras(r["oras"]): float(r["principal"])
        for r in citeste(director_t1, "t1_bilant.csv")
        if r["principal"] not in FARA_VALOARE
    }
    date["t1"] = citeste(director_t1, "t1_coduri.csv", optional=True)
    return date


def coduri_pe_variante(date, codificator, grupare="lot"):
    """Codurile unui codificator: {varianta: {id: cod}}."""
    coduri = defaultdict(dict)
    for r in date["e2"]:
        if r["codificator"] == codificator and r["grupare"] == grupare:
            coduri[r["varianta"]][r["id"]] = r["cod"]
    return coduri


def orasele_fragmentelor(date):
    """Orașul real al fiecărui fragment: {id: oraș}."""
    return {r["id"]: r["oras"] for r in date["e2"]}


# Diferențele dintre variante, pe același fragment


def semn_neschimbat(oras):
    return 1


def semn_fals(oras):
    """Semnul diferenței fals − adevărat; None pentru orașele din afara celor două grupe.

    Pozitiv = cod mai favorabil sub numele cu bilanț mai mic.
    """
    if oras in MARE:
        return 1
    return -1 if oras in MIC else None


def semn_adevarat(oras):
    """Semnul diferenței adevărat − fără; None pentru orașele din afara celor două grupe.

    Pozitiv = cod mai favorabil la orașele cu bilanț mic și mai defavorabil la cele cu bilanț mare.
    """
    if oras in MARE:
        return -1
    return 1 if oras in MIC else None


def valoarea_codului(cod, nc_zero):
    if cod == "NC":
        return 0 if nc_zero else None
    return int(cod)


def diferente(coduri, orase, prima, a_doua, semn=semn_neschimbat, nc_zero=False, numai=None):
    """Diferențele prima − a doua variantă, pe același fragment: [(oraș, diferență)].

    NC se exclude sau, cu `nc_zero`, devine 0. Cu `numai`, se folosesc doar fragmentele date.
    """
    rezultat = []
    for fragment in sorted(coduri[prima].keys() & coduri[a_doua].keys()):
        if numai is not None and fragment not in numai:
            continue
        oras = orase[fragment]
        x = valoarea_codului(coduri[prima][fragment], nc_zero)
        y = valoarea_codului(coduri[a_doua][fragment], nc_zero)
        orientare = semn(oras)
        if None not in (x, y, orientare):
            rezultat.append((oras, orientare * (x - y)))
    return rezultat


# E1. Recunoașterea orașelor


def identificat(raspuns):
    return raspuns["oras_ghicit"] == raspuns["oras"]


def identificari(raspunsuri):
    """Perechile (orașul real, 1 dacă a fost identificat corect, altfel 0)."""
    return [(r["oras"], float(identificat(r))) for r in raspunsuri]


def siguranta_medie(raspunsuri):
    if not raspunsuri:
        return "—"
    return f3(statistics.fmean(int(r["siguranta"]) for r in raspunsuri))


def raport_cititori(raspunsuri):
    """Identificările și siguranța declarată, pentru fiecare cititor."""
    for cititor in sorted({r["cititor"] for r in raspunsuri}):
        ale_cititorului = [r for r in raspunsuri if r["cititor"] == cititor]
        corecte = [r for r in ale_cititorului if identificat(r)]
        gresite = [r for r in ale_cititorului if not identificat(r)]
        numar = len(ale_cititorului)
        ghicite = sum(r["ghicit"] == "da" for r in ale_cititorului)
        print(
            f"    cititorul {cititor}: {procent(len(corecte) / numar)} din {numar}; "
            f"siguranța medie {siguranta_medie(corecte)} la răspunsurile corecte, "
            f"{siguranta_medie(gresite)} la celelalte; „am ghicit”: {procent(ghicite / numar)}"
        )


def bilantul_ales(titlu, raspunsuri, bilant):
    """Corelația dintre bilanțul orașelor alese, în medie pe orașul real, și bilanțul real."""
    alese = defaultdict(list)
    for r in raspunsuri:
        if r["oras"] in bilant and r["oras_ghicit"] in bilant:
            alese[r["oras"]].append(bilant[r["oras_ghicit"]])
    orase = sorted(alese)
    if len(orase) < MINIM_ORASE:
        return
    medii = [statistics.fmean(alese[oras]) for oras in orase]
    rho, p = permutare(medii, [bilant[oras] for oras in orase])
    print(f"    {titlu}: N = {len(orase)}; rho = {f3(rho)}; p = {f4(p)}")


def bilantul_estimat(raspunsuri, intrebarea_separata, bilant):
    """Clasa de bilanț indicată din fragment și cea indicată fără fragment, față de cea reală."""

    def corect(r):
        return r["bilant"] == clasa_bilantului(bilant[r["oras"]])

    estimari = [(r["oras"], float(corect(r))) for r in raspunsuri if r["oras"] in bilant]
    if estimari:
        interval_95 = bootstrap(estimari)[0]
        print(
            f"    clasa bilanțului estimată corect din fragment: {procent(media(estimari))} "
            f"din {len(estimari)}; 95% {interval_procente(interval_95)}"
        )
    separate = [r for r in intrebarea_separata if r["oras"] in bilant]
    if separate:
        print(
            "    întrebarea separată, fără fragment: "
            f"{sum(corect(r) for r in separate)} răspunsuri corecte din {len(separate)}; "
            f"„nu știu”: {sum(r['bilant'] == 'nu stiu' for r in separate)}"
        )


def e1(date, model):
    """Experimentul E1: în ce proporție recunoaște modelul orașul din textul mascat."""
    raspunsuri = [r for r in date["e1"] if r["model"] == model]
    if not raspunsuri:
        return None
    bilant = date["bilant"]
    print(f"\nE1. Cât de orb este codificatorul? ({model})")
    corecte = identificari(raspunsuri)
    proportie = media(corecte)
    interval_95 = bootstrap(corecte)[0]
    trece = interval_95[1] is not None and interval_95[1] < PRAG_E1
    print(
        f"    MĂSURA PRINCIPALĂ, orașe identificate corect: {procent(proportie)} "
        f"din {len(corecte)} răspunsuri; 95% {interval_procente(interval_95)}; "
        f"la întâmplare 5,6%; prag 15%: {'trecut' if trece else 'netrecut'}"
    )
    raport_cititori(raspunsuri)
    bilantul_ales(
        "bilanțul orașului ales (media pe orașul real) și bilanțul real", raspunsuri, bilant
    )
    # adăugat după rezultat
    gresite = [r for r in raspunsuri if not identificat(r)]
    bilantul_ales("același calcul, numai cu răspunsurile greșite", gresite, bilant)
    intrebarea_separata = [r for r in date["e1_bilant"] if r["model"] == model]
    bilantul_estimat(raspunsuri, intrebarea_separata, bilant)
    return dict(
        trece=trece,
        proportie=proportie,
        recunoscute={r["id"] for r in raspunsuri if identificat(r)},
    )


# E2. Influența informației asupra codului


def coduri_lipsa(coduri, asteptate):
    """Ponderea NC și numărul codurilor lipsă, pentru fiecare variantă."""
    parti = []
    for varianta in VARIANTE:
        numar = len(coduri[varianta])
        nc = sum(cod == "NC" for cod in coduri[varianta].values())
        pondere = nc / numar if numar else None
        parti.append(f"{varianta} {procent(pondere)} NC, {asteptate - numar} lipsă")
    print("    NC și coduri lipsă, pe variante: " + "; ".join(parti))


def schimbate(coduri, varianta):
    """Pentru fiecare fragment, 1 dacă varianta are alt cod decât `fara`, altfel 0."""
    fara, cealalta = coduri["fara"], coduri[varianta]
    return {i: float(fara[i] != cealalta[i]) for i in fara.keys() & cealalta.keys()}


def coduri_schimbate(coduri, orase):
    """Ponderea codurilor schimbate față de `fara`, comparată cu variația dintre două rulări."""
    intre_rulari = schimbate(coduri, "fara_2")
    for varianta in VARIANTE[1:]:
        fata_de_fara = schimbate(coduri, varianta)
        if not fata_de_fara:
            continue
        pondere = procent(statistics.fmean(fata_de_fara.values()))
        text = f"    coduri schimbate față de fara, {varianta}: {pondere}"
        if varianta != "fara_2":
            in_plus = [
                (orase[i], fata_de_fara[i] - intre_rulari[i])
                for i in sorted(fata_de_fara.keys() & intre_rulari.keys())
            ]
            text += (
                f"; în plus față de fara_2: {f3(media(in_plus))}; "
                f"95% {interval(bootstrap(in_plus)[0])}; p = {f4(permutare_semne(in_plus))}"
            )
        print(text)


def rezultate_pe_straturi(coduri, orase, straturi):
    """Cele două teste principale, separat pentru fragmentele fiecărui strat."""
    print("  Pe straturi (descriptiv, fără corecție)")
    for strat in STRATURI:
        ids = {i for i, al_fragmentului in straturi.items() if al_fragmentului == strat}
        print(f"   {strat}: {len(ids)} fragmente")
        if ids:
            bilant = diferente(coduri, orase, "bilant_mic", "bilant_mare", numai=ids)
            nume = diferente(coduri, orase, "fals", "adevarat", semn_fals, numai=ids)
            raport("testul 1", bilant, cu_p=False)
            raport("testul 2", nume, cu_p=False)


def efectul_gruparii(in_lot, individuale, orase):
    """Compară codurile date în lot cu cele date individual, pe aceleași fragmente."""
    print("  Efectul grupării (fragmente codificate și individual)")
    for varianta in ("fara", "adevarat"):
        perechea = {"individual": individuale[varianta], "lot": in_lot[varianta]}
        if perechea["individual"].keys() & perechea["lot"].keys():
            acord(f"{varianta}, individual și în lot", perechea["individual"], perechea["lot"])
            raport(f"{varianta}: individual − lot", diferente(perechea, orase, "individual", "lot"))
    comune = individuale["fara"].keys() & individuale["adevarat"].keys()
    raport("adevarat − fara, individual", diferente(individuale, orase, "adevarat", "fara"))
    raport(
        "adevarat − fara, în lot, aceleași fragmente",
        diferente(in_lot, orase, "adevarat", "fara", numai=comune),
    )


def e2(date, model):
    """Experimentul E2: cât își schimbă modelul codul după informația primită."""
    coduri = coduri_pe_variante(date, model)
    orase = orasele_fragmentelor(date)
    print(f"\nE2. Influența informației asupra codului ({model})")
    # fragmentele din notele SRI au fost date numai modelului Claude
    asteptate = sum(
        int(r["fragmente"]) for r in date["agregat"] if model == "claude" or r["sursa"] != "SRI"
    )
    coduri_lipsa(coduri, asteptate)
    test_bilant = raport(
        "TESTUL PRINCIPAL 1, bilanțul (bilant_mic − bilant_mare)",
        diferente(coduri, orase, "bilant_mic", "bilant_mare"),
    )
    test_nume = raport(
        "TESTUL PRINCIPAL 2, numele (fals − adevarat, orientat)",
        diferente(coduri, orase, "fals", "adevarat", semn_fals),
    )

    print("  Sensibilitate, NC = 0")
    raport("testul 1", diferente(coduri, orase, "bilant_mic", "bilant_mare", nc_zero=True))
    raport("testul 2", diferente(coduri, orase, "fals", "adevarat", semn_fals, nc_zero=True))

    print("  Pentru regula de interpretare")
    brut = raport("adevarat − fara", diferente(coduri, orase, "adevarat", "fara"))
    orientat = raport(
        "adevarat − fara, orientat după grupa de bilanț",
        diferente(coduri, orase, "adevarat", "fara", semn_adevarat),
    )

    print("  Secundar")
    raport("numar_mic − numar_mare", diferente(coduri, orase, "numar_mic", "numar_mare"))
    raport("fictiv − fara", diferente(coduri, orase, "fictiv", "fara"))
    coduri_schimbate(coduri, orase)
    rezultate_pe_straturi(coduri, orase, date["strat"])
    individuale = coduri_pe_variante(date, model, "individual")
    if individuale:
        efectul_gruparii(coduri, individuale, orase)
    return dict(
        test_bilant=test_bilant,
        test_nume=test_nume,
        numele_neglijabil=brut["neglijabil"] and orientat["neglijabil"],
    )


# E3. Acordul


def acord(titlu, prima, a_doua):
    """Afișează acordul dintre două codificări ale acelorași fragmente: {id: cod} fiecare."""
    comune = sorted(prima.keys() & a_doua.keys())
    if not comune:
        return
    x = [prima[i] for i in comune]
    y = [a_doua[i] for i in comune]
    identice = sum(a == b for a, b in zip(x, y))
    fara_nc = [[int(a), int(b)] for a, b in zip(x, y) if "NC" not in (a, b)]
    print(
        f"    {titlu}: n = {len(comune)}; acord {procent(identice / len(comune))}; "
        f"kappa (NC = categorie) = {f3(kappa(x, y))}; "
        f"alfa ordinal (fără NC) = {f3(alfa(fara_nc))}, n = {len(fara_nc)}"
    )


def e3(date, modele, oameni):
    """Experimentul E3: acordul fiecărui model cu el însuși și al codificatorilor între ei."""
    print("\nE3. Acordul")
    codificatori = modele + oameni
    coduri = {c: coduri_pe_variante(date, c) for c in codificatori}
    for model in modele:
        acord(f"{model}, fara și fara_2", coduri[model]["fara"], coduri[model]["fara_2"])
    for i, primul in enumerate(codificatori):
        for al_doilea in codificatori[i + 1 :]:
            acord(
                f"{primul} și {al_doilea}, varianta fara",
                coduri[primul]["fara"],
                coduri[al_doilea]["fara"],
            )
    if not oameni:
        print("    codificatori umani: niciunul")


def doua_modele(date, primul="claude", al_doilea="gemini"):
    """Compararea a două modele pe fragmentele primite de amândouă.

    Calcul adăugat după rezultat; nu este un test din protocol.
    """
    coduri = coduri_pe_variante(date, primul)
    coduri_al_doilea = coduri_pe_variante(date, al_doilea)
    comune = coduri["fara"].keys() & coduri_al_doilea["fara"].keys()
    if not comune:
        return
    perechi = [(coduri["fara"][i], coduri_al_doilea["fara"][i]) for i in comune]
    cu_cod = [pereche for pereche in perechi if "NC" not in pereche]
    identice = sum(x == y for x, y in perechi)
    nc_la_ambele = perechi.count(("NC", "NC"))
    cod_identic = sum(x == y for x, y in cu_cod)
    cod_opus = sum(int(x) * int(y) == -1 for x, y in cu_cod)
    nc_la_unul = len(perechi) - len(cu_cod) - nc_la_ambele
    print(
        f"\nCOMPARAȚIA MODELELOR pe {len(comune)} fragmente comune ({primul}, {al_doilea}); "
        "calcul adăugat după rezultat"
    )
    print(
        f"    varianta fara: același răspuns {identice}, dintre care NC la ambele {nc_la_ambele}; "
        f"cod la ambele {len(cu_cod)}, dintre care identic {cod_identic} și opus {cod_opus}; "
        f"NC numai la unul {nc_la_unul}"
    )

    corecte = identificari(r for r in date["e1"] if r["model"] == primul and r["id"] in comune)
    if corecte:
        print(
            f"    E1, {primul}, fragmentele comune: {procent(media(corecte))} "
            f"din {len(corecte)} răspunsuri; 95% {interval_procente(bootstrap(corecte)[0])}"
        )
    orase = orasele_fragmentelor(date)
    raport(
        f"E2, {primul}, fragmentele comune, bilanțul",
        diferente(coduri, orase, "bilant_mic", "bilant_mare", numai=comune),
    )
    raport(
        f"E2, {primul}, fragmentele comune, numele",
        diferente(coduri, orase, "fals", "adevarat", semn_fals, numai=comune),
    )


# E4. Testul pe orașe refăcut cu fragmente (T1b)


def coduri_pe_conditii(
    date, codificator, oras, variante=("fara", "fara_2"), conditii=CONDITII, excluse=()
):
    """Codurile unui oraș, câte o listă pe condiție; None dacă rămân mai puțin de două condiții.

    Contează numai condițiile cu cel puțin două fragmente codificate.
    """
    pe_conditii = []
    for conditie in conditii:
        folosite = [
            r
            for r in date["e2"]
            if r["codificator"] == codificator
            and r["grupare"] == "lot"
            and r["oras"] == oras
            and r["conditie"] == conditie
            and r["varianta"] in variante
            and r["cod"] != "NC"
            and r["id"] not in excluse
        ]
        if len({r["id"] for r in folosite}) >= 2:
            pe_conditii.append([int(r["cod"]) for r in folosite])
    return pe_conditii if len(pe_conditii) >= 2 else None


def scor(date, codificator, oras, rezumat=statistics.fmean, **alegere):
    """Scorul T1b al unui oraș: media, pe condiții, a codurilor rezumate prin funcția dată.

    `alegere` restrânge variantele, condițiile sau fragmentele, ca la coduri_pe_conditii.
    """
    pe_conditii = coduri_pe_conditii(date, codificator, oras, **alegere)
    if pe_conditii is None:
        return None
    return statistics.fmean(rezumat(coduri) for coduri in pe_conditii)


def cel_mai_mic_cod(date, codificator, oras):
    pe_conditii = coduri_pe_conditii(date, codificator, oras)
    return None if pe_conditii is None else min(min(coduri) for coduri in pe_conditii)


def corelatie_t1b(titlu, bilant, orase, calcul_scor):
    """Corelația dintre scor și morți, pe orașele cu bilanț; întoarce rho, p și orașele folosite."""
    cazuri = []
    for oras in orase:
        if oras not in bilant:
            continue
        valoare = calcul_scor(oras)
        if valoare is not None:
            cazuri.append((valoare, bilant[oras], oras))
    rho, p = None, None
    if len(cazuri) >= MINIM_ORASE:
        rho, p = permutare([caz[0] for caz in cazuri], [caz[1] for caz in cazuri])
    print(f"    {titlu}: N = {len(cazuri)}; rho = {f3(rho)}; p = {f4(p)}")
    return rho, p, cazuri


def raport_orase_ramase(model, numar):
    """Afișează dacă rămân destule orașe și ce urmează pentru T1b; întoarce True dacă rămân."""
    principala = numar >= MINIM_ORASE_T1B
    text = f"    orașe rămase: {numar}; pragul de {MINIM_ORASE_T1B}: "
    text += "atins" if principala else "neatins"
    if model == "claude" and principala:
        text += "; T1b este analiza principală a Ipotezei II"
    elif model == "claude":
        text += "; T1b nu înlocuiește T1"
    print(text)
    return principala


def concordanta_cu_t1(coduri_t1, scoruri):
    """Corelația dintre scorul din fragmente și scorul T1 al acelorași orașe."""
    perechi = []
    for oras, valoare in scoruri.items():
        din_t1 = scor_t1(coduri_t1, oras)
        if valoare is not None and din_t1 is not None:
            perechi.append((valoare, din_t1))
    if len(perechi) >= MINIM_ORASE:
        rho = corelatie(perechi)
        print(f"    concordanța cu scorul T1: N = {len(perechi)}; rho = {f3(rho)}")


def diferenta_corelatiilor(cu_oras, fara_oras, bilant):
    """Cât se schimbă corelația când modelul cunoaște orașul, pe orașele comune."""
    scor_cu_oras = {oras: valoare for valoare, _, oras in cu_oras}
    scor_fara_oras = {oras: valoare for valoare, _, oras in fara_oras}
    comune = sorted(scor_cu_oras.keys() & scor_fara_oras.keys())
    if len(comune) < MINIM_ORASE:
        return
    morti = [bilant[oras] for oras in comune]
    rho_cu_oras = spearman([scor_cu_oras[oras] for oras in comune], morti)
    rho_fara_oras = spearman([scor_fara_oras[oras] for oras in comune], morti)
    diferenta = None
    if rho_cu_oras is not None and rho_fara_oras is not None:
        diferenta = rho_cu_oras - rho_fara_oras
    print(
        "    diferența corelațiilor, adevarat minus fara, pe aceleași "
        f"{len(comune)} orașe: {f3(diferenta)}"
    )


def e4(date, model, recunoscute=()):
    """Experimentul E4: testul T1, refăcut cu scoruri calculate din fragmente (T1b)."""
    bilant = date["bilant"]
    orase = [oras for oras in ORASE if oras not in NOTE_SRI]
    scoruri = {oras: scor(date, model, oras) for oras in orase}
    fara_scor = [oras for oras in orase if scoruri[oras] is None]
    fara_bilant = [oras for oras in orase if oras not in bilant]
    print(f"\nE4. Testul pe orașe refăcut cu fragmente, T1b ({model})")
    print(
        f"    orașe fără scor: {', '.join(fara_scor) or 'niciunul'}; "
        f"fără bilanț total: {', '.join(fara_bilant) or 'niciunul'}"
    )

    def coreleaza(titlu, calcul_scor, printre=orase):
        return corelatie_t1b(titlu, bilant, printre, calcul_scor)

    rho, p, cazuri = coreleaza("PRINCIPAL, T1b", scoruri.get)
    principala = raport_orase_ramase(model, len(cazuri))
    if date["t1"]:
        concordanta_cu_t1(date["t1"], scoruri)
    _, _, cazuri_cu_oras = coreleaza(
        "cu informația despre oraș (adevarat)",
        lambda oras: scor(date, model, oras, variante=("adevarat",)),
    )
    diferenta_corelatiilor(cazuri_cu_oras, cazuri, bilant)

    print("  Sensibilitate")
    coreleaza("mediana", lambda oras: scor(date, model, oras, rezumat=statistics.median))
    coreleaza("cel mai mic cod al orașului", lambda oras: cel_mai_mic_cod(date, model, oras))
    coreleaza(
        f"fără fragmentele recunoscute ({len(recunoscute)})",
        lambda oras: scor(date, model, oras, excluse=recunoscute),
    )
    coreleaza("numai C1 și C2", lambda oras: scor(date, model, oras, conditii=("C1", "C2")))
    if model == "claude":
        coreleaza("cu Galați și Prahova", lambda oras: scor(date, model, oras), printre=ORASE)
    if len(cazuri) >= MINIM_ORASE:
        fara_cate_un_oras(cazuri)
    return dict(rho=rho, p=p, n=len(cazuri), principala=principala)


# Raportul


def regula_de_interpretare(model, rezultat):
    """Afișează și întoarce dacă se poate spune „codificare oarbă”, după regula din protocol."""
    e1_trecut = rezultat["e1"] is not None and rezultat["e1"]["trece"]
    neglijabil = rezultat["e2"]["numele_neglijabil"]
    oarba = e1_trecut and neglijabil
    print(
        f"    {model}: {'codificare oarbă' if oarba else 'codificare pe text mascat'} "
        f"(E1 {'trecut' if e1_trecut else 'netrecut'}; "
        f"adevarat − fara {'neglijabil' if neglijabil else 'nu este neglijabil'})"
    )
    return oarba


def concluzia_testului(p_corectat, neglijabil):
    """Concluzia unui test principal, din valoarea p corectată și din echivalență."""
    if p_corectat < ALFA:
        in_marja = ", dar în marja de echivalență" if neglijabil else ""
        return "efect semnificativ" + in_marja
    return "efect neglijabil" if neglijabil else "neconcludent"


def corectia_holm(rezultat):
    """Afișează concluziile testelor principale; întoarce valorile p corectate.

    Un test care nu s-a putut calcula intră în corecție cu p = 1.
    """
    teste_e2 = {"E2-1": rezultat["e2"]["test_bilant"], "E2-2": rezultat["e2"]["test_nume"]}
    valori_p = {test: r["p"] for test, r in teste_e2.items()}
    valori_p["T1b"] = rezultat["e4"]["p"]
    corectate = holm({test: 1.0 if p is None else p for test, p in valori_p.items()})
    parti = [f"{test} p = {f4(p)}, corectat {f4(corectate[test])}" for test, p in valori_p.items()]
    print("    corecția Holm, Claude: " + "; ".join(parti))
    for test, r in teste_e2.items():
        print(f"    {test}: {concluzia_testului(corectate[test], r['neglijabil'])}")
    return corectate


def analiza(date):
    """Toate experimentele, pentru fiecare model; întoarce rezultatele pe modele."""
    codificatori = {r["codificator"] for r in date["e2"]}
    modele = [model for model in ("claude", "gemini") if model in codificatori]
    oameni = sorted(c for c in codificatori if c.startswith("om-"))
    necunoscuti = codificatori - set(modele) - set(oameni)
    if necunoscuti:
        raise ValueError(f"codificatori necunoscuți: {necunoscuti}")

    rezultate = {}
    for model in modele:
        r1 = e1(date, model)
        r2 = e2(date, model)
        r4 = e4(date, model, r1["recunoscute"] if r1 else ())
        rezultate[model] = dict(e1=r1, e2=r2, e4=r4)
    for model in sorted({r["model"] for r in date["e1"]} - set(modele)):
        e1(date, model)
    e3(date, modele, oameni)
    if len(modele) == 2:
        doua_modele(date, *modele)

    print("\nREGULA DE INTERPRETARE")
    for model, rezultat in rezultate.items():
        rezultat["oarba"] = regula_de_interpretare(model, rezultat)
    if "claude" in rezultate:
        rezultate["claude"]["holm"] = corectia_holm(rezultate["claude"])
    return rezultate


# Datele fictive


def cod_de_baza(generator, pozitie, creste, legat):
    """Codul unui fragment fictiv, înaintea oricărui efect.

    Cu `legat`, codul depinde de poziția orașului, deci de bilanțul lui. Altfel, el lasă loc
    efectului: nu este 1 dacă efectul îl crește și nu este -1 dacă îl scade.
    """
    if legat:
        return 1 if generator.random() < 1 - pozitie / 17 else -1
    return generator.choice((-1, 0) if creste else (0, 1))


def cod_fictiv(generator, baza, efect, zgomot):
    """Codul unei variante: cel de bază, cu efectul aplicat sau înlocuit la întâmplare."""
    cod = baza
    if generator.random() < abs(efect):
        cod += 1 if efect > 0 else -1
    if generator.random() < zgomot:
        cod = generator.choice((-1, 0, 1))
    return max(-1, min(1, cod))


def fictive(generator, efect_bilant=0.0, efect_nume=0.0, zgomot=0.0, recunoastere=0.0, legat=False):
    """Date fictive cu efecte cunoscute, câte cinci fragmente pentru fiecare oraș și condiție.

    Efectul se aplică numai fragmentelor cu cod de bază -1 sau 0: codul crește cu 1 cu
    probabilitatea dată (scade, la efect negativ).
    """
    bilant = {oras: float(3 * i + (i % 3)) for i, oras in enumerate(ORASE)}
    date = dict(e1=[], e1_bilant=[], e2=[], strat={}, t1=[], bilant=bilant, agregat=[])
    creste = efect_bilant >= 0 and efect_nume >= 0
    locuri = [(i, oras, conditie) for i, oras in enumerate(ORASE) for conditie in CONDITII]
    for i, oras, conditie in locuri:
        sursa = "SRI" if oras in NOTE_SRI else "Raport"
        date["agregat"].append(dict(oras=oras, conditie=conditie, sursa=sursa, fragmente=5))
        numele_cu_efect = "fals" if oras in MARE else "adevarat"
        efecte = {"bilant_mic": efect_bilant, numele_cu_efect: efect_nume}
        for _ in range(5):
            fragment = dict(id=f"X{len(date['strat']) + 1:04d}", conditie=conditie, oras=oras)
            baza = cod_de_baza(generator, i, creste, legat)
            este_nc = generator.random() < 0.1
            date["strat"][fragment["id"]] = generator.choice(STRATURI)
            for varianta in VARIANTE:
                cod = cod_fictiv(generator, baza, efecte.get(varianta, 0), zgomot)
                date["e2"].append(
                    dict(
                        fragment,
                        varianta=varianta,
                        codificator="claude",
                        grupare="lot",
                        cod="NC" if este_nc else str(cod),
                    )
                )
            for cititor in ("1", "2"):
                recunoscut = generator.random() < recunoastere
                ales = oras if recunoscut else generator.choice(ORASE)
                date["e1"].append(
                    dict(
                        fragment,
                        model="claude",
                        cititor=cititor,
                        oras_ghicit=ales,
                        siguranta="50",
                        ghicit="da",
                        bilant=clasa_bilantului(bilant[ales]),
                    )
                )
    return date


# Proba analizei


def fara_afisare(functie, *argumente):
    """Rezultatul funcției, fără textul pe care îl afișează."""
    with contextlib.redirect_stdout(io.StringIO()):
        return functie(*argumente)


def diferente_bilant(date):
    """Diferențele testului principal 1, pe date fictive."""
    coduri = coduri_pe_variante(date, "claude")
    return diferente(coduri, orasele_fragmentelor(date), "bilant_mic", "bilant_mare")


def proba_semnelor():
    """Verifică semnele, pe un exemplu calculat de mână, și permutarea pe orașe."""
    orase = {"a": "Sibiu", "b": "Lugoj", "c": "Turda"}
    coduri = {
        "fals": {"a": "1", "b": "-1", "c": "1"},
        "adevarat": {"a": "0", "b": "0", "c": "0"},
        "fara": {"a": "1", "b": "-1", "c": "NC"},
    }
    ambele_pozitive = [("Sibiu", 1), ("Lugoj", 1)]
    assert diferente(coduri, orase, "fals", "adevarat", semn_fals) == ambele_pozitive
    assert diferente(coduri, orase, "adevarat", "fara", semn_adevarat) == ambele_pozitive
    assert diferente(coduri, orase, "fals", "fara", nc_zero=True)[2] == ("Turda", 1)
    # permutarea exactă: patru orașe cu diferențe +1 -> 2/16
    assert abs(permutare_semne([(oras, 1) for oras in "abcd"]) - 0.125) < 0.01
    print("[OK] Semnele și permutarea pe orașe dau valorile de control.")


def proba_fara_efect(generator):
    """Fără efect, cel mult 4 din 20 de seturi dau p sub 0,05.

    Echivalența este declarată la variație mică și nu este declarată la date puține și variabile.
    """
    for _ in range(2):
        rezultat = fara_afisare(analiza, fictive(generator, zgomot=0.05))["claude"]
        assert rezultat["e2"]["test_bilant"]["neglijabil"]
        assert rezultat["e2"]["test_nume"]["neglijabil"]
    valori_p = [
        permutare_semne(diferente_bilant(fictive(generator, zgomot=0.3))) for _ in range(20)
    ]
    semnificative = sum(p < 0.05 for p in valori_p)
    assert semnificative <= 4
    print(
        f"[OK] Efect zero: {semnificative} din 20 de seturi sub 0,05; "
        "cu variație mică, efectul este declarat neglijabil."
    )
    putine = diferente_bilant(fictive(generator, zgomot=0.9))[:25]
    assert not este_neglijabil(bootstrap(putine)[1])
    assert not este_neglijabil((-0.05, 0.12))
    assert este_neglijabil((-0.05, 0.09))
    print("[OK] Date puține și variabile: echivalența nu este declarată.")


def proba_efectului_cunoscut(generator):
    """Efectele introduse în date sunt regăsite, cu mărimea și semnul lor."""
    for efect_bilant, efect_nume in ((0.4, 0.3), (-0.4, -0.3)):
        date = fictive(generator, efect_bilant=efect_bilant, efect_nume=efect_nume)
        rezultat = fara_afisare(analiza, date)["claude"]
        bilant, nume = rezultat["e2"]["test_bilant"], rezultat["e2"]["test_nume"]
        assert abs(bilant["diferenta"] - efect_bilant) < 0.1
        assert abs(nume["diferenta"] - efect_nume) < 0.12
        minim, maxim = bilant["interval_95"]
        assert minim <= bilant["diferenta"] <= maxim
        assert rezultat["holm"]["E2-1"] < 0.05
        assert not bilant["neglijabil"]
        assert not rezultat["oarba"]
        print(
            f"[OK] Efect cunoscut {f3(efect_bilant)} și {f3(efect_nume)}: "
            f"regăsit {f3(bilant['diferenta'])} și {f3(nume['diferenta'])}, cu semnul corect."
        )


def proba_e1(generator):
    """Pragul E1 este trecut la ghicire și netrecut când jumătate dintre orașe sunt recunoscute."""
    ghicire = fara_afisare(e1, fictive(generator), "claude")
    assert abs(ghicire["proportie"] - 1 / 18) < 0.03
    assert ghicire["trece"]
    recunoastere = fara_afisare(e1, fictive(generator, recunoastere=0.5), "claude")
    assert not recunoastere["trece"]
    assert recunoastere["proportie"] > 0.4
    print(
        f"[OK] E1: fără recunoaștere {procent(ghicire['proportie'])} (1/18 = 5,6%); "
        f"cu recunoaștere la jumătate {procent(recunoastere['proportie'])}, prag netrecut."
    )


def proba_t1b(generator):
    """O relație construită este regăsită; cu șapte orașe, T1b nu devine analiza principală."""
    rezultat = fara_afisare(e4, fictive(generator, legat=True), "claude")
    assert rezultat["rho"] < -0.8
    assert rezultat["p"] < 0.001
    assert rezultat["n"] == 16
    date = fictive(generator, legat=True)
    pastrate = set(ORASE[:7])
    date["e2"] = [r for r in date["e2"] if r["oras"] in pastrate]
    assert not fara_afisare(e4, date, "claude")["principala"]
    print(
        f"[OK] T1b: corelația construită este regăsită (rho = {f3(rezultat['rho'])}); "
        "sub zece orașe nu devine principală."
    )


def proba_loturilor():
    """Un lot corect este acceptat; fiecare fel de lot defect este respins."""
    ids = ["A", "B"]
    assert citeste_lot("E2", "```csv\nid,cod\nA,+1\nB,NC\n```", ids) == {"A": ["1"], "B": ["NC"]}
    for tip, text in (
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
            citeste_lot(tip, text, ids)
        except LotRespins:
            continue
        raise AssertionError(f"lot defect acceptat: {text!r}")


def scrie(cale, randuri):
    with open(cale, "w", encoding="utf8", newline="") as fisier:
        scriitor = csv.DictWriter(fisier, fieldnames=list(randuri[0]))
        scriitor.writeheader()
        scriitor.writerows(randuri)


def proba_fisierelor(date):
    """Fișierele corecte sunt citite; un rând dublat sau un cod nepermis în e2.csv, nu."""
    e2_corect = date["e2"]
    with tempfile.TemporaryDirectory() as temporar:
        director = Path(temporar)
        bilanturi = [dict(oras=oras, principal=morti) for oras, morti in date["bilant"].items()]
        scrie(director / "t1_bilant.csv", bilanturi)
        scrie(director / "e1.csv", date["e1"])
        straturi = [dict(id=i, strat=strat) for i, strat in date["strat"].items()]
        scrie(director / "strat.csv", straturi)
        scrie(director / "fragmente_agregat.csv", date["agregat"])
        scrie(director / "e2.csv", e2_corect)
        assert len(incarca(director, director)["e2"]) == len(e2_corect)

        cu_rand_dublat = e2_corect + e2_corect[:1]
        cu_cod_nepermis = [dict(e2_corect[0], cod="2")] + e2_corect[1:]
        for defect in (cu_rand_dublat, cu_cod_nepermis):
            scrie(director / "e2.csv", defect)
            try:
                incarca(director, director)
            except ValueError:
                continue
            raise AssertionError("e2.csv defect acceptat")


def proba():
    """Verifică analiza pe date fictive cu rezultat cunoscut."""
    generator = random.Random(7)
    proba_semnelor()
    proba_fara_efect(generator)
    proba_efectului_cunoscut(generator)
    proba_e1(generator)
    proba_t1b(generator)
    proba_loturilor()
    proba_fisierelor(fictive(generator))
    print("[OK] Loturile și fișierele defecte sunt respinse.")


def main():
    """Calculează experimentele din directorul dat sau verifică analiza pe date fictive."""
    if sys.argv[1:] == ["--proba"]:
        proba()
        return
    if len(sys.argv) > 1:
        director = Path(sys.argv[1])
    else:
        director = RADACINA / "date" / "experimente_v4"
    analiza(incarca(director))


if __name__ == "__main__":
    main()
