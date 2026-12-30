---
id: HIP-016
titlu: "Garnizoanele majore, cadrele de Securitate și frontiera cu URSS: test pe 40 de județe al distribuției morților de după 22 decembrie 1989"
statut: activă
versiune: "v4.4"
ipoteza: "Ipoteza I. În datele pe județe, decesele de după 22 decembrie sunt asociate cu prezența garnizoanelor majore; între județele cu garnizoane nu apare o corelație cu efectivele Securității județene."
verdict: "Asociere robustă în date, pe baza unei liste de garnizoane stabilite de autor; nu este confirmată pe date independente și nu arată cauza."
incadrare: "capitolul 8, Figura 18, împreună cu HIP-018; Anexa A.1"
nivel_evidenta: "asociere statistică robustă pentru garnizoanele majore; exploratoriu sau nesemnificativ pentru celelalte variabile"
tip_corelatie: "cuantificat aici"
data_formulare: "2026-12-21"
surse_primare:
  - OFF-2019-parchet-militar-rechizitoriu
  - PRM-1989-sri-fond-11408-vol9-efective-dss
  - PRM-1989-sri-fond-11408-vol2
  - PRM-1989-sri-fond-11408-vol3
  - OFF-1994-comisia-senatoriala-part7-national
ipoteze_conexe: [HIP-005, HIP-010, HIP-017, HIP-018, HIP-019, HIP-024]
---

# HIP-016 — Garnizoanele majore, cadrele de Securitate și frontiera cu URSS (test pe 40 de județe)

**Locul în lucrare (v4.7):** Ipoteza I. În datele pe județe, decesele de după 22 decembrie sunt asociate cu prezența garnizoanelor majore; între județele cu garnizoane nu apare o corelație cu efectivele Securității județene; capitolul 8, Figura 18, împreună cu HIP-018; Anexa A.1.

**Verdict:** Asociere robustă în date, pe baza unei liste de garnizoane stabilite de autor; nu este confirmată pe date independente și nu arată cauza.

## 1. Enunțul ipotezei

În cele `40` de județe din provincie au fost înregistrați după `22 decembrie 1989` `373` de morți și `976` de răniți, din totalul național de `853` de morți și `2.157` de răniți. Ipoteza este că distribuția morților este asociată cu garnizoanele majore mai strâns decât cu numărul cadrelor de Securitate din județ.

1. **Garnizoanele majore.** Cele `18` județe cu garnizoane majore concentrează `347` dintre cei `373` de morți (`93,0%`). Media este de `19,28` morți pe județ, față de `1,18` în celelalte `22` (`p_mean = 0,0001`; `p_rank = 0,0001`; `p = 0,0007` după corecția Holm). Rezultatul arată o asociere, nu o cauză. Au fost considerate majore garnizoanele cu un comandament de armată, de divizie sau de marină, cu o bază aeriană importantă, o școală militară de ofițeri ori unități de blindate sau de rachete antiaeriene. Lista este stabilită de autor, după explorarea acelorași date: Arad, Bacău, Bihor, Brașov, Brăila, Buzău, Caraș-Severin, Cluj, Constanța, Dâmbovița, Dolj, Hunedoara, Iași, Mureș, Prahova, Sibiu, Timiș și Vrancea.
2. **Armele distribuite civililor.** Cele patru județe în care este consemnată distribuirea (Arad, Brașov, Brăila, Cluj/Turda) au în medie `33,50` morți, față de `6,64` în rest (`p_rank = 0,0016`). Toate patru au însă garnizoane majore. Față de celelalte județe cu garnizoane majore, diferența nu este semnificativă (`33,50` față de `15,21`; `p_rank = 0,0833`).
3. **Cadrele de Securitate.** Pe toată provincia există o corelație moderată (`r = 0,313`; `ρ = 0,411`, `p = 0,0089`; `0,0356` după corecția Holm). Între cele `18` județe cu garnizoane majore ea nu se mai observă (`r = −0,005`; `ρ = −0,068`), nici între celelalte `22` (`ρ = 0,041`; `p = 0,85`); cu `18` cazuri, un efect moderat nu poate fi exclus.
4. **Frontiera cu URSS.** Cele șapte județe (Maramureș, Suceava, Botoșani, Iași, Vaslui, Galați, Tulcea) au avut împreună `3` morți (`p_rank = 0,0285`), dar diferența nu este semnificativă după corecție (`p = 0,0856`). Șase dintre ele nu au garnizoane majore, astfel încât cei doi factori nu pot fi separați.

**Ce nu arată testul.** Variabila „cadre DSS” cuprinde numai cadrele teritoriale (ofițeri, maiștri militari și subofițeri) din `SRI Vol. 9`, p. 4. Nu include Trupele de Securitate, USLA și Direcția a V-a. Testul nu permite deci concluzii asupra rolului acestor structuri. Datele nu identifică autorii focurilor și nu exclud grupuri mici de trăgători.

**Cum poate fi infirmată:** printr-un model care include, alături de populația urbană, efectivele reale ale MApN și în care asocierea cu garnizoanele majore dispare, sau printr-o listă de garnizoane majore întocmită independent care dă alt rezultat.

---

## 2. Surse și date

### A. Morții și răniții pe județe
- **Situația pe județe reținută în rechizitoriu:** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L2552–L2571]`
  > *"După data de 22 decembrie 1989, au decedat 853 de persoane. [...] Din total, 2157 au fost rănite după data de 22 decembrie 1989. Situaţia pe judeţele ţării, ulterior datei de 22 decembrie 1989, se prezintă astfel: jud. Alba – 11 decedaţi, 22 răniţi; jud. Arad – 19 decedaţi, 35 răniţi [...] jud. Brăila – 35 decedaţi, 81 răniţi; jud. Braşov – 68 decedaţi, 147 răniţi; Bucureşti – 409 decedaţi, 1079 răniţi; jud. Buzău – 26 decedaţi, 57 răniţi [...] jud. Galaţi – 2 decedaţi, 2 răniţi [...] jud. Iaşi – 1 decedat, 1 rănit; Ilfov – 71 decedaţi, 102 răniţi [...] jud. Prahova - 1 rănit; jud. Sibiu – 86 decedaţi, 241 răniţi; jud. Timiş – 19 decedaţi, 79 răniţi"*
- **Efectivele DSS:** `5.438` de cadre în cele `41` de structuri teritoriale (`Vol. 9`, p. 4) și `16` cadre decedate, niciunul în Moldova (`Vol. 9`, p. 5). Tabelele au fost verificate vizual pe imaginile scanate. Prelucrarea se află în [analyze_macro_hypotheses.py](../scripturi/analyze_macro_hypotheses.py).

![Figura 18 — Morții de după 22 decembrie pe județe și testul efectivelor județene ale Securității (HIP-016)](../figuri/fig1_harta_romania_hip016.png)

### B. Comparația pe grupuri de județe (`N = 40`)

| Grup de județe | Județe | Cadre DSS (`22.12`) | Morți după 22 dec. | Medie / județ | Morți / 100 DSS | Test (`20.000` de permutări) |
|---|---:|---:|---:|---:|---:|---|
| **Garnizoane majore MApN** | 18 | 2.859 | 347 (`93,0%`) | 19,28 | 12,14 | `p_mean = 0,0001`, `p_rank = 0,0001` |
| Fără garnizoane majore | 22 | 2.009 | 26 (`7,0%`) | 1,18 | 1,29 | referință |
| **Arme distribuite civililor** (AR, BV, BR, CJ/Turda) | 4 | 658 | 134 | 33,50 | 20,36 | `p_mean = 0,0110`, `p_rank = 0,0016`; între garnizoane majore `0,0833` |
| **Frontiera cu URSS** (MM, SV, BT, IS, VS, GL, TL) | 7 | 811 | 3 | 0,43 | 0,37 | `p_mean = 0,1069`, `p_rank = 0,0285`; după corecție `0,0856` |
| **Moldova istorică** (SV, BT, IS, NT, BC, VS, VN, GL) | 8 | 934 | 6 | 0,75 | 0,64 | `p_rank = 0,0576` |
| **Transilvania** | 11 | 1.394 | 190 | 17,27 | 13,63 | descriptiv |
| **Distrugerea arhivelor DSS** (AR, AG, GR, HR, HD, IL, MH, SJ) | 8 | 813 | 38 | 4,75 | 4,67 | `p_mean = 0,4820`, `p_rank = 0,5672` (neconcludent) |

### C. Distrugerea arhivelor
În opt județe este consemnată distrugerea unor documente în jurul zilei de `22 decembrie`. Numai pentru cinci dintre ele sursele menționează explicit arderea. Giurgiu scrie „distruse din ordin”, iar Ialomița și Sălaj „distruse”, fără să menționeze focul. Grupul are în medie `4,75` morți, față de `10,47` în celelalte `32` de județe; diferența nu este semnificativă (`p_rank = 0,5672`), dar cu opt județe testul are putere redusă. Sibiul, unde arhiva a ars odată cu clădirea, fără un ordin cunoscut, și Sighetu Marmației, unde documentele au fost arse la pătrunderea unor grupuri în sediu, nu au fost incluse în grup. Rezultatul este neconcludent: nu arată o legătură și nici nu o exclude. Detaliile sunt în [HIP-024](HIP-024-revolta-invizibila-ardere-arhive-contraspionaj-vol10-12-13.md).

---

## 3. Verificări și limite

1. **Sursele.** Bilanțul victimelor provine din rechizitoriul din `2019` (`T3`), iar efectivele DSS din documente ale SRI (`T1`). Rechizitoriul este un act de acuzare, nu o hotărâre judecătorească. Pentru Harghita și Covasna, el indică un singur total, de doi morți; în setul de date este atribuit câte unul fiecărui județ.
2. **Variabile care lipsesc.** Efectivele militare nu sunt incluse în model; populația urbană este controlată printr-un test suplimentar (v3.8).
3. **Garnizoane cu puține victime.** Patru dintre cele `18` județe cu garnizoane majore au avut cel mult un mort (Prahova `0`, Bacău `0`, Bihor `1`, Iași `1`). Prezența unei garnizoane nu este deci suficientă pentru un bilanț ridicat. Condițiile locale sunt discutate în [HIP-019](HIP-019-anatomia-pacii-perechi-oglinda-4-comutatoare.md).
4. **Stabilitatea rezultatului.** Asocierea cu garnizoanele majore se menține în toate cele cinci variante de robustețe (`p_rank ≤ 0,0001`) și la recodificarea, pe rând, a fiecărei garnizoane (pondere între `70,0%` și `93,0%`; `p_rank ≤ 0,0002`). Ea se menține și pe a doua statistică a deceselor, publicată de Marin (2010): pentru decesele din 23–31 decembrie, `305` din `342` (`89,2%`; `p_mean = 0,0001`), iar în cele cinci variante stabilite înaintea calculului, dar după o primă lectură a tabelului, între `85,6%` și `89,7%` (`date/protocol_repetare_ipoteza1.md`); repetarea este un control al robusteții, nu un test pe date necunoscute. Cele două statistici numără, în mare parte, aceleași victime, deci repetarea nu este o confirmare independentă. Capitala este analizată separat, în [HIP-020](HIP-020-anatomia-bucurestiului-480-morti.md), pentru că o singură valoare extremă ar domina corelațiile.
5. **Frontiera de est.** Datele nu susțin o acțiune la frontiera cu URSS, dar efectul nu poate fi separat de lipsa garnizoanelor majore. Vezi [HIP-005](HIP-005-anatomia-cifrelor-turisti-sovietici.md) și [HIP-010](HIP-010-interventia-sovietica-si-contradictia-t0.md).
6. **Statut față de literatură.** Faptul că cele mai multe decese sunt ulterioare zilei de `22 decembrie` (`853` din `1.006`, potrivit rechizitoriului din `2019`) este cunoscut. Concentrarea lor în marile centre administrative, care aveau de obicei garnizoane, a fost observată de Siani-Davies (1995, p. 87); aici este testată statistic pentru județele cu garnizoane majore.

---

## 4. Verificări viitoare
1. Un model cu efectivele MApN din decembrie 1989, unitățile antiaeriene și populația urbană a fiecărui județ.
2. O listă a garnizoanelor majore întocmită independent, de o persoană care nu cunoaște bilanțul.
3. Date despre Trupele de Securitate, USLA și unitățile centrale ale DSS (`5.966` de cadre la București), absente din testul județean.

---

## 5. Corecții față de v3.1
- Efectivele DSS nu mai sunt prezentate ca infirmare a tezei despre Securitate.
- Armele la civili și frontiera cu URSS nu mai sunt prezentate ca efecte de sine stătătoare.
- Distrugerea arhivelor trece de la „fără corelație” la „neconcludent”. Afirmația că niciunul dintre primele șase județe după numărul de morți nu a distrus arhive a fost retrasă: Aradul, inclus în grup, are `19` morți, la fel ca Timișul. A fost retrasă și afirmația că la Sălaj ar fi fost ars un dosar; sursa scrie numai „distruse”.
- Totalurile cadrelor DSS pe grupuri au fost refăcute după setul de date: `2.859` (garnizoane majore), `2.009` (celelalte județe) și `813` (distrugerea arhivelor), în loc de `2.863`, `2.005` și `805`.
- Au fost eliminate comparația dintre șase și patru județe alese după cunoașterea bilanțului și ponderea populației Moldovei, care nu avea sursă în corpus.

## Completări în v3.8

După controlul populației urbane din 1992 (`date/populatie_urbana_1992.csv`), corelația de rang dintre statutul de garnizoană și numărul morților scade de la `0,674` la `0,587` (`p = 0,0002`; `40` de județe). Testul este suplimentar și nu face parte din familia corectată Holm; calculul se află în secțiunea 7 din `analyze_macro_hypotheses.py`.
