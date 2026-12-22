# HIP-020: Anatomia Bucureștiului (480 morți, 22–27 dec. 1989) — Supra-concentrarea militară ilegală, cele 4 focare fratricide și curba prăbușirii înainte de Târgoviște

- **Status:** `candidat_nou` (modul dedicat Capitalei — necesită Filtrul 5 față de monografiile sub copyright din Palierul 2)
- **Pilon / Modul:** Modul Special Dedicat Capitalei (`București 409 + Ilfov 71 = 480 morți`, `1.181 răniți` = `56,3%` din România)
- **Surse principale (`>90%` non-SRI):** `OFF-2019` (Rechizitoriul Parchetului Militar `11/P/2014`), `OFF-1994 Partea IV` (Raportul Comisiei Senatoriale — București), `PRM-1989-monitorul-oficial-nr2-25dec` (`T0`), `DOS-2011-cedo-asociatia-21-decembrie` (`T3`, CEDO), coroborate cu `PRM-1989-sri-fond-11408-vol5-tvr` și `vol9-efective-dss` (`T1`, cu avertisment de bias).

---

## 1. Enunț falsificabil (testabil)

**București + Ilfov (`480` morți post-22 dec., `56,3%` din România)** nu contrazice Legea celor 4 Comutatoare Binare (`HIP-019`), ci reprezintă **cazul-limită la scară `10×` al eșecului simultan al `C1–C4`**, produs prin cinci mecanisme verificabile documentar:

1. **Supra-concentrarea militară ilegală în mediul urban (`OFF-2019`):** În pofida propriului `Regulament Tc-3` din `09.04.1988` (art. `462`), conducerea MApN a masat simultan pe străzile Capitalei **`11.032` militari, `166` tancuri și `108` TAB-uri** aduși din **`15` garnizoane din afara Capitalei**, peste `6.536` cadre DSS, `14` uzine de Gărzi Patriotice venite necoordonat și mii de civili înarmați ad-hoc — cu concentrare extremă în doar `4` focare (`MApN`, `TVR`, `Otopeni–Băneasa`, `Piața Palatului–CC`).
2. **Tripla ambuscadă fratricidă din perimetrul MApN (`300` m) și ponderea zdrobitoare a Otopeniului în Ilfov:** Trei coloane proprii neanunțate au fost nimicite succesiv în fața sediului MApN în `48` de ore (`Buzău` `4M/7R`, `ATM` `5M/8R`, `USLA Trosca` `7M/2R` = `43,75%` din toți morții DSS ai României!), iar un singur episod fratricid — **Aeroportul Otopeni (`48` morți, `15` răniți)** — reprezintă **`67,6%` (`48/71`) din toți morții județului Ilfov**.
3. **Demontarea cronologică a mitului „opririi exclusiv la execuția lui Ceaușescu (`25 dec. 14:50`)”:** Curba zilnică a răniților din cel mai sângeros obiectiv al Capitalei (**TVR: `78` morți, `267` răniți**) dovedește că **`86,5%` (`231/267`)** au căzut în primele `27` de ore (`22–23 dec.`), prăbușindu-se cu **`−89,2%`** încă de pe **`24 decembrie` (`25` răniți)** — fapt confirmat verbatim `T0` de Ion Iliescu în `Monitorul Oficial nr. 2` (`25 dec.`, *„deși, precum vedeți, sînt în slăbire”*), în timp ce stingerea finală (`6` → `5`) coincide cu dezarmarea civililor până la `17:00` și comanda unică MApN (`M.O. nr. 2`).
4. **De ce Capitala este exclusă din corelațiile liniare `N = 40`, dar întărește testele pe ranguri (`N = 41`):** Includerea unui singur mega-outlier (`480` morți, `6.536` cadre DSS) într-o regresie liniară cu `40` de județe (mediană `1,5`) umflă artificial `Pearson r` pentru DSS de la `0,313` (`R² = 9,8%`) la **`0,974` (`R² = 94,9%`)**, în timp ce `Spearman rho` abia se mișcă (`0,411 → 0,454`), iar toate testele structurale pe ranguri devin **și mai semnificative** (`Noduri MApN: 97,0%, p < 0,0001`; `Arme pe buletin: p = 0,0004`; `Frontieră URSS: p = 0,0237`).
5. **Audit aritmetic nou (4 discrepanțe verificate programatic) + reținerea onestă a Stratului 2:** Auditul sumelor interne din actele Bucureștiului identifică erori aritmetice exacte în `OFF-2019` (`TAB-uri: 96 ≠ 108`) și `OFF-1994 Partea IV` (`TVR morți 91 ≠ 78`, `răniți 274 ≠ 267`; `Otopeni 51 ≠ 49`), reținând totodată onest scânteile balistice neexplicate din fața MApN, Piața Palatului și Misiunea Comercială URSS.

---

## 2. Dovezi verbatim verificate programatic (`audit_corpus.py`)

### A. Bilanțul București + Ilfov și supra-concentrarea ilegală de blindate (`OFF-2019`, `0%` SRI)

- **Bilanțul Capitalei + Ilfov (`480` morți, `1.181` răniți):** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L2562-L2568]`
  > "Bucureşti – 409 decedaţi, 1079 răniţi [...] Ilfov – 71 decedaţi, 102 răniţi"
- **Notele telefonice `38` și `39` emise la `14:10` când era liniște deplină:** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L2704-L2718]`
  > "la orele 14:10 ale zilei de 22 decembrie 1989, de la MApN au fost emise notele telefonice cu numerele 38 şi 39 [...] Pe întregul teritoriu al României, la acea oră (14:10) era linişte, nu se trăgea, nu mai existau violenţe"
- **Dispozitivul masat la sediul MApN (`2.173` militari, `63` tancuri, `49` TAB-uri):** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L2766-L2771]`
  > "În dispozitivul de pază al MApN au existat, în afara forţelor proprii, 2173 militari cu 63 de tancuri, 49 de TAB-uri şi 6 mitraliere AA"
- **Totalul declarat al forțelor MApN pe străzile Capitalei (`11.032` militari, `166` tancuri, `108` TAB-uri):** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L2835-L2840]`
  > "doar în Bucureşti, în preajma obiectivelor importante (civile şi militare), aşadar pe străzile capitalei, au desfăşurat acţiuni de luptă, concomitent , 11032 de militari, cu 166 de tancuri şi 108 TAB-uri."
- **Ordinul de trimitere a blindatelor în Piața Palatului la `18:00`, înainte de primele focuri (`18:30`):** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L2864-L2868]`
  > "La orele 18:00, în Piaţa Palatului nu se trăgea. Întregul probatoriu administrat a relevat că incidentele din această zonă au debutat la orele 18:30."
- **Încălcarea directă a `Regulamentului Tc-3` (`09.04.1988`, art. `462`):** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L2924-L2952]`
  > "forţele blindate puteau fi folosite în misiuni de luptă reale DOAR dacă erau angrenate în lupta cu un inamic străin şi DOAR după decretarea în prealabil a stării de război [...] vârful decizional al MApN a ordonat afluirea succesivă a mai multor regimente de blindate spre aceleaşi perimetre urbane"

### B. Focarul 1 — Perimetrul MApN (Tripla ambuscadă fratricidă în `48` ore)

- **1. Parașutiști `UM 01171` Buzău (`22 dec. 23:45` — `4` morți, `7` răniți):** `[OFF-1994-comisia-senatoriala-part4-bucuresti | T2 | L660-L664]`
  > "Ajungând în faţa M.Ap.N. în jurul orelor 2345 [...] cele două autovehicule au intrat în zona de foc [...] Duelul de foc s-a soldat cu 4 persoane decedate şi rănirea altor 7 din rândul cercetaşilor."
- **2. Studenții Academiei Tehnice Militare (`23 dec. 01:00–01:15` — `5` morți, `8` răniți):** `[OFF-1994-comisia-senatoriala-part4-bucuresti | T2 | L675-L678]`
  > "nu au fost precizate şi nici nu s-a numit un şef al întregului detaşament [...] coloana de şase autobuze cu studenţi a ajuns în jurul orelor 0100-0115 în faţa Centrului de Calcul al M.Ap.N. [...] Au fost ucişi 5 elevi şi răniţi alţi 8."
- **3. Echipajele USLA (`lt.col. Trosca`, `23/24 dec.` — `7` morți = `43,75%` din morții DSS ai țării):** `[OFF-1994-comisia-senatoriala-part4-bucuresti | T2 | L697-L698]`
  > "În urma tirului nimicitor şi-au pierdut viaţa lt.col. Trosca Gheorghe, sg.maj. Neagoe Stelian-Theodor, sg.maj. Costache Ion Ion [...] Alte doua persoane au fost grav rănite"
- **Cadavrele USLA lăsate în stradă cu inscripția „TERORIȘTI”:** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L3102-L3113]`
  > "cadavrele luptătorilor USLA au fost lăsate la vedere, în faţa ministerului, mai multe zile, spre a fi batjocorite crunt de către populaţie [...] pe ABI-urile respective a fost inscripţionat cu cretă de culoare albă, cu majuscule"

### C. Focarul 2 — Aeroportul Otopeni (`48` morți = `67,6%` din Ilfov) & Boteni/Ghencea

- **Masacrul de la Aeroportul Otopeni (`23 dec. 06:30`) și revopsirea cocardelor Boteni (`OFF-2019`):** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L3867-L3873]`
  > "contribuind decisiv la moartea a 48 de persoane (40 de militari şi 8 civili) precum şi la rănirea gravă a altor 15 persoane şi care la 23.12.1989 a dat în deplină cunoştinţă de cauză ordinul diversionist de schimbare a cocardelor elicopterelor aparţinând Regimentului 61 Boteni"
- **Mecanismul erorii de la Otopeni (întârziere `7`h + alarmă TVR `03:00–04:00`):** `[OFF-1994-comisia-senatoriala-part4-bucuresti | T2 | L782-L786]`
  > "întârzierea cu 7 ore cuplată cu anunţul dat pe postul naţional de televiziune între orele 0300-0400, cu privire la [...] o coloană de camioane cu terorişti se îndreaptă către aeroportul Otopeni"
- **Elicoptere MApN lovite de forțe proprii la Ghencea fără ordinul gen. Gușă:** `[OFF-1994-comisia-senatoriala-part4-bucuresti | T2 | L613-L614]`
  > "în jurul orelor 1200, cu 4 elicoptere, la nimicirea teroriştilor din cimitirul Ghencea. Înaintea ajungerii la obiectiv, datorită lipsei de informare şi cooperare, două elicoptere au fost avariate de efectivele dispuse în apărarea obiectivelor pe deasupra cărora au trecut."

### D. Focarul 3 — TVR (`78` morți, `267` răniți): prăbușirea `−89,2%` pe `24 dec.` & haosul civil/GP

- **14 uzine de Gărzi Patriotice fără legătură cu comandamentul unic + arme date civililor:** `[OFF-1994-comisia-senatoriala-part4-bucuresti | T2 | L833-L856]`
  > "în nici un caz nu s-a luat legătura cu comandamentul militar unic ce asigura paza instituţiei TV [...] mr. Ciocodei Mihai din U.M. 0800 Bucureşti, care a adus arme de la garajul Porumbaru şi le-a împărţit civililor."
- **Bilanțul TVR și prăbușirea bruscă a răniților pe `24 dec.` (`231 → 25 → 6 → 5`):** `[OFF-1994-comisia-senatoriala-part4-bucuresti | T2 | L858-L861]`
  > "în zona Televiziunii au decedat 78 de persoane din care 18 erau militari şi 60 civili [...] În perioada 22 decembrie 1989 orele 2100 până pe 23 decembrie 1989 orele 2400 au fost rănite 231 de persoane; pe 24 decembrie 1989 au fost rănite 25 de persoane, pe 25 decembrie 1989 au fost rănite 6 persoane, iar pe 26 decembrie 1989 au fost rănite 5 persoane."
- **Confirmarea verbatim `T0` a lui Ion Iliescu (`25 dec.`, `M.O. nr. 2`) că atacurile erau „în slăbire” + predarea armelor până la `17:00`:** `[PRM-1989-monitorul-oficial-nr2-25dec | T0 | L98-L108]`
  > "Toți care au intrat în aceste zile în posesia armamentului și al munițiilor, indiferent de împrejurări, trebuie să-l predea de urgență, cel mai tîrziu pînă luni 25 decembrie ora 17 [...] și a actelor teroriste care au continuat – deși, precum vedeți, sînt în slăbire"
- **Coroborare `T1` (cu avertisment de bias): mesajele USLA de dezarmare nedifuzate de TVR:** `[PRM-1989-sri-fond-11408-vol5-tvr | T1 | L319-L331]`
  > "mesajelor transmise de fosta U.S.L.A. în ziua de 22 decembrie 1989 [...] USLA este în cazarmă, dezarmată"

### E. Stratul 2 (scântei reziduale reținute onest) & Blocajul judiciar CEDO (București)

- **Scânteia de foc din fața MApN (martoră bloc A2) și proiectilul atipic la studenții ATM:** `[OFF-1994-comisia-senatoriala-part4-bucuresti | T2 | L591-L688]`
  > "Patru din studenţii ucişi au fost împuşcaţi în cap şi unul în inima. În unul din cadavre a fost găsit un glonţ atipic armamentului din dotarea armatei [...] am remarcat privind pe geamul de la bucătărie prezenţa unui grup de tineri"
- **Blocajul judiciar CEDO pe București (NUP `20 sept. 1995` pe „eroare de fapt”, fără jurnale militare):** `[DOS-2011-cedo-asociatia-21-decembrie | T3 | L57-L65]`
  > "a anulat, prin decizia din 7 decembrie 2004, ordonanţa din 20 septembrie 1995 pronunţată în dosarul nr. 97/P/1990 [...] jurnalele ţinute de unităţile militare implicate în represiune nu au fost cerute [...] în Bucureşti, în cartierul în care se afla televiziunea publică şi în strada Antiaeriană"

---

## 3. Auditul aritmetic determinist al actelor despre București

| Document oficial | Cifre declarate | Suma verificată programatic | Diferență / natură |
|---|---:|---:|---|
| **`OFF-2019` (`L2766–L2840`)** | `11.032` mil. / `166` tanc. / `108` TAB | `11.032` mil. / `166` tanc. / **`96` TAB** | Militarii & tancurile coincid exact (`0`); **`−12` TAB-uri** lipsesc din defalcarea pe cele 31 obiective. |
| **`OFF-1994 P. IV` (`L858–859`, TVR)** | `78` morți (`18` mil. + `60` civ.) | `56 + 25 + 10` = **`91` morți** | **`+13` morți** neconcordanță între totalul `L858` și suma pe zile din fraza imediat următoare (`L859`). |
| **`OFF-1994 P. IV` (`L860–861`, TVR)** | `267` răniți (`231+25+6+5 = 267`) | `61` mil. + `213` civ. = **`274` răniți** | **`+7` răniți** eroare în defalcarea militari/civili (`L860`). |
| **`OFF-1994 P. IV` (`L782`, Otopeni)** | `49` morți (vs. `48` în `OFF-2019`) | `1+36+2 + 2 + 1 + 9` = **`51` morți** | **`+2` morți** eroare în defalcarea internă a aceleiași fraze (`L782`). |
| **`OFF-1994 P. IV` (`L657`, București)** | `1.104` morți / `3.352` răniți | `107+997 = 1.104` (total NAȚIONAL!) | Totalul național al Revoluției lipit eronat ca bilanț al Capitalei (real: `480–495`). |

---

## 4. Criteriu direct de infirmare

Ipoteza `HIP-020` poate fi infirmată prin publicarea registrelor medico-legale nominale ale celor `480` de victime din București + Ilfov (`IML Mina Minovici` + Spitalul Militar Central) care să arate: (a) o pondere majoritară de proiectile străine/atipice (infirmând dominanța muniției standard MApN/GP) și (b) un profil temporal plat sau crescător pe `24–25 dec.` până la ora `14:50` (infirmând prăbușirea de `−89,2%` constatată deja pe `24 dec.` la TVR).
