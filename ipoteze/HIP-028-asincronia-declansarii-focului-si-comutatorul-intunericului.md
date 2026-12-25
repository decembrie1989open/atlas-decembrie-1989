# HIP-028: Asincronia de 29–58 de ore a debutului focului terestru (22–24 dec. 1989) și comutatorul întunericului (13/14 orașe după apus, p_2s = 0,0237 / p_1s = 0,0139) — Infirmarea „Orei H” sincronizate și a undei geografice

- **Status:** `candidat_nou` (Working Paper v3.1 — Pilonul III, Ipoteza IX · `Test B`, reproductibil prin `scripturi/analyze_pillar2_pillar3.py`)
- **Pilon / Modul:** Audit Computațional Transversal — Dinamică crono-spațială a declanșării Fazei 2 (`14` orașe cu oră/interval documentat + `3` orașe de control)
- **Surse principale (`100%` non-SRI):** `OFF-1994 Partea III, IV, V, VI, VII, VIII` (`T2`), `OFF-2019` (`T3`), `DOS-2011-cedo-asociatia-21-decembrie` (`T3`, CEDO).

---

## 1. Enunț testabil (susceptibil de verificare și infirmare)

Două modele concurente domină explicațiile clasice ale izbucnirii violențelor din Faza 2 (după fuga lui Nicolae Ceaușescu, `22 dec. 12:08`): (a) **modelul „Orei H” coordonate** (o rețea centralizată de teroriști ar fi declanșat atacurile sincronizat la semnal în seara de `22 dec.`); și (b) **modelul undei geografice** (violența s-ar fi propagat concentric dinspre București sau Timișoara).

Extragerea exhaustivă a **orei exacte a primului foc terestru de Faza 2** pentru toate cele **`14` orașe** cu datare explicită din corpusul oficial (`13` cu oră exactă + `Constanța` cu interval „noaptea 22/23”) infirmă ambele modele și identifică un **mecanism stocastic guvernat de întuneric, pregătire mediatică și scântei locale aleatorii**:

1. **Infirmarea „Orei H” coordonate (dispersie de `28,75 – 57,75` ore):** Debutul focului terestru nu este sincronizat, ci se întinde de la **`22 dec. 12:15`** (Sibiu) și **`22 dec. 18:00`** (Hunedoara) până la **`23 dec. 17:00`** (Brăila — la **`22,5` ore după București**) și **`24/25 dec. noaptea`** (Caransebeș — la **`~54` ore după București**), cu o mediană la **`22 dec. 23:00`** și un interval intercuartilic **`IQR = 8,0` ore** (`18:30 → 02:30`).
2. **Infirmarea undei geografice (`Spearman ρ = −0,175` pe `N = 12` orașe cu oră exactă; `ρ = −0,318` pe `N = 11` provinciale față de București):** Nu există propagare spațială dinspre Capitală și nici dinspre Timișoara (`ρ = +0,385`, nesemnificativ): orașe aflate la `75–183` km de București (`Târgoviște 00:15`, `Brașov 02:30`, `Brăila 23 dec. 17:00`) au deschis focul cu **`6` până la `22,5` ore mai târziu** decât orașe aflate la `293–409` km (`Hunedoara 18:00`, `Timișoara ~18:15`).
3. **Semnificația exploratorie a „comutatorului întunericului” (`13 / 14 = 92,9%` după apus; `p_1s = 0,0139`, `p_2s = 0,0237`; sensibilitate `N = 12`: `11/12`, `p_1s = 0,0307`, `p_2s = 0,0395`):** Pe `22 decembrie 1989` (solstițiul de iarnă, apus `~16:45`, răsărit `~07:50`), întunericul acoperă `15,08 / 24` ore (`62,8%`). Cu **o singură excepție diurnă** (`Sibiu 12:15`, declanșată de fractura sediu-la-sediu imediat după anunțul morții lui Milea), **toate celelalte `13` orașe (`92,9%`) au deschis focul terestru după lăsarea întunericului** (`p_1s = 0,0139`, test exact **bilateral `p_2s = 0,0237`**; pe fereastra efectivă de risc post-fugă `22 dec. 12:08 → 23 dec. 17:00`, unde noaptea ocupă `52,2%`, `p_1s = 0,00155`). *Notă metodologică (`F2` confounder):* pe `22 dec.`, lăsarea întunericului (`16:45`) se suprapune temporal peste valul de alarme TVR (`18:30–20:30`), astfel că din `N = 14` orașe cele două mecanisme (vizibilitate nocturnă și alarmare TV) nu pot fi separate pur statistic, ci acționează conjugat.
4. **Secvența TVR (`20:30–21:00`) + scântei locale documentate:** **`9` din `14` orașe (`64,3%`)** au intrat în foc abia **după** valul de alarme de pe TVR (`20:30–21:00`: *„la CCA lupte între Securitate și Armată”*, *„2.000 de teroriști spre TV”*, `OFF-1994 Partea IV L903–918`). În două dintre cele mai sângeroase focare provinciale, documentele judiciare identifică explicit **scânteia locală minoră** care a declanșat canonada generală: la **Arad (`22 dec. 23:00`)**, primul cartuș a fost tras de `cpt. Memetea` *ca avertisment pentru a se face liniște la sediu* (`Partea VII L96`); la **Brașov (`23 dec. 02:30`)**, primul foc a fost tras de un militar de la `UM 01181` asupra unei *Dacii 1300 albe* (coroborat în `CEDO L90` cu focurile civilului `I.E.`, cu trupe nedormite din noaptea `21/22` și civili chemați de TVR chiar în centrul focului încrucișat).

---

## 2. Tabelul complet al orelor de declanșare (`N = 14` orașe + `3` controale negative)

| Oraș | Debut foc terestru F2 | Distanță București (km) | După apus (`~16:45`)? | După valul TVR (`20:30`)? | Declanșator / context documentat (`OFF-1994` / `OFF-2019` / `CEDO`) |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Sibiu** | `22 dec. 12:15` | `215` | Nu (zi) | Nu | Fractură sediu-la-sediu `IJMI–UM 01512` după anunțul morții lui Milea |
| **Hunedoara** | `22 dec. 18:00` | `293` | **Da** | Nu | Ținte aeriene luminoase + atacuri terestre (`P7 L781`) |
| **Timișoara** | `22 dec. ~18:15` | `409` | **Da** | Nu | *„Odată cu lăsarea întunericului”* (`P3 L351`) |
| **București** | `22 dec. 18:30` | `0` | **Da** | Nu | Piața Palatului, la `30` min. după ordinul MApN de blindate (`OFF-2019 L2865`) |
| **Buzău** | `22 dec. 19:00` | `98` | **Da** | Nu | Tiruri asupra `UM 02233` din pădurea Crâng (`P7 L208`) |
| **Reșița** | `22 dec. 22:00` | `343` | **Da** | **Da** | Foc asupra unităților militare din garnizoană (`P7 L808`) |
| **Arad** | `22 dec. 23:00` | `421` | **Da** | **Da** | **Scânteie documentată:** `1` cartuș avertisment `cpt. Memetea` → foc masiv la `24:00` (`P7 L96–98`) |
| **Constanța** | `noaptea 22/23 dec.` | `203` | **Da** | **Da** | Tir antiaerian/naval + fratricid `Eforie Sud` (`P7 L657–679`) |
| **Târgoviște** | `23 dec. 00:15` | `75` | **Da** | **Da** | Foc asupra `UM 01417` unde erau deținuți soții Ceaușescu (`P7 L904`) |
| **Turda** | `23 dec. 02:00` | `299` | **Da** | **Da** | Foc asupra `UM 01291` pe ceață densă (`P7 L847–848`) |
| **Brașov** | `23 dec. 02:30` | `141` | **Da** | **Da** | **Scânteie documentată:** `1` foc avertisment Dacia 1300 albă (`UM 01181`) / civil `I.E.` (`P7 L316`; `CEDO L90`) |
| **Craiova** | `23 dec. 05:30` | `183` | **Da** | **Da** | Foc terestru după seara de zvonuri din `22 dec.` (`P7 L718, L730`) |
| **Brăila** | `23 dec. 17:00` | `173` | **Da** | **Da** | La `22,5` ore după București, exact la apusul din `23 dec.` (`P7 L166`) |
| **Caransebeș** | `24/25 dec. noaptea` | `324` | **Da** | **Da** | Primul foc automat terestru abia în a treia noapte, `0` victime (`P7 L703`) |
| *Controale negative:* | *Cluj-Napoca, Tg. Mureș, Lugoj* | — | — | — | *`0` atacuri teroriste F2 consemnate (`P5 L398`, `P7 L762, L888`)* |

---

## 3. Dovezi verbatim verificate programatic (`audit_corpus.py`)

- **Timișoara (`22 dec.`, lăsarea întunericului):** `[OFF-1994-comisia-senatoriala-part3-timisoara | T2 | L351-L351]`
  > "Odată cu lăsarea întunericului, în municpiul Timişoara au început să răsune în diferite puncte ale oraşului, din nou, focuri de armă provocând panică şi derută în rândul armatei şi a populaţiei."
- **Valul de alarme TVR (`22 dec. 20:30–21:00`):** `[OFF-1994-comisia-senatoriala-part4-bucuresti | T2 | L903-L918]`
  > "Odată cu lăsarea întunericului în jurul orei 2030-2100 încep să se anunţe pe post acţiuni de luptă [...] teroriştii se îndreaptă spre TV, armata să-şi facă datoria"
- **Buzău (`22 dec. 19:00`) și Reșița (`22 dec. 22:00`):** `[OFF-1994-comisia-senatoriala-part7-national | T2 | L208-L208]`
  > "Cu începere de la orele 1900 şi până în zorii zilei următoare, U.M. 02233 Buzău a fost ţinta tirurilor diversioniste, executate din pădurea Crâng."
- **Reșița (`22 dec. 22:00`):** `[OFF-1994-comisia-senatoriala-part7-national | T2 | L808-L808]`
  > "Începând cu orele 2200, asupra unităţilor militare din garnizoană s-a descins foc real şi simulat cu armament, individual."
- **Arad (`22 dec. 23:00` — scânteia focului de avertisment `cpt. Memetea`):** `[OFF-1994-comisia-senatoriala-part7-national | T2 | L96-L98]`
  > "După orele 2300 au fost trase primele focuri de armă. Mr, Marcu afirmă ca primul cartuş a fost tras – cu aprobarea sa – de cpt. Memetea ca avertisment, pentru a se face linişte la sediu."
- **Brașov (`23 dec. 02:30` — Dacia 1300 albă + confirmare CEDO asupra civililor chemați de TVR):** `[OFF-1994-comisia-senatoriala-part7-national | T2 | L316-L316]`
  > "În ziua de 23 decembrie 1989, orele 230, în municipiul Braşov s-a tras primul foc de la depozitul Apărării Civile, de către 1 militar de la U.M. 01181, asupra unei maşini, DACIA 1300 albă"
- **CEDO 2011 — mecanismul declanșării focului încrucișat la Brașov (`23 dec.`):** `[DOS-2011-cedo-asociatia-21-decembrie | T3 | L86-L90]`
  > "au răspuns apelului televiziunii naţionale care le-a cerut să iasă în stradă [...] Toţi aceşti civili au fost prinşi în mijlocul tragerilor încrucişate ale militarilor care ocupau poziţii opuse [...] a fost suficient ca civilul I.E. să tragă primele focuri în direcţia persoanelor pe care le considera suspecte pentru ca toţi militarii care se aflau în centru să declanşeze focul la rândul lor, fără un ordin"
- **Brăila (`23 dec. 17:00` — decalaj `22,5` ore față de București) și Caransebeș (`24/25 dec.`):** `[OFF-1994-comisia-senatoriala-part7-national | T2 | L166-L166]`
  > "În ziua de 23 decembrie 1989, orele 1700 asupra unităţilor militare şi a obiectivelor apărate de revoluţionari şi armată, persoane rămase neidentificate au acţionat"
- **Caransebeș (`24/25 dec. noaptea`):** `[OFF-1994-comisia-senatoriala-part7-national | T2 | L703-L703]`
  > "În noaptea de 24 spre 25 decembrie 1989, asupra unităţilor militare din Caransebeş s-a acţionat pentru prima dată cu foc de armă automată."

---

## 4. Ipoteză alternativă și condiții de infirmare

- **Ipoteza alternativă (tactică intenționată nocturnă):** Un susținător al tezei grupurilor diversioniste ar putea argumenta că eventualii atacatori au ales deliberat întunericul (`13/14` orașe după apus) pentru camuflaj tactic. Totuși, **tactica nocturnă nu explică de ce Brăila a așteptat până în a doua seară (`23 dec. 17:00`), Caransebeș până în a treia noapte (`24/25 dec.`), iar la Arad (`23:00`) și Brașov (`02:30`) primele focuri au fost trase de proprii militari/civili în stare de panică**, cu `0` atacatori capturați.
- **Condiții de infirmare:** Dacă jurnalele de luptă primare ale tuturor celor `41` de garnizoane județene (fondul MApN nepublicat integral) ar arăta atacuri armate reale declanșate simultan în intervalul `18:00–19:00` pe `22 dec.` și în orașele în care rapoartele `1994/2019` consemnează debutul abia pe `23–24 dec.`, asincronia de `29–58` ore ar fi infirmată.

---

## 5. Protocolul celor 5 Filtre (`F1–F5`)

- **F1 (Stratificare & bias):** `100%` surse non-SRI (`OFF-1994`, `OFF-2019`, `DOS-2011 CEDO`); elimină biasul instituțional `T1`.
- **F2 (Confounders):** Recunoaște explicit suprapunerea temporală dintre lăsarea întunericului (`16:45`) și difuzarea alarmelor TVR (`18:30–20:30`), precum și caracterul exploratoriu al pragului `p_2s = 0,0237` în contextul testărilor multiple.
- **F3 (Control negativ):** Include `3` controale negative provinciale (`Cluj-Napoca`, `Târgu-Mureș`, `Lugoj`) fără atacuri F2 + excepția diurnă `Sibiu 12:15`.
- **F4 (Reproductibilitate & sensibilitate):** Reproductibil integral prin `python3 scripturi/analyze_pillar2_pillar3.py` (incl. `p_2s = 0,0237`, sensibilitate `N = 12` excluzând `Constanța`/`Caransebeș`: `p_1s = 0,0307`, `p_2s = 0,0395`, și fereastra efectivă post-12:08: `p_1s = 0,00155`) + `9` ancore verbatim (`0` erori).
- **F5 (Verificarea noutății istoriografice — *Literature Gap Check*):** **Deschis (`candidat_nou`).** Necesită confruntare cu cronologiile de garnizoană din monografiile sub copyright și din jurnalele primare MApN.
