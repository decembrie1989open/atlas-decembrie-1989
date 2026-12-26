# Decembrie 1989 în sursele oficiale: auditul documentelor și geografia violenței după 22 decembrie

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25481446.svg)](https://doi.org/10.5281/zenodo.25481446)

**Working Paper v3.7 (decembrie 2026) · Decembrie 1989 · Open Data**, proiect independent de analiză de text și date.

- **Lucrarea (PDF, 62 de pagini):** [working-paper/atlas-decembrie-1989-working-paper-v3.pdf](working-paper/atlas-decembrie-1989-working-paper-v3.pdf) · [versiunea Markdown](working-paper/atlas-decembrie-1989-working-paper-v3.md)
- **Site interactiv:** [decembrie1989open.github.io/atlas-decembrie-1989](https://decembrie1989open.github.io/atlas-decembrie-1989/)
- **DOI (toate versiunile):** [10.5281/zenodo.25481446](https://doi.org/10.5281/zenodo.25481446)
- **Contact:** `decembrie1989.open@gmail.com`

Între 22 și 27 decembrie 1989, după plecarea lui Nicolae Ceaușescu, și-au pierdut viața 853 de persoane, de peste cinci ori mai multe decât în perioada anterioară, începută la 16 decembrie. Studiul analizează condițiile în care orașe comparabile au înregistrat, în acest interval, bilanțuri foarte diferite și măsura în care documentele oficiale ce descriu aceste condiții se confirmă independent. Rezultatele sunt prezentate sub forma a unsprezece ipoteze, fiecare însoțită de un verdict.

Datele permit analiza condițiilor în care violența s-a amplificat, nu și identificarea autorilor tirurilor neelucidate. Rechizitoriul din 2019, sursa bilanțului pe județe, și cel din 29 iulie 2022, versiunea de referință a acuzării, sunt acte pe care nicio instanță nu le-a confirmat pe fond; cauza a fost restituită definitiv la parchet la 20 septembrie 2024. Toate persoanele acuzate beneficiază de prezumția de nevinovăție.

Versiunea 3.7 revizuiește integral formularea textului, fără modificarea datelor, a testelor statistice sau a verdictelor, și corectează o precizare privind încheierea Înaltei Curți (Anexa D).

Versiunea 3.6 explică sistemul de citare, prezintă bibliografia după normele Academiei Române și corectează datarea și încadrarea unei surse britanice (Anexa D); separă Ipoteza V în V.a și V.b și mută testul privind arhivele de la Ipoteza XI la Ipoteza II. Versiunea 3.5 prezintă Bucureștiul ca studiu de caz numai pentru Ipotezele I și III; proba privind consumul de muniție de la Otopeni este analizată la Ipoteza X (capitolul 13). Versiunea 3.4 raportează textele comune la lungimea fiecărui document, reformulează Ipoteza VII, reface Figura 8 și corectează erori de citare și de atribuire (Anexa D). Versiunea 3.3 reorganizează lucrarea în jurul a unsprezece ipoteze, include rechizitoriul din 2022 și folosește surse complementare, între care ordonanța parchetului militar din 2010 și încheierea Înaltei Curți din 2024. De asemenea, readuce dovezi și argumente eliminate în v3.2, reverificate în surse, și corectează erori, între care bilanțul incidentului din noaptea de 26 spre 27 decembrie de la Brăila: cinci militari și doi civili. Anexa D enumeră cele 30 de corecturi introduse în v3.2 și cele 28 introduse în v3.3 și cele 15 din v3.4. Setul de date județean nu s-a modificat; dintre testele pe județe s-a corectat numai valoarea privind recodificarea Sibiului.

## Corpusul

| | Surse | Cuvinte |
|---|---:|---:|
| Texte incluse în [`texte/`](texte/) | 33 | 714.376 |
| Surse externe, indicate prin link | 10 | 686.526 |
| **Total analizat** | **43** | **1.400.902** |

77,9% dintre cuvinte provin din afara Fondului SRI 11408. Fișele din `ipoteze/` conțin 186 de ancore către surse, dintre care 178 sunt verificate automat, iar 8 trimit la arhive externe. Verificarea stabilește numai că textul citat există în sursă; interpretarea și contextul omis rămân în afara ei.

Sursele complementare (ordonanța din 2010, încheierea Înaltei Curți din 2024, documente militare din 1990–1991, fragmente din *Sinteza Parchetelor Militare* și scanări din dosarul penal) sunt citate prin link. Ele nu fac parte din corpus și nu au fost incluse în măsurători sau în testele statistice. Lista lor se află în [`date/ATRIBUIRE_SI_SURSE.md`](date/ATRIBUIRE_SI_SURSE.md).

## Cele unsprezece ipoteze

| Nr. | Ipoteza | Verdict | Capitol | Fișe |
|---|---|---|:---:|---|
| **I** | Diferențele dintre bilanțurile unor orașe vecine, după 22 decembrie, se explică parțial prin patru condiții locale: comanda unică, absența civililor înarmați, evidența cadrelor Securității și verificarea reciprocă între unități | Exploratorie; cazul Turda rămâne parțial neexplicat | 3, 6 | [HIP-019](ipoteze/HIP-019-anatomia-pacii-perechi-oglinda-4-comutatoare.md) |
| **II** | Violența de după 22 decembrie s-a concentrat în județele cu garnizoane majore; în interiorul acestui grup nu s-a constatat o corelație cu efectivele Securității județene | Asociere robustă în variantele de codificare testate, pe baza unei liste de garnizoane stabilite de autor; relația cauzală nu este demonstrată | 4 | [HIP-018](ipoteze/HIP-018-cele-doua-revolutii-decuplate-16-21-vs-22-27dec.md), [HIP-016](ipoteze/HIP-016-paradoxul-moldovei-frontiera-urss-si-nodurile-militare.md), [HIP-024](ipoteze/HIP-024-revolta-invizibila-ardere-arhive-contraspionaj-vol10-12-13.md) |
| **III** | Absența legăturilor dintre unități și alarmele neverificate au transformat incidente izolate în confruntări armate | Mecanism plauzibil; originea semnalelor radar nestabilită | 5, 6 | [HIP-017](ipoteze/HIP-017-orbirea-comunicationala-23dec-si-motorul-bistratificat.md), [HIP-007](ipoteze/HIP-007-diversiunea-radioelectronica-si-comunicatiile.md) |
| **IV** | Sursele nu susțin o intervenție sovietică decisă în prealabil | Susținută în limitele corpusului | 7 | [HIP-012](ipoteze/HIP-012-mitul-malta-panama-doctrina-brejnev.md), [HIP-010](ipoteze/HIP-010-interventia-sovietica-si-contradictia-t0.md), [HIP-005](ipoteze/HIP-005-anatomia-cifrelor-turisti-sovietici.md) |
| **V.a** | Bilanțurile oficiale conțin erori | Susținută; verificabilă prin recalcularea totalurilor și prin compararea documentelor | 8 | [HIP-011](ipoteze/HIP-011-audit-statistic-si-saltul-victimelor.md) |
| **V.b** | Anchetele au fost afectate de lipsa de independență | Susținută; explică numai o parte a blocajului judiciar | 8 | [HIP-013](ipoteze/HIP-013-audit-cedo-blocaj-judiciar-si-brasov.md) |
| **VI** | Termenul „terorist” este atribuit fără temei teleconferinței din 20 decembrie | Susținută; condiționată de vol. XII | 9 | [HIP-003](ipoteze/HIP-003-teroristi-si-inversiunea-20dec.md) |
| **VII** | Raportul Senatului și rechizitoriile au pasaje comune, concentrate în prezentarea contextului și a evenimentelor de până în seara zilei de 22 decembrie, provenite unele din altele sau dintr-un izvor comun; în aceste pasaje, ele nu se confirmă independent | Susținută; direcția preluării incertă | 10 | [HIP-027](ipoteze/HIP-027-arborele-copierii-ascunse-text-reuse.md) |
| **VIII** | Rechizitoriile concentrează mențiunile nominale asupra inculpaților | Susținută; absența corelației cu Senatul (v3.1) a fost infirmată | 11 | [HIP-022](ipoteze/HIP-022-asimetria-memoriei-judiciare-si-sri-vol8.md) |
| **IX** | În orașele pentru care debutul tirurilor este datat, acesta s-a produs la ore diferite și, cu o singură excepție, după apusul soarelui | Descriptivă; testul inferențial retras | 12 | [HIP-028](ipoteze/HIP-028-asincronia-declansarii-focului-si-comutatorul-intunericului.md) |
| **X** | Documentele militare descriu consumul de muniție ca urmare a unui foc în mare măsură necontrolat | Susținută; nu dovedește absența atacatorilor | 13 | [HIP-029](ipoteze/HIP-029-semnatura-balistica-12-6-milioane-cartuse-si-zero-teroristi.md) |
| **XI** | O parte a conducerii primea date false privind producția de energie | Atestată de o singură sursă; neconfirmată independent | 14 | [HIP-023](ipoteze/HIP-023-dubla-contabilitate-colaps-energetic-alimentar-vol9-11.md) |

Cele 480 de decese din București și Ilfov formează un studiu de caz pentru Ipotezele I și III (capitolul 6, [HIP-020](ipoteze/HIP-020-anatomia-bucurestiului-480-morti.md)). Primele trei ipoteze alcătuiesc modelul propus, pe două niveluri: declanșarea incidentelor, uneori neelucidată, și amplificarea lor. Ipoteza VII condiționează valoarea probatorie a surselor pentru toate celelalte ipoteze. Scara verdictelor este definită în capitolul 1.

## Partea I. Violența după 22 decembrie

### Ipoteza I. Condițiile locale și bilanțurile orașelor vecine ([HIP-019](ipoteze/HIP-019-anatomia-pacii-perechi-oglinda-4-comutatoare.md))

Brăila și Galați, Brașov și Prahova, Turda și Cluj-Napoca au cunoscut evoluții foarte diferite după 22 decembrie. Niciunul dintre cele trei cazuri cu bilanț redus nu are toate cele patru condiții documentate. Diferențele cele mai clare față de orașele-pereche privesc comanda unică, consemnată în toate trei, și verificarea reciprocă, consemnată în întregime la Prahova și Cluj-Napoca și parțial la Galați. Înarmarea civililor și evidența cadrelor Securității diferențiază mai puțin orașele comparate: la Galați, sursa nu spune dacă existau arme la civili, iar în Prahova și la Cluj-Napoca sunt semnalați civili înarmați. Distribuirea armelor, singura dintre cele patru condiții testată statistic, se asociază cu un număr mai mare de morți la nivelul provinciei (`p_rank = 0,0016`), dar nu și în interiorul grupului de județe cu garnizoane majore (`p_rank = 0,0833`). Rechizitoriul din 2022 atribuie focul din seara de 23 decembrie de la Brăila unei trageri involuntare, iar pe cel de la Brașov unui civil înarmat. Temeiul fiecărei codificări este indicat în Anexa A.1. Orașele au fost alese după cunoașterea bilanțului, iar la Turda o parte importantă a deceselor nu se explică prin aceste condiții.

![Figura 1 — Trei perechi de orașe și cele patru condiții locale C1–C4 (HIP-019)](figuri/fig4_anatomia_pacii_perechi_oglinda_hip019.png)

### Ipoteza II. Garnizoanele majore și distribuția teritorială a violenței ([HIP-018](ipoteze/HIP-018-cele-doua-revolutii-decuplate-16-21-vs-22-27dec.md), [HIP-016](ipoteze/HIP-016-paradoxul-moldovei-frontiera-urss-si-nodurile-militare.md), [HIP-024](ipoteze/HIP-024-revolta-invizibila-ardere-arhive-contraspionaj-vol10-12-13.md))

În cele 18 județe cu garnizoane majore s-au înregistrat 93,0% dintre decesele din provincie de după 22 decembrie, asociere care rămâne semnificativă după corecția Holm–Bonferroni (`p = 0,0007`). Prezența unei garnizoane nu este însă o condiție suficientă: în patru dintre aceste județe a fost înregistrat cel mult un deces. Între cele două faze, decuplarea privește amploarea violenței (`r = 0,126`), pe când ordinea județelor rămâne moderat corelată (`ρ = 0,467`); între cele 18 garnizoane, corelația de rang coboară la `0,231` și nu mai este semnificativă (`p = 0,35`). În interiorul aceluiași grup dispare și corelația cu numărul ofițerilor de Securitate (`ρ = −0,068`), deși, cu 18 cazuri, un efect moderat nu poate fi exclus. Efectivele județene ale Securității cuprind numai ofițerii teritoriali, fără Trupele de Securitate, USLA și Direcția a V-a, astfel încât teza implicării instituției nu poate fi testată prin ele. Asocierea dintre distrugerea arhivelor Securității, raportată de opt județe, și numărul morților nu a putut fi stabilită (`p_rank = 0,5672`); variabila reunește distrugeri de documente de natură și amploare diferite.

![Figura 2A — Morții din Faza 1 și din Faza 2 în cele 40 de județe din provincie (HIP-018)](figuri/fig3_doua_revolutii_decuplate_hip018.png)

![Figura 2B — Morții de după 22 decembrie pe județe și testul efectivelor județene ale Securității (HIP-016)](figuri/fig1_harta_romania_hip016.png)

### Ipoteza III. Comunicațiile întrerupte, alarmele și amplificarea incidentelor ([HIP-017](ipoteze/HIP-017-orbirea-comunicationala-23dec-si-motorul-bistratificat.md), [HIP-007](ipoteze/HIP-007-diversiunea-radioelectronica-si-comunicatiile.md))

Întreruperea, începând din 23 decembrie, a legăturilor telefonice speciale dintre București și mai multe județe a îngreunat verificarea alarmelor, dar nu poate explica luptele din noaptea de 22 spre 23 decembrie; acolo sursele descriu legături care nu fuseseră organizate. În paralel, Raportul Senatului consemnează fenomene radar care nu par explicabile în întregime prin sistemul `Almaz-2 / Vozduh`, invocat în rechizitorii, între care bruiajul radiolocatoarelor de la bordul avioanelor, care are numai explicații parțiale. Rechizitoriul din 2022 atribuie simulările unor forțe ale MApN, fără o expertiză tehnică. Contribuția semnalelor radar la luptele de la sol este afirmată de surse, dar nu este dovedită în niciun caz concret. În județul Arad, forțe ale aceleiași părți s-au întâlnit de trei ori în situații în care se puteau confunda reciproc cu adversarul; în două cazuri focul a fost evitat, iar în al treilea a fost ucis un căpitan de miliție. Modelul propus separă incidentele inițiale, uneori cu autori necunoscuți, de amplificarea lor prin lipsa legăturilor dintre unități.

![Figura 3 — Modelul propus: comunicații întrerupte, alarme și incidente locale (HIP-017 + HIP-007)](figuri/fig2_graf_motor_bistratificat_hip017.png)

### București, studiu de caz pentru Ipotezele I și III ([HIP-020](ipoteze/HIP-020-anatomia-bucurestiului-480-morti.md))

Cele 480 de decese din București și Ilfov reprezintă 56,3% din totalul morților de după 22 decembrie. Incidentele cel mai bine documentate au o structură comună: o coloană chemată în ajutor ajunge în fața unor apărători care nu au fost anunțați și care așteaptă un atac. Cele șase incidente dintre unități proprii cu bilanț separat însumează 74 de morți (15,4%). La Otopeni, unde verificarea coloanei a fost încercată și a eșuat, au murit 48 de persoane; la Boteni, în seara aceleiași zile, o coloană asemănătoare s-a oprit la aproximativ doi kilometri, înaintea contactului, fără victime. Cele două cazuri nu sunt independente. Ordonanța din 2010 permite localizarea a circa 85% dintre cele 409 decese din Capitală; în cele mai multe cazuri, împrejurările și autorul rămân necunoscute.

![Figura 4 — București și Ilfov: dispunerea trupelor, incidentele majore și răniții de la Televiziune (HIP-020)](figuri/fig9_anatomia_bucurestiului_480_hip020.png)

## Partea a II-a. Explicații și evidențe oficiale

### Ipoteza IV. Intervenția sovietică ([HIP-012](ipoteze/HIP-012-mitul-malta-panama-doctrina-brejnev.md), [HIP-010](ipoteze/HIP-010-interventia-sovietica-si-contradictia-t0.md), [HIP-005](ipoteze/HIP-005-anatomia-cifrelor-turisti-sovietici.md))

Sursele consultate nu susțin o intervenție sovietică decisă în prealabil. Ele documentează creșterea intrărilor de cetățeni sovietici, de la 30.879 în decembrie 1988 la 67.530 în decembrie 1989, și un demers exploratoriu pe linie militară, pornit de la București, al cărui inițiator politic rămâne neclar. Verdictul privește starea probelor: activitatea serviciilor sovietice de informații nu poate fi evaluată pe baza corpusului.

![Figura 5 — Pista sovietică: patru verificări în documente (HIP-012 + HIP-010 + HIP-005)](figuri/fig6_audit_pista_sovietica_v2.png)

### Ipoteza V. Evidența victimelor: bilanțurile (V.a) și anchetele (V.b) ([HIP-011](ipoteze/HIP-011-audit-statistic-si-saltul-victimelor.md), [HIP-013](ipoteze/HIP-013-audit-cedo-blocaj-judiciar-si-brasov.md))

Mai multe bilanțuri oficiale conțin totaluri care nu corespund sumei componentelor sau cifre atribuite eronat altei categorii ori altei arii teritoriale: rechizitoriul din 2019 înscrie numărul celor reținuți (890) în locul numărului răniților (831), deși totalul de 2.988 este exact, iar Raportul Senatului plasează totalul național de 1.104 morți în capitolul despre București. Șase hotărâri CEDO descriu contextul în care au fost produse aceste cifre: anchete închise în anii 1990 fără o evidență completă a victimelor, când procurorii militari făceau parte din ierarhia militară, și reluate ulterior. Rechizitoriul din 2022 reține 1.010 morți, dintre care 857 după 22 decembrie, fără să explice diferența față de cei 1.006 din 2019.

![Figura 6 — Bilanțurile oficiale, erorile de adunare și soluțiile de neurmărire penală (HIP-011 + HIP-013)](figuri/fig7_audit_matematic_si_cedo_v2.png)

### Ipoteza VI. Termenul „terorist” și teleconferința din 20 decembrie ([HIP-003](ipoteze/HIP-003-teroristi-si-inversiunea-20dec.md))

Ambele rechizitorii afirmă că Nicolae Ceaușescu i-a numit „teroriști” pe manifestanți în teleconferința din 20 decembrie. Textul publicat al teleconferinței nu conține cuvântul, iar alte documente îl atestă mai devreme în vocabularul aparatului militar, cel mai vechi fiind un plan de aplicație din 30 august 1989. Verificarea se întemeiază pe transcrierea de pe Wikisource și rămâne sub rezerva colaționării cu stenograma sau cu înregistrarea originală.

![Figura 7 — Vocabularul teleconferinței și al cuvântării televizate din 20 decembrie și atestările anterioare ale termenului „terorist” (HIP-003)](figuri/fig8_audit_nlp_terorist_20dec_v2.png)

## Partea a III-a. Documentele și limitele lor

### Ipoteza VII. Filiația textuală a documentelor oficiale ([HIP-027](ipoteze/HIP-027-arborele-copierii-ascunse-text-reuse.md))

Raportul Senatului (1994) și rechizitoriul din 2019 au în comun 2.451 de cuvinte în 104 pasaje și prezintă orașele din provincie cu aceleași patru abateri de la ordinea alfabetică. Fără dubla numărare, în textul rechizitoriului rămân 91 de fragmente, cu 2.131 de cuvinte (3,7% din rechizitoriu; 10,8% din capitolele despre context și despre evenimentele de până în seara zilei de 22 decembrie și 0,3% din rest), dintre care 1.260 de proză proprie, reluată fără trimitere ([clasificarea fiecărui fragment](date/clasificare_pasaje_senat_rechizitoriu.csv)). Al doilea document reia pasaje din primul sau ambele derivă dintr-un text comun; în pasajele comune, concordanța lor are valoarea unei singure mărturii. Rechizitoriul din 2022 nu mai citează Raportul, exclus din probe în 2020, dar păstrează 1.159 dintre cele 1.260 de cuvinte. *Sinteza Parchetelor Militare (1990–1994)* este un izvor comun parțial.

![Figura 8 — Textele comune dintre SRI, Senat și Parchet și poziția separată a Raportului Tismăneanu (HIP-027)](figuri/fig10_arbore_copiere_hip027.png)

### Ipoteza VIII. Distribuția mențiunilor nominale în rechizitorii ([HIP-022](ipoteze/HIP-022-asimetria-memoriei-judiciare-si-sri-vol8.md))

Ponderea celor trei inculpați în mențiunile actorilor-cheie crește de la 11,9% în Raportul Senatului la 50,7% în extrasul anonimizat din 2019 și la 45,9% în rechizitoriul din 2022. Explicația principală este procedurală: numai persoanele în viață pot fi trimise în judecată. Corelația dintre ierarhiile actorilor din Raportul Senatului și din rechizitoriu, foarte slabă în 2019 (`ρ = +0,075`), devine moderată în 2022 (`ρ = +0,488`), când numele nu mai sunt mascate. Raportul Tismăneanu, consacrat dictaturii, menționează doar marginal comanda militară din decembrie 1989.

![Figura 9 — Mențiunile actorilor-cheie în Raportul Senatului, în rechizitorii și în Raportul Tismăneanu (HIP-022)](figuri/fig11_selectie_biologica_hip022.png)

### Ipoteza IX. Cronologia primelor focuri ([HIP-028](ipoteze/HIP-028-asincronia-declansarii-focului-si-comutatorul-intunericului.md))

În 12 dintre cele 13 orașe cu debut datat, primul foc este consemnat după apus. Intervalul dintre debutul de la Sibiu și cel de la Brăila este de 28,75 de ore, iar până la cel de la Caransebeș au trecut peste două zile. Decalajele contrazic o declanșare la aceeași oră în toate orașele, dar nu exclud o coordonare pe etape. Testul inferențial publicat anterior a fost retras.

![Figura 10 — Ora primului foc terestru în orașele cu debut documentat (HIP-028)](figuri/fig12_asincronie_intuneric_hip028.png)

### Ipoteza X. Consumul de muniție și focul necontrolat ([HIP-029](ipoteze/HIP-029-semnatura-balistica-12-6-milioane-cartuse-si-zero-teroristi.md))

Rechizitoriul din 2022 atribuie forțelor MApN circa 12,6 milioane de cartușe trase între 22 și 30 decembrie, adică 14.702 raportat la fiecare dintre cele 857 de decese din același interval. La Otopeni, din registrul unui singur regiment rezultă 9.961 de cartușe la un deces. Cifra atestă un volum de foc foarte mare; lipsa de control rezultă din documentele care descriu modul de conducere a focului, între care ordinul Marelui Stat Major din 23 decembrie privind „limitarea consumului exagerat de muniţie”. Consumul face puțin plauzibilă o forță adversă numeroasă și angajată continuu, dar nu permite distincția dintre focul dezorganizat și riposta la o provocare limitată. În privința simulatoarelor de foc, a căror existență rechizitoriile o consideră nedovedită, Raportul Senatului reproduce două declarații contrare. Cele șase expertize cunoscute din 1990–1991 nu leagă niciun proiectil „atipic” de o victimă. *Opiniile separate* consemnează însă uciderea a doi necunoscuți într-un apartament din Piața Iancului, identificat ca loc din care se trăgea; relatarea rămâne neverificată.

![Figura 11 — Muniția raportată la numărul morților, pe locuri documentate (HIP-029)](figuri/fig13_semnatura_balistica_hip029.png)

### Ipoteza XI. Falsificarea datelor privind producția de energie ([HIP-023](ipoteze/HIP-023-dubla-contabilitate-colaps-energetic-alimentar-vol9-11.md))

O notă a Securității economice din decembrie 1989 afirmă că Ministerul Energiei Electrice modifica cifrele afișate pe terminalele din cabinetele Guvernului. Tabelele anexate arată că era disimulat mai ales consumul rezervelor de apă, prezentat ca producție pe cărbune. Documentul este primar, dar singular, în absența unor serii comparabile din anii anteriori.

![Figura 12 — Producția raportată și cea reală de energie: 4 decembrie 1989 și diferențele din 4–8 decembrie (HIP-023)](figuri/fig14_orbire_cibernetica_hip023.png)

## Metodologie

Pentru cele 40 de județe din provincie au fost folosite teste prin permutare (20.000 de repetări, `seed = 42`), iar valorile `p` ale celor șapte teste principale au fost ajustate prin procedura Holm–Bonferroni. Ipotezele au fost formulate după explorarea acelorași date, astfel încât valorile `p` nu au caracterul confirmator al unui test stabilit anterior analizei. Lucrarea a fost realizată cu ajutorul unor modele mari de limbaj, al căror rol este descris în capitolul 16 și pe [pagina de metodologie](https://decembrie1989open.github.io/atlas-decembrie-1989/metodologie.html#ai).

![Figura 13 — Etapele de lucru: corpus, formularea ipotezelor, verificarea citatelor, statistică și evaluare](figuri/fig5_metodologie_pipeline.png)

## Anexe

- **Anexa A — Documentare suplimentară**, în ordinea ipotezelor (A.1–A.12): temeiul codificării C1–C4 și verificarea alarmelor în Prahova, evoluția victimelor între cele două faze, rețelele de comunicații și fenomenele radar, localizarea deceselor din București, relatările despre ajutorul militar sovietic, inventarul neconcordanțelor numerice, atestările termenului „terorist”, relațiile textuale, debutul focului în 14 orașe, expertizele criminalistice și producția de energie.
- **Anexa B — Abrevieri și notații**
- **Anexa C — Lista celor 43 de surse**, sursele complementare și bibliografia
- **Anexa D — Erată**: corecturile introduse în v3.2, v3.3, v3.4, v3.6 și v3.7

Abrevierile, sursele și erata sunt disponibile și pe [site](https://decembrie1989open.github.io/atlas-decembrie-1989/anexe.html).

## Reproducerea calculelor

```bash
# Testele pe județe, analiza dintre garnizoane, corecția Holm–Bonferroni și testele de sensibilitate
python3 scripturi/analyze_macro_hypotheses.py

# Textele comune, numărătorile de cuvinte, adunările, muniția și energia
python3 scripturi/analyze_pillar2_pillar3.py

# Existența fiecărui citat în fișierul-sursă
python3 scripturi/audit_corpus.py

# Planșele (necesită Pillow)
python3 scripturi/generate_macro_figures.py
python3 scripturi/generate_pillar3_figures.py
```

Scriptul `analyze_pillar2_pillar3.py` recalculează și totalurile pe categorii din `date/clasificare_pasaje_senat_rechizitoriu.csv` și din varianta pentru 2022. Refacerea rezultatelor care folosesc surse externe cere descărcarea prealabilă a acestora în directorul `texte_externe/`; în lipsa lor, auditul verifică numai ancorele din textele incluse. Pașii necesari sunt descriși în [`texte/README.md`](texte/README.md).

## Structura repository-ului

| Director / fișier | Conținut |
|---|---|
| `index.html` | Acasă: sinteza, cele unsprezece ipoteze, întrebarea și sursele, literatura, concluziile (capitolele 1–2 și 15) |
| `pilon1.html` | Partea I, Ipotezele I–III: orașe vecine, garnizoane, comunicații (capitolele 3–5) |
| `bucuresti.html` | Studiul de caz București și Ilfov (capitolul 6) |
| `pilon2.html` | Partea a II-a, Ipotezele IV–VI: intervenția sovietică, bilanțuri și anchete, termenul „terorist” (capitolele 7–9) |
| `pilon3.html` | Partea a III-a, Ipotezele VII–XI: filiația textelor, mențiunile nominale, cronologia primelor focuri, muniția și datele energetice (capitolele 10–14) |
| `metodologie.html` | Metodologia (capitolul 16) și tabelul interactiv al celor 42 de unități teritoriale |
| `anexe.html` | Abrevieri, surse, bibliografie și erată (Anexele B–D) |
| `assets/` | Stilurile și scripturile comune ale site-ului |
| `working-paper/` | Lucrarea v3.7, în Markdown și PDF |
| `texte/` | Cele 33 de texte incluse și descrierea regimului lor juridic |
| `figuri/` | Cele 14 planșe (PNG, 300 DPI) |
| `ipoteze/` | Cele 18 fișe de lucru, fiecare cu ipoteza de care aparține, verdictul și ancorele către surse |
| `date/` | Datele pe județe și pe obiectivele din București, clasificarea pasajelor comune Raportului Senatului și rechizitoriilor, mențiunile actorilor, geometria hărții, atribuirea surselor |
| `scripturi/` | Scripturile de analiză, audit și generare a planșelor |
| `extractii/` | Extrase verbatim din surse |

Numele fișierelor `pilon1.html`–`pilon3.html` au fost păstrate din versiunile anterioare, pentru ca linkurile existente să rămână valabile.

## Licență

- **Text, date și planșe:** CC BY 4.0.
- **Cod:** MIT.
- **Textele-sursă din `texte/`** nu sunt acoperite de aceste licențe, regimul fiecăruia fiind descris în [`texte/README.md`](texte/README.md) și în [`LICENSE`](LICENSE).
