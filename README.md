# Ce se poate verifica prin calcul? Statistică, analiză de text și modele mari de limbaj aplicate documentelor oficiale despre decembrie 1989

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25481446.svg)](https://doi.org/10.5281/zenodo.25481446)

**Autor:** Bogdan Cioc  
**Working Paper v4.7 (decembrie 2026) · Decembrie 1989 · Open Data**, proiect independent de analiză de text și date.

- **Lucrarea (PDF, 145 de pagini):** [working-paper/atlas-decembrie-1989-working-paper-v3.pdf](working-paper/atlas-decembrie-1989-working-paper-v3.pdf) · [versiunea Markdown](working-paper/atlas-decembrie-1989-working-paper-v3.md)
- **Versiunea scurtă în engleză / Short English version:** [pagina](https://decembrie1989open.github.io/atlas-decembrie-1989/en/) · [PDF](working-paper/atlas-december-1989-short-en.pdf) · [Markdown](working-paper/atlas-december-1989-short-en.md). Prezintă metoda și trei aplicații; lucrarea în română este textul de referință.
- **Site interactiv:** [decembrie1989open.github.io/atlas-decembrie-1989](https://decembrie1989open.github.io/atlas-decembrie-1989/)
- **DOI (toate versiunile):** [10.5281/zenodo.25481446](https://doi.org/10.5281/zenodo.25481446)
- **Contact:** `decembrie1989.open@gmail.com`

Studiul examinează ce afirmații despre Revoluția din decembrie 1989 pot fi verificate prin calcul, pe baza documentelor oficiale, și care sunt limitele acestei verificări. Procedeele sunt statistica, calculul asupra textelor (comparația automată, numărarea mențiunilor, căutarea unui termen și recalcularea totalurilor) și modelele mari de limbaj (*Large Language Models*, LLM), folosite drept codificatori. Sunt verificate zece ipoteze despre violența din decembrie 1989 și despre documentele care o descriu, pe un corpus de 43 de surse, cu 1.400.902 cuvinte; fiecare ipoteză are un verdict.

**1. Metoda (capitolele 2–6 și 19).** Întrebările privind conținutul documentelor au primit răspunsuri reproductibile: totaluri, citate, pasaje comune. Testele statistice au pus în evidență regularități, fără a le stabili cauzele. La două rulări, modelul de limbaj a încadrat fragmentele identic în 87,3% din cazuri (kappa 0,782), iar informațiile adevărate sau false despre oraș și despre numărul morților nu i-au modificat sistematic răspunsurile. El a recunoscut însă orașul în 24,2% dintre răspunsuri (interval de 95%: 18,7–29,1%; protocolul cerea o limită superioară sub 15%), deși numele fuseseră eliminate, astfel încât codificarea nu poate fi numită oarbă, adică făcută fără cunoașterea cazului. Acordul cu codificatori umani nu a fost măsurat.

**5. Întinderea concluziilor.** Datele permit analiza condițiilor în care violența s-a amplificat, nu și identificarea autorilor tirurilor neelucidate. Rechizitoriul din 2022 atribuie violența inducerii în eroare a populației de către noua conducere; probele pe care le prezintă atestă panica și focul între unități proprii, dar nu permit alegerea între trei explicații: panica neprovocată, provocarea din partea unui număr redus de trăgători și alarmarea deliberată de către persoane care știau că alarmele erau false.

Rechizitoriul din 2019, sursa bilanțului pe județe, și cel din 29 iulie 2022, versiunea de referință a acuzării, sunt acte pe care nicio instanță nu le-a confirmat pe fond; cauza a fost restituită definitiv la parchet la 20 septembrie 2024. Toate persoanele acuzate beneficiază de prezumția de nevinovăție.

v4.7 revizuiește v4.6, fără modificarea datelor, a testelor statistice și a verdictelor. Titlul și rezumatul folosesc termenul *modele mari de limbaj* (*Large Language Models*, LLM). Criteriile după care au fost reținute ipotezele sunt prezentate într-un tabel, cu aplicarea lor la Ipoteza III și cu exemple de ipoteze nereținute. Programele și testele de regresie au fost rescrise pentru a fi citite mai ușor, iar rezultatele lor au rămas aceleași. Patru neconcordanțe dintre text și programe sunt corectate (Anexa D). Structura rămâne cea din v4.3: partea I prezintă metoda, iar partea a II-a, aplicația ei. Corespondența numerelor vechi cu cele noi se află în Anexa D. Erata enumeră cele 220 de corecturi: 30 introduse în v3.2, 28 în v3.3, 15 în v3.4, 2 în v3.6, 1 în v3.7, 69 în v3.8, 2 în v3.8.1, 25 în v4.0, 3 în v4.1, 2 în v4.2, 2 în v4.3, 6 în v4.4, 31 în v4.6 și 4 în v4.7; v4.5 nu conține corecturi. Cele din v4.3, v4.4, v4.6 și v4.7 se află în Anexa D, iar celelalte, împreună cu istoricul versiunilor, pe [site](https://decembrie1989open.github.io/atlas-decembrie-1989/anexe.html#anexa-d) și în [`erata-v3.2-v4.2.md`](working-paper/erata-v3.2-v4.2.md).

## Corpusul

| | Surse | Cuvinte |
|---|---:|---:|
| Texte incluse în [`texte/`](texte/) | 33 | 714.376 |
| Surse externe, indicate prin link | 10 | 686.526 |
| **Total analizat** | **43** | **1.400.902** |

Fondul SRI 11408, declasificat la 22 decembrie 2022, reprezintă 22,1% dintre cuvinte; restul de 77,9% provine din alte surse. Fișele din `ipoteze/` conțin 194 de ancore către surse, iar lucrarea și site-ul, 650 de texte între ghilimele, dintre care 492 sunt citate din surse; celelalte 158 sunt titluri, nume de cauze, termeni discutați și formulări proprii, precum și șase ocurențe pentru care nu există un text de comparație, toate declarate în [`date/citate_exceptii.csv`](date/citate_exceptii.csv). Ancorele și citatele sunt verificate automat. Verificarea stabilește numai că textul citat există în sursă, la locul indicat; interpretarea și contextul omis rămân în afara ei. Raportul Senatului este folosit după o republicare online neoficială (Ziariști Online), necolaționată cu originalul; proveniența fiecărui text este descrisă în [`texte/README.md`](texte/README.md).

Sursele complementare oficiale (volumul I integral al rechizitoriului din 2019, ordonanțele din 2010 și 2015, sinteza Parchetelor Militare din 1992, încheierea Înaltei Curți din 2024, stenograma refăcută a teleconferinței din 20 decembrie, tabelul de frontieră din 1991, recensământul din 1992, documente militare din 1990–1991, fragmente din *Sinteza Parchetelor Militare (1990–1994)* și scanări din dosarul penal) și cele neoficiale (cea mai folosită fiind cartea lui Romeo Bălan despre victimele de la Timișoara) sunt citate prin link. Ele nu fac parte din corpus și nu intră în numărul de cuvinte sau în testele principale. Volumul I integral al rechizitoriului din 2019 servește măsurătorilor Ipotezelor IV și V, sinteza din 1992, unei comparații textuale, iar recensământul, controlului suplimentar al Ipotezei I. Lista lor se află în [`date/ATRIBUIRE_SI_SURSE.md`](date/ATRIBUIRE_SI_SURSE.md).

## Metoda

| Întrebarea | Procedeul | Rezultatul | Capitol |
|---|---|---|:---:|
| Verificarea cifrelor și a citatelor din documentele oficiale fără cunoașterea adevărului faptelor | Recalcularea totalurilor, căutarea în text | Posibilă: au fost identificate totaluri eronate și un termen atribuit fără temei în textul disponibil | 14, 15 |
| Verificarea independenței a două documente care se confirmă reciproc | Comparația automată a textelor | Posibilă în parte: pasajele comune pot fi identificate și măsurate, dar izvorul comun este dovedit numai pentru pasajele din *Sinteza Parchetelor Militare (1990–1994)*, iar pentru rest direcția preluării rămâne incertă | 12 |
| Codificarea unui text de către un model de limbaj fără recunoașterea orașului descris | Experimentul E1 | Nerealizată în măsura cerută: Claude identifică corect orașul în 24,2% dintre răspunsuri, Gemini în 14,9%; la ambele, limita superioară a intervalului de 95% (29,1%, respectiv 21,7%) depășește pragul de 15% | 5 |
| Influența unei informații despre oraș sau despre numărul morților asupra răspunsurilor modelului | Experimentul E2 | Fără efect sistematic: diferențe medii de −0,015, respectiv 0,012, pe o scară de la −1 la +1; rezultat similar la Gemini (0,018 și −0,014) | 5 |
| Stabilitatea răspunsurilor modelului la o nouă rulare | Experimentul E3 | Răspunsuri identice în 87,3% din cazuri la Claude și în 88,8% la Gemini: kappa 0,782, respectiv 0,809; între cele două modele, 0,689; acordul cu codificatori umani nu este măsurat | 5 |
| Menținerea unei asocieri atunci când codificatorul nu cunoaște ipoteza și bilanțul | Testele T1 și T2 | La T2, asocierea se menține (p = 0,0001), dar condiția stabilită în prealabil nu este îndeplinită: ar fi suficient ca sursele să fi omis 16 întâlniri fără foc pentru ca ea să nu mai fie semnificativă, față de cel puțin 21, cât cerea regula. La T1, ea apare (ρ = −0,702), dar cititorii de control au recunoscut 15 dintre cele 16 orașe; dacă sunt folosite numai codurile celor care nu au recunoscut orașul, ea nu se mai observă (șase orașe) | 5, 9, 10 |
| Menținerea asocierii din T1 atunci când modelul primește fragmente scurte în locul textului întreg | Experimentul E4 | Neconcludent: au rămas opt orașe, la Gemini șapte, sub minimul de zece stabilit în prealabil | 5, 9 |

Pentru cele 40 de județe din provincie au fost folosite teste prin permutare (20.000 de repetări, `seed = 42`), iar valorile `p` ale celor șapte teste principale au fost ajustate prin procedura Holm–Bonferroni. Ipotezele au fost formulate după explorarea datelor pe care sunt testate, astfel încât valorile `p` nu au caracterul confirmator al unui test stabilit anterior analizei. Lucrarea a fost realizată cu ajutorul unor modele mari de limbaj, care au fost folosite și drept codificatori; rolul și limitele lor sunt descrise în capitolul 5 și pe [pagina de metodologie](https://decembrie1989open.github.io/atlas-decembrie-1989/metodologie.html#ai).

![Figura 3 — Etapele de lucru: corpus, ipoteze, protocol și codificare, verificare după tipul probei, verdict, control și evaluare](figuri/fig5_metodologie_pipeline.png)

[Ghidul](https://decembrie1989open.github.io/atlas-decembrie-1989/ghid.html) din capitolul 19 prezintă, printr-un studiu de caz pe etape, aplicarea procedeelor de către istorici, juriști și jurnaliști.

## Cele zece ipoteze

| Nr. | Ipoteza | Verdict | Capitol | Fișe |
|---|---|---|:---:|---|
| **I** | În datele pe județe, decesele de după 22 decembrie sunt asociate cu prezența garnizoanelor majore; între județele cu garnizoane nu apare o corelație cu efectivele Securității județene | Asociere robustă în date, pe baza unei liste de garnizoane stabilite de autor; nu este confirmată pe date independente și nu arată cauza | 8 | [HIP-018](ipoteze/HIP-018-cele-doua-revolutii-decuplate-16-21-vs-22-27dec.md), [HIP-016](ipoteze/HIP-016-paradoxul-moldovei-frontiera-urss-si-nodurile-militare.md), [HIP-024](ipoteze/HIP-024-revolta-invizibila-ardere-arhive-contraspionaj-vol10-12-13.md) |
| **II** | Diferențele dintre bilanțurile unor orașe vecine, după 22 decembrie, se explică parțial prin patru condiții locale: comanda unică, absența civililor înarmați, evidența cadrelor Securității și verificarea reciprocă între unități | Exploratorie; o parte dintre orașe au fost recunoscute de codificatori, iar cazul Turda rămâne parțial neexplicat | 9, 11 | [HIP-019](ipoteze/HIP-019-anatomia-pacii-perechi-oglinda-4-comutatoare.md) |
| **III** | Absența legăturilor dintre unități și alarmele neverificate au transformat incidente izolate în confruntări armate | Mecanism plauzibil, descris de documente; originea semnalelor radar nestabilită | 10, 11 | [HIP-017](ipoteze/HIP-017-orbirea-comunicationala-23dec-si-motorul-bistratificat.md), [HIP-007](ipoteze/HIP-007-diversiunea-radioelectronica-si-comunicatiile.md) |
| **IV** | Raportul Senatului și rechizitoriile au pasaje comune, concentrate în prezentarea contextului și a evenimentelor de până în seara zilei de 22 decembrie, provenite unele din altele sau dintr-un izvor comun; în aceste pasaje, ele nu se confirmă independent | Susținută; izvor comun dovedit pentru unele pasaje, direcția incertă pentru rest | 12 | [HIP-027](ipoteze/HIP-027-arborele-copierii-ascunse-text-reuse.md) |
| **V** | Rechizitoriile concentrează mențiunile nominale asupra inculpaților | Susținută | 13 | [HIP-022](ipoteze/HIP-022-asimetria-memoriei-judiciare-si-sri-vol8.md) |
| **VI** | Termenul „terorist”, atribuit de rechizitorii teleconferinței din 20 decembrie, nu apare în stenograma publicată | Susținută pe textul disponibil, o stenogramă refăcută; condiționată de vol. XII | 14 | [HIP-003](ipoteze/HIP-003-teroristi-si-inversiunea-20dec.md) |
| **VII** | Bilanțurile oficiale conțin neconcordanțe care pot fi găsite prin recalculare și prin compararea documentelor | Susținută; cel puțin cinci neconcordanțe, pe care oricine le poate verifica | 15 | [HIP-011](ipoteze/HIP-011-audit-statistic-si-saltul-victimelor.md) |
| **VIII** | Documentele din corpus nu conțin o decizie prealabilă de intervenție sovietică | Susținută în limitele corpusului | 16 | [HIP-012](ipoteze/HIP-012-mitul-malta-panama-doctrina-brejnev.md), [HIP-010](ipoteze/HIP-010-interventia-sovietica-si-contradictia-t0.md), [HIP-005](ipoteze/HIP-005-anatomia-cifrelor-turisti-sovietici.md) |
| **IX** | Documentele datează primele focuri din 13 orașe la ore diferite și, cu o singură excepție, după apusul soarelui | Descriptivă; testul inferențial retras | 17 | [HIP-028](ipoteze/HIP-028-asincronia-declansarii-focului-si-comutatorul-intunericului.md) |
| **X** | Documentele militare cunoscute și actele de anchetă descriu consumul de muniție ca urmare a unui foc în mare măsură necontrolat | Susținută ca descriere a documentelor; nu dovedește absența atacatorilor | 18 | [HIP-029](ipoteze/HIP-029-semnatura-balistica-12-6-milioane-cartuse-si-zero-teroristi.md) |

Cele 480 de decese din București și Ilfov sunt obiectul unui studiu de caz pentru Ipotezele II și III (capitolul 11, [HIP-020](ipoteze/HIP-020-anatomia-bucurestiului-480-morti.md)). Primele trei ipoteze formează modelul explicativ propus, care distinge două niveluri: incidentele inițiale și amplificarea lor (capitolul 10). Ipoteza IV condiționează valoarea probatorie a surselor pentru toate celelalte ipoteze. Scara verdictelor este definită în capitolul 1.

## Aplicația. Violența după 22 decembrie

### Ipoteza I. Asocierea statistică dintre decese și garnizoane și sursele ei de eroare ([HIP-018](ipoteze/HIP-018-cele-doua-revolutii-decuplate-16-21-vs-22-27dec.md), [HIP-016](ipoteze/HIP-016-paradoxul-moldovei-frontiera-urss-si-nodurile-militare.md), [HIP-024](ipoteze/HIP-024-revolta-invizibila-ardere-arhive-contraspionaj-vol10-12-13.md))

În cele 18 județe cu garnizoane majore s-au înregistrat 347 dintre cele 373 de decese din provincie (93,0%) de după 22 decembrie, asociere care rămâne semnificativă după corecția Holm–Bonferroni (`p = 0,0007`). Prezența unei garnizoane nu este însă o condiție suficientă: în patru dintre aceste județe a fost înregistrat cel mult un deces. Între Faza 1 (16–21 decembrie) și Faza 2 (22–27 decembrie), numărul morților pe județe este slab corelat (`r = 0,141`), pe când ordinea județelor rămâne moderat corelată (`ρ = 0,443`); între cele 18 județe cu garnizoane majore, corelația de rang coboară la `0,194` și nu mai este semnificativă (`p = 0,44`). În interiorul aceluiași grup nu se mai observă corelația cu numărul cadrelor de Securitate (`ρ = −0,068`), deși, cu 18 cazuri, un efect moderat nu poate fi exclus. Efectivele județene ale Securității cuprind numai cadrele teritoriale, fără Trupele de Securitate, USLA și Direcția a V-a, astfel încât teza implicării instituției nu poate fi testată prin ele. Controlul prin populația urbană reduce corelația dintre garnizoane și decese de la `0,674` la `0,587`, fără să o elimine. Asocierea dintre distrugerea arhivelor Securității, raportată de opt județe, și numărul morților nu a putut fi stabilită (`p_rank = 0,5672`); variabila reunește distrugeri de documente de natură și amploare diferite.

![Figura 18 — Morții de după 22 decembrie pe județe și testul efectivelor județene ale Securității (HIP-016); geometria județelor: Runfola et al. 2020](figuri/fig1_harta_romania_hip016.png)

![Figura 40 — Morții din Faza 1 și din Faza 2 în cele 40 de județe din provincie (HIP-018)](figuri/fig3_doua_revolutii_decuplate_hip018.png)

### Ipoteza II. Codificarea pe text mascat și controalele ei: condițiile locale din orașele vecine ([HIP-019](ipoteze/HIP-019-anatomia-pacii-perechi-oglinda-4-comutatoare.md))

Trei codificatori, modele de limbaj care nu au primit ipoteza și bilanțurile, au încadrat condițiile din 16 orașe pe texte mascate. În cele 12 orașe care au putut fi analizate, condițiile mai bine îndeplinite sunt asociate cu mai puțini morți (`ρ = −0,702`), dar în 24 dintre cele 54 de codificări (cele 16 orașe, la care se adaugă Galațiul și Prahova) codificatorul cunoștea sau presupunea bilanțul, iar dacă se păstrează numai codurile celor care nu au recunoscut orașul, rămân șase orașe și relația nu se mai observă.

Brăila și Galați, Brașov și Prahova, Turda și Cluj-Napoca au cunoscut evoluții foarte diferite după 22 decembrie. Niciunul dintre cele trei cazuri cu bilanț redus nu are toate cele patru condiții documentate. Nicio condiție nu diferă clar în toate cele trei perechi: verificarea reciprocă și evidența cadrelor Securității diferă numai în primele două, iar pentru Turda lipsa verificării este afirmată numai de parchetele militare, a căror apreciere nu este independentă de rezultat. Comanda unică este consemnată numai la Cluj-Napoca, iar la Galați și în Prahova este îndeplinită parțial. Pentru înarmarea civililor, diferențele sunt mai puțin documentate: la Galați, sursa nu spune dacă existau arme la civili, iar în Prahova și la Cluj-Napoca sunt semnalați civili înarmați. Distribuirea armelor, singura dintre cele patru condiții pentru care există date despre toate județele, se asociază cu un număr mai mare de morți la nivelul provinciei (`p_rank = 0,0016`), dar nu și în interiorul grupului de județe cu garnizoane majore (`p_rank = 0,0833`). Rechizitoriul din 2022 atribuie focul din seara de 23 decembrie de la Brăila unei trageri involuntare, iar pe cel de la Brașov unui civil înarmat. Temeiul fiecărei codificări este indicat în Anexa A.2. Orașele au fost alese după cunoașterea bilanțului, iar la Turda armata și parchetele militare dau explicații opuse deceselor.

![Figura 19 — Trei perechi de orașe și cele patru condiții locale C1–C4 (HIP-019)](figuri/fig4_anatomia_pacii_perechi_oglinda_hip019.png)

### Ipoteza III. Verificarea reciprocă și deschiderea focului: analiza tuturor întâlnirilor consemnate ([HIP-017](ipoteze/HIP-017-orbirea-comunicationala-23dec-si-motorul-bistratificat.md), [HIP-007](ipoteze/HIP-007-diversiunea-radioelectronica-si-comunicatiile.md))

Testul pornește de la toate cele 102 întâlniri dintre forțe proprii găsite în documente, nu numai de la incidente. Dintre cele 42 care pot fi încadrate, focul este consemnat în 17 din 21 când verificarea nu era posibilă și în 4 din 21 când era. Ar fi însă suficient ca sursele să fi omis 16 întâlniri fără foc în care verificarea nu era posibilă pentru ca asocierea să nu mai fie semnificativă.

Întreruperea legăturilor telefonice, începută la 22 decembrie pentru rețelele Securității și ale Ministerului de Interne și extinsă la 23 decembrie la legăturile guvernamentale cu județele, a putut îngreuna verificarea alarmelor, dar nicio sursă nu o leagă de un incident din noaptea de 22 spre 23 decembrie; pentru București și Brașov, sursele descriu legături care nu fuseseră organizate. În paralel, Raportul Senatului consemnează fenomene radar care nu par explicabile în întregime prin sistemul `Almaz-2 / Vozduh`, invocat în rechizitorii, între care bruiajul radiolocatoarelor de la bordul avioanelor, care are numai explicații parțiale. Rechizitoriul din 2022 atribuie simulările unor forțe ale MApN, fără o expertiză tehnică. Contribuția semnalelor radar la luptele de la sol este documentată, indirect, într-un singur caz: elicoptere trimise de la Tuzla să verifice ținte neconfirmate au fost lovite de apărarea aeroportului Kogălniceanu. Pentru luptele dintre unități terestre, ea nu este dovedită. În județul Arad, forțe ale aceleiași părți s-au întâlnit de trei ori în situații în care se puteau confunda reciproc cu adversarul; în două cazuri focul a fost evitat, iar în al treilea a fost ucis un căpitan de miliție. Modelul propus separă incidentele inițiale de amplificarea lor prin lipsa legăturilor dintre unități.

![Figura 20 — Modelul propus: comunicații întrerupte, alarme și incidente locale (HIP-017 + HIP-007)](figuri/fig2_graf_motor_bistratificat_hip017.png)

### București. Analiza deceselor cu autor neidentificat: studiu de caz pentru Ipotezele II și III ([HIP-020](ipoteze/HIP-020-anatomia-bucurestiului-480-morti.md))

Cele 480 de decese din București și Ilfov reprezintă 56,3% din totalul morților de după 22 decembrie. Incidentele cel mai bine documentate au o structură comună: o coloană chemată în ajutor ajunge în fața unor apărători care nu au fost anunțați și care așteaptă un atac. Cele șase incidente dintre unități proprii cu bilanț separat însumează cel puțin 74 de morți (15,4%). La Otopeni, coloana fusese recunoscută la intersecția cu DN 1, dar recunoașterea nu a ajuns la apărători, și au murit 48 de persoane; la Boteni, în seara aceleiași zile, comandantul bazei a primit el însuși o coloană asemănătoare, fără victime. Cele două cazuri nu sunt independente. Ordonanța din 2010, infirmată ulterior, permite localizarea a circa 85% dintre cele 409 decese din Capitală; în cele mai multe cazuri, împrejurările și autorul rămân necunoscute. În ordonanța din 2015, infirmată în anul următor, ponderea focului propriu în decesele din București poate avea orice valoare între 5,0% și 86,5%; din acest document nu rezultă nici că cele mai multe decese provin din foc propriu, nici contrariul.

![Figura 21 — București și Ilfov: dispunerea trupelor, incidentele majore și răniții de la Televiziune (HIP-020)](figuri/fig9_anatomia_bucurestiului_480_hip020.png)

## Aplicația. Documentele oficiale, verificate prin calcul

### Ipoteza IV. Textul comun și mărturia unică: Raportul Senatului și rechizitoriile ([HIP-027](ipoteze/HIP-027-arborele-copierii-ascunse-text-reuse.md))

Raportul Senatului (1994) și rechizitoriul din 2019 au în comun 178 de fragmente, cu 5.836 de cuvinte (3,6% din volumul integral; 10,3% din capitolele despre context și despre evenimentele de până în seara zilei de 22 decembrie și 1,3% din rest), și prezintă orașele din provincie cu aceleași patru abateri de la ordinea alfabetică. Dintre aceste cuvinte, 1.309 sunt proză neatribuită, adică nici citate, nici documente reproduse ([clasificarea fiecărui fragment](date/clasificare_pasaje_senat_rechizitoriu_2019_integral.csv)). Al doilea document reia pasaje din primul sau ambele derivă dintr-un text comun; în pasajele comune, concordanța lor are valoarea unei singure mărturii. Rechizitoriul din 2022 nu mai citează Raportul, exclus din probe în 2020, dar păstrează 1.185 dintre cele 1.309 cuvinte. *Sinteza Parchetelor Militare (1990–1994)*, din care rechizitoriul din 2019 reproduce extrase de 9.605 cuvinte, este un izvor comun dovedit pentru unele pasaje; pentru rest, direcția preluării rămâne incertă.

![Figura 22 — Textele comune dintre SRI, Senat și Parchet și poziția separată a Raportului Tismăneanu (HIP-027)](figuri/fig10_arbore_copiere_hip027.png)

### Ipoteza V. Numărarea numelor și efectul mascării: persoanele din rechizitorii ([HIP-022](ipoteze/HIP-022-asimetria-memoriei-judiciare-si-sri-vol8.md))

Ponderea celor trei inculpați în mențiunile actorilor-cheie crește de la 12,3% în Raportul Senatului la 33,1% în rechizitoriul din 2019 și la 45,3% în cel din 2022. Explicația principală este procedurală: persoanele decedate și cele deja judecate nu mai pot fi trimise în judecată. Corelația dintre ierarhiile actorilor din Raportul Senatului și din rechizitorii este moderată (`ρ = +0,399` în 2019 și `+0,435` în 2022); valoarea foarte slabă publicată inițial era un efect al extrasului anonimizat. Raportul Tismăneanu, consacrat dictaturii, nu menționează 16 dintre cei 26 de actori-cheie.

![Figura 23 — Mențiunile actorilor-cheie în Raportul Senatului, în rechizitorii și în Raportul Tismăneanu (HIP-022)](figuri/fig11_selectie_biologica_hip022.png)

### Ipoteza VI. Căutarea unui termen și limitele absenței: „terorist” în teleconferința din 20 decembrie ([HIP-003](ipoteze/HIP-003-teroristi-si-inversiunea-20dec.md))

Ambele rechizitorii afirmă că Nicolae Ceaușescu i-a numit „teroriști” pe manifestanți în teleconferința din 20 decembrie. Textul publicat al teleconferinței nu conține cuvântul, iar alte documente îl atestă mai devreme în vocabularul armatei și al Securității, cel mai vechi fiind un plan de aplicație din 30 august 1989. Verificarea se întemeiază pe o singură stenogramă, refăcută la 4 ianuarie 1990 și publicată pe Wikisource și în *Revista 22*, și rămâne condiționată de colaționarea cu volumul XII al dosarului sau cu înregistrarea.

![Figura 24 — Vocabularul teleconferinței și al cuvântării televizate din 20 decembrie și atestările anterioare ale termenului „terorist” (HIP-003)](figuri/fig8_audit_nlp_terorist_20dec_v2.png)

### Ipoteza VII. Recalcularea totalurilor: bilanțurile oficiale ale victimelor ([HIP-011](ipoteze/HIP-011-audit-statistic-si-saltul-victimelor.md), [HIP-013](ipoteze/HIP-013-audit-cedo-blocaj-judiciar-si-brasov.md))

Mai multe bilanțuri oficiale conțin totaluri care nu corespund sumei componentelor sau cifre atribuite eronat altei categorii ori altei arii teritoriale: rechizitoriul din 2019 înscrie numărul celor reținuți (890) în locul numărului răniților (831), deși totalul de 2.988 este exact, iar Raportul Senatului plasează totalul național de 1.104 morți în capitolul despre București. Același rechizitoriu indică, pentru morții de după 22 decembrie, atât 853, cât și 862. Un program a recalculat cele 28 de totaluri scrise lângă toate componentele lor: opt nu corespund sumei componentelor, dintre care trei nu fuseseră observate la lectură. Șase hotărâri CEDO descriu contextul în care au fost produse aceste cifre: anchete închise în anii 1990 fără o evidență completă a victimelor și reluate ulterior, conduse, cel puțin până în 2004, de procurori militari fără independență ierarhică față de instituția cercetată. Efectul acestei deficiențe asupra soluțiilor nu este dovedit. Rechizitoriul din 2022 reține 1.010 morți, dintre care 857 după 22 decembrie, fără să explice diferența față de cei 1.006 din 2019.

![Figura 25 — Bilanțurile oficiale, erorile de adunare și soluțiile din cinci anchete examinate de CEDO (HIP-011 + HIP-013)](figuri/fig7_audit_matematic_si_cedo_v2.png)

## Aplicația. Explicațiile concurente și limitele calculului

### Ipoteza VIII. Proba necesară și proba identificată: intervenția sovietică ([HIP-012](ipoteze/HIP-012-mitul-malta-panama-doctrina-brejnev.md), [HIP-010](ipoteze/HIP-010-interventia-sovietica-si-contradictia-t0.md), [HIP-005](ipoteze/HIP-005-anatomia-cifrelor-turisti-sovietici.md))

Documentele consultate nu conțin o decizie prealabilă de intervenție sovietică. Ele documentează creșterea intrărilor de cetățeni sovietici, de la 30.879 în decembrie 1988 la 67.530 în decembrie 1989, și un demers exploratoriu pe linie militară, pornit de la București, a cărui inițiativă politică este contestată. Verdictul privește starea probelor: activitatea serviciilor sovietice de informații nu poate fi evaluată pe baza corpusului. În stenograma de la Malta, România apare o singură dată; absența altor mențiuni are o valoare probatorie redusă, deoarece și ceilalți aliați ai Uniunii Sovietice apar rar: Polonia și Republica Democrată Germană de câte două ori, Cehoslovacia o dată, iar Ungaria și Bulgaria niciodată.

![Figura 26 — Pista sovietică: patru verificări în documente (HIP-012 + HIP-010 + HIP-005)](figuri/fig6_audit_pista_sovietica_v2.png)

### Ipoteza IX. Cronologia primelor focuri: un test retras ([HIP-028](ipoteze/HIP-028-asincronia-declansarii-focului-si-comutatorul-intunericului.md))

În 12 dintre cele 13 orașe cu debut datat, primul foc este consemnat după apus. Intervalul dintre debutul de la Sibiu și cel de la Brăila este de circa 29 de ore, iar până la cel de la Caransebeș au trecut peste două zile. Decalajele contrazic o declanșare la aceeași oră în toate orașele, dar nu exclud o coordonare pe etape. Testul inferențial publicat anterior a fost retras; refăcut pentru cele 16 combinații dintre patru moduri de a număra orașele și patru intervale în care putea să înceapă focul, el este semnificativ în 10 dintre ele, iar sursele nu permit stabilirea combinației corecte.

![Figura 27 — Ora primului foc terestru în orașele cu debut documentat (HIP-028)](figuri/fig12_asincronie_intuneric_hip028.png)

### Ipoteza X. Consumul de muniție și focul necontrolat: un raport orientativ și limitele lui ([HIP-029](ipoteze/HIP-029-semnatura-balistica-12-6-milioane-cartuse-si-zero-teroristi.md))

Rechizitoriul din 2022 atribuie forțelor MApN circa 12,6 milioane de cartușe trase între 22 și 30 decembrie, adică 14.702 raportat la fiecare dintre cele 857 de decese din același interval. La Otopeni, din registrul unui singur regiment rezultă 9.961 de cartușe la un deces. Cifra atestă un volum de foc foarte mare; lipsa de control rezultă din documentele care descriu modul de conducere a focului, între care registrul aceluiași regiment și ordinul Marelui Stat Major din 23 decembrie, redat de Raportul Senatului, privind „limitarea consumului exagerat de muniţie”. O forță adversă numeroasă este puțin plauzibilă, deoarece documentele nu confirmă morți, prizonieri și armament capturat în proporții corespunzătoare; consumul singur nu permite distincția dintre focul dezorganizat și riposta la o provocare limitată. În privința simulatoarelor de foc, a căror existență rechizitoriile o consideră nedovedită, Raportul Senatului afirmă că unele au fost capturate. Cele șase expertize cunoscute din 1990–1991 nu leagă niciun proiectil „atipic” de o victimă. *Opiniile separate* consemnează însă uciderea a doi necunoscuți într-un apartament din Piața Iancului, identificat ca loc din care se trăgea; relatarea rămâne neverificată.

![Figura 28 — Muniția raportată la numărul morților, pe locuri documentate (HIP-029)](figuri/fig13_semnatura_balistica_hip029.png)

## Anexe

- **Anexa A — Datele, regulile și testele** (A.1–A.9): testele complete pe județe, regula codificării C1–C4, codificarea și localizarea deceselor din București, relațiile textuale, explicația procedurală a mențiunilor din rechizitorii, atestările termenului „terorist”, neconcordanțele numerice, debutul focului în 14 orașe, dintre care unul rămâne nedatat și codificarea deceselor de la Timișoara.
- **Anexa B — Abrevieri și notații**
- **Anexa C — Lista celor 43 de surse** și sursele complementare
- **Anexa D — Erată**: corespondența numerelor vechi cu cele noi, corecturile din v4.3, v4.4, v4.6 și v4.7, reformulările din v4.3, titlurile reformulate în v4.6 și un rezumat al versiunilor anterioare
- **Anexa E — Dosar documentar** (E.1–E.13): materialul istoric strâns în timpul studiului, cu versiunile contradictorii și contraprobele; metoda și rezultatele statistice sau textuale pot fi evaluate fără el
- **Anexa F — Ipotezele de lucru care nu au fost reținute**: conținutul fiecăreia, elementele păstrate în lucrare și motivul abandonării
- **Anexa G — Persoanele cu funcții de conducere numite în lucrare**: funcția din decembrie 1989, situația judiciară și locul în lucrare
- **Anexa H — Bibliografie**: izvoarele și lucrările citate

Abrevierile, sursele, erata, ipotezele nereținute, persoanele și bibliografia sunt disponibile și pe [site](https://decembrie1989open.github.io/atlas-decembrie-1989/anexe.html).

## Reproducerea calculelor

```bash
# Testele pe județe, analiza dintre garnizoane, corecția Holm–Bonferroni și testele de sensibilitate
python3 scripturi/analyze_macro_hypotheses.py

# Textele comune, numărătorile de cuvinte, adunările și muniția
python3 scripturi/analyze_pillar2_pillar3.py

# Exemplele de calcul din secțiunea de metodologie
python3 scripturi/exemple_metodologie.py

# Testele T1–T3 și experimentele E1–E4
python3 scripturi/teste_v4.py date/teste_v4
python3 scripturi/experimente_v4.py
python3 scripturi/extrage_fragmente.py

# Citatele din fișele de ipoteză și din extrase
python3 scripturi/audit_corpus.py

# Citatele din lucrare și de pe site
python3 scripturi/audit_citate.py

# Testele de regresie (--fara-externe, dacă sursele externe nu au fost descărcate; --fara-lista-nume, deoarece lista numelor protejate nu este publică)
python3 teste/ruleaza.py --fara-externe --fara-lista-nume

# Planșele (necesită Pillow și fonturile Noto Serif, Noto Serif Display, Liberation Sans și DejaVu Sans Mono, la căile scrise în scripturi)
python3 scripturi/generate_macro_figures.py
python3 scripturi/generate_pillar3_figures.py
```

Scriptul `analyze_pillar2_pillar3.py` recalculează și totalurile pe categorii din fișierele `date/clasificare_pasaje_senat_rechizitoriu*.csv` (extrasul din 2019, volumul integral din 2019 și volumul din 2022). Refacerea rezultatelor care folosesc surse externe necesită descărcarea prealabilă a acestora în directorul `texte_externe/`; în lipsa lor, cele două audituri verifică numai citatele din textele incluse și indică numărul celor necontrolate. Pașii necesari sunt descriși în [`texte/README.md`](texte/README.md).

## Structura repository-ului

| Director / fișier | Conținut |
|---|---|
| `index.html` | Acasă: sinteza, cele zece ipoteze, întrebările metodei, paginile site-ului, citarea (capitolul 1) |
| `concluzii.html` | Întrebarea și sursele, literatura și explicațiile concurente, concluziile și limitele (capitolele 1, 7 și 20) |
| `pilon1.html` | Ipotezele I–III: garnizoane, orașe vecine, întâlniri între forțe proprii (capitolele 8–10) |
| `bucuresti.html` | Studiul de caz București și Ilfov (capitolul 11) |
| `pilon2.html` | Ipotezele IV–VII: textul comun, mențiunile nominale, termenul „terorist” și bilanțurile (capitolele 12–15) |
| `pilon3.html` | Ipotezele VIII–X: intervenția sovietică, cronologia primelor focuri și muniția (capitolele 16–18) |
| `actori.html` | Actorii: funcțiile, afilierile atribuite și conflictele, la patru momente, cu sursa fiecăreia și, unde a fost găsită, cu contraproba; fotografiile se află în `img-actori/` |
| `metodologie.html` | Metoda (capitolele 2–6) și tabelul interactiv al celor 42 de unități teritoriale |
| `ghid.html` | Ghidul pentru istorici, juriști și jurnaliști (capitolul 19) |
| `anexe.html` | Lista secțiunilor din Anexele A și E, abrevieri, surse, erată, ipotezele de lucru care nu au fost reținute (Anexa F), persoanele cu funcții de conducere (Anexa G) și bibliografia (Anexa H) |
| `assets/` | Stilurile și scripturile comune ale site-ului |
| `working-paper/` | Lucrarea v4.7 și versiunea ei scurtă în engleză, în Markdown și PDF |
| `en/` | Pagina versiunii engleze |
| `texte/` | Cele 33 de texte incluse și descrierea regimului lor juridic |
| `figuri/` | Cele 15 planșe, dintre care 14 ca imagini (PNG, 300 DPI), și, în `figuri/scheme/`, imaginile planșei conducerii (`e3`) și ale celor 27 de figuri explicative (`m1`–`m16`, `g1`–`g8`, `c1`–`c3`), care pe site și în PDF sunt redate ca text (HTML), nu ca imagini; `figuri/scheme-en/` cuprinde cele opt figuri ale versiunii engleze |
| `ipoteze/` | Cele 18 fișe de lucru, fiecare cu ipoteza de care ține, verdictul și ancorele către surse |
| `date/` | 29 dintre cele 31 de tabele cu date (celelalte două sunt în `texte_mascate/`), descrise în capitolul 3: datele pe județe și pe obiectivele din București, populația urbană din 1992, decesele de la Timișoara după 22 decembrie, totalurile din ordonanța din 2015, clasificarea pasajelor comune Raportului Senatului și rechizitoriilor, mențiunile actorilor, titularii funcțiilor centrale în 21–31 decembrie, lista textelor între ghilimele care nu sunt citate din surse, codurile și răspunsurile din testele T1–T3 și din experimentele E1–E4, cu protocoalele lor, geometria hărții, atribuirea surselor. `DICTIONAR.md` explică fiecare coloană și fiecare cod |
| `texte_mascate/` | Textele mascate folosite la codificare, în care numele sunt înlocuite prin etichete: 18 pachete și cele 229 de fragmente ale experimentelor E1–E4 |
| `scripturi/` | Scripturile de analiză și audit și cele care generează planșele, figurile explicative și textul site-ului |
| `teste/` | Testele de regresie, rezultatele de referință și lista afirmațiilor retrase |
| `extractii/` | Extrase literale din surse |
| `LICENSE` | Licențele, pe categorii de materiale |
| `CITATION.cff` | Citarea recomandată, în formatul citit de GitHub |
| `CONTRIBUTING.md` | Cum se semnalează o eroare și cum se propune o modificare |

Numele fișierelor `pilon1.html`–`pilon3.html` au fost păstrate din versiunile anterioare, pentru ca linkurile existente să rămână valabile.

## Licență

- **Text, date, planșe și figuri explicative:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ro).
- **Cod și teste:** MIT.
- **Textele-sursă din `texte/`** nu sunt acoperite de aceste licențe, regimul fiecăruia fiind descris în [`texte/README.md`](texte/README.md) și în [`LICENSE`](LICENSE).
- **Fotografiile din `img-actori/`** au regimul juridic indicat în creditul fiecăreia, în `actori.html`. O parte aparțin titularilor lor și nu intră sub CC BY 4.0. Cele cu drepturi rezervate se află pe site și în repository, dar lipsesc din arhivele versiunilor (Zenodo, GitHub Releases), care nu mai pot fi modificate.
