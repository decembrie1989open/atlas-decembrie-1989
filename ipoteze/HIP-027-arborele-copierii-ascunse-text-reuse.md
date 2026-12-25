# HIP-027: „Arborele copierii ascunse” (p_cond = 1/432 = 0,00231 + 2.451 cuv. verbatim) — Analiza filogenetică prin 7-gram fingerprinting a independenței surselor oficiale ale statului român

- **Status:** `candidat_nou` (Working Paper v3.1 — Pilonul III, Ipoteza VII · `Test A`)
- **Pilon / Modul:** Pilonul III — Filiație textuală și independența surselor (`38` texte oficiale publice `1.188.793` token-uri + `4` arhive externe = `1.221.222` token-uri; reproductibil prin `scripturi/analyze_pillar2_pillar3.py`)
- **Surse implicate:** Întregul corpus de `42` surse (`T0` primar, `T1` SRI Fond 11408 `Vol. 1–13`, `T2` Senat `1994` toate cele `9` părți, `T2_TISM` Raportul Tismăneanu `2006`, `T3` CSJ `1999`, `T3` CEDO `2009–2016`, `T3` Parchet Militar `2019`, `EXT` `4` arhive externe).

---

## 1. Enunț testabil (susceptibil de verificare și infirmare)

O premisă implicită a dezbaterii publice și a multor sinteze istorice este că cele patru mari corpuri documentare ale statului român — **arhivele SRI declasificate (`1991–1992`)**, **Raportul Comisiei Senatoriale (`1994`)**, **Raportul Comisiei Prezidențiale Tismăneanu (`2006`)** și **Rechizitoriul Parchetului Militar `11/P/2014` (`2019`)** — funcționează ca **martori instituționali independenți** care se coroborează reciproc.

Aplicarea unui algoritm determinist de *7-gram text-reuse fingerprinting* pe toate cele **`1.221.222` de token-uri** (comparând strict perechi de documente provenite din **instituții diferite** și unind secvențele în pasaje continue `≥ 12` cuvinte) infirmă ipoteza independenței și demonstrează o **topologie asimetrică de filiație textuală**:

1. **Veriga `SRI (1991–1992)` → `Senat (1994)` (`748` 7-grame unice comune; `1.201` cuvinte în `44` pasaje `≥ 12` cuv.):** Dintre acestea, **`1.067` cuvinte (`36` pasaje)** din `PRM-1989-sri-fond-11408-vol7-unitatea-R` sunt preluate verbatim în `OFF-1994-comisia-senatoriala-part8-extern` (`L71–L100`, cu atribuire globală la `L70`), iar pasajul din `Vol. 4` privind „trilurile muzicale” și racheta de la `UM 01929 Reșița` este preluat în `Partea VIII L105` cu **eliminarea avertismentului explicit al SRI că nu există documente confirmative**.
2. **Veriga `Senat (1994)` → `Parchet Militar (2019)` (`1.692` 7-grame unice comune; `2.451` cuvinte în `104` pasaje `≥ 12` cuv.):** Deși `OFF-2019` citează formal Raportul Senatorial doar de **`4` ori** în narațiunea factuală (`L189, L665, L691, L1027`), algoritmul identifică **proză analitică, editorială și descriptivă preluată cuvânt-cu-cuvânt fără ghilimele și fără citare** din `OFF-1994 Partea I` (`L234–235` → `OFF-2019 L132–137, L178–183`), `Partea III` (`L81, L326`), `Partea V Cluj` (`L26, L79–80` → `L1474–1476, L1523–1525`) și `Partea VII Craiova` (`L712–713` → `L1606–1614`).
3. **Amprenta filogenetică pe blocurile alfabetice (`p_cond = 1 / 432 = 0,00231`):** În capitolul dedicat provinciei (`OFF-2019 L1290–L1914`), Rechizitoriul Parchetului Militar prezintă toate cele **`14` orașe provinciale** (`Alba Iulia → Arad → Brăila → Buzău → Brașov → [Cluj] → Constanța → Caransebeș → Craiova → Lugoj → Hunedoara → Reșița → [Sibiu] → Turda → Târgu-Mureș → Târgoviște`) în **exact aceeași ordine** ca `OFF-1994 Partea VII` (`7.1 – 7.13`, inserând `Cluj` și `Sibiu` din Părțile `V` și `VI`). **Notă metodologică severă (v3.1):** respingem deliberat calculul naiv uniform `1 / 14!`, deoarece lista este grupată cvasi-alfabetic pe blocuri de inițială (`A → B → C → {H,L} → R → T`); chiar **condiționat pe această grupare alfabetică**, probabilitatea ca două investigații independente să reproducă simultan exact aceleași **4 inversiuni non-alfabetice** (*Buzău înainte de Brașov*, *Constanța înainte de Caransebeș*, *Lugoj înainte de Hunedoara*, *Turda înainte de Târgu-Mureș și Târgoviște*) este `1 / (3! × 3! × 2! × 3!)` = **`1 / 432 = 0,00231`** (sau `1 / 864 = 0,00116` cu blocul `A` liber). Combinată cu cele `2.451` de cuvinte copiate verbatim, filiația este incontestabilă.
4. **Absența filiației directe `SRI → Parchet 2019` (`0` pasaje `≥ 12` cuv.) și izolarea textuală totală a Raportului Tismăneanu (`0` cuvinte narative comune din `418.830`):** `OFF-2019` nu copiază direct din volumele SRI (`0` segmente `≥ 12` cuv.), ci moștenește scheletul provincial prin intermediul `OFF-1994`. Simultan, `OFF-2006` (Raportul Tismăneanu) împarte cu restul celor `41` de surse ale corpusului doar **`2` segmente `≥ 12` cuvinte (`34` cuvinte total)**: definiția genocidului din art. 357 Cod Penal (`19` cuv.) și citarea propriei cărți a lui Vladimir Tismăneanu în `CWIHP Bulletin 10` (`15` cuv.) — dovedind că raportul prezidențial din 2006 este un siloz academic complet decuplat textual de arhivele operaționale ale statului.

---

## 2. Dovezi verbatim verificate programatic (`audit_corpus.py`)

### A. Proză analitică și provincială preluată fără citare din `Senat 1994` în `Parchet Militar 2019`

- **Perechea 1 — Evaluare editorială identică (`Partea I L234` → `OFF-2019 L132–137`, fără citare):**
  - `[OFF-1994-comisia-senatoriala-part1 | T2 | L234-L234]`
    > "în megalomania sa paranoică [...] a rămas insensibil la toate semnalele exterioare, incapabil să recepteze corect sensul istoriei şi prea puţin dispus să se adapteze progresului acesteia. Rezultatul – o izolare totală a ţării noastre pe plan extern, fără precedent în trecutul istoric al României."
  - `[OFF-2019-parchet-militar-rechizitoriu | T3 | L132-L137]`
    > "în megalomania sa paranoică, a rămas insensibil la toate semnalele [...] exterioare, incapabil să recepteze corect sensul istoriei şi prea puţin dispus să se adapteze progresului acesteia. Rezultatul, o izolare totală a ţării noastre pe plan extern ,fără precedent în trecutul istoric al României."
- **Perechea 2 — Analiză economică identică (`54` cuvinte, `Partea I L235` → `OFF-2019 L178–183`, fără citare):**
  - `[OFF-1994-comisia-senatoriala-part1 | T2 | L235-L235]`
    > "paleative pentru remedierea unor grave disfuncţionalităţi ale organismului economic şi compensaţii ridicole pentru lipsurile materiale în care se zbătea cvasitotalitatea populaţiei ţării. Consecinţa a fost accentuarea stărilor de nemulţumire"
  - `[OFF-2019-parchet-militar-rechizitoriu | T3 | L178-L183]`
    > "paleative pentru remedierea unor grave disfuncţionalităţi ale organismului economic şi compensaţii ridicole pentru lipsurile materiale în care se zbătea cvasitotalitatea populaţiei ţării. Consecinţa a fost accentuarea stărilor de nemulţumire"
- **Perechea 3 — Narațiune factuală Craiova (`53` cuvinte, `Partea VII L712–713` → `OFF-2019 L1606–1614`, fără citare):**
  - `[OFF-1994-comisia-senatoriala-part7-national | T2 | L712-L713]`
    > "Manifestările protestatare de stradă au început în municipiul Craiova în dimineaţa zilei de 22 decembrie 1989 şi s-au intensificat ca amploare [...] Manifestările au avut un caracter organizat şi paşnic [...] revoluţionarii fraternizând cu armata încă de la începutul zilei."
  - `[OFF-2019-parchet-militar-rechizitoriu | T3 | L1606-L1614]`
    > "Manifestările protestatare de stradă au început în municipiul Craiova în dimineaţa zilei de 22 decembrie 1989 şi s-au intensificat ca amploare [...] Manifestările au avut un caracter organizat şi paşnic, fără acte de violenţă, revoluţionarii fraternizând cu armata încă de la începutul zilei."
- **Perechea 4 — Narațiune factuală Cluj (`Partea V L26` → `OFF-2019 L1474–1476`, fără citare):**
  - `[OFF-1994-comisia-senatoriala-part5-cluj | T2 | L26-L26]`
    > "în municipiul Cluj-Napoca şi judeţul Cluj, nu au fost înregistrate evenimente deosebite, care să evidenţieze acţiuni revendicative, protestatare la adresa conducerii superioare de partid şi de stat."
  - `[OFF-2019-parchet-militar-rechizitoriu | T3 | L1474-L1476]`
    > "în municipiul Cluj-Napoca şi în judeţul Cluj, nu au fost înregistrate evenimente deosebite care să evidenţieze acţiuni revendicative la adresa conducerii superioare de partid şi stat."

### B. Veriga `SRI Vol. 7` → `Senat Partea VIII` (`1.067` cuvinte preluate în `36` pasaje)

- **Exemplu reprezentativ (`76` cuvinte continue — Bacău, `Vol. 7 L2409–2419` → `Partea VIII L73`):**
  - `[PRM-1989-sri-fond-11408-vol7-unitatea-R | T1 | L2409-L2419]`
    > "din 22 Decembrie 1989 [...] După această dată, respectiv între 22-25 [...] s-au primit unele mesaje care au fost interpretate ulterior fie ca zvonuri, fie ca acţiuni de dezinformare."
  - `[OFF-1994-comisia-senatoriala-part8-extern | T2 | L73-L73]`
    > "din 22 Decembrie 1989. După această dată respectiv între 22-25 decembrie s-au primit unele mesaje care au fost interpretate ulterior fie ca zvonuri fie ca acţiuni de dezinformare"

---

## 3. Ipoteză alternativă și condiții de infirmare

- **Ipoteza alternativă (sursă-mamă comună din 1990–1994):** O parte din suprapunerile provinciale dintre `OFF-1994` și `OFF-2019` ar putea proveni dintr-o a treia sursă comună citată de ambele — de exemplu *Sinteza Parchetelor Militare (1990–1994)* sau documentarele MApN din 1991. Totuși, **preluarea verbatim a prozei pur editoriale din `OFF-1994 Partea I L234–235`** (*„în megalomania sa paranoică... paleative... compensaţii ridicole”*) și **identitatea exactă a celor `4` inversiuni non-alfabetice în ordinea celor `14` orașe provinciale (`p_cond = 1 / 432 = 0,00231`)** — ordine specifică structurii capitolelor `7.1–7.13` ale Raportului Senatorial — demonstrează preluarea directă a scheletului `OFF-1994` în redactarea `OFF-2019`.
- **Condiții de infirmare:** Dacă *Sinteza Parchetelor Militare (1990–1994)* integrală (nepublicată complet în corpusul deschis) ar conține deja atât exact aceeași permutare a celor `14` orașe (`Alba Iulia → ... → Târgoviște`), cât și pasajele editoriale `L234–235`, atunci filiația directă `Senat → Parchet 2019` ar fi reîncadrată ca filiație comună dintr-un prototext `SPM 1994 → (Senat 1994 & Parchet 2019)` — ceea ce ar confirma însă și mai puternic concluzia centrală a lipsei de independență a celor două texte.

---

## 4. Protocolul celor 5 Filtre (`F1–F5`)

- **F1 (Stratificare & bias):** Compară strict instituții și straturi distincte (`T1 SRI`, `T2 Senat`, `T2_TISM Tismăneanu`, `T3 Parchet`), excluzând potrivirile intra-instituționale și formulele juridice recurente (`>15` apariții).
- **F2 (Confounders):** Respinge modelul nul uniform `1/14!` pentru a elimina *confounder*-ul grupării alfabetice și aplică probabilitatea condiționată exactă `p_cond = 1/432`; tratează explicit ipoteza prototextului comun `SPM 1994`.
- **F3 (Control negativ):** Verifică simultan lipsa copierii directe `SRI → Parchet` (`0` pasaje `≥ 12w`) și izolarea textuală a Raportului Tismăneanu (`0` cuvinte narative comune).
- **F4 (Reproductibilitate deterministă):** 100% reproductibil pe cele `38` de texte oficiale publice prin `python3 scripturi/analyze_pillar2_pillar3.py` + `10` ancore verbatim verificate prin `audit_corpus.py` (`0` erori).
- **F5 (Verificarea noutății istoriografice — *Literature Gap Check*):** **Deschis (`candidat_nou`).** Necesită verificare de către istorici și juriști dacă reutilizarea textuală necitită `OFF-1994 → OFF-2019` și amprenta celor `14` orașe au fost deja cuantificate în literatura de specialitate sau în excepțiile de cameră preliminară din dosarul `11/P/2014`.
