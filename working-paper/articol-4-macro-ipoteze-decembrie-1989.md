# Patru macro-ipoteze structurale despre violența din Decembrie 1989: un test cantitativ și comparativ pe 40 de județe, arhivele SRI și jurnalele militare

**Working Paper v1.0 (Open Research — 21 decembrie 2026) | Autor: Inițiativa de Cercetare Deschisă „Decembrie 1989” | Contact: `decembrie1989.open@gmail.com`**  
**Site interactiv & cod open-source:** `decembrie1989open.github.io/atlas-decembrie-1989` | `github.com/decembrie1989open/atlas-decembrie-1989` | **Licență:** `CC BY 4.0` (text/date/figuri) / `MIT` (cod)  
**Corpus auditat:** `1.203.350` cuvinte (`42` surse publice, incl. `13/13` vol. SRI Fond 11408, Senat 1994, Rechizitoriu 2019, `6` hotărâri CEDO) | `101` extracții, `139` ancore verbatim (`0` erori) | `20.000` permutări + `5` teste de sensibilitate

---

## 1. De la erate punctuale la legi structurale falsificabile

Timp de peste trei decenii, dezbaterea despre cele **853 de decese** și **2.157 de răniri** produse *după* fuga lui Nicolae Ceaușescu (`22–27 decembrie 1989`) a rămas blocată între trei teze concurente, rareori supuse unui test cantitativ simultan pe întreaga geografie a țării: (1) teza **intervenției/diversiunii sovietice** („turiști”/comando-uri venite de peste graniță); (2) teza **războiului de gherilă al Securității teritoriale**; și (3) teza **psihozei/diversiunii interne orchestrate de noua putere**.

În prima fază a acestui proiect (`HIP-001`–`HIP-015`), am verificat coerența internă a arhivelor. În etapa curentă (`Pilot 5`, `HIP-016`–`HIP-019`), am folosit întreaga bază de date de **1,2 milioane de cuvinte** — incluzând toate cele **13 volume declasificate ale Fondului SRI 11408** (cu efectivele exacte ale fiecărei Securități județene la `22.12.1989` și harta distrugerii arhivelor) încrucișate cu tabelul județean complet al victimelor din Rechizitoriul `2019` și cu jurnalele provinciale ale Comisiei Senatoriale (`1994`) — pentru a testa **patru macro-ipoteze falsificabile de nivel structural**.

> **Ce înseamnă „ipoteză falsificabilă” în această cercetare?** Nu o presupunere nedovedită și nici un verdict definitiv, ci o **afirmație cauzală precisă, măsurabilă, care indică explicit ce date concrete ar putea să o dărâme**. Dacă o teorie explică orice (nu poate fi infirmată de nicio probă), ea este mit politic, nu știință istorică. Fiecare dintre cele patru macro-ipoteze de mai jos este enunțată direct într-o casetă dedicată, testată statistic sau prin experimente naturale controlate și însoțită de criteriile ei exacte de falsificare.

---

## 2. Macro-Ipoteza 1 (`HIP-016`): Paradoxul Moldovei, al frontierei URSS și Legea Nodurilor Militare

> **IPOTEZĂ (`HIP-016`):** Harta letalității post-22 decembrie 1989 în cele 40 de județe provinciale ale României (`373` morți, `976` răniți) falsifică statistic atât ipoteza unei gherile terestre sovietice de frontieră, cât și ipoteza că dimensiunea aparatului local al Securității a determinat violența. Variabila structurală necesară este **densitatea nodurilor militare majore MApN** (`93,0%` din morții provinciei, `p = 0,0001`), potențată multiplicativ de **înarmarea civililor pe buletin** (`p = 0,0016`), în timp ce frontiera cu URSS (`0,35%` din România) și Moldova (`0,70%`) prezintă o rată de letalitate de `21–30×` mai mică decât interiorul țării și Transilvania, iar arderea arhivelor DSS pe `22 dec.` este complet decuplată de luptele de stradă (`p = 0,57`).

![Figura 1 — Harta letalității post-22 dec. 1989 pe cele 42 de județe și testul tezei „Securității județene” (HIP-016)](../figuri/fig1_harta_romania_hip016.png)

### Testul statistic pe cele 40 de județe provinciale (`20.000` permutări exacte)

Excludem deliberat Capitala (`București + Ilfov = 480` morți, `1.181` răniți) pentru a nu lăsa un singur mega-outlier să distorsioneze corelațiile. Pe cele **40 de județe provinciale** (`4.868` cadre DSS teritoriale, `115` morți pre-22 dec. din bilanțurile nominale `OFF-1994` — față de `153` agregat național în `OFF-2019` vs. `163` nominal cu Capitala — și `373` morți post-22 dec.), `16` județe au avut **zero morți** și `22` județe au avut cel mult un mort. Variabila *nod militar major* (`18` județe) codifică operațional județele cu sediu de Armată, Divizie, Marină, Bază Aeriană, Școală militară sau mare garnizoană MApN cu blindate/rachete AA. Rezultatele testelor exacte bilaterale (`analyze_macro_hypotheses.py`) sunt tranșante:

| Factor structural testat (`N = 40` județe provinciale) | Județe | Cadre DSS (`22.12`) | Morți post-22 | Medie / județ | Morți / 100 DSS | Semnificație (`20.000` permutări) |
|---|---:|---:|---:|---:|---:|---|
| **Noduri militare majore MApN** | 18 | 2.863 | **347 (`93,0%`)** | **19,28** | 12,12 | **`p_mean = 0,0001`, `p_rank = 0,0001`** |
| Județe non-nod militar | 22 | 2.005 | 26 (`7,0%`) | 1,18 | 1,30 | referință (**`16,3×` mai mic**) |
| **Înarmare civili pe buletin** (Arad, Brașov, Brăila, Cluj/Turda) | 4 | 658 | **134** | **33,50** | 20,36 | **`p_mean = 0,0110`, `p_rank = 0,0016`** |
| **Frontiera cu URSS** (MM, SV, BT, IS, VS, GL, TL) | 7 | 811 | **3 (`0,35%` RO)** | **0,43** | **0,37** | **`p_rank = 0,0285`** (**`30,0×` sub interior**) |
| **Moldova istorică** (SV, BT, IS, NT, BC, VS, VN, GL) | 8 | 934 | **6 (`0,70%` RO)** | **0,75** | **0,64** | `p_rank = 0,0576` (**`21,3×` sub Transilvania**) |
| **Transilvania** (11 județe) | 11 | 1.394 | **190** | 17,27 | **13,63** | cea mai mare rată regională |
| **Ardere arhive DSS la ordin (`22 dec.`)** | 8 | 805 | 38 | 4,75 | 4,72 | `p_rank = 0,5672` (**fără corelație**) |

### Cele trei consecințe empirice majore
1. **Falsificarea tezei „Securității județene ca armată teroristă”:** Corelația liniară dintre mărimea Securității județene (`Vol. 9, pag. 4`) și numărul de morți post-22 dec. explică sub `10%` din variație (`Pearson r = 0,313`, `R² = 9,8%`). Contrastul extrem este elocvent: **6 județe cu aparate masive ale Securității** — `Prahova (190 → 0)`, `Bihor (173 → 1)`, `Iași (162 → 1)`, `Bacău (159 → 0)`, `Argeș (147 → 1)`, `Suceava (145 → 0)` — aveau împreună **`976` de cadre DSS**, dar au produs doar **`3` morți (`0,31` morți / 100 cadre)**. În oglindă, **4 noduri militare cu aparate DSS de aproape două ori mai mici** — `Sibiu (143 → 86)`, `Brăila (95 → 35)`, `Buzău (86 → 26)`, `Brașov (194 → 68)` — totalizau **`518` cadre DSS**, dar au înregistrat **`215` morți (`41,5` morți / 100 cadre = de `135×` mai mult!)**.
2. **Paradoxul Frontierei URSS și al Moldovei:** Moldova nu este o regiune pustie sau demilitarizată — include **Iașul** (al doilea centru universitar și sediu divizionar), **Bacăul** (mare bază a Aviației Militare), **Galațiul** (combinat siderurgic și port dunărean), **Focșaniul** (mare nod MApN) și `~20%` din populația României. Cu toate acestea, întreaga regiune a avut doar **6 morți și 8 răniți**, iar cele 7 județe de pe granița directă cu URSS doar **3 morți** (`0,35%` din România) — de `30×` mai puțin ca medie decât interiorul țării (`12,90`). Acest rezultat lovește direct ipoteza infiltrării terestre masive dinspre Est (`HIP-005`), deși nu exclude *singur* operațiuni de război electronic sau agenți punctuali în Capitală.
3. **Decuplarea arderii arhivelor de violența stradală:** Cele 8 județe în care volumele `Vol. 2` și `Vol. 3` documentează arderea ordonată a arhivelor DSS pe `22 dec.` (`Arad, Argeș, Giurgiu, Harghita, Hunedoara, Ialomița, Mehedinți, Sălaj` — inclusiv distrugerea dosarului László Tőkés la Mineu/Sălaj, unde au fost `0` morți!) au avut o mortalitate *mai scăzută* decât media națională (`4,75` vs. `10,47`), iar **niciunul dintre primele 6 județe ca număr de victime** nu a executat o ardere preventivă pe `22 dec.` Arderea arhivelor a fost un reflex de curățare informativă/CI, nu semnalul intrării în luptă.
4. **Nuanță critică & test de robustețe (`5` specificații alternative):** `5` dintre cele `18` noduri militare majore au rămas pașnice (`Prahova 0`, `Bacău 0`, `Bihor 1`, `Iași 1`, mun. `Cluj-Napoca 0`), demonstrând că densitatea militară este **condiție necesară (`93%`), dar NU suficientă** (`HIP-019`). *Robustețe:* rezultatele rămân stabile dacă recodificăm `Galați`, `Alba`, `Tulcea` și `Suceava` ca noduri militare (`96,5%`, `p = 0,0001`), dacă alocăm `Harghita=2 / Covasna=0` (`p = 0,0001`; URSS `p_rank = 0,0351`), și chiar dacă **eliminăm simultan ambii outlieri extremi (`Sibiu` și `Brașov`, `N = 38`)**: nodurile păstrează `88,1%` din morți (`p < 0,0001`), frontiera URSS rămâne semnificativă (`p_rank = 0,0427`), înarmarea pe buletin rămâne semnificativă (`p_rank = 0,0049`), iar corelațiile DSS (`r = 0,32`) și F1–F2 (`r = 0,28`) rămân slabe.

- **Cum poate fi falsificată `HIP-016`:** Prin demonstrarea unor victime neînregistrate în Moldova/frontiera URSS în dosarele nominale `11/P/2014`, ori printr-o regresie multivariată cu efectivele exacte MApN și populația urbană pe județe care ar arăta că efectivul DSS devine predictor dominant.

---

## 3. Macro-Ipoteza 2 (`HIP-017`): Orbirea comunicațională auto-indusă din `23 decembrie` și Motorul Bistratificat

> **IPOTEZĂ (`HIP-017`):** Escaladarea sângeroasă din `23–25 decembrie 1989` a fost declanșată de un **catalizator instituțional neglijat în sinteze**: decizia de la vârf din **`23 decembrie`** (propusă de gen. DSS Stelian Pintilie, aprobată de gen. Ștefan Gușă și executată prin gen. Victor Stănculescu și col. ing. Victor Danci) de a **tăia pentru mai multe zile toate legăturile telefonice guvernamentale (`„S”`, `„T.O.”`) și `MI` între București și județele afectate**, amputând sistemul nervos al statului exact în vârful crizei. În această stare de **orbire comunicațională**, violența a fost produsă de un **motor bistratificat**: un **Strat 1 amplificator** (TVR + `34+` alarme radar false cu `35+` rachete AA trase + dislocări militare neanunțate) detonat local de un **Strat 2 rezidual** de atacuri reale, punctuale, rămase neidentificate.

![Figura 2 — Graf cauzal al orbirii comunicaționale din 23 dec. 1989 și al motorului bistratificat (HIP-017)](../figuri/fig2_graf_motor_bistratificat_hip017.png)

### A. Catalizatorul: „tăierea nervilor statului” pe `23 decembrie` (`T2` + `T1`)
Într-un pasaj-cheie îngropat în secțiunea Arad a Raportului Comisiei Senatoriale (`OFF-1994 Partea VII, L134`), este reconstituită decizia centrală care a paralizat verificarea informațiilor în întreaga țară: la propunerea adjunctului ministrului Telecomunicațiilor (**gen. de securitate Stelian Pintilie**), șeful Marelui Stat Major (**gen. Ștefan Gușă**) a aprobat începând din **`23 decembrie`** întreruperea legăturilor guvernamentale cu județele în care existau evenimente (sub pretextul izolării aparaturii de ascultare a Securității în rețelele `„S”` și `„T.O.”`), iar **gen. Victor Stănculescu** i-a ordonat locțiitorului Unității Speciale „R” (**col. ing. Victor Danci**) să desființeze telefoanele `„S”`, `„T.O.”` și `MI`. Conducerea M.T.Tc. a tăiat apoi, **pentru mai multe zile**, practic toate legăturile guvernamentale și MI dintre București și județele afectate.

Această decizie este coroborată independent în sursele `T1` ale Fondului SRI 11408: **Unitatea Specială „R”** (`Vol. 7, pag. 3`) raportează paralizarea goniometriei radio prin *„întreruperea legăturilor și dezafectarea”* posturilor, iar notele județene din **Brăila** (`23–28 dec.`), **Gorj** (`23 dec.–ian. 1990`) și **Reșița** (`Vol. 4, pag. 12`) confirmă simultan tăierea tuturor liniilor telefonice exact pe **`23 decembrie`**. Consecința imediată este ilustrată exemplar la **Arad (`24 dec.`, `L133`)**: întreruperea bruscă a telefoanelor i-a convins pe revoluționari că este vorba de trădare, determinându-i să trimită un **tanc** pentru a-i aresta pe comandantul garnizoanei (`mr. Marcu`) și pe directorii PTTR; aflând de reținere, comandantul diviziei din Oradea (`gl. Șchiopu`) a ordonat trimiterea de trupe din Ineu (`202` militari) și Gai spre centrul Aradului!

### B. Motorul bistratificat: Amplificatorul sistemic (`Stratul 1`) × Scânteile reale (`Stratul 2`)
- **Stratul 1 — Amplificarea TVR, cascada rachetelor radar și friendly fire orb:**
  1. *Televiziunea ca detonator de stradă:* Pe lângă blocarea la TVR a cel puțin `4` încercări ale USLA și a telexului Direcției a II-a de a anunța dezarmarea (`HIP-014`), în **Brașov** (`L303–L304`) s-a montat un **televizor color pe pervazul CJP cu sunetul amplificat exterior** chiar în fața mulțimii de peste **`2.000` de oameni înarmați**, proiectând direct în stradă imaginile din București și anunțul că „revoluția din Brașov este în pericol”.
  2. *Cascada radar–rachete:* Doar în `Partea VII` există **`34` de pasaje de alarme radar/ținte aeriene false**. La **Craiova** (`L744–L747`), unitățile antiaeriene au tras **`28` de rachete** (`17` pe `23 dec.` + `11` pe `24 dec.`) asupra unor ținte care „dispăreau de pe ecran”, dar **`15` ieșiri/avion ale aviației militare din Craiova au demonstrat direct că majoritatea țintelor erau simulări radioelectronice**. La **Medgidia** (`UM 01459`) s-au lansat **`6` rachete KUB**; rachete și tiruri antiaeriene fără nicio epavă s-au înregistrat și la **Reșița**, **Florești/Cluj** și **Gorj**.
  3. *Dislocări militare orbe:* La **Eforie Sud** (`L678–L679`), Marina Militară a trimis `UM 02039 Mangalia` fără să știe că obiectivul era deja păzit de forțe proprii (`cpt. Șercăieanu` ucis). La **Arad** (`L130–L138`), un TAB MApN din Lipova a tras **`86` de găuri de glonț** în ABI-ul Miliției care se întorcea dintr-o misiune mixtă (`cpt. Duma` ucis, răniții păziți la spital ca „teroriști”), două subunități din Ineu au fost la un pas de anihilare reciprocă la Moneasa pe un apel fals cu „vorbitori de arabă”, iar **`5` tancuri trimise neanunțat din Lipova** au ajuns față în față cu tancurile din Arad pe drumul Zădărenilor — masacrul fiind evitat **numai pentru că comandanții celor două subunități se cunoșteau personal**!
- **Stratul 2 — Scânteile balistice reziduale (reținute onest, nu negate dogmatic):** Modelul bistratificat respinge reducționismul conform căruia „nu a tras niciun element ostil nicăieri”. Sursele oficiale consemnează un nucleu rezidual de atacuri reale, punctuale, inexplicabile prin simplu *friendly fire*: la **Turda (`UM 01291`, `22–24 dec.`, `L848–L852`)**, militari din dispozitiv (`lt.maj. Ștefan Rus`, lovit în frunte prin casca de oțel, `sold. Sorin Suciu`, `sold. Cristian Stoica`) au fost loviți mortal cu mare precizie în cap și gât, din exterior, în condiții de ceață groasă; la **Reșița (`23 dec. 20:00`, `L815`)**, un autoturism ARO neidentificat a condus o coloană de autosanitare chemată fals la `UM 01920`, a împușcat mortal santinela și a dispărut; la **Arad (`L129`)**, dintr-o Dacia 1300 albă fără număr s-a tras mortal asupra `plt. de miliție Clepe Gheorghe`. Numeric, aceste scântei reprezintă o fracțiune infimă din morți — dar funcțional, într-un sistem cu comunicațiile tăiate și mii de arme pe stradă, **o singură scânteie reală era suficientă pentru a declanșa ore întregi de măcel fratricid**.

- **Cum poate fi falsificată `HIP-017`:** Prin jurnalele de trafic `T0` ale M.T.Tc./MStM care ar arăta funcționarea continuă a liniilor `„S”`/`„T.O.”` în `23–25 dec.` (sau lipsa corelației orare cu incidentele de *friendly fire*), respectiv prin expertize balistice complete care ar demonstra fie că majoritatea celor `853` de victime au fost ucise de arme absente din dotarea forțelor proprii, fie că și cazurile `Turda`/`Reșița`/`Arad` au fost accidente interne.

---

## 4. Macro-Ipoteza 3 (`HIP-018`): „Cele două revoluții decuplate” (`16–21 dec.` vs. `22–27 dec.`)

> **IPOTEZĂ (`HIP-018`):** Decembrie 1989 nu reprezintă un singur proces continuu de violență revoluționară, ci **două fenomene geografic și cauzal decuplate**: *Faza 1* (represiunea politică anticeaușistă, `16–21 dec.`, `153–163` morți) și *Faza 2* (războiul panicii și diversiunii de după fuga lui Ceaușescu, `22–27 dec.`, `853` morți). În cele 40 de județe provinciale, corelația liniară dintre morții celor două faze este practic nulă (**`Pearson r = 0,126`, `R² = 1,6%`**): **`34` de județe cu ZERO morți în Faza 1 au produs `58,2%` (`217/373`) din toți morții provinciali ai Fazei 2**, în timp ce marile epicentre ale revoltei anticeaușiste (`Timiș`, `Cluj-Napoca`) și-au prăbușit letalitatea cu `75%–100%` printr-un **efect de „vaccinare organizațională”**.

![Figura 3 — Dispersia celor 40 de județe (r = 0,126) și inversiunea epicentrelor Faza 1 vs. Faza 2 (HIP-018)](../figuri/fig3_doua_revolutii_decuplate_hip018.png)

### Tabelul inversiunii geografice (`Faza 1` vs. `Faza 2`, provincie)

| Categorie și județ / oraș | Morți Faza 1 (`16–21 dec.`) | Morți Faza 2 (`22–27 dec.`) | Evoluție F1 → F2 | Dinamica locală determinantă |
|---|---:|---:|---:|---|
| *Epicentre F1 care se sting în F2* | | | | |
| **Timiș** (Timișoara + Lugoj) | 75 | 19 | **`-74,7%`** | Contact armată–revoluționari stabilit deja de pe `20 dec.` |
| **Cluj-Napoca** (municipiu) | 26 | **0** | **`-100,0%`** | Armata a 4-a strânge armele civile; GP trag `6/40.940` cartușe |
| **Mureș** | 6 | 4 | `-33,3%` | Dispozitiv stabilizat fără înarmare civilă pe buletin |
| *Județe cu `0` morți în F1 care explodează în F2* | | | | |
| **Brașov** | **0** | **68** | `+∞` | Primul foc abia pe `23 dec. 02:30`; `>2.000` înarmați + TVR în stradă |
| **Brăila** | **0** | **35** | `+∞` | Proteste pașnice abia din `22 dec.` după-amiaza; `3` comandamente |
| **Buzău** | **0** | **26** | `+∞` | Nod Armata a 2-a + alarme aeriene/terestre post-22 dec. |
| **Dolj (Craiova)** | **0** | **22** | `+∞` | `28` rachete AA pe simulări radar + trageri post-22 dec. |
| **Constanța** | **0** | **18** | `+∞` | Nod Marina Militară/AA + `6` KUB + dislocări neanunțate |
| **Alba / Dâmbovița** | **0 / 0** | **11 / 10** | `+∞` | Elicopterul Nuță–Mihalea (Alba) + Târgoviște |
| *Excepția amplificării prin război sediu-la-sediu* | | | | |
| **Sibiu** | 4 | **86** | **`+2.050%`** | Confruntarea directă peste stradă `UM 01512` vs. IJMI (`22 dec. 12:10`) |
| **TOTAL PROVINCIE (`40` județe)** | **115** | **373** | **`+224,3%`** | **`Pearson r = 0,126` (`R² = 1,6%`); `34` jud. „0 în F1” = `58,2%` din F2** |

### Mecanismul explicativ: „efectul de vaccinare organizațională”
De ce au sângerat mult mai puțin în `22–27 dec.` exact orașele care suportaseră represiunea cea mai dură în `16–21 dec.`? În **Timișoara** (declarată „oraș liber” încă de pe `20 dec.`) și în **Cluj-Napoca** (după șocul din `21 dec.`), autoritățile militare și liderii protestatarilor fuseseră forțați să stabilească linii clare de comandă, predări controlate ale Securității și strângerea armelor civile *înainte* de valul de panică TVR din seara de `22 dec.` În schimb, marile garnizoane care rămăseseră complet calme până pe `22 dec.` la prânz (`Brașov`, `Brăila`, `Buzău`, `Craiova`, `Constanța`) au fost lovite de psihoza televizată și alarmele radar **exact în orele haotice ale constituirii noilor comitete locale** (`22 dec. 16:00 – 23 dec. 03:00`). Iar excepția **Sibiu** (`4 → 86`) confirmă regula prin negativ: acolo tranziția din dimineața de `22 dec.` nu a fost o preluare ordonată a Securității, ci un asediu fizic direct între două cazărmi aflate peste stradă (`UM 01512` vs. IJMI).

- **Cum poate fi falsificată `HIP-018`:** Prin identificarea unor represiuni sângeroase majore pre-22 dec. neînregistrate în Brașov, Brăila, Buzău, Dolj sau Constanța, ori printr-o cronologie orară medico-legală care ar arăta că majoritatea victimelor din aceste județe au căzut *înainte* de ora `12:06` din `22 decembrie`.

---

## 5. Macro-Ipoteza 4 (`HIP-019`): „Anatomia păcii” — Perechi-Oglindă și Legea celor 4 Comutatoare Binare

> **IPOTEZĂ (`HIP-019`):** Întoarcerea întrebării de cercetare de la *„Cine a tras?”* la ***„De ce NU s-au ucis între ei în jumătatea pașnică a României?”*** prin experimente naturale pe **perechi-oglindă de orașe vecine** (`20–60 km` distanță, expuse la aceleași emisiuni TVR și efective DSS comparabile sau mai mari în orașul pașnic) izolează **patru comutatoare binare locale** care au decis soarta fiecărui nod militar: **`C1` Unitate unică de comandă militară**, **`C2` Zero înarmare a civililor pe buletin**, **`C3` Contabilitate fizică transparentă a cadrelor DSS din `22 dec.` dimineața** și **`C4` Verificare orizontală și disciplină de foc**.

![Figura 4 — Anatomia păcii: Perechi-Oglindă, Matricea celor 4 Comutatoare Binare și impactul C2 (72% din morții RO) — HIP-019](../figuri/fig4_anatomia_pacii_perechi_oglinda_hip019.png)

### Experimentele naturale pe 3 perechi-oglindă verificate arhivistic

1. **Perechea A (`20 km` distanță): `Brăila` (`95` DSS → `35` morți) vs. `Galați` (`147` DSS → `2` morți).**  
   Deși Galațiul avea cu **`55%` mai multe cadre DSS** decât Brăila și se afla chiar pe frontiera cu URSS, bilanțul său a fost de `17,5×` mai mic! *De ce?* La **Galați** (`Vol. 2, L17584–L17617`), pe `22 dec.` la ora `10:00`, Securitatea a inventariat și predat cu proces-verbal la `UM 01247` tot armamentul (inclusiv al gărzii de militari în termen!), în sediu a fost instalat un **comandament unic MApN**, toate cadrele au fost **prezente zilnic între `08:00` și `16:00`** până la `30 dec.`, iar verificările s-au făcut exclusiv mixt cu MApN, fără arme date civililor. La **`20 km` distanță, în Brăila** (`OFF-1994 Partea VII, L160–L192`), toate cele 4 comutatoare au cedat simultan: șeful Securității și-a trimis cadrele acasă la `14:00` (`~75%` din personalul IJMI a lipsit până pe `26 dec.`, alimentând instantaneu suspiciunea de „teroriști ascunși”), au acționat **trei comandamente militare rivale** (`col. Rizea`, `gl.mr. (r.) Pancea Marin` autoproclamat *„conducător militar al Revoluției”*, `col. Mihăilescu` GP) care trimiteau unități neanunțate una peste alta, s-au distribuit **arme civililor pe buletin**, iar militarii `UM 01478` au deschis focul din proprie inițiativă asupra unei subunități proprii (`7` morți într-un singur incident). Comisia notează explicit (`L186`): *„nu au fost descoperite mijloace de probă sau materiale referitoare la acțiunile unor elemente diversioniste”*.
2. **Perechea B (`60 km` distanță): `Brașov` (`194` DSS → `68` morți) vs. `Prahova` (`190` DSS → `0` morți).**  
   Aparate DSS practic identice (`194` vs. `190` cadre), ambele mari noduri industriale și militare! În **Prahova** (`Vol. 7, L2020–L2099`), județul **nu a fost ocolit de alarme**: în nopțile de `22/23` și `23/24 dec.`, au avut loc **5 „misiuni-capcană” directe** (ABI-uri USLA/MI trimise pe alarme false de parașutiști peste tancuri MApN la Negoiești–Strejnic, Câmpina, Târgșor, Teleajen și Hipodromul Ploiești). Și totuși Prahova a avut **`0` morți** pentru că: (a) nu s-au dat arme civililor pe buletin (`C2`), (b) comanda și evidența DSS au rămas sub control (`C1`, `C3`), și (c) la Negoiești comandanții au dialogat și s-au recunoscut personal, iar la Hipodrom echipajele ABI mitraliate au **refuzat ordinul de ripostă** când au văzut studenții IPG (`C4`). La `60 km` peste munți, în **Brașov** (`OFF-1994 Partea VII, L303–L315`), `UM 01107` a dat arme pe buletin la **`595` de civili**, alți **`>200`** au spart magaziile, `48` de cadre antitero MI plus cadre DSS absente de la apel au creat confuzie totală, iar televizorul cu stație de amplificare de la geamul CJP a aprins **`>2.000` de oameni înarmați** — rezultând `310.559` cartușe trase (`99,65%` MApN+GP) și `68` de morți (inclusiv un „terorist” ucis în arest, `Tibescu Gheorghe`, dovedit ulterior a fi un civil bolnav psihic înarmat chiar dintre apărătorii CFSN!).
3. **Perechea C (`30 km` distanță, în același județ!): `Turda` (`12–13` morți) vs. `Cluj-Napoca` (`0` morți post-22).**  
   În **Cluj-Napoca**, Armata a 4-a a strâns toate armele civililor, Gărzile Patriotice au consumat doar **`6` cartușe din `40.940`** distribuite (`OFF-1994 Partea V, L291–L292`), iar Securitatea a fost preluată ordonat pe `22 dec.` la `15:00` → **`0` morți**. La `30 km`, în **Turda** (`Partea VII, L844`), președintele FSN (`Oprea Eugen`) a ignorat opoziția ofițerilor, a spart sigiliile magaziei Securității și a **distribuit arme civililor pe buletin**, declanșând haosul stradal (suprapus aici, onest notat, și peste scânteia balistică reziduală din ceață asupra `UM 01291`).

### Matricea celor 4 Comutatoare Binare

| Pereche-Oglindă | Oraș / Județ | Cadre DSS | `C1` Comandă unică | `C2` Zero arme pe buletin | `C3` DSS inventariat & prezent | `C4` Verificare & disciplină foc | **Morți post-22** |
|---|---|---:|:---:|:---:|:---:|:---:|---:|
| **Perechea A (`20 km`)** | **Brăila** | 95 | **NU** (3 com.) | **NU** (buletin) | **NU** (75% lipsă) | **NU** (UM 01478) | **35** |
| | **Galați** | 147 | **DA** (MApN) | **DA** | **DA** (10:00+zilnic) | **DA** (mixt MApN) | **2** |
| **Perechea B (`60 km`)** | **Brașov** | 194 | **NU** (22/23) | **NU** (595+200) | **NU** (absenți+48) | **NU** (TVR+310k gl.) | **68** |
| | **Prahova** | 190 | **DA** | **DA** | **DA** (100% control) | **DA** (5 crize oprite) | **0** |
| **Perechea C (`30 km`)** | **Turda** | *(CJ)* | Parțial | **NU** (buletin) | Parțial (spart) | **NU** (+foc ceață) | **12–13** |
| | **Cluj-Napoca** | 236 | **DA** (A.4-a) | **DA** (strânse) | **DA** (15:00 preluat) | **DA** (6/40.940) | **0** |
| **Control extrem** | **Sibiu** | 143 | **NU** (MApN/MI) | Parțial | **NU** (asediu IJMI) | **NU** (foc masiv) | **86** |

Extins la scară națională, efectul unui singur comutator (`C2` — înarmarea civililor pe buletin) este zdrobitor: cele `4` județe provinciale unde este atestată (`Arad, Brașov, Brăila, Cluj/Turda`) au o medie de **`33,50` morți** față de `6,64` în restul provinciei (`p_rank = 0,0016`), iar împreună cu **București+Ilfov** (`480` morți), cele **5 zone cu `C2 = EȘEC`** concentrează **`614` din cei `853` de morți ai României (`72,0%`)**!

- **Cum poate fi falsificată `HIP-019`:** Prin găsirea unui singur nod militar major din cele `18` ale țării care a menținut activ toate cele 4 comutatoare (`C1–C4 = DA`) și a suferit totuși un masacru (`>15` morți), **sau** a unui nod militar unde `C1–C3` au eșuat simultan (comandamente rivale + arme pe buletin + `75%` MI lipsă) dar a rămas cu `0` morți.

---

## 6. Sinteza unificată, limite asumate și agenda de cercetare (Faza 2)

Cele patru macro-ipoteze se închid într-un **model explicativ integrat** care depășește falsul antagonism „au fost teroriști” vs. „a fost doar psihoză”. În `22–27 decembrie 1989`, violența letală nu a urmat nici harta frontierei sovietice (`0,35%`), nici mărimea Securității județene (`R² = 9,8%`), nici harta revoltei anticeaușiste din `16–21 dec.` (`R² = 1,6%`). Ea a izbucnit aproape exclusiv în **nodurile militare majore nevaccinate organizațional** (`93%` din provincia sângeroasă), acolo unde **orbirea comunicațională auto-indusă din `23 dec.`** (`HIP-017`) și **căderea celor 4 comutatoare locale de comandă și disciplină** (`HIP-019`) au transformat un amplificator mediatic-radar masiv (`TVR` + `35+` rachete AA pe ținte simulate) și câteva **scântei balistice reziduale** (`Turda`, `Reșița`, `Arad`) într-o reacție în lanț fratricidă. Acolo unde comutatoarele locale au rezistat (`Galați`, `Prahova`, `Cluj-Napoca`, `Bacău`, `Iași`), aceeași furtună informațională a trecut cu `0–2` morți.

**Limite metodologice asumate onest:** (1) notele `T1` ale SRI (`1991–1992`, ex. Galați, Prahova) poartă un bias instituțional auto-justificativ și necesită coroborare cu jurnalele `T0` ale unităților MApN; (2) arhiva `UM 0544` (spionaj extern/DIE) nu se află în Fondul SRI 11408; (3) analiza cantitativă provincială nu înlocuiește dezagregarea pe zone de foc a Capitalei (`480` morți); (4) evaluarea definitivă a noutății istoriografice (Filtrul 5) față de monografiile sub copyright (*Siani-Davies*, *Hall*, *Cesereanu*, *Ursu–Thomason–Hodor*, *Deletant*) va fi finalizată după ingestia legală a acestora în Palierul 2 (`surse-private/`).

**Patru teste decisive pentru Faza 2:** (1) codificarea integrală a tuturor celor `18` noduri militare pe matricea `C1–C4` (în special `Buzău`, `Dolj`, `Constanța`, `Bacău`, `Iași`); (2) corelarea la nivel de oră a tăierii rețelelor `„S”`/`„T.O.”` din `23 dec.` cu curba orară a incidentelor de *friendly fire*; (3) regresie multivariată cu efectivele exacte MApN și populația urbană pe toate cele `40` de județe; (4) expertiza balistică și medico-legală țintită a anomaliilor reziduale ale Stratului 2 (`Turda`, `Reșița`, `Arad`, `Buzău`).
