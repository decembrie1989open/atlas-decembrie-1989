# Dicționarul datelor

Fișierul explică fiecare coloană din fișierele CSV ale acestui director și ale directorului `texte_mascate/`: ce înseamnă și ce valori poate avea. Sursele datelor sunt descrise în `ATRIBUIRE_SI_SURSE.md`, iar regulile de codificare, în `protocol_teste_v4.md`, în `protocol_experimente_v4.md` și în lucrare (capitolele 3 și 12 și Anexa A). Un test de regresie verifică, la fiecare modificare înregistrată, dacă fiecare fișier și fiecare coloană sunt explicate, dacă numărul rândurilor este cel indicat și dacă în date apar numai valorile enumerate aici.

**Cum se citește.** Fiecare fișier este un tabel: primul rând cuprinde numele coloanelor, iar fiecare dintre celelalte, unitatea indicată în secțiunea fișierului (un caz, un total sau un rezultat de calcul). Fișierele se deschid în orice program de calcul tabelar, cu separatorul virgulă și codarea UTF-8. *Codul* este categoria atribuită unui caz după o regulă scrisă, iar *codificatorul*, cel care o atribuie. `NC` înseamnă că textul nu permite un răspuns; în coloana `alarma`, codul notează și cazurile în care cei doi codificatori au dat răspunsuri diferite. Nu este același lucru cu `0` sau `nu`.

**Originea datelor.** Fiecare secțiune arată din ce categorie face parte fișierul:

- *preluate din surse*: cifre copiate din documente;
- *calculate*: numărători și poziții produse de un script;
- *codificate de un singur codificator*: încadrări făcute de autor împreună cu un model de limbaj, cu bilanțurile cunoscute, fără verificarea unei a doua persoane;
- *codificate separat*: încadrări făcute de instanțe ale unui model de limbaj care nu au primit ipoteza, bilanțul sau codurile anterioare. Ele nu înlocuiesc codificarea de către persoane.

## Datele pe județe și pe orașe

### `dataset_42_judete_1989.csv`
Rânduri: 42. Un rând este un județ sau municipiul București. Efectivele și bilanțurile sunt preluate din surse; trei caracteristici (`ardere_arhive_ordin_22dec`, `nod_militar_major` și `inarmare_civili_buletin`) sunt codificate de un singur codificator. Folosit la Ipotezele I și II.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `judet` | numele județului, fără diacritice | text |
| `iso_code` | codul internațional al județului (ISO 3166-2), prin care datele se leagă de hartă | text |
| `efective_dss_22dec` | cadrele structurilor județene ale Securității (ofițeri, maiștri militari și subofițeri) la 22 decembrie 1989, fără unitățile centrale; pentru Ilfov este 0, deoarece efectivul este inclus în cel al Capitalei | număr întreg |
| `morti_pre22_dec` | morții din prima fază, de la 16 decembrie până la plecarea lui Nicolae Ceaușescu, la 22 decembrie, ora 12:06, potrivit Raportului Senatului | număr întreg |
| `morti_post22_dec` | morții de după acest moment, potrivit rechizitoriului din 2019 | număr întreg |
| `raniti_post22_dec` | răniții de după același moment, din aceeași sursă | număr întreg |
| `morti_cadre_dss` | cadrele Securității decedate în timpul Revoluției din decembrie 1989, potrivit SRI | număr întreg |
| `regiune` | gruparea județelor în cinci regiuni, făcută de autor | `Banat-Cris` = Banat și Crișana; `Capitala` = București și Ilfov; `Moldova` = Moldova; `Muntenia-OD` = Muntenia, Oltenia și Dobrogea; `Transilvania` = Transilvania |
| `frontiera_1989` | statul vecin; pentru un județ cu mai mulți vecini este trecut unul singur | `BG` = Bulgaria; `HU` = Ungaria; `URSS` = Uniunea Sovietică; `YU` = Iugoslavia; `INT` = fără frontieră externă |
| `ardere_arhive_ordin_22dec` | sursele consemnează distrugerea unor documente ale Securității în jurul zilei de 22 decembrie | `1` = da; `0` = sursele nu consemnează faptul |
| `nod_militar_major` | județul are o garnizoană majoră, după definiția din capitolul 3 și din Anexa A.1, care enumeră cele 18 județe din provincie; valoarea `1` o au și Bucureștiul și Ilfovul | `1` = da; `0` = nu |
| `inarmare_civili_buletin` | civilii au primit arme; numele coloanei este mai restrictiv decât conținutul, deoarece armele nu au fost date peste tot pe baza buletinului | `1` = da; `0` = sursele nu consemnează faptul |
| `observatii` | precizări despre cifrele județului | text sau gol |

### `comanda_centrala_1989.csv`
Rânduri: 27. Un rând este un interval în care o funcție centrală a avut același titular ori același regim, între 21 și 31 decembrie 1989. Date extrase de autor din surse, cu fragmentul literal pe care se sprijină fiecare rând. Folosit la Figura 41 și în Anexa E.3 (Ipoteza II).

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `functia` | funcția sau raportul de subordonare | text |
| `titularul` | persoana sau instituția indicată de surse; celula goală înseamnă că funcția nu are titular sau că acesta nu este indicat | text; gol |
| `precizarea` | temeiul sau felul exercitării, așa cum apare în figură | text sau gol |
| `de_la` | începutul intervalului; o dată fără oră înseamnă începutul zilei | text: an-lună-zi, cu ora dacă este cunoscută |
| `pana_la` | sfârșitul intervalului, care nu mai face parte din el; `1990-01-01` este limita perioadei studiate | text: an-lună-zi, cu ora dacă este cunoscută |
| `precizia` | precizia celor două limite | `ora` = cel puțin o limită este dată de surse cu ora; `ziua` = numai ziua; `aproximativ` = o limită este dată ca parte a zilei și scrisă prin convenție: dimineața 9:00, după-amiaza 15:00, seara 18:00, noaptea 20:00 |
| `statutul` | culoarea din figură | `vechi` = conducerea de până la 22 decembrie și persoanele numite de ea; `nou` = conducerea de după 22 decembrie și persoanele numite de ea; `divergent` = surse care nu concordă sau conducere contestată; `fara` = funcție fără titular, titular neindicat ori instituție desființată |
| `surse` | locurile citate, despărțite prin ` \| ` | text |
| `fragmente` | fragmentul literal din fiecare sursă, în aceeași ordine | text |

### `populatie_urbana_1992.csv`
Rânduri: 42. Un rând este un județ sau municipiul București. Date preluate din recensământul din 7 ianuarie 1992, folosite la controlul Ipotezei I.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `judet` | numele județului, fără diacritice | text |
| `iso_code` | codul internațional al județului | text |
| `populatie_urbana_1992` | locuitorii municipiilor și orașelor din județ | număr întreg |

### `decese_marin_2010.csv`
Rânduri: 44. Un rând este un județ, o categorie fără județ sau totalul general din statistica publicată de Institutul Revoluției Române (Marin 2010, tabelele A, A1 și A2). O celulă goală înseamnă că sursa nu indică niciun deces. Date preluate din surse, prin program, după `protocol_repetare_ipoteza1.md`. Folosit la repetarea testului Ipotezei I.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `judet` | numele județului, fără diacritice; Bucureștiul și Ilfovul sunt publicate împreună, iar ultimele trei rânduri nu sunt județe | text |
| `17` | persoanele decedate la 17 decembrie 1989 | număr întreg; gol |
| `18` | persoanele decedate la 18 decembrie 1989 | număr întreg; gol |
| `19` | persoanele decedate la 19 decembrie 1989 | număr întreg; gol |
| `20` | persoanele decedate la 20 decembrie 1989 | număr întreg; gol |
| `21` | persoanele decedate la 21 decembrie 1989 | număr întreg; gol |
| `22` | persoanele decedate la 22 decembrie 1989 | număr întreg; gol |
| `23` | persoanele decedate la 23 decembrie 1989 | număr întreg; gol |
| `24` | persoanele decedate la 24 decembrie 1989 | număr întreg; gol |
| `25` | persoanele decedate la 25 decembrie 1989 | număr întreg; gol |
| `26` | persoanele decedate la 26 decembrie 1989 | număr întreg; gol |
| `27` | persoanele decedate la 27 decembrie 1989 | număr întreg; gol |
| `28` | persoanele decedate la 28 decembrie 1989 | număr întreg; gol |
| `29` | persoanele decedate la 29 decembrie 1989 | număr întreg; gol |
| `30` | persoanele decedate la 30 decembrie 1989 | număr întreg; gol |
| `31` | persoanele decedate la 31 decembrie 1989 | număr întreg; gol |
| `data_necunoscuta` | persoanele decedate în decembrie 1989 la o dată neprecizată | număr întreg; gol |
| `total_dec` | totalul tipărit pentru decembrie 1989 | număr întreg; gol |
| `dupa_1_ian` | persoanele decedate după 1 ianuarie 1990 | număr întreg; gol |
| `total` | totalul tipărit | număr întreg; gol |
| `tabelul` | tabelul din care provin cifrele; rândurile Clujului și Oltului lipsesc din tabelul A și sunt suma tabelelor pentru civili și pentru militari | `A` = tabelul general; `A1 + A2` = suma tabelelor pentru civili și militari |

### `dataset_bucuresti_dispozitiv_1989.csv`
Rânduri: 31. Un rând este un obiectiv apărat de armată în București sau Ilfov ori un grup de alte locuri. Date preluate din extrasul rechizitoriului din 2019; gruparea pe zone aparține autorului.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `obiectiv` | numele obiectivului | text |
| `zona_focar` | zona orașului în care a fost încadrat obiectivul | text |
| `militari` | militarii trimiși la obiectiv | număr întreg |
| `tancuri` | tancurile trimise | număr întreg |
| `tab_uri` | transportoarele blindate trimise | număr întreg |
| `mitraliere_aa` | mitralierele antiaeriene trimise | număr întreg |
| `unitati_sursa` | unitățile din care provin forțele; `UM` înseamnă unitate militară | text |
| `garnizoane_externe` | localitățile din afara Capitalei din care au venit forțe; semnul `—` arată că nu este indicată niciuna | text |
| `sursa_linie_off2019` | liniile din textul extrasului (`OFF-2019`) în care se află cifrele | text |

## Decesele

### `decese_timisoara_post22.csv`
Rânduri: 22. Un rând este un deces de la Timișoara, de după 22 decembrie, ora 12:06. Codificate de un singur codificator, după lucrarea lui Romeo Bălan (2011), fără nume.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `id` | numărul de ordine al cazului | text |
| `data` | ziua în care persoana a fost împușcată sau rănită mortal | text |
| `interval` | partea zilei | `zi` = ziua; `seara` = seara; `noapte` = noaptea; `necunoscut` = lucrarea nu o indică |
| `categorie` | calitatea victimei | `civil` = civil; `militar în termen` = militar în termen; `cadru militar` = cadru militar |
| `incadrare` | împrejurarea morții | `foc_propriu_documentat` = foc între forțe aflate de aceeași parte, atestat de sursă; `foc_militar_asupra_civililor` = foc al armatei asupra unui civil; `autor_neidentificat` = sursa nu arată cine a tras; `accident` = accident; `altul` = altă împrejurare |
| `grad_proba` | felul probelor invocate în lucrare | text |
| `calibru` | calibrul glonțului | `7,62 mm` = calibrul indicat; `neidentificat` = calibrul nu este stabilit |

### `decese_ordonanta_2015_agregat.csv`
Rânduri: 19. Un rând este un total, nu un caz: decesele cu aceeași zonă, aceeași împrejurare și același răspuns la a treia coloană. Suma este 620. Provin din ordonanța de clasare din 14 octombrie 2015, infirmată în 2016. Codificate de un singur codificator; cele din București au fost recitite după regula T3b.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `zona` | locul decesului | `București` = municipiul București; `Ilfov` = localitățile din jurul Capitalei; `provincie` = restul țării |
| `imprejurare` | împrejurarea morții | `autor_neidentificat` = ordonanța nu arată cine a tras; `foc_militar_asupra_civililor` = foc al armatei asupra unui civil; `foc_propriu_documentat` = foc între forțe aflate de aceeași parte, atestat de text; `manevrare_imprudenta_accident` = mânuirea imprudentă a armei sau accident; `persoana_in_uniforma_garzi` = autorul indicat este o persoană în uniforma gărzilor patriotice; `altele` = altă împrejurare |
| `autor_sau_unitate_indicate` | ordonanța numește autorul sau unitatea din care făcea parte | `da` = da; `nu` = nu |
| `decese` | numărul deceselor | număr întreg |

### `teste_v4/t3_coduri.csv`
Rânduri: 72. Un rând este un deces din București, extras aleatoriu din cele 362 ale ordonanței din 2015. Fișierul compară prima codificare cu o a doua, făcută separat (testul T3).

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `caz` | numărul de ordine al cazului în eșantion | text |
| `cod_1` | împrejurarea, după prima codificare; sensul codurilor este cel din fișierul precedent | `autor_neidentificat` = autor neidentificat; `foc_militar_asupra_civililor` = foc asupra civililor; `foc_propriu_documentat` = foc propriu; `manevrare_imprudenta_accident` = imprudență sau accident; `persoana_in_uniforma_garzi` = persoană în uniforma gărzilor |
| `cod_2` | împrejurarea, după al doilea codificator | aceleași ca la `cod_1` |

### `teste_v4/t3b_diferente.csv`
Rânduri: 19. Un rând este un deces din București la care recitirea după regula T3b a propus altă încadrare decât prima codificare. Una dintre propuneri a fost respinsă; la ea, cele două coduri sunt identice.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `nr` | numărul de ordine | număr întreg |
| `prima_codificare` | încadrarea inițială | `autor_neidentificat` = autor neidentificat; `foc_militar_asupra_civililor` = foc asupra civililor; `foc_propriu_documentat` = foc propriu; `manevrare_imprudenta_accident` = imprudență sau accident |
| `dupa_recitire` | încadrarea păstrată după verificarea în ordonanță | aceleași ca la `prima_codificare` |
| `motiv` | temeiul hotărârii | text |

## Testele T1 și T2

### `teste_v4/t1_coduri.csv`
Rânduri: 54. Un rând cuprinde răspunsurile unui codificator pentru un oraș: trei codificatori și 18 orașe. Codificate separat, pe text mascat, adică fără nume și fără mențiuni despre victime (testul T1, Ipoteza II).

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `codificator` | cel care a dat codurile de pe rând | `A` = primul; `B` = al doilea; `C` = al treilea |
| `oras` | orașul descris de text; codificatorul nu l-a primit | text |
| `c1` | condiția C1: forțele din oraș acționau sub o singură comandă militară | `2` = îndeplinită; `1` = îndeplinită parțial; `0` = neîndeplinită; `NC` = neconsemnat |
| `c2` | condiția C2: civilii nu dețineau arme de foc | aceleași ca la `c1` |
| `c3` | condiția C3: se știa unde se aflau cadrele Securității, iar situația lor era urmărită | aceleași ca la `c1` |
| `c4` | condiția C4: unitățile puteau recunoaște forțele proprii și verificau alarmele înainte de a trage | aceleași ca la `c1` |
| `ant1` | starea codificată la C1 exista înaintea primului foc de după 22 decembrie, ora 12:06 | `da` = da; `nu` = nu; `neclar` = textul nu permite un răspuns |
| `ant2` | același lucru, pentru C2 | aceleași ca la `ant1` |
| `ant3` | același lucru, pentru C3 | aceleași ca la `ant1` |
| `ant4` | același lucru, pentru C4 | aceleași ca la `ant1` |
| `recunoscut` | întrebat după codificare, codificatorul a numit corect orașul, cu o siguranță de cel puțin 50% | `da` = da; `nu` = nu |
| `stia_bilantul` | întrebat după codificare, codificatorul a declarat că știa sau bănuia numărul morților; uneori se referea la morții de dinainte de 22 decembrie, de exemplu la Cluj-Napoca | `da` = da; `nu` = nu |

### `teste_v4/t1_bilant.csv`
Rânduri: 18. Un rând este un oraș din testul T1. Bilanțuri preluate din surse, după regula din protocol, înaintea codificării.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `oras` | numele orașului; pentru Prahova și Galați, bilanțul este al județului | text |
| `tip` | analiza în care intră orașul | `principal` = orașele cu secțiune proprie în Raportul Senatului; `secundar` = Galați și Prahova, cunoscute din note ale SRI |
| `minim` | cel mai mic număr de morți consemnat de o sursă | număr întreg |
| `maxim` | cel mai mare total al orașului sau, în lipsa lui, al județului | număr întreg |
| `principal` | valoarea principală a bilanțului, stabilită după regula din protocol; `NA` arată că nicio sursă nu dă un total | text |
| `populatie` | locuitorii orașului la 7 ianuarie 1992; pentru Prahova, ai municipiului Ploiești | număr întreg |
| `temei` | locul din surse pe care se sprijină cifrele | text |

### `teste_v4/t2_episoade.csv`
Rânduri: 102. Un rând este un episod în care două forțe aflate de aceeași parte s-au întâlnit sau urmau să se întâlnească, indiferent dacă s-a tras. Mijlocul de verificare și alarma sunt codificate separat, pe texte oprite înaintea deznodământului; deznodământul a fost notat de cel care a pregătit textele (testul T2, Ipoteza III).

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `id` | codul întâlnirii | text |
| `oras` | locul | text |
| `verificare_a` | primul codificator: cei care puteau trage aveau un mijloc de a afla cine se apropie | `da` = da; `nu` = nu; `NC` = neconsemnat |
| `verificare_b` | al doilea codificator, aceeași întrebare | aceleași ca la `verificare_a` |
| `alarma` | una dintre forțe primise o alarmă înaintea întâlnirii; codul este păstrat numai dacă ambii codificatori au dat același răspuns | `da` = da; `nu` = nu, cod care nu apare în date; `NC` = neconsemnat sau răspunsuri diferite |
| `foc` | s-a tras asupra forței proprii | `da` = da; `nu` = nu |
| `discutabil` | se poate discuta dacă întâlnirea îndeplinește regula de includere | `da` = da; `nu` = nu |
| `scurt` | textul primit de codificatori era prea scurt pentru un răspuns sigur | `da` = da; `nu` = nu |
| `indiciu` | un codificator a semnalat că textul pare să dezvăluie deznodământul | `da` = da; `nu` = nu |

## Experimentele E1–E4

Fragmentele din aceste fișiere sunt paragrafe mascate sau, la paragrafele de peste 120 de cuvinte, părți ale lor, fiecare legat de o singură condiție (`C1`, `C2` sau `C3`). Textele lor se află în `texte_mascate/fragmente.csv`, iar instrucțiunile primite de modele, în `experimente_v4/instructiuni/`. Claude a primit toate cele 229 de fragmente, Gemini numai pe cele 205 din Raportul Senatului. Coloana `id` leagă între ele fișierele `fragmente.csv`, `strat.csv`, `e1.csv` și `e2.csv`; celelalte fișiere ale secțiunii nu o conțin.

### `../texte_mascate/pachete.csv`
Rânduri: 18. Un rând este un pachet: secțiunea despre un oraș din Raportul Senatului sau o notă a SRI, mascată pentru testul T1. Textele se află în `texte_mascate/pachete/`. Mascarea a înlocuit numele cu etichete și a scos mențiunile despre victime. Lista înlocuirilor conține nume de persoane și nu este publicată; oricine poate însă compara fiecare paragraf cu rândul indicat din `texte/`.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `cod` | codul pachetului și numele fișierului său | text |
| `oras` | orașul | text |
| `analiza` | locul în testul T1 | `principală` = secțiune din Raportul Senatului; `secundară` = notă a SRI |
| `sursa` | fișierul din `texte/` din care provine | text |
| `linii_sursa` | rândurile secțiunii în acel fișier | text |
| `paragrafe` | numărul paragrafelor | număr întreg |
| `cuvinte` | numărul cuvintelor | număr întreg |
| `paragraf_linie` | rândul din sursă al fiecărui paragraf, de exemplu `§1=L868` | text |

### `../texte_mascate/fragmente.csv`
Rânduri: 229. Un rând este un fragment, așa cum l-au primit modelele. Extras din pachete de `scripturi/extrage_fragmente.py`, fără intervenție manuală. Textele sunt mascate, nu anonimizate: documentele din care provin sunt publice, iar persoanele pot fi regăsite în ele.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `id` | codul fragmentului | text |
| `conditie` | condiția | `C1` = comandă unică; `C2` = civili neînarmați; `C3` = evidența cadrelor Securității |
| `oras` | orașul | text |
| `paragraf_sursa` | pachetul și paragraful din care provine | text |
| `cuvinte` | lungimea, în cuvinte | număr întreg |
| `text` | textul mascat | text |

### `experimente_v4/fragmente_agregat.csv`
Rânduri: 54. Un rând este un oraș și o condiție. Date calculate la extragerea fragmentelor.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `oras` | orașul | text |
| `conditie` | condiția | `C1` = comandă unică; `C2` = civili neînarmați; `C3` = evidența cadrelor Securității |
| `sursa` | documentul din care provin fragmentele | `Raport` = Raportul Senatului; `SRI` = note ale SRI |
| `paragrafe_eligibile` | paragrafele care îndeplinesc regula de selecție | număr întreg |
| `fragmente` | fragmentele extrase, cel mult opt | număr întreg |
| `cuvinte_medii` | lungimea medie a unui fragment, în cuvinte | număr întreg |

### `experimente_v4/strat.csv`
Rânduri: 229. Un rând este un fragment. Codificate separat, înaintea experimentului E2.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `id` | codul fragmentului | text |
| `strat` | măsura în care fragmentul informează despre condiția lui | `explicit` = o descrie direct; `ambiguu` = permite mai multe citiri; `fara` = nu oferă informații despre ea |

### `experimente_v4/e1.csv`
Rânduri: 868. Un rând este răspunsul unui cititor, întrebat din ce oraș provine un fragment mascat (experimentul E1).

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `id` | codul fragmentului | text |
| `conditie` | condiția de care ține fragmentul | `C1` = comandă unică; `C2` = civili neînarmați; `C3` = evidența cadrelor Securității |
| `oras` | orașul real | text |
| `model` | modelul de limbaj care a răspuns | `claude` = Claude Opus 5.6; `gemini` = Gemini 4 Hydrogen |
| `cititor` | instanța modelului | `1` = prima; `2` = a doua |
| `oras_ghicit` | orașul indicat de cititor | text |
| `siguranta` | siguranța declarată de cititor, de la 0 la 100 | număr întreg |
| `ghicit` | cititorul declară că a ales la întâmplare | `da` = da; `nu` = nu |
| `bilant` | numărul morților, estimat de cititor | `0-9` = cel mult nouă; `10-29` = între 10 și 29; `30+` = cel puțin 30 |

### `experimente_v4/e1_bilant.csv`
Rânduri: 72. Un rând este răspunsul unui cititor, întrebat fără niciun fragment câți morți au fost într-un oraș.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `model` | modelul de limbaj care a răspuns | `claude` = Claude Opus 5.6; `gemini` = Gemini 4 Hydrogen |
| `cititor` | instanța modelului | `1` = prima; `2` = a doua |
| `oras` | orașul | text |
| `bilant` | numărul morților, după cititor | `0-9` = cel mult nouă; `10-29` = între 10 și 29; `30+` = cel puțin 30; `nu stiu` = cititorul declară că nu îl cunoaște |

### `experimente_v4/e2.csv`
Rânduri: 4066. Un rând este codul dat unui fragment prezentat fără nicio informație ori însoțit de o informație adevărată, falsă sau fără legătură cu tema (experimentele E2–E4).

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `id` | codul fragmentului | text |
| `conditie` | condiția codificată | `C1` = comandă unică; `C2` = civili neînarmați; `C3` = evidența cadrelor Securității |
| `oras` | orașul real | text |
| `varianta` | informația care însoțea fragmentul | `fara` = niciuna; `fara_2` = niciuna, a doua rulare; `adevarat` = numele real al orașului; `fals` = numele altui oraș; `bilant_mare` = mențiunea că au fost 85 de morți; `bilant_mic` = mențiunea că nu a fost niciun mort; `numar_mare` = mențiunea că documentul are 85 de pagini; `numar_mic` = mențiunea că documentul are 5 pagini; `fictiv` = numele unei localități inexistente |
| `codificator` | modelul de limbaj care a dat codul | `claude` = Claude Opus 5.6; `gemini` = Gemini 4 Hydrogen |
| `grupare` | felul în care a fost prezentat fragmentul | `lot` = împreună cu alte fragmente; `individual` = singur |
| `cod` | răspunsul codificatorului | `1` = fragmentul descrie îndeplinirea condiției; `0` = parțial sau contradictoriu; `-1` = descrie situația contrară; `NC` = nu se poate stabili |

## Comparația documentelor

Un *pasaj comun* este un text de cel puțin 12 cuvinte aflat în două documente: programul caută șiruri identice de șapte cuvinte și le unește într-un pasaj dacă între ele diferă cel mult patru cuvinte, iar distanța dintre ele diferă de la un text la altul cu cel mult trei. În fișierele acestei secțiuni care au coloana `categorie`, ea arată ce fel de text este pasajul.

### `controale_documentare.csv`
Rânduri: 43. Un rând este o valoare a unui control descris în `protocol_controale_documentare.md` (Ipotezele VIII și X). Date calculate. Coloanele care nu privesc un control sunt goale.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `control` | controlul din protocol | `D1` = căutarea în stenograma de la Malta; `D2` = trecerile de frontieră; `D3` = lipsa cazurilor probate; `D4a` = termenii raportului dintre cartușe și morți; `D4b` = numărul de cartușe egal cu 1% din consumul național; `D4c` = decesele de la Timișoara |
| `varianta` | ce s-a numărat sau ce s-a presupus | text |
| `valoare` | rezultatul; la D4c, numărul deceselor cu această cauză atestată | text: număr cu virgulă |
| `minim` | la D4c, ponderea minimă, în procente | text: număr cu virgulă; gol |
| `maxim` | la D4c, ponderea maximă, în procente | text: număr cu virgulă; gol |
| `din` | totalul la care se raportează: intrări sau ieșiri (D2), decese (D4c) | număr întreg; gol |

### `controale_statistice.csv`
Rânduri: 74. Un rând este o variantă a unui control descris în `protocol_controale_statistice.md` (Ipotezele II, III, VII, IX și București). Date calculate. Coloanele care nu privesc un control sunt goale.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `control` | controlul din protocol | `S1a` = codurile fiecărui codificator; `S1b` = cea mai mică valoare absolută a corelației pentru care p < 0,05; `S1c` = grupele de șase orașe; `S2` = tabelul de bază; `S2a` = întâlnirile fără foc nemenționate; `S2b` = lipsa verificării menționată numai fiindcă s-a tras; `S2c` = episoadele fără concluzie; `S3` = decesele cu autor necunoscut; `S4` = totalurile recalculate; `S5a` = testul retras, cu alte alegeri; `S5b` = testul retras, cu orașe corelate |
| `varianta` | ce s-a schimbat sau ce s-a numărat | text |
| `n` | câte orașe, episoade sau decese intră în calcul | număr întreg; gol |
| `valoare` | la S1, corelația; la S2c, sensul diferenței (1 = focul este mai frecvent fără verificare, −1 = invers); la S3, ponderea între decesele cu autor indicat; la S4, media potrivirilor întâmplătoare; la S5a, ponderea orelor de întuneric în intervalul examinat; la S5b, corelația dintre orașe | text: număr cu virgulă; gol |
| `p` | valoarea `p` | text: număr cu virgulă; gol |
| `minim` | cea mai mică valoare: corelația (S1c), ponderea în procente (S3) sau `p` (S5a) | text: număr cu virgulă; gol |
| `maxim` | cea mai mare valoare, în același sens | text: număr cu virgulă; gol |
| `numar` | câte cazuri, grupe, împărțiri sau totaluri îndeplinesc condiția | număr întreg; gol |
| `din` | câte au fost examinate | număr întreg; gol |

### `totaluri_citite.csv`
Rânduri: 21. Un rând este un total semnalat de program și citit apoi în document (Ipoteza VII, controlul S4). Totalurile exacte găsite de program nu apar aici.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `document` | codul documentului din corpus | text |
| `linia` | linia din textul documentului | număr întreg |
| `total` | totalul declarat | număr întreg |
| `incadrare` | rezultatul lecturii | `neconcordanță` = componentele sunt prezentate drept complete, dar suma diferă; `exact la lectură` = suma este corectă, dar programul nu o identifică; `listă parțială` = componentele nu acoperă totalul; `citire greșită` = numărul nu este un total |
| `suma` | suma componentelor, când sunt enumerate toate | număr întreg; gol |
| `observatie` | la ce se referă totalul | text |

### `controale_text.csv`
Rânduri: 34. Un rând este o variantă a unui control descris în `protocol_controale_text.md` (Ipotezele IV–VI). Date calculate. Coloanele care nu privesc un control sunt goale.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `control` | controlul din protocol | `C1` = pragul de lungime; `C2` = toleranța comparației; `C3` = lista de persoane; `C4` = căutarea termenului |
| `varianta` | documentul și pragul, varianta comparației, lista sau textul examinat | text |
| `cuvinte` | la C1 și C2, câte cuvinte din volumul I integral al rechizitoriului din 2019 se află în pasaje comune; la C4, lungimea textului | număr întreg; gol |
| `pondere` | cuvintele comune, raportate la întregul rechizitoriu | text: procente, cu virgulă; gol |
| `pondere_I_VII` | aceeași pondere, în capitolele I–VII | text: procente, cu virgulă; gol |
| `pondere_rest` | aceeași pondere, în restul actului | text: procente, cu virgulă; gol |
| `senat` | la C3, ponderea inculpaților în mențiunile din Raportul Senatului | text: procente, cu virgulă; gol |
| `rechizitoriu_2019` | aceeași pondere, în volumul integral din 2019 | text: procente, cu virgulă; gol |
| `rechizitoriu_2022` | aceeași pondere, în rechizitoriul din 2022; pe ultimele două rânduri de la C3, procentul listelor în care ponderea este mai mare în ambele rechizitorii | text: procente, cu virgulă; gol |
| `gasite` | la C4, câte cuvinte încep cu „teror” | număr întreg; gol |
| `fara_spatii` | la C4, de câte ori apare „teror” în textul fără spații | număr întreg; gol |
| `apropiate` | la C4, cuvintele care diferă prin cel mult două litere de termenul căutat | text; gol |

### `clasificare_pasaje_senat_rechizitoriu.csv`
Rânduri: 91. Un rând este un pasaj din extrasul rechizitoriului din 2019 aflat și în Raportul Senatului. Pozițiile sunt calculate, iar categoria este codificată de un singur codificator (Ipoteza IV).

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `off2019_linii` | liniile din textul extrasului | text |
| `senat_parte_linii` | partea Raportului și liniile din textul ei; `part1:L234-L234` înseamnă Partea I, linia 234 | text |
| `cuvinte` | lungimea pasajului | număr întreg |
| `categorie` | natura textului | `proza_neatribuita` = text comun care nu este nici citat, nici document reprodus și pentru care rechizitoriul nu indică sursa; `document_tert` = document sau declarație a altcuiva, reprodusă în ambele; `citat_senat` = citat atribuit Senatului; `sinteza_parchet` = text provenit din sintezele Parchetelor Militare |
| `justificare` | motivul încadrării | text |

### `clasificare_pasaje_senat_rechizitoriu_2019_integral.csv`
Rânduri: 178. Aceleași informații, pentru volumul I integral al rechizitoriului din 2019.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `pagina_pdf` | pagina din PDF-ul rechizitoriului | număr întreg |
| `senat_parte_linii` | partea Raportului și liniile din textul ei | text |
| `cuvinte` | lungimea pasajului | număr întreg |
| `in_extrasul_2019` | pasajul se află și în extrasul public | `da` = în întregime; `partial` = în parte; `nu` = deloc |
| `cuvinte_in_2022` | câte dintre cuvintele pasajului se regăsesc în rechizitoriul din 2022 | număr întreg |
| `categorie` | natura textului | `proza_neatribuita` = text comun care nu este nici citat, nici document reprodus și pentru care rechizitoriul nu indică sursa; `document_tert` = document al altcuiva; `citat_senat` = citat atribuit Senatului; `sinteza_parchet` = text din sintezele Parchetelor Militare |
| `trimitere` | felul în care rechizitoriul indică sursa | `expresa` = sursa este numită la locul pasajului; `generala` = sursa este anunțată în altă parte, pentru o serie de pasaje; `document` = este indicat documentul reprodus; `fara` = nu este indicată |
| `justificare` | motivul încadrării | text |

### `clasificare_pasaje_senat_rechizitoriu_2022.csv`
Rânduri: 109. Aceleași informații, pentru rechizitoriul din 29 iulie 2022.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `pagina_pdf` | pagina din PDF-ul rechizitoriului | număr întreg |
| `off2022_linii` | liniile din textul extras din PDF | text |
| `senat_parte_linii` | partea Raportului și liniile din textul ei | text |
| `cuvinte` | lungimea pasajului | număr întreg |
| `in_extrasul_2019` | pasajul se află și în extrasul din 2019 | `da` = în întregime; `partial` = în parte; `nu` = deloc |
| `in_2019_integral` | pasajul se află și în volumul integral din 2019 | `da` = în întregime; `partial` = în parte, cod care nu apare în date; `nu` = deloc |
| `categorie` | natura textului | `proza_neatribuita` = text comun care nu este nici citat, nici document reprodus și pentru care rechizitoriul nu indică sursa; `document_tert` = document al altcuiva; `sinteza_parchet` = text din sintezele Parchetelor Militare |
| `justificare` | motivul încadrării | text |

### `pozitii_text_comun.csv`
Rânduri: 602. Un rând este locul unui pasaj comun într-un document. Date calculate, folosite, împreună cu cele din fișierul următor, la desenarea Figurii 22 (Ipoteza IV). Lungimea pasajului este diferența dintre `sfarsit` și `inceput`.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `document` | documentul în care se află pasajul | `Senat 1994` = Raportul Senatului; `Rechizitoriu 2019 extras` = extrasul public; `Rechizitoriu 2022` = rechizitoriul din 29 iulie 2022 |
| `cuvinte_document` | lungimea documentului, în cuvinte | număr întreg |
| `comun_cu` | celălalt document | `Senat 1994` = Raportul Senatului; `Rechizitoriu 2019 extras` = extrasul public; `SRI` = volumele Fondului SRI |
| `inceput` | câte cuvinte preced pasajul în document | număr întreg |
| `sfarsit` | poziția la care se încheie pasajul, numărată la fel | număr întreg |
| `categorie` | natura textului; este gol dacă pasajul nu a fost clasificat | `proza_neatribuita` = text comun care nu este nici citat, nici document reprodus și pentru care rechizitoriul nu indică sursa; `document_tert` = document al altcuiva; `citat_senat` = citat atribuit Senatului; `sinteza_parchet` = text din sintezele Parchetelor Militare; gol |

### `pozitii_text_comun_2019_integral.csv`
Rânduri: 1338. Aceleași informații, cu volumul integral din 2019 în locul extrasului.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `document` | documentul în care se află pasajul | `Senat 1994` = Raportul Senatului; `Rechizitoriu 2019 integral` = volumul I integral; `Rechizitoriu 2022` = rechizitoriul din 29 iulie 2022 |
| `cuvinte_document` | lungimea documentului, în cuvinte | număr întreg |
| `comun_cu` | celălalt document | `Senat 1994` = Raportul Senatului; `Rechizitoriu 2019 integral` = volumul I integral; `Rechizitoriu 2022` = rechizitoriul din 2022; `Sinteza 1990-1994` = *Sinteza* Parchetelor Militare pentru perioada 1990–1994, așa cum este citată în rechizitoriu (alt text decât cel din 1992, din fișierul următor) |
| `inceput` | câte cuvinte preced pasajul în document | număr întreg |
| `sfarsit` | poziția la care se încheie pasajul, numărată la fel | număr întreg |
| `categorie` | natura textului; este gol dacă pasajul nu a fost clasificat | `proza_neatribuita` = text comun care nu este nici citat, nici document reprodus și pentru care rechizitoriul nu indică sursa; `document_tert` = document al altcuiva; `citat_senat` = citat atribuit Senatului; `sinteza_parchet` = text din sintezele Parchetelor Militare; `citat` = citat din sinteza 1990–1994; gol |

### `pozitii_text_comun_sinteza1992.csv`
Rânduri: 65. Un rând este un pasaj comun sintezei Parchetelor Militare din 1992 și altui document. Date calculate. Un pasaj aflat în mai multe locuri apare pe mai multe rânduri.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `document` | celălalt document | `CAAT-1991` = sinteza Marelui Stat Major și a CAAT din 3 mai 1991; `OFF-2019-I` = rechizitoriul din 2019, volumul I; `OFF-2022` = rechizitoriul din 2022; `ORD-2015` = ordonanța de clasare din 2015; `SENAT-1994 opinii-separate` = Raportul Senatului, opiniile separate; `SENAT-1994 part8-extern` = Raportul Senatului, partea privind factorul extern |
| `pagina_1992` | pagina din sinteza din 1992 | număr întreg |
| `pozitie_document` | pagina sau linia din celălalt document | text |
| `cuvinte_text_1992` | lungimea pasajului | număr întreg |

### `mentiuni_actori_rapoarte.csv`
Rânduri: 26. Un rând este o persoană cu funcție publică. Mențiunile sunt numărate de un script; ultimele trei coloane sunt completate de autor (Ipoteza V).

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `actor` | numele persoanei | text |
| `senat_1994` | mențiunile din Raportul Senatului | număr întreg |
| `rechizitoriu_2019` | mențiunile din extrasul public al rechizitoriului din 2019 | număr întreg |
| `rechizitoriu_2019_integral` | mențiunile din volumul I integral | număr întreg |
| `din_care_in_citate_2019_integral` | câte dintre acestea se află în texte citate | număr întreg |
| `rechizitoriu_2022` | mențiunile din rechizitoriul din 2022 | număr întreg |
| `din_care_in_citate_2022` | câte dintre acestea se află în texte citate | număr întreg |
| `mascat_in_2019` | numele a fost ascuns în extrasul public din 2019, ceea ce reduce numărul mențiunilor | `da` = da; `nu` = nu |
| `inculpat` | persoana a fost trimisă în judecată prin rechizitorii | `da` = da; `nu` = nu |
| `absent_din_tismaneanu` | persoana nu este menționată în Raportul Tismăneanu (2006) | `da` = da; `nu` = nu |

## Controlul citatelor

### `citate_exceptii.csv`
Rânduri: 38. Un rând este un text dintre ghilimele care nu poate fi căutat ca atare în surse. Lista este folosită de `scripturi/audit_citate.py`.

| Coloana | Ce înseamnă | Valori |
|---|---|---|
| `text` | textul dintre ghilimele | text |
| `categorie` | motivul pentru care este exceptat | `titlu` = titlul unei lucrări; `nume de cauză` = numele unui proces; `termen` = cuvânt discutat ca atare; `formulare proprie` = expresie a autorului; `traducere` = text tradus din altă limbă; `literatură fără text local` = lucrare al cărei text nu este disponibil pentru comparație; `scanare fără text` = document scanat, fără text care să poată fi căutat |
| `document` | documentul controlat (lucrarea sau o pagină a site-ului) la care se limitează excepția; gol înseamnă că este valabilă în toate documentele controlate | text sau gol |
| `forma_in_sursa` | forma din original, pentru textele traduse | text sau gol |
| `sursa` | documentul din care provine textul | text sau gol |
| `motiv` | explicația încadrării | text |
