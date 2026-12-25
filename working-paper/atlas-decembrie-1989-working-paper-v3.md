# Decembrie 1989 în sursele oficiale: auditul documentelor și geografia violenței după 22 decembrie

**Working Paper v3.2 (decembrie 2026) | Decembrie 1989 · Open Data (proiect independent de analiză de text și date) | Concept DOI: `10.5281/zenodo.25481446`**  
**Site interactiv și date:** `decembrie1989open.github.io/atlas-decembrie-1989` | **Contact:** `decembrie1989.open@gmail.com`  
**Corpus analizat:** `42` de surse, `1.200.138` de cuvinte (`74,2%` din afara Fondului SRI): `33` de texte incluse în repository și `9` surse externe, indicate prin link | `160` de ancore către surse, dintre care `152` verificate automat | `14` planșe

---

> **SINTEZA STUDIULUI:** Lucrarea are două părți cu statut diferit. Prima verifică documentele oficiale despre Decembrie 1989; a doua explorează, pe date județene, violența de după 22 decembrie. Autorul nu este istoric, iar lucrarea nu a trecut prin evaluare colegială.
> **1. Partea I — Auditul surselor.** Raportul Senatului (`1994`) și Rechizitoriul din `2019` nu sunt surse independente: au în comun `2.451` de cuvinte în pasaje identice și aceeași ordine neobișnuită a orașelor. Documentele oficiale conțin erori de adunare care se pot verifica direct. Textul publicat al teleconferinței din `20 decembrie` nu conține cuvântul „terorist”, deși rechizitoriul afirmă contrariul.
> **2. Partea a II-a — Violența după 22 decembrie (analiză exploratorie).** `93,0%` dintre morții din provincie se află în cele `18` județe cu garnizoane majore, asociere care rezistă corecției pentru teste multiple. Distribuirea de arme către civili este asociată cu mai multe victime la nivelul provinciei, dar nu și atunci când comparăm numai județele cu garnizoane majore. Datele nu identifică autorii focurilor.
> **3. Ce nu arată studiul.** Nu stabilește vinovății și nu exclude existența unor trăgători organizați. Efectivele județene ale Securității folosite aici cuprind numai ofițeri teritoriali, nu Trupele de Securitate, USLA sau Direcția a V-a.
> **4. Anexe.** Distrugerea arhivelor (rezultat neconcludent), cronologia primelor focuri (descriptivă), pista sovietică, abrevierile, lista surselor și erata față de v3.1.

---

## 1. Întrebarea, sursele și statutul constatărilor

Între `22` și `27 decembrie 1989`, după plecarea lui Nicolae Ceaușescu, au murit `853` de persoane și au fost rănite `2.157`, potrivit rechizitoriului din `2019` (`OFF-2019 L2552`). Sunt de peste cinci ori mai mulți morți decât în zilele `16–21 decembrie`. Studiul pune două întrebări. Cât de solide și de independente sunt documentele oficiale pe care se sprijină discuția? Ce se poate spune, pornind de la ele, despre locurile în care s-a murit?

Fiecare ipoteză este formulată astfel încât să poată fi infirmată, în sensul lui Karl Popper: fiecare capitol spune ce probă ar infirma-o. Codurile `HIP-NNN` trimit la fișele din directorul `ipoteze/`, iar trimiterile de forma `L123` indică linia din fișierul text al sursei.

### Statutul procedural al rechizitoriului

- **Textul folosit** este extrasul anonimizat al rechizitoriului nr. `11/P/2014`, din aprilie `2019`. Un rechizitoriu este actul de acuzare al procurorului, nu o hotărâre judecătorească. De aceea scriem „rechizitoriul reține” sau „rechizitoriul acuză”.
- **Parcursul dosarului:** Înalta Curte a restituit cauza la parchet prin decizie definitivă în noiembrie `2021`. Un nou rechizitoriu a fost emis la `29 iulie 2022`, iar la `20 septembrie 2024` cauza a fost din nou restituită definitiv. La sfârșitul anului `2026`, presa o consemna ca aflată la Secția Parchetelor Militare.
- **Persoanele acuzate:** Ion Iliescu a murit la `5 august 2025`. Nu există o hotărâre pe fond. Toate persoanele acuzate beneficiază de prezumția de nevinovăție.

### Criterii de numire a persoanelor

Numim persoanele care ocupau funcții de conducere la nivel central, pe cele inculpate public și pe cele care dau numele unei hotărâri CEDO. Ofițerii de rang mediu, martorii și persoanele private apar prin funcție sau rol, chiar dacă numele lor figurează în sursă. Unele nume mascate cu `(...)` în rechizitoriu apar în clar în Raportul Senatului; le folosim numai pentru conducerea centrală și semnalăm mascarea.

### Constatări robuste și constatări exploratorii

Pentru fiecare ipoteză statistică am ales un singur test principal, pe ranguri, și am aplicat corecția Holm–Bonferroni pe toate cele șapte teste. „Robust” se referă la asocierea statistică, nu la o relație de cauzalitate.

| Test principal | `p` | `p` corectat (Holm) | Statut |
|---|---:|---:|---|
| Garnizoane majore și morți (`N = 40`) | `0,0001` | `0,0007` | Asociere robustă |
| Arme distribuite civililor și morți (`N = 40`) | `0,0016` | `0,0096` | Robustă la nivelul provinciei, confundată cu garnizoanele |
| Arme distribuite civililor, numai între garnizoane (`N = 18`) | `0,0833` | `0,1666` | Nesemnificativ |
| Faza 1 și Faza 2, corelație de rang | `0,0016` | `0,0096` | Asociere robustă |
| Ofițeri DSS și morți, corelație de rang | `0,0089` | `0,0356` | Exploratoriu; dispare între garnizoane |
| Frontiera cu URSS și morți | `0,0285` | `0,0856` | Nesemnificativ după corecție |
| Distrugerea arhivelor și morți | `0,5672` | `0,5672` | Neconcludent |

Constatările fără test statistic au alt fel de temei. Textele comune (`HIP-027`), erorile de adunare (`HIP-011`) și numărătoarea cuvintelor (`HIP-003`) se verifică direct în surse. Capitolele despre comunicații, București, muniție și energie sunt analize documentare exploratorii.

---

## 2. Literatura existentă și ipotezele concurente

### Ce se știa deja

Lucrarea nu pornește de la zero. Peter Siani-Davies (`2005`) oferă reconstrucția de referință a evenimentelor și a miturilor lor. Dragoș Petrescu (`2010`) explică revoluția prin cultură, structură și contingență. Ruxandra Cesereanu (`2004`) clasifică interpretările în „revoluție pură”, teorii ale conspirației și teorii hibride. Richard Andrew Hall (`1997`) analizează felul în care versiunile provenite din Securitate au modelat relatările de după `1989`. Dennis Deletant (`1995`) descrie aparatul Securității înainte de `1989`, iar Nestor Ratesh (`1991`) este una dintre primele sinteze. Alex Mihai Stoenescu (`2004–2005`) tratează evenimentele într-o istorie a loviturilor de stat. Andrei Ursu, Roland O. Thomasson și Mădălin Hodor (`2019`) susțin teza unei contrarevoluții a Securității. Documentele sovietice din *CWIHP Bulletin* nr. `10` sunt publicate din `1998`.

Clasificarea de mai jos este provizorie: nu am făcut încă o confruntare pagină cu pagină cu aceste volume, iar rubrica „posibil nou” trebuie verificată de specialiști.

| Constatare | Statut față de literatură |
|---|---|
| Cei mai mulți morți sunt după 22 decembrie; foc între unități proprii; arme la civili | Cunoscut; aici cuantificat pe județe |
| Lipsa dovezilor pentru o înțelegere la Malta; refuzul sovietic de a interveni | Cunoscut; aici verificat lexical |
| Blocarea anchetelor în anii 1990 | Cunoscut, inclusiv din hotărârile CEDO |
| Concentrarea morților în județele cu garnizoane majore | Cuantificat aici |
| Textele comune dintre Raportul Senatului și rechizitoriu | Posibil nou (de verificat) |
| Inventarul erorilor de adunare din documentele oficiale | Posibil nou (de verificat) |
| Absența cuvântului „terorist” din teleconferința din 20 decembrie | Posibil nou (de verificat) |
| Seria zilnică a notelor energetice `UM 0617` | Posibil nou (de verificat) |

### Ipoteze concurente

| Ipoteză | Ce este compatibil cu ea în surse | Ce pot spune datele județene |
|---|---|---|
| **Contrarevoluție organizată a Securității** | Tiruri precise la Turda, focuri din blocuri la București, vehicule neidentificate la Reșița și Arad | Nu o pot testa. Efectivele folosite exclud Trupele de Securitate, USLA și Direcția a V-a, iar puțini trăgători pot produce multe victime |
| **Lovitură de stat sau diversiune a noii puteri** | Ordine contradictorii, alarme difuzate la TVR, tăierea legăturilor telefonice | Nu pot separa intenția de dezorganizare |
| **Panică și foc între unități proprii** | Otopeni, sediul MApN, Brăila; concentrarea morților în garnizoane | Compatibile, dar nu decisive: garnizoanele puteau fi și ținte |
| **Intervenție străină** | Creșterea intrărilor sovietice în decembrie 1989; estimări din Raportul Senatului | Nu susțin o acțiune la frontiera de est, dar efectul se confundă cu lipsa garnizoanelor |

Ipotezele nu se exclud reciproc. Absența condamnărilor nu dovedește absența trăgătorilor, mai ales că anchetele au fost ele însele deficitare (capitolul 4).

---

## 3. [Partea I · Auditul surselor] Rapoartele oficiale nu sunt martori independenți (`HIP-027`)

> **PE SCURT:** Citite separat, Raportul Senatului și rechizitoriul din 2019 par două anchete care se confirmă reciproc. Comparația automată arată că al doilea reia pasaje întregi din primul sau că ambele provin dintr-un text comun. Acordul dintre ele nu este deci o confirmare independentă.

> **IPOTEZĂ (`HIP-027`):** Volumele SRI, Raportul Senatului (`1994`) și Rechizitoriul (`2019`) formează un lanț de texte înrudite. Am căutat secvențe comune de șapte cuvinte în `38` de texte (`1.185.296` de unități lexicale), fără potrivirile din interiorul aceleiași instituții, și am reținut pasajele de cel puțin `12` cuvinte.

![Figura 1 — Textele comune dintre SRI, Senat și Parchet și poziția separată a Raportului Tismăneanu (HIP-027)](../figuri/fig10_arbore_copiere_hip027.png)

### Pasajele comune

| Pereche instituțională | 7-grame unice comune | Cuvinte comune (`≥ 12` cuv.) | Pasaje | Observații |
|---|---:|---:|---:|---|
| **Senat (1994) și Parchet (2019)** | **`1.692`** | **`2.451`** | **`104`** | `OFF-2019` citează Senatul de `4` ori (`L189, L665, L691, L1027`), dar reia fără citare și alte pasaje (`P. I L234–235`, `P. V L26`, `P. VII L712–713`). |
| **SRI (1991–1992) și Senat (1994)** | `748` | **`1.201`** | `44` | `1.067` de cuvinte din Vol. 7 apar în Partea VIII (`L71–100`). Un pasaj despre bruiajul de la Reșița apare și în Vol. 4, și în Partea VIII (`L106`). |
| **SRI (1991–1992) și Parchet (2019)** | `23` | `0` | `0` | Nu apar preluări directe. |
| **Tismăneanu (2006) și restul corpusului** | `84` | `19` | `1` | Singurul pasaj comun este definiția genocidului din art. 357 C.p. |

### Ordinea orașelor

Ambele texte prezintă orașele din provincie grupate după inițială, dar cu aceleași patru abateri de la ordinea alfabetică: Buzău înainte de Brașov, Constanța înainte de Caransebeș, Lugoj înainte de Hunedoara, Turda înainte de Târgu-Mureș și Târgoviște (`OFF-2019 L1290–L1914`; `OFF-1994` Partea VII). Dacă ordinea din fiecare grup ar fi fost aleasă independent și la întâmplare, probabilitatea coincidenței ar fi `1 / (3! × 3! × 2! × 3!)` = **`1/432 = 0,0023`**. Calculul este orientativ, pentru că presupune alegeri aleatorii. Argumentul principal rămân pasajele comune.

### Exemple de proză comună

`OFF-1994 Partea I L234` → `OFF-2019 L132–L137` (*„în megalomania sa paranoică, a rămas insensibil la toate semnalele exterioare, incapabil să recepteze corect sensul istoriei şi prea puţin dispus să se adapteze progresului acesteia. Rezultatul, o izolare totală a ţării noastre pe plan extern, fără precedent în trecutul istoric al României.”*); `Partea I L235` → `OFF-2019 L178–L183` (`54` cuvinte verbatim: *„paleative pentru remedierea unor grave disfuncţionalităţi ale organismului economic...”*); `Partea VII L712–713` → `OFF-2019 L1606–1614` (`53` cuvinte verbatim, Craiova) și `Partea V L26` → `OFF-2019 L1474–1476` (Cluj).

**Consecința pentru restul lucrării.** Afirmațiile care se sprijină numai pe acest lanț de texte au o singură confirmare, nu trei. Hotărârile CEDO, documentele din decembrie 1989 și arhivele externe rămân surse separate.

- **Cum poate fi infirmată (`HIP-027`):** Dacă *Sinteza Parchetelor Militare (1990–1994)* conține deja aceleași pasaje și aceeași ordine a orașelor, filiația directă devine descendență dintr-un text comun. Lipsa de independență ar rămâne.

---

## 4. [Partea I · Auditul surselor] Erori de calcul și anchete blocate (`HIP-011` + `HIP-013`)

> **PE SCURT:** Mai multe totaluri din documentele oficiale nu se potrivesc cu propriile lor componente. Separat, șase hotărâri CEDO descriu anchete închise în anii 1990 și reluate ulterior, într-o perioadă în care procurorii militari făceau parte din ierarhia militară.

> **IPOTEZĂ (`HIP-011` + `HIP-013`):** Bilanțurile oficiale publicate între `1989` și `2019` conțin erori interne care pot fi verificate prin simplă adunare. Hotărârile CEDO oferă o explicație instituțională pentru slăbiciunea anchetelor, fără să stabilească autorii faptelor.

![Figura 2 — Bilanțurile oficiale, erorile de adunare și soluțiile de neurmărire penală (HIP-011 + HIP-013)](../figuri/fig7_audit_matematic_si_cedo_v2.png)

### Verificarea bilanțurilor

| Document oficial al statului  | Morți total | Morți post-22 (`%`) | Răniți total | Eroare aritmetică / anomalie verificată verbatim |
|---|---:|---:|---:|---|
| **Stenograma Târgoviște (`25 dec. 1989`, `T0`)** | `64.000` / `>60.000` | — | — | **Cifre diferite în aceeași zi:** sală `64.000` / `400 mil. $` (`L135, L196`) → TVR `14:50` `>60.000` / `>1 mld. $` (`L343–347`); *„Cu drept de recurs”* (`L362`); decret antedatat `24 dec.` vs. numire `26 dec.` (`M.O. nr. 4`). |
| **Senat Partea IV — București (`1994`, `L657`)** | `1.104`* | `1.104`* | `3.352`* | **Total greșit atribuit:** `107` MApN + `997` civili = `1.104` și `312 + 3.040 = 3.352` — totalul **național** prezentat drept „populația civilă din București după 22 dec.” (real: `480–495`). |
| **Senat Opinii separate (`1994`, `L902, L927`)** | `1.104` | `942` (`85,3%`) | `3.352` | **Trunchiere & suspecți:** răniți București `127` în loc de `1.275` (`495+1275=1770`); suspecți declarați `1.425`, dar `1.146 + 727 = 1.873` (diferență `+448`). |
| **Parchet Militar ÎCCJ — adresă CEDO (`5 iun. 2008`)** | **`>1.200`** | — | **`>5.000`** | **Diferență între documentele aceleiași instituții (`L35`):** cu circa `200` de morți și `2.000` de răniți mai mult decât rechizitoriul din `2019`. |
| **Rechizitoriu Parchet Militar (`2019`, `L2553–3877`)** | `1.006` | `853` (`84,8%`) | `2.988` vs. **`3.047`** | **Eroare aritmetică:** `890 + 2.157 = 3.047 ≠ 2.988` (diferență `+59` răniți) + 3 bilanțuri incompatibile: `853/2.157` (Iliescu), `853/2.150` (alt inculpat, `L3606`), `814/2.135` (Rus `L3877`). |

Alte neconcordanțe: la Turda, `13` morți și `31` de răniți fac `44`, nu `34` de victime (`P. VII L866`), probabil o greșeală de transcriere, pentru că `P. V L399` dă `21` de răniți; la Otopeni, componentele însumează `51`, nu `49` de morți (`P. IV L781`); la Televiziune, `61` de militari și `213` civili răniți fac `274`, nu `267` (`P. IV L860`); benzile de altitudine CAAT însumează `142%` (`P. VIII L124`). Unele pot fi simple greșeli de transcriere.

### Ce arată hotărârile CEDO

1. **Soluțiile de neurmărire.** Anchetele au fost închise la Cluj (`15 oct. 1992`), Brașov (`28 dec. 1994`), București (`20 sept. 1995`) și Timișoara (`29 mar. 1996`); la Târgu Secuiesc, dosarul a dispărut o vreme. O scrisoare a parchetului din `22 mai 2009` arată că `126` de decizii de neîncepere a urmăririi penale, pronunțate în dosare separate, au fost infirmate și conexate la dosarul `97/P/1990` (`DOS-2011`, `§36`). Textul nu spune că ele fuseseră emise simultan sau coordonat.
2. **Subordonarea procurorilor militari.** În *Elena Apostol* (`L94`), Curtea reține că procurorii militari se aflau, cel puțin până în `2004`, într-un raport de subordonare în cadrul ierarhiei militare.
3. **Brașov, noaptea de `22/23 decembrie`.** Decizia parchetului militar citată de CEDO (`§48`) privește `39` de morți și `82` de răniți. Militarii MApN au folosit `270.000` de cartușe, gărzile patriotice și civilii `39.480`, iar „trupele de miliție din Securitate” `1.079`. În total, `310.559`. Tot în hotărâre, un medic militar declară că primise ordin să nu facă autopsii (`L76`).
4. **Un contraexemplu.** În *Agache* (`L90`), un raport parlamentar consemnează că în Harghita și Covasna au fost distruse `38` de posturi de miliție și uciși `6` angajați ai Ministerului de Interne, fără ca aceștia să fi folosit armele.

Presa a relatat despre trei hotărâri CEDO noi, pronunțate în toamna anului `2026` (*Gîndilă*, *Sandu* și *Chirca*). Ele nu sunt incluse în corpus.

- **Cum poate fi infirmată (`HIP-011` + `HIP-013`):** Prin refacerea adunărilor la liniile citate sau prin documente care arată că anchetele au fost închise din motive independente de statutul procurorilor.

---

## 5. [Partea I · Auditul surselor] Cuvântul „terorist” în 20 decembrie 1989 (`HIP-003`)

> **PE SCURT:** Rechizitoriul afirmă că Nicolae Ceaușescu i-a numit „teroriști” pe manifestanți în teleconferința din 20 decembrie și că a folosit termenul pentru prima dată în acea seară, la televizor. Textul publicat al teleconferinței nu conține cuvântul, iar alte documente îl atestă în aparatul militar cu câteva zile mai devreme.

> **IPOTEZĂ (`HIP-003`):** Două afirmații din rechizitoriu (`OFF-2019 L544–L548` și `L261–L263`) nu se potrivesc cu textele din decembrie 1989 disponibile public. Verificarea se face pe transcrierea de pe Wikisource și rămâne sub rezerva colaționării cu stenograma sau înregistrarea originală.

![Figura 3 — Vocabularul teleconferinței și al cuvântării televizate din 20 decembrie și atestările anterioare ale termenului „terorist” (HIP-003)](../figuri/fig8_audit_nlp_terorist_20dec_v2.png)

### Teleconferința și cuvântarea televizată

| Termen | Teleconferința (circa `17:30`, `L90–L106`) | Cuvântarea (`19:00`, `L107–L148`) | Observații |
|---|---:|---:|---|
| Gorbaciov / Bush / Malta / SUA / Panama | `6 / 3 / 3 / 3 / 2` (`17`) | `0` | Referirile la marile puteri lipsesc din discursul public. |
| Budapesta | `2` | `1` | Apare în ambele texte. |
| terorist* | **`0`** | **`6`** | `OFF-2019 L547` îl plasează în teleconferință. |
| fascist* | `0` | `3` | Apare numai în cuvântare. |
| huligan* | `1` | `1` | Apare în ambele texte. |

### Atestări anterioare

1. **`17 decembrie, 15:15`:** Marele Stat Major cere pregătirea truselor din *„completele de luptă antiteroristă”* (`OFF-1994` Partea III, `L121`).
2. **`17 decembrie`, seara (dată dedusă din context):** IJMI Dâmbovița avertizează asupra unui atac *„diversionist-terorist”* (`SRI Vol. 12`, p. 50, f. 45).
3. **`18 decembrie, 06:15`:** generalul Ștefan Gușă raportează despre *„elemente străine, specializate în acțiuni de diversiune și terorism”* (`Opinii separate`, `L533`).
4. **`18–19 decembrie` (dată dedusă din ordinea filelor):** jurnalul Diviziei 18 Mecanizate îi atribuie generalului Mihai Chițac ordinul de a face manevre *„pentru a nu se permite formarea grupurilor de teroriști”* (Sentința CSJ `9/1999`, `L535–L542`).
5. **`19 decembrie, 12:00`:** generalul Ilie Ceaușescu vorbește cadrelor de la Timișoara despre *„elemente teroriste”* (`Opinii separate`, `L605`).

- **Cum poate fi infirmată (`HIP-003`):** Printr-o stenogramă completă sau o înregistrare a teleconferinței în care termenul apare, ori prin facsimile care datează atestările de mai sus după ora `19:00` din `20 decembrie`.

---

## 6. [Partea I · Auditul surselor] Pe cine numesc rapoartele (`HIP-022`)

> **PE SCURT:** Rechizitoriul din 2019 vorbește proporțional mult mai des decât Raportul Senatului despre cei trei inculpați. Explicația cea mai simplă este procedurală: numai persoanele în viață pot fi trimise în judecată. Raportul Tismăneanu, consacrat dictaturii, aproape că nu menționează comanda militară din decembrie 1989.

> **IPOTEZĂ (`HIP-022`):** Rapoartele distribuie diferit atenția între aceiași `26` de actori. Corelația de rang dintre mențiunile din Senat și cele din rechizitoriu este slabă (`ρ = +0,075`; fără cei `7` actori mascați, `ρ = +0,167`). Alegerea actorilor aparține autorului, iar mascarea numelor afectează direct numărătoarea.

![Figura 4 — Mențiunile actorilor-cheie în Raportul Senatului, în rechizitoriu și în Raportul Tismăneanu (HIP-022)](../figuri/fig11_selectie_biologica_hip022.png)

| Actor-cheie (`N = 26` selectați) | `Senat 1994` (`T2`) | `Parchet 2019` (`T3` nominal) | `Tismăneanu 2006` (`T3`) | Situația în dispozitivul `OFF-2019` (`L5462–L5558`) |
|---|---:|---:|---:|---|
| **Ion Iliescu** *(inculpat)* | `107` (`8,1%`) | **`132` (`35,2%`)** | **`50`** *(+ fișă `L44721`)* | **Trimis în judecată** (`art. 439 C.p.`) |
| **Gelu Voican Voiculescu** *(inculpat)* | `38` (`2,9%`) | **`34` (`9,1%`)** | `0` | **Trimis în judecată** (`art. 439 C.p.`) |
| **gl. Iosif Rus** *(inculpat)* | `13` (`1,0%`) | **`24` (`6,4%`)** | `0` | **Trimis în judecată** (`art. 439 C.p.`) |
| **gl. Nicolae Militaru / Eftimescu / Hortopan / Brucan / Cico** | `161` (`12,1%`) | `108` (`28,8%`) | `10` *(doar Brucan)* | Clasare prin **deces** (`art. 16(1)(f)`, fapte reținute de procuror) |
| **gl. Victor Stănculescu** *(decedat `2016`)* | **`96` (`7,2%`)** | **`0`** *(mascat `(...)`)* | `1` (`L44059`) | Clasare prin **deces**, **mascat `(...)` chiar în dispozitiv (`L5506`)** |
| **gl. Vasile Milea** *(decedat `22 dec. 1989`)* | **`232` (`17,5%`)** | `20` (`5,3%`) | **`0`** | Clasare prin **deces** (Faza 1) |
| **gl. Ștefan Gușă** *(decedat `1994`)* | **`160` (`12,1%`)** | **`2` (`0,5%`)** *(pasiv)* | **`0`** | Nu apare în dispozitiv (mascat la `L3315`) |
| **gl. Mircea Mocanu** *(CAAT, decedat `2016`)* | `4` (`0,3%`) | `2` (`0,5%`) | `0` | Clasare lipsă probe — mascat la `L3309`, numit la `L5534` |
| **Comandanți militari absenți din `OFF-2006`** | `787` (`59,4%`) | `169` (`45,1%`) | **`0` (`13` actori)** | *Milea, Gușă, Eftimescu, Militaru, Hortopan, Chițac, Rus, Voican, Cico, doi ofițeri USLA, Dragomir, Nuță* |

Ponderea celor trei inculpați crește de la `11,9%` (`158` din `1.326` de mențiuni) la `50,7%` (`190` din `375`), adică de `4,25` ori. Nu aplicăm un test de semnificație, pentru că mențiunile din același text nu sunt independente. Dintre cei `9` decidenți în privința cărora rechizitoriul reține fapte, `6` muriseră deja. Raportul Tismăneanu nu menționează `16` dintre cei `26` de actori, între care cei `13` din ultimul rând al tabelului; absența este în parte firească, dat fiind mandatul comisiei.

- **Cum poate fi infirmată (`HIP-022`):** Prin refacerea numărătorii pe varianta neanonimizată a rechizitoriului sau pe o listă de actori aleasă independent.

---

## 7. [Partea a II-a · Analiză exploratorie] Orașe vecine, bilanțuri diferite (`HIP-019`)

> **PE SCURT:** Brăila și Galați, Brașov și Prahova, Turda și Cluj-Napoca au avut soarte foarte diferite după 22 decembrie. Comparația sugerează patru condiții locale care merită verificate, dar perechile au fost alese după ce rezultatul era cunoscut, așa că ele ilustrează o ipoteză, nu o demonstrează.

> **IPOTEZĂ (`HIP-019`):** Violența a rămas limitată acolo unde au fost îndeplinite patru condiții: **`C1`** comandă militară unică, **`C2`** nicio distribuire de arme către civili, **`C3`** evidența și prezența cadrelor DSS, **`C4`** verificare între unități și disciplină de foc.

![Figura 5 — Trei perechi de orașe și cele patru condiții locale C1–C4 (HIP-019)](../figuri/fig4_anatomia_pacii_perechi_oglinda_hip019.png)

### Cele trei perechi

1. **Brăila (`35` de morți) și Galați (`2`), la `20 km`.** La Galați, Securitatea și-a strâns armamentul în cursul dimineții și l-a predat armatei după-amiază, comanda a fost preluată de MApN, iar cadrele au rămas prezente zilnic (`Vol. 2, L17584–L17617`). Informația provine de la SRI și poate fi părtinitoare. La Brăila au acționat trei comandamente rivale, conduse de doi ofițeri activi și un general în rezervă; circa `75%` din personalul IJMI lipsea la ora `17:00`, după ce comandantul Securității îi trimisese acasă pe lucrătorii operativi (`L182`), s-au distribuit arme civililor, iar militari ai `UM 01478` au ucis `7` oameni dintr-o subunitate proprie (`OFF-1994` Partea VII, `L160–L192`).
2. **Brașov (`68` de morți) și Prahova (`0`), la `60 km`.** În Prahova, cinci alarme false au fost oprite prin dialog între echipaje (`Vol. 7, L2030–L2043`, tot o sursă SRI). La Brașov s-au distribuit arme la `595` de civili, alți peste `200` au luat arme din depozite, iar un televizor cu amplificare transmitea alarmele mulțimii (`Partea VII, L303–L315`). Cele `310.559` cartușe și cei `39` de morți din documentul citat de CEDO se referă numai la centrul orașului, în noaptea de `22/23 decembrie`.
3. **Turda (`12–13` morți) și Cluj-Napoca (`0`), la `30 km`.** La Cluj-Napoca, armata a strâns armele civililor, iar gărzile patriotice au tras `6` cartușe din `40.940` (`Partea V, L291–L292`). La Turda, președintele local al FSN a deschis magazia Securității și a distribuit arme (`Partea VII, L844`). Tot la Turda sunt consemnate tiruri precise asupra unei unități militare.

| Pereche-Oglindă | Oraș / Județ | Cadre DSS | `C1` Comandă unică | `C2` Fără arme la civili | `C3` DSS inventariat & prezent | `C4` Verificare & disciplină foc | **Morți după 22 dec.** |
|---|---|---:|:---:|:---:|:---:|:---:|---:|
| **Perechea A (`20 km`)** | **Brăila** | 95 | **NU** (3 com.) | **NU** (arme distribuite) | **NU** (75% lipsă) | **NU** (UM 01478) | **35** |
| | **Galați** | 147 | **DA** (MApN) | **DA** | **DA** (22 dec. + zilnic) | **DA** (mixt MApN) | **2** |
| **Perechea B (`60 km`)** | **Brașov** | 194 | **NU** (22/23) | **NU** (595+200) | **NU** (absenți+48) | **NU** (alarme TVR) | **68** |
| | **Prahova** | 190 | **DA** | **DA** | **DA** (100% control) | **DA** (5 crize oprite) | **0** |
| **Perechea C (`30 km`)** | **Turda** | *(CJ)* | Parțial | **NU** (arme distribuite) | Parțial (spart) | **NU** (+foc ceață) | **12–13** |
| | **Cluj-Napoca** | 236 | **DA** (A.4-a) | **DA** (strânse) | **DA** (15:00 preluat) | **DA** (6/40.940) | **0** |
| **Control extrem** | **Sibiu** | 143 | **NU** (MApN/MI) | Parțial | **NU** (asediu IJMI) | **NU** (foc masiv) | **86** |

### Rezultatul la nivelul provinciei și limita lui

Cele patru județe în care s-au distribuit arme civililor (Arad, Brașov, Brăila, Cluj/Turda) au în medie `33,50` de morți, față de `6,64` în rest (`p_rank = 0,0016`). Împreună cu București și Ilfov, ele concentrează `614` dintre cei `853` de morți (`72,0%`). Toate patru sunt însă și județe cu garnizoane majore. **Comparate numai cu celelalte garnizoane, diferența nu mai este semnificativă** (`33,50` față de `15,21`; `p_rank = 0,083`).

Codificarea are și ea limite. La Arad, armele s-au dat pe tabel nominal, nu pe buletin (`P. VII L81`). Sibiul, codificat `0`, a avut o înarmare parțială, iar recodificarea lui schimbă rezultatul dintre garnizoane (`p_rank < 0,0001`). Județul Cluj reunește Cluj-Napoca și Turda, cu situații opuse. O concluzie fermă cere codificarea condițiilor `C1–C4` pentru toate cele `18` garnizoane, de către o persoană care nu cunoaște bilanțul.

- **Cum poate fi infirmată (`HIP-019`):** Printr-o garnizoană majoră care a îndeplinit toate cele patru condiții și a avut totuși peste `15` morți, sau printr-una în care `C1–C3` au lipsit și nu a murit nimeni.

---

## 8. [Partea a II-a · Analiză exploratorie] Garnizoanele și cele două faze ale violenței (`HIP-018` + `HIP-016`)

> **PE SCURT:** Peste nouă din zece morți din provincie, după 22 decembrie, se află în județe cu garnizoane majore. Este cel mai solid rezultat statistic al studiului. Harta celor două faze se schimbă mai ales prin amploarea violenței, nu prin ordinea județelor.

> **IPOTEZĂ (`HIP-018` + `HIP-016`):** Geografia morților de după `22 decembrie` este asociată cu garnizoanele majore mai strâns decât cu numărul ofițerilor de Securitate din județ. Între cele două faze se decuplează amploarea, în timp ce ordinea județelor rămâne moderat corelată.

![Figura 6A — Morții din Faza 1 și din Faza 2 în cele 40 de județe din provincie (HIP-018)](../figuri/fig3_doua_revolutii_decuplate_hip018.png)

### Faza 1 și Faza 2

| Categorie și județ / oraș | Morți Faza 1 (`16–21 dec.`) | Morți Faza 2 (`22–27 dec.`) | Evoluție F1 → F2 | Context local consemnat |
|---|---:|---:|---:|---|
| *Epicentre din Faza 1 cu scădere în Faza 2* | | | | |
| **Timiș** (Timișoara + Lugoj) | 75 | 19 | **`-74,7%`** | Contact armată–revoluționari stabilit deja de pe `20 dec.` |
| **Cluj-Napoca** (municipiu) | 26 | **0** | **`-100,0%`** | Armata a 4-a strânge armele civile; GP trag `6/40.940` cartușe |
| **Mureș** | 6 | 4 | `-33,3%` | Dispozitiv stabilizat fără distribuire de arme |
| *Județe fără morți în Faza 1 și cu creștere în Faza 2* | | | | |
| **Brașov / Brăila / Buzău** | **0 / 0 / 0** | **68 / 35 / 26** | de la `0` | Primul foc BV `23 dec. 02:30` (`L316`); BR proteste `22 dec. p.m.` (`L158`) |
| **Dolj / Constanța / Alba / Dâmbovița** | **0 / 0 / 0 / 0** | **22 / 18 / 11 / 10** | de la `0` | `28` rachete AA Craiova; `6` KUB Medgidia; Târgoviște |
| *Confruntare între sedii vecine* | | | | |
| **Sibiu** | 4 | **86** | **`+2.050%`** | Confruntarea directă peste stradă `UM 01512` vs. IJMI (`22 dec.`, circa `12:10–12:15`) |
| **TOTAL PROVINCIE (`40` județe)** | **115** | **373** | **`+224,3%`** | `r = 0,126`; `ρ = 0,467` |

Corelația liniară dintre faze este slabă (`r = 0,126`, `p = 0,12`), dar corelația de rang este moderată și semnificativă (**`ρ = 0,467`, `p = 0,0016`**; pe scară logaritmică, `r = 0,407`). Versiunea anterioară raporta numai prima cifră. Formularea corectă este că amploarea se inversează în câteva locuri, precum Timișoara și Cluj-Napoca, nu că fazele nu au legătură. Cele `34` de județe fără morți în Faza 1 dau `217` dintre cei `373` de morți ai Fazei 2 (`58,2%`).

![Figura 6B — Morții de după 22 decembrie pe județe și testul efectivelor județene ale Securității (HIP-016)](../figuri/fig1_harta_romania_hip016.png)

### Garnizoane, Securitate, arme și frontieră

Capitala este analizată separat (capitolul 10), pentru că o singură valoare extremă ar domina corelațiile.

| Factor structural testat (`N = 40` județe provinciale) | Județe | Cadre DSS (`22.12`) | Morți după 22 dec. | Medie / județ | Morți / 100 DSS | Test (`20.000` de permutări) |
|---|---:|---:|---:|---:|---:|---|
| **Noduri militare majore MApN** | 18 | 2.859 | **347 (`93,0%`)** | **19,28** | 12,14 | **`p_mean = 0,0001`, `p_rank = 0,0001`** |
| Județe non-nod militar | 22 | 2.009 | 26 (`7,0%`) | 1,18 | 1,29 | referință |
| **Arme distribuite civililor** (AR, BV, BR, CJ/Turda) | 4 | 658 | **134** | **33,50** | 20,36 | **`p_mean = 0,0110`, `p_rank = 0,0016`**; între garnizoane `0,083` |
| **Transilvania** (11 județe) | 11 | 1.394 | **190** | 17,27 | **13,63** | descriptiv |
| **Moldova istorică** (8 județe) | 8 | 934 | **6 (`0,70%` RO)** | **0,75** | **0,64** | `p_rank = 0,0576` |
| **Distrugerea arhivelor DSS** | 8 | 813 | 38 | 4,75 | 4,67 | `p_rank = 0,5672` (neconcludent) |

1. **Garnizoanele.** Asocierea rezistă corecției Holm (`p = 0,0007`) și tuturor celor cinci variante de codificare (capitolul 14). Lista garnizoanelor majore este stabilită de autor, iar populația urbană și efectivele militare nu sunt încă incluse în model.
2. **Ofițerii de Securitate.** Pe toată provincia există o corelație moderată (`r = 0,313`; `ρ = 0,411`, `p = 0,0089`). Între cele `18` garnizoane ea dispare (`r = −0,005`; `ρ = −0,068`). Variabila numără numai ofițerii teritoriali din `Vol. 9`. Rezultatul nu infirmă deci implicarea altor structuri ale Securității.
3. **Frontiera cu URSS.** Cele șapte județe au avut împreună `3` morți, dar șase dintre ele nu au garnizoane majore. După corecție, diferența nu este semnificativă (`p = 0,0856`).

- **Cum poate fi infirmată (`HIP-018` + `HIP-016`):** Printr-un model cu efectivele reale ale MApN și populația urbană, în care asocierea cu garnizoanele dispare, sau printr-o listă de garnizoane întocmită independent care dă alt rezultat.

---

## 9. [Partea a II-a · Analiză exploratorie] Comunicații tăiate și ținte false (`HIP-017` + `HIP-007`)

> **PE SCURT:** În 23 decembrie au fost întrerupte legăturile telefonice speciale dintre București și mai multe județe, ceea ce a îngreunat verificarea alarmelor. În același timp, Raportul Senatului consemnează fenomene radar care nu par explicate în întregime de un simulator folosit de armată, așa cum susține rechizitoriul.

> **IPOTEZĂ (`HIP-017` + `HIP-007`):** Lipsa comunicațiilor, alarmele TVR și mișcările de trupe neanunțate au amplificat incidente locale, dintre care unele rămân neexplicate. Dovezile sunt documentare. Nu există un test statistic, iar o parte dintre surse aparțin lanțului descris în capitolul 3.

![Figura 7 — Modelul propus: comunicații întrerupte, alarme și incidente locale (HIP-017 + HIP-007)](../figuri/fig2_graf_motor_bistratificat_hip017.png)

### Întreruperea comunicațiilor

Potrivit Raportului Senatului (`Partea VII, L134`), întreruperea legăturilor guvernamentale cu alte județe a fost propusă de generalul de securitate Stelian Pintilie și aprobată de generalul Ștefan Gușă, începând din `23 decembrie`. Generalul Victor Stănculescu i-a ordonat separat locțiitorului comandantului Unității „R” să desființeze unele telefoane speciale. Întreruperea generală a fost executată de Ministerul Transporturilor și Telecomunicațiilor. Volumele 4 și 7 ale Fondului SRI consemnează întreruperi în aceeași zi. La Arad, legăturile au fost tăiate din ordinul comandantului diviziei. În dimineața de `24 decembrie`, conducătorii revoluționarilor au trimis un tanc după comandantul garnizoanei, bănuit că ar fi dat ordinul (`L133`).

Rechizitoriul susține că din seara de `22 decembrie` comunicațiile aparțineau exclusiv MApN (`L3121–L3138`). Un documentar al MApN din `1994` dă alte repere: rețeaua guvernamentală întreruptă la `25 decembrie, ora 11:00`, iar punctele de interceptare ale MI dezactivate la ora `22:00` (`Partea IV, L631–L638`). În noaptea de `22 decembrie`, generalul Iulian Vlad folosea încă telefonul guvernamental (`Partea VIII, L131`).

### Fenomenele radar

Rechizitoriul explică țintele aeriene prin simulatorul `Almaz-2 / Vozduh` (`L3699–L3718`). Raportul Senatului consemnează cinci elemente pe care această explicație nu le acoperă evident:

1. teste înainte de revoluție și ținte luminoase la Mangalia, `8–12 decembrie` (`Partea VIII, L119`);
2. bruiaj asupra radiolocatoarelor de bord, cu aprinderea indicatorului „bruiaj activ”; ținte au fost descoperite la bord în `5` din cele `52` de ieșiri ale aviației de vânătoare (`L129`);
3. explozia la parametrii țintei a peste `60%` dintre rachete, fără epave; numărul rachetelor este `53` în rechizitoriu și `58` în raportul CAAT;
4. ținte care urmau calea ferată Medgidia–Tulcea, potrivit unui ofițer CAAT (`L140–L141`);
5. bruiaj vocal în limba rusă la Reșița (`Partea VII, L824`).

Aceste elemente sunt relatări, nu măsurători verificate. Raportul tehnic CAAT din `9 aprilie 1990` ar putea arăta dacă au o explicație comună.

### Foc între unități proprii și incidente neexplicate

Rechizitoriul reține că însemnele unor elicoptere au fost revopsite din ordin (`OFF-2019 L3808–3811`). Raportul Senatului nu menționează acest lucru, dar descrie misiunea elicopterelor la Cimitirul Ghencea, în care două aparate au fost avariate de trupe proprii (`Partea IV, L613`). Alte incidente rămân neexplicate: tiruri precise asupra `UM 01291` Turda, unde un locotenent-major a fost lovit prin cască (`L848–L852`), un ARO neidentificat la Reșița (`L815`) și o Dacia albă fără număr la Arad (`L129`).

- **Cum poate fi infirmată (`HIP-017` + `HIP-007`):** Prin raportul tehnic CAAT, dacă arată că `Almaz-2` putea produce toate cele cinci fenomene, sau prin jurnale din decembrie 1989 cu alte ore pentru întreruperea comunicațiilor.

---

## 10. [Partea a II-a · Analiză exploratorie] București și Ilfov (`HIP-020`)

> **PE SCURT:** Peste jumătate dintre morții de după 22 decembrie sunt în București și Ilfov. O mare parte a victimelor documentate provine din incidente între unități care nu se recunoșteau. La Televiziune, numărul răniților scăzuse puternic încă din 24 decembrie, înaintea execuției soților Ceaușescu.

> **IPOTEZĂ (`HIP-020`):** Cele `480` de decese (`409` în București și `71` în Ilfov, `56,3%` din total) sunt legate în parte de concentrarea unor trupe numeroase, fără legături radio comune, în câteva zone înguste.

![Figura 8 — București și Ilfov: dispunerea trupelor, incidentele majore și răniții de la Televiziune (HIP-020)](../figuri/fig9_anatomia_bucurestiului_480_hip020.png)

### Dispozitivul militar

Rechizitoriul enumeră `31` de obiective cu `11.032` de militari, `166` de tancuri și `108` TAB-uri (`L2766–2840`); suma TAB-urilor pe obiective este însă `96`. Trupele veneau din `15` garnizoane. La sediul MApN se aflau `112` dintre cele `274` de blindate. Spre Piața Palatului au fost trimise „efective importante de blindate grele”, deși „la orele 18:00, în Piaţa Palatului nu se trăgea”; incidentele au început la `18:30` (`L2861–2866`).

### Incidentele majore

1. **Sediul MApN.** În mai puțin de `48` de ore, trei coloane proprii au fost primite cu foc: parașutiști din Buzău (`4` morți), autobuze cu `347` de studenți militari (`5` morți) și două autoblindate USLA chemate de la minister (`7` morți). Trupurile luptătorilor USLA au fost lăsate la vedere mai multe zile (`L3102`), iar pe autoblindate s-a scris cu cretă „TERORIŞTI” (`L3111`).
2. **Aeroportul Otopeni, `23 decembrie`.** Un singur incident explică `48` dintre cei `71` de morți din Ilfov, potrivit rechizitoriului (`L3867–3873`). Raportul Senatului dă `49`.
3. **Televiziunea.** Au murit `78` de persoane și au fost rănite `267`. `231` de răniri s-au produs până la sfârșitul zilei de `23 decembrie`, `25` pe `24 decembrie` (`−89,2%`), `6` pe `25` și `5` pe `26` (`P. IV L859–862`). Defalcarea zilnică `56/25/10` din aceeași sursă se referă la „victime”, nu la morți. Același pasaj vorbește și despre „un sistem de dezinformare bine organizat şi condus de factori necunoscuţi”.

### Elemente care nu se încadrează în explicație

Raportul Senatului consemnează foc din blocuri, relatat de locatari (`P. IV L688`), patru dintre cei cinci studenți loviți în cap și un proiectil atipic (`L593`). Jurnalul sovietic Aboimov menționează atacul asupra Misiunii Comerciale a URSS, cu doi răniți. În *Opiniile separate* (`L952–953`), senatorii minoritari scriu: „Nu putem afirma că nu au existat indivizi înarmaţi care cu intenţie au acţionat pentru a provoca panică, diversiune, teroare”, dar adaugă că „nu există dovezi că a existat o organizaţie absolut ocultă” care să fi condus acțiunea la nivel național.

### De ce Capitala este analizată separat

| Indicator | `N = 40` (provincie) | `N = 41` (cu București și Ilfov) | Interpretare |
|---|---:|---:|---|
| Ofițeri DSS și morți, `r` | `0,313` | `0,974` | Efectul unui singur punct; cu `570` de cadre teritoriale, `0,818` |
| Ofițeri DSS și morți, `ρ` | `0,411` | `0,454` | Stabil |
| Faza 1 și Faza 2, `r` | `0,126` | `0,510` | Efectul unui singur punct |
| Faza 1 și Faza 2, `ρ` | `0,467` | `0,521` | Stabil |
| Garnizoane majore, pondere | `93,0%` | `97,0%` | Stabil |
| Arme la civili, `p_rank` | `0,0016` | `0,0004` | Aceeași confuzie cu garnizoanele |
| Frontiera URSS, `p_rank` | `0,0285` | `0,0237` | Nesemnificativ după corecție la `N = 40` |

- **Cum poate fi infirmată (`HIP-020`):** Prin registre medico-legale nominale care arată o pondere mare a proiectilelor atipice sau o distribuție în timp diferită.

---

## 11. [Partea a II-a · Analiză exploratorie] Muniția consumată (`HIP-029`)

> **PE SCURT:** Rechizitoriul estimează circa 12,6 milioane de cartușe trase în decembrie 1989 și afirmă că nu a fost dovedit niciun terorist. Cifrele descriu un consum enorm, dar nu pot demonstra singure că nu au existat atacatori.

> **IPOTEZĂ (`HIP-029`):** Consumul de muniție, lipsa condamnărilor și lipsa simulatoarelor de foc găsite fizic sunt mai ușor de împăcat cu un foc dezorganizat decât cu un război urban împotriva unei forțe numeroase. Raportul cartușe pe mort este orientativ.

![Figura 9 — Muniția raportată la numărul morților, pe locuri documentate (HIP-029)](../figuri/fig13_semnatura_balistica_hip029.png)

| Loc | Muniție trasă | Morți | Cartușe pe mort | Sursă |
|---|---:|---:|---:|---|
| **România** | circa `12.600.000` | `853` | `14.771` (cu `862`: `14.617`) | `OFF-2019 L2535–2552, L3267, L4639` |
| **Otopeni** | circa `500.000` | `48` | `10.417` | `OFF-2019 L4528–4538, L3867–3873` |
| **Brașov, centru, noaptea `22/23 dec.`** | `310.559` | `39` | `7.963` | CEDO `2011`, `§48` |
| **Cluj-Napoca, gărzile patriotice** | `6` din `40.940` | `0` | — | `Partea V, L291–295` |

### Limitele indicatorului

Muniția națională acoperă zilele `16–27 decembrie`, iar numărul morților numai Faza 2. Nu avem un etalon din alte lupte urbane. Mai ales, volumul de foc nu măsoară letalitatea: câteva focuri țintite pot ucide mai mult decât mii de focuri trase în aer.

Rechizitoriul afirmă că nu a fost dovedit niciun terorist (`L4517`) și că nimeni nu a văzut un simulator de foc terestru (`L4481–4502`). *Opiniile separate* (`L953`) vorbesc despre peste `1.000` de suspecți cercetați în stare de arest și scoși de sub urmărire penală din lipsă de dovezi. Având în vedere starea anchetelor (capitolul 4), lipsa dovezilor judiciare este un indiciu, nu o infirmare.

- **Cum poate fi infirmată (`HIP-029`):** Prin expertize balistice care arată o pondere semnificativă a unor calibre străine de dotarea unităților aflate în zonă.

---

## 12. [Partea a II-a · Analiză exploratorie] Ce știa conducerea despre criza energetică (`HIP-023`)

> **PE SCURT:** O notă a Securității economice din decembrie 1989 afirmă că Ministerul Energiei modifica cifrele afișate pe terminalele din cabinetele Guvernului. Este un document primar interesant, dar unic, și nu avem serii comparabile din anii anteriori.

> **IPOTEZĂ (`HIP-023`):** Notele zilnice ale `UM 0617` (`1–19 decembrie 1989`, `SRI Vol. 9` și `11`) arată că o parte a conducerii primea date false despre producția de energie. Capitolul privește contextul revoluției, nu violența de după `22 decembrie`.

![Figura 10 — Producția reală și cea raportată de energie, 4 decembrie 1989; în dreapta, controalele din Anexa A (HIP-023 + HIP-024)](../figuri/fig14_orbire_cibernetica_hip023.png)

- **Cifrele raportate.** Pentru `4 decembrie`, nota consemnează o producție pe cărbune de `2.830 MW`, față de `3.610 MW` raportați și `4.250 MW` programați. Alți `550 MW` produși în hidrocentrale nu erau raportați. Ministerul „a recurs chiar la modificarea artificială a cifrelor afișate continuu pe ecranele terminalelor video instalate în unele cabinete ale membrilor din conducerea Guvernului” (`Vol. 9, L2750–L2780`).
- **Rezervele.** Rezerva lacurilor scade în note de la circa `70` la `50` de zile. La `12 decembrie`, termocentrala Brazi mai avea păcură pentru `35` de ore (`L5086–L5103`).
- **Efectele.** Sunt consemnate `651` de întreprinderi cu întreruperi în `24` de ore (`L5054, L5109`), `88` de butelii de oxigen impurificate ajunse la spitale (`L4716–4737`) și, în București, restanțe de `4.871 t` de carne la `19 decembrie` (`L698–726`).

Afirmația despre terminale provine dintr-o singură notă a unei instituții cu interese proprii. Nu știm dacă practica era nouă.

- **Cum poate fi infirmată (`HIP-023`):** Prin note similare din `1987` și `1988` care arată aceleași practici, caz în care nu ar fi un semn al crizei finale, sau prin documente ale ministerului care contrazic cifrele.

---

## 13. Concluzii și limite

**Ce susțin datele.** Raportul Senatului și rechizitoriul sunt texte înrudite, iar acordul lor trebuie tratat ca o singură mărturie. Documentele oficiale conțin erori de adunare ușor de verificat. Textul publicat al teleconferinței din `20 decembrie` contrazice rechizitoriul. În provincie, morții de după `22 decembrie` sunt puternic concentrați în județele cu garnizoane majore.

**Ce rămâne exploratoriu.** Rolul armelor distribuite civililor, al comunicațiilor întrerupte și al celor patru condiții locale este plauzibil, dar nu a fost separat statistic de prezența garnizoanelor. Raportul cartușe pe mort și seria energetică sunt descriptive.

**Ce nu poate fi stabilit.** Datele nu arată cine a tras în cazurile neelucidate și nu exclud grupuri mici de atacatori. Nu permit atribuirea de responsabilități penale.

### Documente care ar schimba cel mai mult analiza

| Document | La ce ar răspunde |
|---|---|
| Jurnalele de luptă ale unităților MApN, decembrie 1989 | Ora și originea primelor focuri; condițiile `C1–C4` |
| Raportul tehnic CAAT, `9 aprilie 1990` | Originea țintelor radar |
| Registrele medico-legale și expertizele balistice | Calibre, distanțe, distribuția în timp |
| *Sinteza Parchetelor Militare (1990–1994)* | Filiația textelor oficiale |
| Rechizitoriul neanonimizat | Refacerea numărătorii din capitolul 6 |
| Înregistrarea teleconferinței din `20 decembrie` | Prezența cuvântului „terorist” |
| Notele `UM 0617` din `1987–1988`; fondurile `UM 0110` și `UM 0544` | Noutatea crizei energetice; contraspionajul |

---

## 14. Metodologie

![Figura 11 — Etapele de lucru: corpus, formularea ipotezelor, verificarea citatelor, statistică și evaluare](../figuri/fig5_metodologie_pipeline.png)

### Corpusul

Au fost analizate `42` de surse, cu `1.200.138` de cuvinte. `33` de texte (`714.376` de cuvinte) sunt incluse în repository. Alte `9` surse (`485.762`) sunt indicate prin link, din motive de drept de autor: Raportul Tismăneanu, trei traduceri CEDO, o transcriere a teleconferinței din `17 decembrie` și patru arhive externe. Fondul SRI `11408` reprezintă `25,8%` din cuvinte. Volumele SRI au fost citite prin OCR, iar tabelele esențiale din `Vol. 9` au fost verificate vizual pe scanuri.

Sursele sunt grupate după momentul redactării: `T0` (decembrie 1989), `T1` (SRI, `1991–1992`), `T2` (anchete și sentințe, `1994–1999`) și `T3` (`2006–2019`).

### Ce verifică și ce nu verifică auditul automat

Scriptul `audit_corpus.py` caută fiecare citat în fișierul-sursă, în jurul liniilor indicate, după normalizarea caracterelor. Sunt verificate astfel `152` de ancore; alte `8` trimit la arhive externe. **Verificarea arată numai că textul citat există.** Nu arată că este interpretat corect, că a fost citat împreună cu contextul necesar sau că OCR-ul este exact. O recitire independentă, în context, a tuturor ancorelor nu a fost făcută.

### Statistica

Pentru cele `40` de județe folosim teste prin permutare (`20.000` de repetări, `seed = 42`), pe medii (`p_mean`) și pe ranguri (`p_rank`), precum și corelațiile Pearson și Spearman. Rezultatul principal rămâne stabil în cinci variante de codificare:

| Specificație de robustețe (`20.000` permutări, `seed = 42`) | Noduri militare MApN (`p_mean` / `p_rank`) | Arme la civili (`p_rank`) | Frontieră URSS (`p_rank`) | DSS (`r`) | F1–F2 (`r`) |
|---|---:|---:|---:|---:|---:|
| **Model de bază (`N = 40`, `18` noduri MApN)** | **`93,0%`** (`0,0001` / `0,0001`) | **`0,0016`** | **`0,0285`** | `0,313` | `0,126` |
| **Sens. 1:** `Galați` recodificat nod militar (`19` noduri) | **`93,6%`** (`<0,0001` / `<0,0001`) | **`0,0016`** | **`0,0285`** | `0,313` | `0,126` |
| **Sens. 2:** `Galați+Alba+Tulcea+Suceava` = nod (`22` noduri) | **`96,5%`** (`0,0004` / `0,0001`) | **`0,0016`** | **`0,0285`** | `0,313` | `0,126` |
| **Sens. 3:** Exclus outlierul extrem `Sibiu` (`N = 39`) | **`90,9%`** (`<0,0001` / `0,0001`) | **`0,0008`** | **`0,0358`** | `0,372` | `0,160` |
| **Sens. 4:** Excluși simultan `Sibiu` și `Brașov` (`N = 38`) | **`88,1%`** (`<0,0001` / `<0,0001`) | **`0,0049`** | **`0,0427`** | `0,322` | `0,285` |
| **Sens. 5:** `Harghita = 2, Covasna = 0` | **`93,0%`** (`0,0001` / `0,0001`) | **`0,0016`** | **`0,0351`** | `0,314` | `0,126` |

Corecția Holm–Bonferroni este prezentată în capitolul 1. Testele secundare nu sunt corectate și trebuie citite ca exploratorii. Ipotezele au fost formulate după explorarea acelorași date, așa că valorile `p` nu au forța unui test planificat dinainte.

### Folosirea inteligenței artificiale

Lucrarea a fost realizată cu ajutorul unor modele mari de limbaj: Claude Opus 5.6 (Anthropic) și Gemini 4 Carbon (Google), cu nivelul de efort setat pe „extra”. Ele au fost folosite pentru căutarea în corpus, formularea ipotezelor, scrierea codului, redactare și revizie. Autorul a ales întrebările, a decis ce se păstrează și a verificat vizual tabelele esențiale din `Vol. 9`. Citatele și cifrele sunt verificate cu scripturile publice, nu preluate din memoria modelului.

Această organizare nu a împiedicat toate greșelile. Versiunea `3.1` conținea afirmații fără acoperire în surse, inclusiv una într-o figură; ele sunt enumerate în Anexa F. Revizia critică ce a dus la `v3.2` a fost făcută tot cu asistență AI și nu înlocuiește evaluarea unui istoric.

### Reproducere

Scripturile `analyze_macro_hypotheses.py`, `analyze_pillar2_pillar3.py` și `audit_corpus.py` refac cifrele și verificările. Cele care folosesc sursele externe cer descărcarea lor locală în `texte_externe/`.

---

## Anexa A — Distrugerea arhivelor și notele de contraspionaj (`HIP-024`)

**Distrugerea arhivelor.** Opt județe au raportat distrugerea unor arhive ale Securității în jurul zilei de `22 decembrie`: Arad, Argeș, Giurgiu, Harghita, Hunedoara, Ialomița, Mehedinți și Sălaj. Numai cinci vorbesc explicit despre ardere; Giurgiu scrie „distruse din ordin”, iar Ialomița și Sălaj „distruse”. Aceste județe au în medie `4,75` morți, față de `10,47` în celelalte `32` (`p_mean = 0,4820`; `p_rank = 0,5672`; cu Capitala, `p_rank = 0,6697`). Codificarea este și ea discutabilă. La Hunedoara au fost arse documente operative, „mai puţin cele din arhive” (`Vol. 13, L94–98`). La Sibiu, arhiva a ars odată cu clădirea (`Vol. 13, L1104–1108`), iar la Sighetu Marmației documentele au fost incendiate la pătrunderea mulțimii (`Vol. 3, L6166–6170`); aceste cazuri nu sunt codificate, pentru că nu rezultă un ordin. Cu numai opt județe, testul are putere redusă. **Rezultatul este neconcludent:** nu arată o legătură, dar nici nu o exclude.

**Contraspionajul.** `SRI Vol. 10` cuprinde note ale Direcției a III-a pentru `1–17 decembrie 1989`. Cuvântul „sovietic” apare de trei ori: de două ori despre specialiști sovietici (`L539`, `L560`) și o dată într-o remarcă a unui specialist est-german despre „Moldova sovietică” (`L556`). Aceleași note arată că `124` dintre cei `455` de specialiști străini din obiectivele economice erau din URSS, cel mai numeros grup (`L505–510`). Nu este semnalată o rețea sovietică, dar volumul nu acoperă unitățile specializate, precum `UM 0110`.

---

## Anexa B — Cronologia primelor focuri după 22 decembrie (`HIP-028`)

Anexa este descriptivă. Versiunea anterioară raporta un test statistic al debutului nocturn, retras aici: orașele nu sunt independente, au primit aceleași emisiuni TVR, iar ora de început nu este definită la fel peste tot.

![Figura 12 — Ora primului foc terestru în orașele cu debut documentat (HIP-028)](../figuri/fig12_asincronie_intuneric_hip028.png)

| Oraș | Debut foc terestru F2 | Distanță Buc. | După apus (`16:45`) | După TVR (`20:30`) | Contextul consemnat |
|---|---|---:|:---:|:---:|---|
| **Sibiu** | `22 dec. 12:15` | `215 km` | **NU** (zi) | Nu | Singurul debut ziua: anunțul sinuciderii lui Milea → confruntare între IJMI și `UM 01512` |
| **Hunedoara** | `22 dec. 18:00` | `293 km` | **DA** | Nu | Ținte luminoase + atacuri terestre (`P. VII L781`) |
| **Timișoara** | `22 dec. ~18:15` | `409 km` | **DA** | Nu | *„Odată cu lăsarea întunericului”* (`P. III L351`) |
| **București** | `22 dec. 18:30` | `0 km` | **DA** | Nu | Piața Palatului (`OFF-2019 L2865`) |
| **Buzău** | nedatat | `98 km` | — | — | Surse divergente: „în seara” de `22 dec.` (`OFF-2019 L1408`) sau `23 dec.`, circa `12:00` (`P. VII L205`) |
| **Reșița / Arad** | `22 dec. 22:00 / 23:00` | `343 / 421 km` | **DA** | **DA** | **Arad `23:00`:** primul cartuș, tras de un căpitan ca avertisment, potrivit comandantului garnizoanei; alți martori vorbesc despre focuri anterioare din clădiri vecine (`P. VII L96`) |
| **Constanța / Târgoviște** | `noaptea 22/23 / 00:15` | `203 / 75 km` | **DA** | **DA** | Constanța: tir naval/AA + fratricid `Eforie`; Târgoviște: `UM 01417` (`P. VII L904`) |
| **Turda / Brașov** | `23 dec. 02:00 / 02:30` | `299 / 141 km` | **DA** | **DA** | **Brașov `02:30`:** foc avertisment Dacia 1300 albă (`UM 01181`) / civil `I.E.` (`CEDO L90`) |
| **Craiova / Brăila / Caransebeș** | `23 dec. 05:30 / 17:00 / 24 dec.` | `183 / 173 / 324 km` | **DA** | **DA** | **Brăila:** la `+22,5` ore după București, la apus (`P. VII L166`); **Caransebeș:** a treia noapte |

Dintre cele `13` orașe datate, `12` au primul foc după apus. Între Sibiu și Brăila trec `28,75` de ore; până la Caransebeș, `57,75`. Datele nu arată un debut simultan, dar nici nu exclud o coordonare parțială. În dimineața zilei de `23 decembrie` au fost întrerupte legăturile telefonice; ora exactă nu este documentată.

---

## Anexa C — Pista sovietică: Malta, Moscova și „turiștii” (`HIP-012` + `HIP-010` + `HIP-005`)

Lipsa dovezilor pentru o înțelegere la Malta și refuzul sovietic de a interveni sunt cunoscute în literatură. Anexa verifică afirmațiile direct în documente.

![Figura 13 — Pista sovietică: patru verificări în documente (HIP-012 + HIP-010 + HIP-005)](../figuri/fig6_audit_pista_sovietica_v2.png)

1. **Malta, `2–3 decembrie`.** În stenograma publicată, numele lui Ceaușescu și Bucureștiul nu apar, iar România este menționată o singură dată (`L1591`). Un document paralel nepublicat ar putea schimba concluzia.
2. **București și Moscova, `22–24 decembrie`.** La București s-a anunțat la TVR un ajutor militar sovietic (`OFF-2019 L4231`). La Moscova, adjunctul ministrului de externe I.P. Aboimov respinge la `24 decembrie` ideea unei intervenții (`ARH-1998, L951–L968`) și notează că noua conducere română *„still lacks clear ideas”* (`L905`). Jurnalul nu este citat în rechizitoriu. Convorbirea generalului Gușă cu șeful Marelui Stat Major sovietic apare însă acolo, cu numele mascat (`L4261`).
3. **Intrările de cetățeni sovietici.** Raportul Senatului consemnează pentru decembrie o creștere de la `30.879` în `1988` la `67.530` în `1989`, în timp ce totalul intrărilor de străini scade de la `300.879` la `231.967` (`Partea I, L288`). Unele rapoarte SRI menționează și ele turiști sovietici, între altele la Brașov (`Vol. 12, L861–871`). Creșterea este deci documentată. Altceva sunt cifrele de `10.000–20.000` de „posibili combatanţi” (`Partea III, L37`) și de circa `40.000` de „agenţi” (`Opinii separate, L1391`), pentru care raportul nu indică o sursă primară.
4. **Județele de frontieră.** Cele șapte județe au avut `3` morți, dar rezultatul nu este semnificativ după corecție și se confundă cu lipsa garnizoanelor (capitolul 8).

Sursele consultate nu conțin dovada unei operațiuni conduse de la Kremlin. Ele nu exclud activități obișnuite de informații.

- **Cum poate fi infirmată (`HIP-012` + `HIP-010` + `HIP-005`):** Prin documente despre o înțelegere privind România, prin ordine sovietice de intervenție sau prin registre de frontieră care arată rămânerea în țară a unor grupuri mari.

---

## Anexa D — Abrevieri și notații

| Abreviere / Notație | Semnificație |
|---|---|
| **7-gram** | Secvență continuă de `7` cuvinte normalizate utilizată în *text-reuse fingerprinting* pentru detectarea pasajelor comune între documente (`HIP-027`). |
| **AA** | Artilerie / rachete Antiaeriene (subunități CAAT implicate în tragerile pe ținte radar din `23–24 dec.`). |
| **ABI** | Autovehicul Blindat de Intervenție (blindat ușor aflat în dotarea USLA, Miliției și Trupelor de Securitate). |
| **Almaz-2 / Vozduh** | Interfață sovietică de simulare automatizată pe radarele de sol CAAT (invocată în `OFF-2019` ca explicație a țintelor aeriene; vezi capitolul 9). |
| **AMAE** | Arhiva Ministerului Afacerilor Externe al României (telegrame diplomatice `T0`, `18–22 dec. 1989`). |
| **CAAT** | Comandamentul Apărării Antiaeriene a Teritoriului (structura MApN responsabilă de radiolocație și rachete AA). |
| **CC al PCR** | Comitetul Central al Partidului Comunist Român. |
| **CEDO / ECtHR** | Curtea Europeană a Drepturilor Omului (Strasbourg) — `6` hotărâri analizate (`2009–2016`). |
| **CFSN / CNFSN** | Consiliul (Național al) Frontului Salvării Naționale — organul provizoriu al puterii constituit pe `22 dec. 1989`. |
| **CI** | Contrainformații (structuri operative DSS / militare; arderea dosarelor CI pe `22 dec.`). |
| **CJP** | Consiliul Județean de Partid / Prefectura (clădirea administrativ-politică centrală în reședințele de județ). |
| **CMJ** | Centrul Militar Județean (structură teritorială MApN de mobilizare/evidență). |
| **CMS** | Consiliul Militar Superior al MApN (`9` generali decedați listați la `OFF-2019 L3301–L3315`). |
| **CNSAS** | Consiliul Național pentru Studierea Arhivelor Securității. |
| **CPEx** | Comitetul Politic Executiv al CC al PCR (ședința din `17 dec. 1989`). |
| **CSJ** | Curtea Supremă de Justiție (Sentința nr. `9/1999` în Dosarul Timișoara). |
| **CWIHP** | *Cold War International History Project* (Woodrow Wilson International Center for Scholars, Washington). |
| **C1 – C4** | Cele `4` condiții locale din `HIP-019`: `C1` comandă militară unică; `C2` fără arme la civili; `C3` evidența cadrelor DSS; `C4` verificare între unități și disciplină de foc. |
| **DIE / CIE (`UM 0544`)** | Direcția / Centrul de Informații Externe (spionajul extern al DSS; arhiva nu se află în Fondul SRI 11408). |
| **DOI** | *Digital Object Identifier* — identificator permanent citabil academic (Zenodo/CERN: `10.5281/zenodo.25481446`). |
| **DSS** | Departamentul Securității Statului (în cadrul MI; `11.404` cadre la `22.12.1989` conform `SRI Vol. 9`, excl. `UM 0544`). |
| **F1 / F2** | Cele două faze ale Revoluției din `HIP-018`: `F1` = `16–21 dec.` (represiunea anticeaușistă); `F2` = `22–27 dec.` (post-fuga lui Ceaușescu). |
| **FTS5** | *Full-Text Search 5* — motorul de indexare deterministă în SQLite utilizat pentru căutări exacte pe `1,2M` cuvinte. |
| **GDPR** | Regulamentul european privind protecția datelor — invocat pentru anonimizările `(...)` din `OFF-2019` (vezi `HIP-022`). |
| **GP** | Gărzile Patriotice (formațiuni paramilitare din întreprinderi și instituții, subordonate statelor majore locale). |
| **HIP-NNN / EX-NN** | Coduri interne de trasabilitate: `HIP-NNN` = fișă de ipoteză formalizată; `EX-NN` = extracție atomică verbatim. |
| **HUDOC** | Baza de date oficială publică a jurisprudenței Curții Europene a Drepturilor Omului (Strasbourg), sursa directă a celor `6` hotărâri. |
| **IJMI** | Inspectoratul Județean al Ministerului de Interne (reunea Securitatea Județeană și Miliția Județeană). |
| **KUB (`2K12`)** | Sistem mobil de rachete sol-aer antiaeriene cu rază medie (`6` rachete lansate la `UM 01459 Medgidia`). |
| **LLM** | *Large Language Model* — model mare de limbaj (AI) utilizat pentru căutare, formularea ipotezelor, cod și redactare. |
| **MApN** | Ministerul Apărării Naționale (Armata Română). |
| **MI** | Ministerul de Interne (cuprindea DSS, Miliția, Trupele de Securitate, Pompierii și Penitenciarele). |
| **M.O.** | *Monitorul Oficial al României* (nr. 1 din `22 dec.` și nr. 2 din `25 dec. 1989`). |
| **MStM** | Marele Stat Major al Armatei Române (condus în dec. 1989 de gen. Ștefan Gușă). |
| **M.T.Tc.** | Ministerul Transporturilor și Telecomunicațiilor (instituția care a executat tăierea liniilor guvernamentale pe `23 dec.`). |
| **NLP** | *Natural Language Processing* — procesare computațională a limbajului (audit lexical exact pe familii de termeni și inversiuni discursive). |
| **NUP** | Neînceperea Urmăririi Penale — soluție prin care procurorul închide ancheta; `126` au fost ulterior infirmate (CEDO `2011`, `§36`). |
| **OCR** | *Optical Character Recognition* — recunoaștere optică a caracterelor pe PDF-uri scanate (`tesseract-ron` + OpenCV). |
| **OFF-1994 / OFF-2019** | Coduri de corpus: Raportul Comisiei Senatoriale (`1994`), respectiv Rechizitoriul Parchetului Militar `11/P/2014` (`2019`). |
| **`p_mean` / `p_rank`** | Valori *p* bilaterale obținute prin `20.000` de permutări pe diferența de medii (`p_mean`), respectiv pe ranguri Mann-Whitney (`p_rank`). |
| **PTTR** | Poștă, Telefoane, Telegraf și Radio (direcțiile județene de telecomunicații). |
| **`r`, `R²`, `rho`** | Coeficientul liniar Pearson (`r`), proporția de variație explicată (`R² = r²`) și corelația de rang Spearman (`rho`). |
| **„S” / „T.O.”** | Rețele telefonice speciale guvernamentale (`„S”` = telefon scurt/special guvernamental; `„T.O.”` = tehnică operativă/comunicații speciale). |
| **SPM 1994** | *Sinteza Parchetelor Militare (1990–1994)* — posibil prototext comun al filiației `Senat 1994 → Parchet 2019` propus spre verificare în `HIP-027`. |
| **SRI** | Serviciul Român de Informații (instituția care a declasificat în dec. 2022 Fondul Documentar `11408`, `13` volume). |
| **T0 – T3** | Straturile temporale ale corpusului: `T0` contemporan (`dec. 1989`), `T1` post-eveniment imediat (`SRI 1991–1992`), `T2` parlamentar/judiciar (`1994–1999`), `T3` sinteze/CEDO/rechizitoriu (`2006–2019`). |
| **TAB** | Transportor Amfibiu Blindat (vehicul blindat MApN). |
| **TVR / RTV** | Televiziunea Română / Radioteleviziunea Română. |
| **UM** | Unitate Militară (cod numeric oficial pentru unități MApN sau MI/DSS, ex. `UM 01512 Sibiu`, `UM 01291 Turda`, `UM 01247 Galați`). |
| **Unitatea „R”** | Unitatea Specială „R” a DSS (radiocomunicații speciale, interceptare și radiogoniometrie; `SRI Vol. 7`). |
| **UM 0110 / UM 0617** | Unități centrale ale DSS: `UM 0110` (contraspionaj bloc estic / anti-KGB) și `UM 0617` (Direcția a II-a Economică, autoarea seriei zilnice `T0` din `SRI Vol. 9 & 11`). |
| **URSS** | Uniunea Republicilor Sovietice Socialiste (frontiera nord-estică și estică a României în decembrie 1989). |
| **USLA** | Unitatea Specială de Luptă Antiteroristă din cadrul DSS (`766` cadre în `dec. 1989`; `7` din `16` morți DSS la nivel național = `43,75%`). |

---

## Anexa E — Lista celor 42 de surse (`1.200.138` de cuvinte)

Sursele marcate „extern” nu sunt redistribuite în repository; `date/ATRIBUIRE_SI_SURSE.md` indică adresele lor. Numărul cuvintelor este cel de după eliminarea elementelor de pagină web.

| Strat / ID sursă | Titlu complet și proveniență arhivistică | Datare | Limbă | Cuvinte |
|---|---|---|---:|---:|
| *Strat `T0` — Surse primare contemporane (`10` surse, `47.710` cuvinte)* | | | | |
| `ARH-1989-cwihp-edossier5-romania` | CWIHP e-Dossier No. 5: *New Evidence on the 1989 Crisis in Romania* (Telegrame AMAE `18–22 dec. 1989`) · *extern* | `1989-12` | EN | `5.174` |
| `ARH-1989-nsarchive-malta-summit` | National Security Archive (`NSAEBB298`): *Bush and Gorbachev at Malta* (`2–3 dec. 1989`) & Jurnalul Cerniaev (`2 ian. 1990`) · *extern* | `1989-12` | EN | `15.229` |
| `ARH-1998-cwihp-bulletin10-end-cold-war` | CWIHP Bulletin No. 10: Documente MAE URSS (Șevardnadze, Aboimov, Veres, Matlock, `20–24 dec. 1989`) · *extern* | `1989-12` | EN | `7.125` |
| `PRM-1989-cc-cfsn-22dec` | Stenograma convorbirilor avute în sediul CC al PCR, `22 decembrie 1989`, înainte de constituirea CFSN | `1989-12-22` | RO | `940` |
| `PRM-1989-cpex-17dec` | Stenograma ședinței Comitetului Politic Executiv (CPEx) al CC al PCR din `17 decembrie 1989` | `1989-12-17` | RO | `4.118` |
| `PRM-1989-monitorul-oficial-nr1-22dec` | *Monitorul Oficial al României* nr. 1 din `22 decembrie 1989` — Comunicatul către țară al CFSN | `1989-12-22` | RO | `1.072` |
| `PRM-1989-monitorul-oficial-nr2-25dec` | *Monitorul Oficial al României* nr. 2 din `25 decembrie 1989` (încetarea focului, predarea armelor, comanda unică MApN) | `1989-12-25` | RO | `690` |
| `PRM-1989-proces-targoviste-25dec` | Stenograma procesului Tribunalului Militar Excepțional de la Târgoviște (`25 decembrie 1989`) | `1989-12-25` | RO | `7.407` |
| `PRM-1989-teleconferinta-17dec` | Teleconferința lui Nicolae Ceaușescu din `17 decembrie 1989` (transcriere corectată după banda audio) · *extern* | `1989-12-17` | RO | `2.290` |
| `PRM-1989-wikisource-10-20dec` | Documente primare `10–20 dec. 1989` (Ordin MApN `17 dec.`, Proclamația FDR, Teleconferința și Cuvântarea `20 dec.`) | `1989-12` | RO | `3.665` |
| *Strat `T1` — Fondul Documentar SRI 11408, declasificat `22.12.2022` (`13/13` volume, `310.090` cuvinte)* | | | | |
| `PRM-1989-sri-fond-11408-vol1` | Fond Documentar SRI — Dosar `11408`, **Vol. 1** (note generale & mențiunea absenței arhivei `UM 0544`) | `1989/1991` | RO | `7.979` |
| `PRM-1989-sri-fond-11408-vol2` | Fond Documentar SRI — Dosar `11408`, **Vol. 2** (rapoarte județene Alba–Gorj, incl. Galați & Dolj, `485` pag. OCR) | `1989/1991` | RO | `102.313` |
| `PRM-1989-sri-fond-11408-vol3` | Fond Documentar SRI — Dosar `11408`, **Vol. 3** (rapoarte județene Harghita–Vrancea, incl. Sălaj/Mineu, `424` pag. OCR) | `1989/1991` | RO | `86.797` |
| `PRM-1989-sri-fond-11408-vol4` | Fond Documentar SRI — Dosar `11408`, **Vol. 4** (note Caraș-Severin/Reșița, Dispecerat MI & tranzit frontalier) | `1989/1992` | RO | `4.070` |
| `PRM-1989-sri-fond-11408-vol5-tvr` | Fond Documentar SRI — Dosar `11408`, **Vol. 5** (comunicări USLA/DSS către TVR și presa locală, `22–27 dec.`) | `1989/1991` | RO | `8.981` |
| `PRM-1989-sri-fond-11408-vol6` | Fond Documentar SRI — Dosar `11408`, **Vol. 6** (note informative și situații operative `dec. 1989`) | `1989/1991` | RO | `6.497` |
| `PRM-1989-sri-fond-11408-vol7-unitatea-R` | Fond Documentar SRI — Dosar `11408`, **Vol. 7** (Unitatea Specială „R”, interceptări radio & note Prahova/Gorj/Tulcea/Brăila/Timiș) | `1989/1991` | RO | `11.284` |
| `PRM-1989-sri-fond-11408-vol8` | Fond Documentar SRI — Dosar `11408`, **Vol. 8** (rapoarte și sinteze informative județene) | `1989/1991` | RO | `7.090` |
| `PRM-1989-sri-fond-11408-vol9-efective-dss` | Fond Documentar SRI — Dosar `11408`, **Vol. 9** (tabele efective & victime DSS `22.12.1989` + sinteze economice/energetice `T0`) | `1989/1991` | RO | `26.955` |
| `PRM-1989-sri-fond-11408-vol10` | Fond Documentar SRI — Dosar `11408`, **Vol. 10** (note de contraspionaj, `1–17 dec. 1989`) | `1989/1991` | RO | `11.448` |
| `PRM-1989-sri-fond-11408-vol11` | Fond Documentar SRI — Dosar `11408`, **Vol. 11** (rapoarte operative centrale și județene) | `1989/1991` | RO | `13.155` |
| `PRM-1989-sri-fond-11408-vol12-dss-1-21dec` | Fond Documentar SRI — Dosar `11408`, **Vol. 12** (activitatea unităților DSS în `1–21 dec. 1989`, incl. Dâmbovița) | `1989/1991` | RO | `14.044` |
| `PRM-1989-sri-fond-11408-vol13` | Fond Documentar SRI — Dosar `11408`, **Vol. 13** (rapoarte județene, incl. Harghita/Covasna & distrugeri de arhive) | `1989/1991` | RO | `9.477` |
| *Strat `T2` — Anchete parlamentare, judiciare și arhive diplomatice (`11` surse, `318.025` cuvinte)* | | | | |
| `ARH-1989-uk-fcdo-british-eyes` | UK Foreign, Commonwealth & Development Office Historians: *Romanian Revolution through British Eyes* · *extern* | `1989-12` | EN | `4.440` |
| `DOS-1999-csj-sentinta9-timisoara` | Curtea Supremă de Justiție, Sentința nr. `9/1999` (Dosar `2955/1998` — Lotul Timișoara: Stănculescu & Chițac) | `1999-07` | RO | `8.231` |
| `OFF-1994-comisia-senatoriala-part1` | Senatul României, Raportul Comisiei Senatoriale „Decembrie 1989” — **Partea I** (Context intern și internațional) | `1994` | RO | `9.685` |
| `OFF-1994-comisia-senatoriala-part2-media` | Raportul Comisiei Senatoriale — **Partea II** (Rolul mass-mediei internaționale) | `1994` | RO | `4.048` |
| `OFF-1994-comisia-senatoriala-part3-timisoara` | Raportul Comisiei Senatoriale — **Partea III** (Timișoara) | `1994` | RO | `26.407` |
| `OFF-1994-comisia-senatoriala-part4-bucuresti` | Raportul Comisiei Senatoriale — **Partea IV** (București) | `1994` | RO | `54.260` |
| `OFF-1994-comisia-senatoriala-part5-cluj` | Raportul Comisiei Senatoriale — **Partea V** (Cluj-Napoca) | `1994` | RO | `27.598` |
| `OFF-1994-comisia-senatoriala-part6-sibiu` | Raportul Comisiei Senatoriale — **Partea VI** (Sibiu) | `1994` | RO | `12.996` |
| `OFF-1994-comisia-senatoriala-part7-national` | Raportul Comisiei Senatoriale — **Partea VII** (Nivel național: Arad, Brăila, Brașov, Constanța, Dolj, Reșița, Turda ș.a.) | `1994` | RO | `46.082` |
| `OFF-1994-comisia-senatoriala-part8-extern` | Raportul Comisiei Senatoriale — **Partea VIII** (Diversiune și servicii externe) | `1994` | RO | `38.162` |
| `OFF-1994-comisia-senatoriala-opinii-separate` | Raportul Comisiei Senatoriale — **Opinii separate** (concluzii minoritare și anexe) | `1994` | RO | `86.116` |
| *Strat `T3` — Sinteze instituționale, jurisprudență CEDO și rechizitoriu (`8` surse, `524.313` cuvinte)* | | | | |
| `OFF-2006-comisia-tismaneanu-raport` | Comisia Prezidențială pentru Analiza Dictaturii Comuniste din România (Raport Final, secțiunile Decembrie 1989) · *extern* | `2006-12` | RO | `418.830` |
| `DOS-2009-cedo-agache-tg-secuiesc` | Hotărârea CEDO — *Agache și alții c. României* (Târgu Secuiesc, trad. oficială CSM/IER) · *extern* | `2009-10` | RO | `6.802` |
| `DOS-2009-cedo-sandru-timisoara` | Hotărârea CEDO — *Șandru și alții c. României* (Timișoara, trad. oficială CSM/IER) · *extern* | `2009-12` | RO | `6.563` |
| `DOS-2011-cedo-lapusan-cluj` | Arrêt CEDH — *Affaire Lăpușan et autres c. Roumanie* (Cluj-Napoca, original oficial HUDOC) | `2011-03` | FR | `6.965` |
| `DOS-2011-cedo-asociatia-21-decembrie` | Hotărârea CEDO — *Asociația „21 Decembrie 1989” și alții c. României* (incl. balistica Brașov, trad. oficială CSM/IER) · *extern* | `2011-05` | RO | `19.309` |
| `DOS-2016-cedo-elena-apostol` | ECtHR Judgment — *Elena Apostol and Others v. Romania* (HUDOC) | `2016-02` | EN | `4.459` |
| `DOS-2016-cedo-ecaterina-mirea` | ECtHR Judgment — *Ecaterina Mirea and Others v. Romania* (HUDOC) | `2016-04` | EN | `5.626` |
| `OFF-2019-parchet-militar-rechizitoriu` | Secția Parchetelor Militare (PÎCCJ), *Rechizitoriul din Dosarul Revoluției nr. 11/P/2014* (`42` județe post-22 dec.) | `2019-04` | RO | `55.759` |
| **TOTAL** | `33` de texte incluse și `9` surse externe; geometrie `geoBoundaries ROU ADM1` (`CC BY 4.0`) | `1989–2019` | RO/EN/FR | **`1.200.138`** |

### Bibliografie

Volumele de mai jos nu fac parte din corpusul analizat automat.

- Cesereanu, Ruxandra. *Decembrie ’89. Deconstrucția unei revoluții*. Iași: Polirom, 2004.
- *Cold War International History Project Bulletin*, nr. 10. Washington: Woodrow Wilson Center, 1998.
- Deletant, Dennis. *Ceaușescu and the Securitate: Coercion and Dissent in Romania, 1965–1989*. Armonk: M.E. Sharpe, 1995.
- Hall, Richard Andrew. *Rewriting the Revolution: Authoritarian Regime-State Relations and the Triumph of Securitate Revisionism in Post-Ceaușescu Romania*. Teză de doctorat, Indiana University, 1997.
- Petrescu, Dragoș. *Explaining the Romanian Revolution of 1989: Culture, Structure, and Contingency*. București: Editura Enciclopedică, 2010.
- Ratesh, Nestor. *Romania: The Entangled Revolution*. The Washington Papers, 1991.
- Siani-Davies, Peter. *The Romanian Revolution of December 1989*. Ithaca: Cornell University Press, 2005.
- Stoenescu, Alex Mihai. *Istoria loviturilor de stat în România*, vol. 4, *Revoluția din decembrie 1989 – o tragedie românească*, 2 părți. București: RAO, 2004–2005.
- Ursu, Andrei, Roland O. Thomasson și Mădălin Hodor. *Trăgători și mistificatori. Contrarevoluția Securității în decembrie 1989*. Iași: Polirom, 2019.

---

## Anexa F — Erată: ce s-a schimbat față de v3.1

| În v3.1 | În v3.2 |
|---|---|
| Figura despre primele focuri conținea o bandă orară „08:30–14:00” pentru întreruperea telefoanelor din `23 decembrie` | Eliminată. Intervalul nu avea nicio sursă; ora exactă nu este documentată |
| Trupurile luptătorilor USLA ar fi fost inscripționate cu creta „TERORIȘTI” | Inscripția era pe autoblindate (`OFF-2019 L3111`); trupurile au fost lăsate la vedere (`L3102`) |
| „`75` de blindate la ora 18:00” în Piața Palatului | Eliminat. Sursa spune „efective importante de blindate grele” |
| La Televiziune, `56 + 25 + 10 = 91 ≠ 78` de morți | Retras. Sursa numără „victime”, nu morți |
| `126` de soluții de neurmărire „sincrone” | Sursa arată numai că au fost infirmate și conexate |
| Fazele violenței sunt „decuplate” (`r = 0,126`) | Corelația de rang este `0,467` (`p = 0,0016`) și nu fusese raportată; se decuplează numai amploarea |
| Efectivele DSS infirmă teza Securității | Variabila cuprinde numai ofițeri teritoriali; teza nu poate fi testată astfel |
| Armele la civili și frontiera URSS, prezentate ca efecte de sine stătătoare | Ambele se confundă cu prezența garnizoanelor |
| Test semnificativ pentru debutul nocturn (`13/14`, `p = 0,0237`) | Retras; `12` din `13` orașe datate, descriptiv. Buzău este nedatat |
| Distrugerea arhivelor, „complet decuplată” de violențe | Neconcludent; numai cinci dintre cele opt județe menționează arderea |
| „Turiștii sovietici”, o creștere artificială „`0 → 40.000`” | Raportul Senatului consemnează o creștere a intrărilor: `30.879 → 67.530` |
| Numele șefului Marelui Stat Major sovietic lipsește din rechizitoriu | Convorbirea apare, cu numele mascat (`L4261`) |
| În `Vol. 10`, trei remarci ale unor specialiști sovietici | Două se referă la specialiști sovietici, una aparține unui specialist est-german; adăugat contextul `124` din `455` |
| Brașov: `308.352` de cartușe, `68` de morți | `310.559` de cartușe și `39` de morți, în centru, în noaptea de `22/23 decembrie` |
| `14.617` cartușe pe mort; total `1.166` de morți | `14.771` pentru `853` de morți; totalul `1.166` nu avea sursă |
| Raportul Tismăneanu: `40 / 34 / 2` potriviri de text | `84 / 19 / 1` |
| Actori-cheie: `ρ = +0,040`, `50,5%`, `4,24×` | `ρ = +0,075`, `50,7%`, `4,25×`; un omonim fusese numărat greșit |
| Corpus de `1.203.350` de cuvinte, `38` de texte incluse | `1.200.138` de cuvinte, `33` de texte incluse; cinci au devenit linkuri, iar elementele de pagină web au fost eliminate |
| Ambele rapoarte ar confirma revopsirea însemnelor elicopterelor | Numai rechizitoriul o menționează |
| Indicatorul „bruiaj activ”, aprins în `5` din `52` de ieșiri | Cele `5` ieșiri sunt cele în care s-au descoperit ținte la bord; aprinderile indicatorului nu sunt numărate |
| Tăierea telefoanelor, aprobată de doi generali și executată de comandantul Unității „R” | Ordine separate; executată de Ministerul Transporturilor și Telecomunicațiilor |
| Comandanți absenți din Raportul Tismăneanu: `647` și `124` de mențiuni | `787` și `169`; adunarea era greșită |
| Un avertisment al SRI, eliminat de Senat la preluarea unui pasaj din Vol. 4 | Retras; nu a putut fi regăsit în textul sursei |
| Efectivele DSS pe grupuri de județe: `2.863`, `2.005` și `805` | `2.859`, `2.009` și `813`, recalculate din setul de date |
| Galați: armamentul Securității, predat la ora `10:00` | Strâns dimineața, predat armatei după-amiază |
| Brăila: `75%` din personalul IJMI, trimis acasă | `75%` lipsea; ordinul îi privea pe lucrătorii operativi ai Securității |
| Rechizitoriul tratat ca o constatare definitivă | Adăugat statutul procedural |
| Ofițeri de rang mediu și persoane private numite | Indicați prin funcție sau rol |
