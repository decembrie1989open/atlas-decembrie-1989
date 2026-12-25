# HIP-023: Dubla contabilitate a prăbușirii (1–19 dec. 1989) — Falsificarea ecranelor video guvernamentale, numărătoarea inversă a sistemului energetic și seria zilnică a penuriei din SRI Vol. 9 & 11

- **Status:** `candidat_nou` (Faza 2, Valul 2 — dezvoltare aprofundată și inedită a secțiunii economice din `HIP-015`, cu serie temporală zilnică completă `1–19 dec. 1989`; necesită verificarea de noutate față de literatura sub copyright)
- **Pilon / Modul:** Radiografia pre-revoluționară a colapsului economic, energetic și social (`T0`, `1–19 dec. 1989`)
- **Surse principale (`T0` primar + `T2_TISM`):** `PRM-1989-sri-fond-11408-vol9-efective-dss` (`148` pag., note `T0` ale Direcției a II-a Economice `UM 0617`), `PRM-1989-sri-fond-11408-vol11` (`60` pag., continuarea `15–19 dec. 1989`), coroborate cu `OFF-2006` (Raportul Tismăneanu, cap. *Criza economică a anilor 1980*, `T2_TISM`).

---

## 1. Enunț testabil (susceptibil de verificare și infirmare)

Pe lângă cele două pagini cu efectivele DSS exploatate în `v2.1`, cele **`208` de pagini neexplorate (`~40.100` cuvinte)** din `SRI Vol. 9` și `SRI Vol. 11` păstrează un corp rar de **note informative zilnice `T0` (`1–19 decembrie 1989`)** ale Direcției a II-a (Contrainformații Economice, `UM 0617`). Extragerea seriei temporale complete demonstrează patru fapte cuantificabile care rafinează chiar și sinteza istorică a Raportului Tismăneanu (`OFF-2006`):

1. **Falsificarea tehnică în timp real a terminalelor video din cabinetele Guvernului (`4–8 dec. 1989`):** În prima decadă a lunii decembrie 1989, conducerea Ministerului Energiei Electrice nu doar falsifica rapoartele scrise către Guvern — ascunzând deficitul cronic de `~25%` din termocentralele pe cărbune (`2.830 MW` realizați vs. `4.250 MW` programați pe `4 dec.`, raportați fictiv ca `3.610 MW`) și omisiunea completă a `550 MW` extrași ilegal din hidrocentrale (`Lotru, Vidraru, Stejaru, Mărișelu`) — ci a recurs explicit la **„modificarea artificială a cifrelor afișate continuu pe ecranele terminalelor video instalate în unele cabinete ale membrilor din conducerea Guvernului”**, pentru ca ecranele live să concorde cu falsul de pe hârtie (`Vol. 9 P67–P73`).
2. **Numărătoarea inversă fizică până la colapsul energetic (`70 zile → 50 zile → 35 ore`):** Prin supra-uzinarea neaprobată a hidrocentralelor (`+600–700 MW` pe `4–8 dec.`, crescută la **`+1.200 MW`** pe `12 dec.`), lacurile de acumulare pierdeau **`200 milioane m³`** în `10` zile, reducând rezerva totală de apă de la **`~70` de zile** (`~8 dec.`) la doar **`50` de zile** (`12 dec.`). Concomitent, după consumarea secretă a **`135.000` tone de păcură** din rezerva de stat și custodie (iulie–nov. 1989), **Termocentrala Brazi** — care alimenta Combinatul Petrochimic Brazi și termoficarea municipiului Ploiești — mai avea pe **`12 decembrie 1989`** combustibil pentru doar **`35` de ore** (`Vol. 9 L5086–L5103`).
3. **Nuanțarea tezei Raportului Tismăneanu (`OFF-2006 L31739`) despre „mamuții industriali”:** Raportul Tismăneanu susține corect că, în anii 1980, populația a suportat raționalizările de energie pentru a proteja marile combinate; notele `T0` din decembrie 1989 demonstrează însă că, în ultimele `2–3` săptămâni ale regimului, **prăbușirea depășise pragul de protecție a industriei grele**: **`651` de întreprinderi** (inclusiv *23 August*, *Tractorul Brașov*, *Electroputere Craiova*, *Autoturisme Pitești*, *ARO Câmpulung*, *Nicolina Iași*) au fost întrerupte de `1–49` ori, **`27–69` de instalații chimice majore** au fost oprite complet, centrala termică a **Institutului de Reactori Energetici Nucleari Pitești** s-a oprit afectând calitatea combustibilului pentru Cernavodă, iar la **șantierul nuclear Cernavodă** lipseau nemotivat zilnic **peste `2.000` de muncitori** (`40%` din cei prezenți nu desfășurau activitate productivă). Pe **`12 decembrie`**, `88` de butelii de oxigen medical impurificate cu azot (cu buletine STAS falsificate la `99,3%`) au ajuns la `3` spitale din Târgu Mureș și Luduș.
4. **Seria zilnică a penuriei alimentare în Capitală (`1–19 dec.`) și refuzurile muncitorești pre-Timișoara (`12–15 dec.`):** Chiar și în Bucureștiul „protejat” de deconectări (`HIP-015`), restanțele cumulate la fondul pieței au crescut monoton din `3 dec.` până în **`19 dec. 1989`** la **`4.871` tone carne tăiată (`66,9%` neîndeplinit), `3.104` tone preparate din carne, `1.758` tone carne preparate culinare (`84,1%`), `12.958` tone legume (`78,3%`), `5.348` tone fasole (`87,4%`) și `0` tone orez livrate din `129` tone planificate pe `19 dec.`** (`Vol. 9 L698–726`; `Vol. 11 L1634–1688`). Pe acest fond, protestele salariale începuseră deja **înainte de Timișoara**: pe **`12–13 dec.`**, `75` de muncitori de la *Prelucrarea Metalelor Neferoase Baia Mare* (dintr-o uzină cu `4.200` salariați penalizați la `80,3%` salariu) refuză retribuția și îl confruntă pe secretarul economic județean PCR pe tema alimentelor și căldurii (`Vol. 9 L4972–4996`), urmat pe **`15 dec.`** de un alt refuz colectiv al `76` de muncitori (`Vol. 11 L889–912`).

---

## 2. Dovezi verbatim verificate programatic (`audit_corpus.py`)

### A. Dubla contabilitate energetică și falsificarea ecranelor video guvernamentale (`4–12 dec. 1989`)

- **Falsificarea rapoartelor scrise și a terminalelor video din cabinetele Guvernului (`Vol. 9 P67–68`):** `[PRM-1989-sri-fond-11408-vol9-efective-dss | T0 | L2750-L2757]`
  > "Pentru a nu fi depistată această practică, în raportul scris [...] conducerea Ministerului Energiei Electrice nu prezintă ponderea reală a unităţilor energeti- [...] în structura producţiei totale de energie electrică [...] s-a recurs chiar la modificarea artificială a cifrelor afişate continuu pe ecranele terminalelor video instalate în unele cabinete ale membrilor din conducerea Guvernului [...] să concorde cu cele prezentate în scris."
- **Cazul `4 decembrie 1989` (cărbune raportat `+780 MW` fictiv, hidro `550 MW` neraportat, epuizare în `70` de zile):** `[PRM-1989-sri-fond-11408-vol9-efective-dss | T0 | L2761-L2780]`
  > "în ziua de 4 decembrie a.c., cînd termocen- [...] tralele pe cărbune au produs în realitate 2830 [...] valoarea medie programată, s-a raportat la Guvern că aceste unități [...] au realizat 3610 [...] hidrocentralele Lotru [...] Vidraru, Stejaru [...] au fost continuu menținute în funcţiu- [...] la Guvern nu s-a raportat nimic des- [...] pre folosirea acestor unităţi. [...] în ultimele 10 zile, din lacurile de acumulare de pe [...] a fost consumată o cantitate de circa 200 milioa- [...] acestor rezerve să fie epuizată în întregime în circa 70 de"
- **Consumarea rezervei strategice de păcură (`135.000` t), Termocentrala Brazi la `35` de ore de oprire și epuizarea hidro în `50` de zile (`12 dec.`):** `[PRM-1989-sri-fond-11408-vol9-efective-dss | T0 | L5086-L5103]`
  > "în perioada iulie — noiembrie a.c., circa 135 mii tone păcură din rezervoarele unde erau depozitate rezerva de stat şi custodia. [...] la termocentrala Brazi, unde pînă la data de 12 decembrie a.c. se consumase 29.000 tone din custodie şi 5.000 tone din rezerva de stat, cantităţile rămase asigurînd funcţionarea [...] numai pentru circa 35 ore [...] rezervele din acumulări să fie epuizate în urmă- [...] 50 zile, după care deficitul de putere se va accentua."

### B. Pragul de colaps al industriei grele, sectorului nuclear și spitalelor (`1–18 dec. 1989`)

- **Întreruperea a `651` de întreprinderi industriale (`Vol. 9 P128`):** `[PRM-1989-sri-fond-11408-vol9-efective-dss | T0 | L5109-L5118]`
  > "Au fost întrerupte de 1 - 49 ori un număr de 651 întreprinderi, din care 11 de interes republican [...] Se exemplifică întreprinderile 23 August [...] din Bucureşti [...] şi Tractorul din Braşov, de Autoturisme Piteşti [...] Electroputere Craiova"
- **Oprirea centralei termice la Institutul de Reactori Nucleari Pitești (`Vol. 9 P45`):** `[PRM-1989-sri-fond-11408-vol9-efective-dss | T0 | L1766-L1770]`
  > "trala termică a fost oprită din cauza presiunii scăzute a gazului metan, ceea ce a determinat scăderea temperaturii din spaţiile de producţie a elementelor combustibile pentru Centrala [...] Cernavodă, cu efecte negative asupra calitaţii"
- **Cernavodă: peste `2.000` de absențe zilnice, `40%` neproductivi, barăci neîncălzite (`Vol. 11 P18`):** `[PRM-1989-sri-fond-11408-vol11 | T0 | L775-L798]`
  > "plină în rîndul personalului muncitor se menţine ridicat [...] iar în timpul programului de lu- [...] nu desfăşoară activităţi [...] din coloniile şantierului [...] nu dispun de instalaţii sanitare corespunzătoare, nu sînt încălzite şi iluminate, iar spaţiul [...] să locuiască 6 - 8 persoane."
- **Cazul celor `88` de butelii de oxigen impurificate cu azot livrate spitalelor din Târgu Mureș și Luduș (`12 dec.`):** `[PRM-1989-sri-fond-11408-vol9-efective-dss | T0 | L4716-L4737]`
  > "a dispus continuarea încărcării celor 88 butelii progra- [...] mate şi consemnarea în buletinele de analiză a valorii STAS [...] In aceste condiţii, cele 88 de butelii au fost distribuite [...] la 2 spitale din Tîrgu Mureş şi unul din Luduş. Sesizarea operativă a concentraţiei periculoase de azot [...] retragerea de la spitalele beneficiare a tuturor celor 88"

### C. Seria zilnică a penuriei din București (`3–19 dec.`), protestele pre-Timișoara și coroborarea cu Raportul Tismăneanu

- **Restanțele cumulate la București în `18 decembrie 1989` (`Vol. 11 P38–39`):** `[PRM-1989-sri-fond-11408-vol11 | T0 | L1634-L1678]`
  > "în ziua de 18 decembrie 1989 [...] carne tăiată: din 383 tone s-au livrat 103 tone [...] fasole boabe: din 322 tone s-au livrat 51 tone [...] restanţe de peste 4.621 tone de carne tăiată [...] 2.945 tone [...] 19.741 mii bucăți ouă [...] 12.278 tone legume [...] 15.991 tone cartofi [...] 5.225 tone fasole boabe"
- **Restanțele din `19 decembrie 1989` — `0` tone orez din `129` planificate (`Vol. 9 P20`):** `[PRM-1989-sri-fond-11408-vol9-efective-dss | T0 | L698-L724]`
  > "privind aprovizionarea Capitalei cu unele produse agroalimentare în ziua de 19 decembrie 1989 [...] orez: din 129 tone nu s-a livrat [...] mulat restanţe de peste 4.871 tone de carne tăiată [...] 1.758 tone carne pentru preparate și semipreparate culinare [...] 12.958 tone legume [...] 5.348 tone fasole boabe"
- **Protest salarial pre-Timișoara la Baia Mare (`12–13 dec. 1989`, `75` muncitori, `4.200` salariați afectați):** `[PRM-1989-sri-fond-11408-vol9-efective-dss | T0 | L4972-L4996]`
  > "Din datele existente rezultă că în cursul zilei de 12 decembrie [...] circa 75 de persoane din cadrul secţiei metalurgică [...] electroliză cupru [...] au refuzat să primească retributia pe motivul că [...] aceasta reprezintă numai 80,3 la sută. [...] la neajunsurile din aprovizionarea cu alimente şi căldură. [...] fiind afectați [...] toți cei 4.200 de oameni ai muncii."
- **Coroborare și nuanțare față de Raportul Tismăneanu (`OFF-2006`, cap. criza anilor 1980):** `[OFF-2006-comisia-tismaneanu-raport | T2_TISM | L31736-L31747]`
  > "Alimente de bază (pâinea, zahărul, uleiul, ouăle, laptele, carnea) deveniseră bunuri rare, în ciuda măsurilor de raţionalizare instituite de regim. [...] Populaţia şi nu mamuţii industriali a fost cea care a trebuit să suporte cu stoicism „raţionalizările" la capitolul energie electrică [...] Alienarea faţă de regim şi nemulţumirea populară au înregistrat în această perioadă de criză cote îngrijorătoare"

---

## 3. Seria temporală extrasă a colapsului aprovizionării Capitalei (`3–19 dec. 1989`, `UM 0617` / MCI)

| Dată (`dec. 1989`) | Sursă (`T0`) | Restanță cumulată carne tăiată (tone) | Restanță preparate carne (tone) | Restanță brânzeturi (tone) | Livrare zilnică preparate carne (din `347` t plan) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **`3 dec.`** | `SRI Vol. 9 L2523–2556` | `802` (`69,7%`) | `489` (`46,9%`) | `250` | `107` t (`30,8%`) |
| **`4 dec.`** | `SRI Vol. 9 L2945–2971` | `1.077` (`70,3%`) | `693` (`49,9%`) | `314` (`72%`) | `144` t (`41,4%`) |
| **`5 dec.`** | `SRI Vol. 9 L3091–3145` | `1.333` (`69,5%`) | `875` (`50,4%`) | `380` (`69,7%`) | `165` t (`47,5%`) |
| **`6 dec.`** | `SRI Vol. 9 L3428–3461` | `1.534` (`66,7%`) | `1.052` (`50,4%`) | `454` (`69,4%`) | `170` t (`48,9%`) |
| **`7 dec.`** | `SRI Vol. 9 L3811–3835` | `1.784` (`66,5%`) | `1.211` (`49,8%`) | `509` | `188` t (`54,1%`) |
| **`11–12 dec.`** | `SRI Vol. 9 L4612–4954` | `2.543 → 2.845` | `1.739 → 1.944` | `716 → 777` | `115 → 143` t (`33–41%`) |
| **`13–15 dec.`** | `SRI Vol. 9 L5320–5569` | `3.103 → 3.823` | `2.105 → 2.454` | `824 → 923` | `166 → 234` t (`48–67%`) |
| **`18 dec.`** | `SRI Vol. 11 L1634–1678` | **`4.621`** (`67,0%`) | **`2.945`** (`47,1%`) | **`1.051`** (`53,5%`) | `146` t (`42,0%`) |
| **`19 dec.`** | `SRI Vol. 9 L698–726` | **`4.871`** (`66,9%`) | **`3.104`** (`47%`) | **`1.105`** (`53,3%`) | `188` t (`54,1%`) *(orez: `0 / 129` t!)* |

*(Notă OCR: procentele din tabelele tipărite au uneori semnul `%` recunoscut de OCR ca `2`, `4` sau `7` — ex. `41,42` = `41,4%`; toate cantitățile în tone sunt verificate prin raportul exact `livrat / planificat`.)*

---

## 4. Ipoteză alternativă și condiții de infirmare

- **Ipoteza alternativă:** Raportările `UM 0617` reflectă o stare endemică a iernilor `1985–1989` (așa cum arată și Raportul Tismăneanu pentru `1981–1988`), deci nu ar fi „cauza suficientă” a izbucnirii Revoluției exact pe `16 dec.` (care a avut un declanșator politico-simbolic la Timișoara).
- **Ce dovedește însă seria `T0`:** Nu explică *scânteia* din `16 dec.`, ci **colapsul capacității de comandă și autocorecție a statului**: în decembrie 1989, sistemul intrase în fază terminală de *auto-orbire cibernetică* (falsificarea terminalelor video din birourile Guvernului pentru a masca epuizarea hidrocentralelor în `50` de zile și a păcurii Brazi în `35` de ore), în timp ce aparatul de contrainformații economice documenta cu precizie prăbușirea fără a o mai putea opri.
- **Condiții de infirmare și limită longitudinală (v3.1):** Prezenta serie `T0` documentează un **fapt primar cert pentru `1–19 dec. 1989`**, dar nu dispune încă de un grup de control istoric (`dec. 1987`, `dec. 1988`). Dacă seriile zilnice `UM 0617` din iernile anterioare ar indica un nivel identic de epuizare a rezervelor de stat de păcură (`35` ore la Brazi) și falsificare activă a terminalelor video guvernamentale, caracterul „fazei terminale specifice lui decembrie 1989” ar trebui reîncadrat ca cronicitate multianuală.
