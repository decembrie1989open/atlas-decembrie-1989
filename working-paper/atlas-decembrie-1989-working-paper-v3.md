# Ce se poate verifica prin calcul? Statistică, analiză de text și modele mari de limbaj aplicate documentelor oficiale despre decembrie 1989

**Autor:** Bogdan Cioc  
**Despre autor:** Bogdan Cioc a lucrat în proiecte de prelucrare automată a limbajului. Perspectiva studiului este cea a tehnologiei limbajului, nu cea a unui istoric. Lucrarea este independentă și face parte din proiectul *Decembrie 1989 · Open Data*, sub numele căruia au fost publicate versiunile anterioare.  
**Working Paper v4.8 (decembrie 2026) | Decembrie 1989 · Open Data (proiect independent de analiză de text și date) | Concept DOI: `10.5281/zenodo.25481446`**  
**Site interactiv și date:** `decembrie1989open.github.io/atlas-decembrie-1989` | **Contact:** `decembrie1989.open@gmail.com`  
**Corpus analizat:** 43 de surse, 1.400.902 cuvinte (77,9% din afara Fondului SRI): 33 de texte incluse în repository și 10 surse externe, indicate prin link | 193 de ancore cu citat în fișele de ipoteză și 492 de citate în lucrare și pe site, verificate automat | 15 planșe și 27 de figuri explicative  
**Notă de versiune:** v4.8 revizuiește v4.7, fără modificarea testelor statistice, a datelor lor și a verdictelor. O figură nouă (Figura 41) prezintă titularii funcțiilor de conducere la nivel central între 21 și 31 decembrie 1989 și intervalele în care sursele nu concordă; datele ei formează un tabel nou. Anexa G enumeră persoanele cu funcții de conducere numite în lucrare, iar bibliografia formează Anexa H. Două erori sunt corectate (Anexa D). Structura rămâne cea din v4.3: partea I prezintă metoda, iar partea a II-a, aplicația ei. Corespondența numerelor vechi cu cele noi se află în Anexa D, iar corecturile din v3.2–v4.2, în erata de pe site.

---

> **SINTEZA STUDIULUI:** Studiul examinează ce afirmații despre Revoluția din decembrie 1989 pot fi verificate prin calcul, pe baza documentelor oficiale, și care sunt limitele acestei verificări. Procedeele sunt statistica, calculul asupra textelor (comparația automată, numărarea mențiunilor, căutarea unui termen și recalcularea totalurilor) și modelele mari de limbaj (*Large Language Models*, LLM), folosite drept codificatori. Sunt verificate zece ipoteze despre violența din decembrie 1989 și despre documentele care o descriu, pe un corpus de 43 de surse, cu 1.400.902 cuvinte; fiecare ipoteză are un verdict.
>
> **1. Metoda (capitolele 2–6 și 19).** Întrebările privind conținutul documentelor au primit răspunsuri reproductibile: totaluri, citate, pasaje comune. Testele statistice au pus în evidență regularități, fără a le stabili cauzele. La două rulări, modelul de limbaj a încadrat fragmentele identic în 87,3% din cazuri (kappa 0,782), iar informațiile adevărate sau false despre oraș și despre numărul morților nu i-au modificat sistematic răspunsurile. El a recunoscut însă orașul în 24,2% dintre răspunsuri (interval de 95%: 18,7–29,1%; protocolul cerea o limită superioară sub 15%), deși numele fuseseră eliminate, astfel încât codificarea nu poate fi numită oarbă, adică făcută fără cunoașterea cazului. Acordul cu codificatori umani nu a fost măsurat.
>
> **2. Violența după 22 decembrie (Ipotezele I–III).** Potrivit rechizitoriului din 2019, singurul dintre cele două rechizitorii care conține un bilanț public complet pe județe, între 22 și 27 decembrie 1989, după plecarea lui Nicolae Ceaușescu, și-au pierdut viața 853 de persoane, față de 153 în perioada anterioară, începută la 16 decembrie. În cele 18 județe cu garnizoane majore s-au înregistrat 347 dintre cele 373 de decese din provincie (93,0%). Asocierea rămâne semnificativă statistic după corecția pentru teste multiple, dar nu demonstrează o relație cauzală; în interiorul acestui grup de județe nu s-a constatat o corelație între numărul morților și efectivele Securității județene (I). Asocierea are excepții: în patru dintre aceste județe a fost înregistrat cel mult un deces. Comparația dintre trei perechi de orașe privește patru condiții locale care ar putea explica parțial diferențele dintre bilanțuri: comanda unică, absența civililor înarmați, evidența cadrelor Securității și verificarea reciprocă între unități. Niciuna nu diferă clar în toate cele trei perechi; pentru Turda, explicațiile armatei și cele ale parchetelor militare privind decesele sunt opuse. În niciunul dintre orașele cu bilanț redus nu sunt documentate toate cele patru condiții (II, exploratorie). Absența legăturilor dintre unități și alarmele neverificate constituie un mecanism plauzibil al transformării unor incidente izolate în confruntări armate; originea semnalelor radar care indicau ținte aeriene nu este stabilită (III). În București și Ilfov, cel puțin 74 dintre cele 480 de decese (15,4%) s-au produs în incidente documentate între unități proprii.
>
> **3. Documentele oficiale, verificate prin calcul (Ipotezele IV–VII).** Raportul Senatului și rechizitoriul din 2019 conțin pasaje comune, care reprezintă 3,6% din volumul integral al rechizitoriului (5.836 din 160.443 de cuvinte). Dintre acestea, 1.309 cuvinte sunt proză neatribuită, adică nici citate, nici documente reproduse, aflată în întregime în capitolele consacrate contextului și evenimentelor petrecute până în seara zilei de 22 decembrie. Pasajele comune provin fie din preluare directă, fie dintr-un izvor comun; concordanța lor are, prin urmare, valoarea unei singure mărturii (IV). Rechizitoriile concentrează mențiunile nominale asupra celor trei inculpați: dintre mențiunile celor 26 de persoane alese de autor, acestora le revin 33,1% în volumul integral al rechizitoriului din 2019 și 45,3% în rechizitoriul din 2022, față de 12,3% în Raportul Senatului (V). Textul publicat al teleconferinței din 20 decembrie, o stenogramă refăcută la 4 ianuarie 1990, nu conține termenul „terorist”, pe care ambele rechizitorii i-l atribuie; constatarea rămâne condiționată de confruntarea cu volumul XII al dosarului (VI). Raportul Senatului, *Opiniile separate* și rechizitoriul din 2019 conțin cel puțin cinci neconcordanțe, între care totaluri care nu corespund sumei componentelor și cifre atribuite eronat altei categorii ori altei arii teritoriale (VII). Contextul acestor cifre este cunoscut: potrivit Curții Europene a Drepturilor Omului, anchetele au fost conduse, cel puțin până în 2004, de procurori militari fără independență ierarhică.
>
> **4. Explicațiile concurente și limitele calculului (Ipotezele VIII–X).** Documentele din corpus nu conțin o decizie prealabilă de intervenție sovietică (VIII). Documentele datează primele focuri din 13 orașe la ore diferite și, cu o singură excepție, după apusul soarelui (IX, descriptivă). Actele de anchetă descriu drept excesiv și în mare măsură necontrolat consumul de circa 12,6 milioane de cartușe; două documente militare (un ordin al Marelui Stat Major, cunoscut numai din Raportul Senatului, și registrul unui regiment) semnalează și ele un consum exagerat și nerespectarea regimului de foc, fără să aprecieze totalul național. Constatarea nu dovedește absența unor atacatori (X).
>
> **5. Întinderea concluziilor.** Datele permit analiza condițiilor în care violența s-a amplificat, nu și identificarea autorilor tirurilor neelucidate. Rechizitoriul din 2022 atribuie violența inducerii în eroare a populației de către noua conducere; probele pe care le prezintă atestă panica și focul între unități proprii, dar nu permit alegerea între trei explicații: panica neprovocată, provocarea din partea unui număr redus de trăgători și alarmarea deliberată de către persoane care știau că alarmele erau false.

---

## 1. Întrebarea de cercetare, sursele și ipotezele

Corpusul cuprinde 43 de surse, cu 1.400.902 cuvinte: documente din decembrie 1989, dosarul Serviciului Român de Informații, rapoartele a două comisii oficiale, rechizitorii, hotărâri judecătorești, trei ediții străine de documente și o mărturie; 418.830 de cuvinte (29,9%) aparțin raportului Comisiei Prezidențiale din 2006, care privește întreaga perioadă comunistă. Unele provin de la instituții implicate în evenimente, altele, de la instituțiile care le-au cercetat ulterior. Mai multe dintre ele reproduc sau citează pasaje din celelalte. La acest volum, lectura nu asigură o evidență completă a cifrelor, a repetărilor și a contradicțiilor. Un program poate ține această evidență, dar nu poate interpreta rezultatul. Studiul pornește de la această diferență și examinează ce afirmații despre un eveniment istoric pot fi verificate prin calcul, cu ce grad de siguranță și prin ce procedeu.

Lucrarea nu propune o nouă istorie a Revoluției și nu înlocuiește cercetarea de arhivă. Partea I descrie metoda și erorile ei măsurate. Partea a II-a o aplică la zece ipoteze despre violența din decembrie 1989 și despre documentele care o descriu. Partea a III-a cuprinde un ghid de folosire a metodei, adresat istoricilor, juriștilor și jurnaliștilor, și concluziile. Subiectul a fost ales deoarece reunește un corpus întins și în mare parte public, cifre care pot fi recalculate, mai multe versiuni oficiale ale acelorași fapte și o controversă în care verificarea este importantă.

Cercetarea este favorizată și de accesul la cele 13 volume ale dosarului intern al Serviciului Român de Informații (SRI) despre Revoluție, declasificate la 22 decembrie 2022. Declasificarea este ulterioară celui de-al doilea rechizitoriu, din 29 iulie 2022, și celor mai multe dintre lucrările discutate în capitolul 7. Volumele conțin efectivele Securității pe județe, pe care se întemeiază comparația dintre distribuția cadrelor și cea a morților (Ipoteza I), și relatări locale despre Galați și Prahova (Ipoteza II). Noutatea privește însă accesul publicului, nu și pe cel al anchetatorilor: dosarul s-a format din corespondența cu Comisia senatorială, în 1991 și 1992, iar documentele au fost alese de instituție (capitolul 3).

Rechizitoriul din 2019 reține 1.006 morți între 16 și 27 decembrie 1989, dintre care 153 până la 22 decembrie și 853 după această dată (`OFF-2019 L2550–L2552`). Cel din 2022 păstrează cifra primei perioade și indică 857 de morți între 22 decembrie, ora 16:00, și 30 decembrie (`OFF-2022, p. 123, 250`). Cea mai mare parte a deceselor s-a produs după căderea regimului, când armata trecuse de partea noii puteri. Dezbaterea publică și o parte a istoriografiei au căutat explicația acestei disproporții în identitatea trăgătorilor: cadre ale Securității, agenți străini sau executanți ai unei diversiuni a noii conduceri (capitolul 7). Formulată astfel, problema nu poate fi rezolvată pe baza surselor accesibile, deoarece anchetele au stabilit autorii numai pentru o parte dintre decese (capitolul 11), iar absența probelor poate fi atribuită deopotrivă inexistenței atacatorilor și insuficienței cercetării judiciare.

Studiul deplasează analiza de la identitatea autorilor la condițiile locale. El verifică dacă datele și descrierile din documente permit compararea unor orașe cu bilanțuri foarte diferite după 22 decembrie, deși expuse acelorași emisiuni ale Televiziunii, și delimitează concluziile care pot fi deduse din această comparație. Această abordare se întemeiază pe împrejurări descrise în documente: exercitarea comenzii, distribuirea de arme către civili, locul în care se aflau cadrele Securității și modul de verificare a alarmelor. Validitatea rezultatelor depinde însă de independența surselor: bilanțurile pe județe provin din rechizitoriul din 2019, descrierile situațiilor locale mai ales din Raportul Senatului, iar pentru Galați și Prahova mai ales din volumele SRI.

### Întrebări metodologice și rezultate

| Întrebarea | Procedeul | Rezultatul | Capitol |
|---|---|---|:---:|
| Verificarea cifrelor și a citatelor din documentele oficiale fără cunoașterea adevărului faptelor | Recalcularea totalurilor, căutarea în text | Posibilă: au fost identificate totaluri eronate și un termen atribuit fără temei în textul disponibil | 14, 15 |
| Verificarea independenței a două documente care se confirmă reciproc | Comparația automată a textelor | Posibilă în parte: pasajele comune pot fi identificate și măsurate, dar izvorul comun este dovedit numai pentru pasajele din *Sinteza Parchetelor Militare (1990–1994)*, iar pentru rest direcția preluării rămâne incertă | 12 |
| Codificarea unui text de către un model de limbaj fără recunoașterea orașului descris | Experimentul E1 | Nerealizată în măsura cerută: Claude identifică corect orașul în 24,2% dintre răspunsuri, Gemini în 14,9%; la ambele, limita superioară a intervalului de 95% (29,1%, respectiv 21,7%) depășește pragul de 15% | 5 |
| Influența unei informații despre oraș sau despre numărul morților asupra răspunsurilor modelului | Experimentul E2 | Fără efect sistematic: diferențe medii de −0,015, respectiv 0,012, pe o scară de la −1 la +1; rezultat similar la Gemini (0,018 și −0,014) | 5 |
| Stabilitatea răspunsurilor modelului la o nouă rulare | Experimentul E3 | Răspunsuri identice în 87,3% din cazuri la Claude și în 88,8% la Gemini: kappa 0,782, respectiv 0,809; între cele două modele, 0,689; acordul cu codificatori umani nu este măsurat | 5 |
| Menținerea unei asocieri atunci când codificatorul nu cunoaște ipoteza și bilanțul | Testele T1 și T2 | La T2, asocierea se menține (p = 0,0001), dar condiția stabilită în prealabil nu este îndeplinită: ar fi suficient ca sursele să fi omis 16 întâlniri fără foc pentru ca ea să nu mai fie semnificativă, față de cel puțin 21, cât cerea regula. La T1, ea apare (ρ = −0,702), dar cititorii de control au recunoscut 15 dintre cele 16 orașe; dacă sunt folosite numai codurile celor care nu au recunoscut orașul, ea nu se mai observă (șase orașe) | 5, 9, 10 |
| Menținerea asocierii din T1 atunci când modelul primește fragmente scurte în locul textului întreg | Experimentul E4 | Neconcludent: au rămas opt orașe, la Gemini șapte, sub minimul de zece stabilit în prealabil | 5, 9 |

Termenii din tabel sunt explicați în capitolele 4 și 5. *Codificarea* este încadrarea unui caz într-o categorie, după o regulă scrisă, iar *kappa* măsoară acordul dintre două codificări, dincolo de cel datorat întâmplării.

### Ipotezele și relațiile dintre ele

| Nr. | Ipoteza | Tipul probei | Verdict | Capitol |
|---|---|---|---|:---:|
| **I** | În datele pe județe, decesele de după 22 decembrie sunt asociate cu prezența garnizoanelor majore; între județele cu garnizoane nu apare o corelație cu efectivele Securității județene | Statistică: teste prin permutări | Asociere robustă în date, pe baza unei liste de garnizoane stabilite de autor; nu este confirmată pe date independente și nu arată cauza | 8 |
| **II** | Diferențele dintre bilanțurile unor orașe vecine, după 22 decembrie, se explică parțial prin patru condiții locale: comanda unică, absența civililor înarmați, evidența cadrelor Securității și verificarea reciprocă între unități | Documentară: comparație de cazuri; test statistic exploratoriu | Exploratorie; o parte dintre orașe au fost recunoscute de codificatori, iar cazul Turda rămâne parțial neexplicat | 9, 11 |
| **III** | Absența legăturilor dintre unități și alarmele neverificate au transformat incidente izolate în confruntări armate | Documentară: cazuri atestate; statistică, pentru rolul verificării | Mecanism plauzibil, descris de documente; originea semnalelor radar nestabilită | 10, 11 |
| **IV** | Raportul Senatului și rechizitoriile au pasaje comune, concentrate în prezentarea contextului și a evenimentelor de până în seara zilei de 22 decembrie, provenite unele din altele sau dintr-un izvor comun; în aceste pasaje, ele nu se confirmă independent | Deterministă: comparație de text; clasificarea pasajelor, de autor | Susținută; izvor comun dovedit pentru unele pasaje, direcția incertă pentru rest | 12 |
| **V** | Rechizitoriile concentrează mențiunile nominale asupra inculpaților | Deterministă: numărare | Susținută | 13 |
| **VI** | Termenul „terorist”, atribuit de rechizitorii teleconferinței din 20 decembrie, nu apare în stenograma publicată | Deterministă: căutare în text; stenogramă refăcută | Susținută pe textul disponibil, o stenogramă refăcută; condiționată de vol. XII | 14 |
| **VII** | Bilanțurile oficiale conțin neconcordanțe care pot fi găsite prin recalculare și prin compararea documentelor | Deterministă: recalculare | Susținută; cel puțin cinci neconcordanțe, pe care oricine le poate verifica | 15 |
| **VIII** | Documentele din corpus nu conțin o decizie prealabilă de intervenție sovietică | Documentară | Susținută în limitele corpusului | 16 |
| **IX** | Documentele datează primele focuri din 13 orașe la ore diferite și, cu o singură excepție, după apusul soarelui | Descriptivă: datare | Descriptivă; testul inferențial retras | 17 |
| **X** | Documentele militare cunoscute și actele de anchetă descriu consumul de muniție ca urmare a unui foc în mare măsură necontrolat | Documentară; raportul cartușe–morți, orientativ | Susținută ca descriere a documentelor; nu dovedește absența atacatorilor | 18 |

*Tipul probei* indică modul în care a fost examinată ipoteza, nu gradul ei de certitudine. Proba *statistică* este un test inferențial, cu date și script publicate. Proba *deterministă* constă în aplicarea unei reguli explicite asupra unei surse sau a unui set de date, astfel încât rezultatul poate fi reprodus; codificarea prealabilă poate cuprinde totuși judecăți ale autorului. Proba *documentară* rezultă din lectura și confruntarea surselor. *Descriptivă* este ordonarea datelor fără test.

Ipotezele nu au aceeași funcție. Primele trei ipoteze formează modelul explicativ propus, care distinge două niveluri: incidentele inițiale și amplificarea lor (capitolul 10). Ipoteza I privește distribuția teritorială a deceselor înregistrate, Ipoteza II, diferențele dintre orașele comparate, iar Ipoteza III, mecanismul prin care un incident a putut evolua într-o confruntare armată. Ipoteza VIII privește explicația concurentă a unei intervenții externe; celelalte explicații concurente sunt confruntate cu modelul în capitolul 7.

Ipoteza IV condiționează valoarea probatorie a surselor pentru toate celelalte ipoteze. Documentele care reproduc același text sunt considerate o singură mărturie; regula este aplicată în întreaga lucrare, iar fundamentarea ei este expusă în capitolul 12. Ipotezele V, VI și VII au, de asemenea, ca obiect documentele: distribuția mențiunilor, exactitatea unui citat și exactitatea cifrelor. Ipotezele IX și X au rol auxiliar: prima privește compatibilitatea cu sursele a unei declanșări simultane la nivel național, iar a doua, concluziile care pot fi deduse din consumul de muniție despre conducerea focului și despre adversar. Respingerea lor nu ar afecta modelul; respingerea Ipotezei I l-ar lipsi de cadrul teritorial, iar respingerea Ipotezei IV ar impune reevaluarea tuturor concordanțelor.

În partea a II-a, capitolele sunt grupate după felul în care calculul contribuie la probă. Ipotezele I–III sunt examinate și prin teste statistice, Ipotezele IV–VII, prin calcul asupra textelor, iar Ipotezele VIII–X, mai ales prin documente, deoarece calculul nu este suficient pentru a le confirma sau a le infirma. Începând cu versiunea 4.3, numerele ipotezelor urmează această ordine. În versiunile 3.3–4.2 și în protocoalele scrise înaintea calculelor, șase dintre ele aveau alt număr:

| Numărul actual | I | II | III | IV | V | VI | VII | VIII | IX | X |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Numărul din v3.3–v4.2** | II | I | III | VII | VIII | VI | V | IV | IX | X |

### Scara verdictelor și testele statistice

*Susținută* înseamnă că afirmația se verifică direct în documente, prin lectură, recalculare sau comparație de text; condiția de care depinde este indicată alături. *Asociere robustă* desemnează o relație statistică ce persistă după corecția pentru teste multiple, fără implicație cauzală. *Mecanism plauzibil* desemnează o explicație ale cărei etape sunt atestate în cazuri concrete, fără ca frecvența lor să fie stabilită. *Exploratorie* este o ipoteză derivată din puține cazuri, alese după cunoașterea rezultatului. *Descriptivă* este o ordonare de date fără test inferențial, iar *neconcludent*, un rezultat care nu permite nici afirmarea, nici respingerea relației. Fiecare dintre capitolele 8–18 indică probele care ar infirma ipoteza examinată, în sensul criteriului de infirmare formulat de Karl Popper (1959).

Pentru fiecare relație examinată statistic a fost ales un singur test principal, pe ranguri, iar valorile `p` ale celor șapte teste au fost ajustate prin procedura Holm–Bonferroni.

| Test principal | `p` | `p` corectat (Holm) | Statut |
|---|---:|---:|---|
| Garnizoane majore și morți (`N = 40`) | `0,0001` | `0,0007` | Asociere robustă |
| Arme distribuite civililor și morți (`N = 40`) | `0,0016` | `0,0096` | Semnificativă pe ansamblul provinciei; asociere inseparabilă de cea cu garnizoanele și de documentarea inegală a județelor |
| Arme distribuite civililor, numai în județele cu garnizoane majore (`N = 18`) | `0,0833` | `0,1666` | Nesemnificativ |
| Morții din Faza 1 (16–22 decembrie, ora 12:06) și cei din Faza 2 (după acest moment), corelație de rang | `0,0043` | `0,0217` | Semnificativă pe ansamblul provinciei; nesemnificativă între județele cu garnizoane majore (ρ = 0,194) |
| Cadre de Securitate și morți, corelație de rang | `0,0089` | `0,0356` | Semnificativă pe ansamblul provinciei; nu se mai observă între județele cu garnizoane majore |
| Frontiera cu URSS și morți | `0,0285` | `0,0856` | Nesemnificativ după corecție |
| Distrugerea arhivelor și morți | `0,5672` | `0,5672` | Neconcludent |

Ipotezele au fost formulate după explorarea datelor pe care sunt testate (secțiunea *Proveniența ipotezelor*, la începutul părții I), astfel încât valorile `p` nu au caracterul confirmator al unui test stabilit anterior analizei. Testele prin permutare și procedura Holm–Bonferroni sunt descrise în capitolul 4, iar testele T1–T3, stabilite printr-un protocol anterior codificării, în capitolul 5.

### Sursele și statutul lor procedural

În dosarul nr. 11/P/2014, Secția Parchetelor Militare a întocmit două rechizitorii. Primul, din 5 aprilie 2019, este disponibil ca extras anonimizat și ca volum integral, difuzat ulterior de presă; restituirea lui la parchet a rămas definitivă la 10 noiembrie 2021, pentru neregularități care priveau, între altele, descrierea faptelor și analiza probelor (`OFF-2022, p. 336, 339`). Al doilea, semnat la 29 iulie 2022, este public în volumul principal, de 345 de pagini. La 14 iunie 2024, Înalta Curte de Casație și Justiție i-a constatat neregularitatea, cu majoritate de două voturi la unul (`ÎCCJ-2024, p. 106–107`), pentru motive care privesc claritatea acuzației și modul de folosire a probelor, nu suficiența acestora (p. 69). Restituirea definitivă la Parchetul Militar a fost dispusă la 20 septembrie 2024 ([Europa Liberă România](https://romania.europalibera.org/a/dosarul-revolutiei-retrimis-la-parchet/33127740.html), 20 septembrie 2024). Până la 21 decembrie 2026 nu fusese emis un al treilea rechizitoriu, iar dosarul se afla din nou în curs de refacere ([*Gândul*](https://www.gandul.ro/justitie/dosarul-revolutiei-la-37-de-ani-de-la-izbucnirea-revoltei-in-bucuresti-doua-trimiteri-in-judecata-refuzate-de-iccj-dosarul-la-a-treia-refacere-la-parchetul-militar-21096260), 21 decembrie 2026).

Niciuna dintre cele două versiuni nu a fost confirmată pe fond, iar afirmațiile lor sunt redate ca susțineri ale acuzării. Inculpații sunt aceiași: Ion Iliescu, decedat la 5 august 2025, Gelu Voican Voiculescu și generalul Iosif Rus. Toate persoanele acuzate beneficiază de prezumția de nevinovăție.

Rechizitoriul din 2022 este versiunea de referință pentru poziția Parchetului, deoarece înlocuiește actul anterior și formulează mai amplu teza inducerii în eroare. Extrasul din 2019 rămâne baza datelor pe județe, întrucât volumul public din 2022 trimite, pentru situația victimelor, la volumele II–IV, nepublicate (`OFF-2022, p. 123`). Aceleiași instituții îi aparține ordonanța din 18 octombrie 2010 (`ORD-2010`), infirmată la 15 aprilie 2011, care prezintă victimele caz cu caz; ea este citată după o transcriere privată. O prezentare individuală conține și ordonanța de clasare din 14 octombrie 2015 (`ORD-2015`), infirmată la 5 aprilie 2016, care cuprinde 709 decese și nu este prezentată drept o evidență completă a victimelor (p. 28, 30). Provenind de la aceeași instituție, actele nu se confirmă independent unele pe altele. Ordonanțele, încheierea Înaltei Curți și piesele de dosar accesibile numai prin publicări private sunt surse complementare, în afara corpusului măsurat (capitolul 3).

Sunt numite persoanele care ocupau funcții de conducere la nivel central, cele inculpate public și cele al căror nume figurează în titlul unei hotărâri a Curții Europene a Drepturilor Omului (CEDO); celelalte sunt desemnate prin funcție sau rol, chiar și atunci când numele lor figurează în sursă. Codurile de forma `HIP-NNN` trimit la fișele din directorul `ipoteze/`, trimiterile de forma L123, la linia din fișierul text al sursei, iar `OFF-2022, p. N` și `OFF-2019-I, p. N`, la pagina fișierului PDF. `OFF-2019` desemnează extrasul anonimizat, iar `OFF-2019-I`, volumul integral din același an. Cuvântul „terorist” este folosit ca termen al surselor și nu califică persoanele la care se referă. Celelalte coduri de surse sunt explicate în Anexele B și C.

---

# Partea I. Metoda

### Procedura de verificare a ipotezelor

Capitolele 2–6 prezintă procedeele separat. Secțiunea de față descrie folosirea lor împreună în verificarea unei ipoteze și trimite la capitolul în care este explicat fiecare.

Procedeul de verificare depinde de obiectul afirmației. Lucrarea folosește trei tipuri de probă, iar fiecare ipoteză este încadrată în unul dintre ele.

| Tipul probei | Obiectul afirmației | Procedeul | Limita concluziei | Ipotezele |
|---|---|---|---|---|
| Deterministă | Conținutul unui document: prezența unui termen, corectitudinea unui total, identitatea unor pasaje din două texte | Căutare în text, recalculare, comparație automată a textelor (capitolul 4) | Rezultatul este același la orice repetare. Nu stabilește cauza unei erori și nici dacă documentul este complet | IV–VII (capitolele 12–15) |
| Statistică | Asocierea dintre două caracteristici ale unei mulțimi de cazuri: județe, orașe, întâlniri între unități | Codificarea tuturor cazurilor după o regulă scrisă, urmată de un test de asociere (capitolele 4 și 5) | Indică probabilitatea ca o asociere cel puțin la fel de puternică precum cea observată să apară din întâmplare, nu și dacă asocierea este cauzală | I–III (capitolele 8–11) |
| Documentară | Existența unei decizii, datarea unui fapt sau caracterizarea unei acțiuni, atunci când datele nu permit un test | Se precizează documentul care ar atesta afirmația și se constată dacă el se află în corpus (capitolul 3) | Concluzia este valabilă în limitele corpusului. Absența documentului nu dovedește absența faptului | VIII–X (capitolele 16–18) |

Verificarea statistică are șase etape, a căror ordine este obligatorie pentru un test confirmator. Primele patru sunt consemnate într-un protocol datat, anterior codificării. Tabelul prezintă conținutul fiecărei etape și aplicarea ei la Ipoteza III, în privința relației dintre posibilitatea verificării reciproce și deschiderea focului. Exemplele urmăresc două dintre întâlnirile examinate: sosirea unei companii la Televiziunea Română, în noaptea de 22 spre 23 decembrie (`Partea IV, L809`), și sosirea a două elicoptere la o cazarmă din Târgoviște, la 25 decembrie (`Partea VII, L916`).

| Etapa | Conținutul | Aplicarea la Ipoteza III | Exemplu |
|---|---|---|---|
| **Protocolul datat, scris înaintea codificării** | | | |
| 1. Reformularea ipotezei | Ipoteza este reformulată ca relație între două caracteristici observabile și se precizează rezultatul care ar infirma-o | La întâlnirile dintre forțe aflate de aceeași parte: posibilitatea verificării reciproce și deschiderea focului. Rezultatul care ar contrazice ipoteza nu a fost precizat expres în protocol (capitolul 5) | O afirmație generală, potrivit căreia lipsa comunicațiilor a dus la victime, devine o întrebare precisă: s-a tras mai des în absența unui mijloc de verificare decât în prezența lui? |
| 2. Populația | Se stabilesc toate cazurile care îndeplinesc o regulă scrisă, nu numai cele deja cunoscute | 102 întâlniri: 37 cu foc și 65 fără foc | Sunt incluse atât sosirea companiei, încheiată cu foc, cât și sosirea elicopterelor, încheiată fără foc |
| 3. Regula de codificare | Se scrie criteriul după care fiecărui caz i se atribuie o categorie | Exista un mijloc de verificare: *da*, *nu* sau *neconsemnat*. Al treilea cod a fost adăugat după protocol, înaintea codificării | Sosirea companiei nu fusese anunțată: *nu*. Pentru elicoptere, măsurile de recunoaștere fuseseră stabilite în prealabil: *da*. Pentru întâlnirile la care textul nu menționează verificarea: *neconsemnat* |
| 4. Testul și pragul | Se aleg testul statistic și pragul de semnificație | Testul exact Fisher; pragul de 0,05, după corecția pentru teste multiple | Testul compară frecvența focului în două grupuri: întâlnirile fără mijloc de verificare, precum cea a companiei, și cele cu un asemenea mijloc, precum cea a elicopterelor |
| **Codificarea și calculul** | | | |
| 5. Codificarea | Cazurile sunt codificate pe texte mascate, din care au fost eliminate numele și deznodământul, de un codificator care nu cunoaște ipoteza | Două codificări, în sesiuni separate ale aceluiași model de limbaj. La 42 de întâlniri, ambele au dat același răspuns, *da* sau *nu* | Textul despre companie se oprește la sosirea ei în fața dispozitivului de apărare. Numele instituției este înlocuit cu [INSTITUȚIA 1], iar focul și victimele nu sunt menționate |
| 6. Calculul și verdictul | Se efectuează calculul, se examinează explicațiile concurente și se formulează verdictul, pe scara din capitolul 1 | Focul a fost deschis în 4 din 21 de întâlniri când verificarea era posibilă și în 17 din 21 când nu era. Verdictul: mecanism plauzibil, descris de documente | O explicație concurentă este omisiunea întâlnirilor fără foc. Dacă sursele ar fi omis 16 întâlniri fără foc în care verificarea nu era posibilă, asocierea nu ar mai fi semnificativă (capitolul 10) |

Întâlnirile provin din Părțile IV–VII ale Raportului Senatului, din secțiunile pe orașe ale rechizitoriului din 2022 și din nota SRI privind Prahova. Potrivit testului exact Fisher, probabilitatea ca o diferență cel puțin la fel de mare ca aceea observată să apară din întâmplare, adică în absența oricărei relații, este de 0,0001 (0,0003 după corecția pentru teste multiple). Limitele rezultatului sunt discutate în capitolul 10, iar cazul este prezentat etapă cu etapă în capitolul 19.

Ordinea etapelor este obligatorie pentru un test confirmator. Testele T1 și T3 au respectat-o. La T2, protocolul a omis să precizeze rezultatul care ar contrazice ipoteza (capitolul 5); omisiunea nu modifică valoarea `p`, deoarece cazurile, testul bilateral și pragul erau fixate. Testele pe județe (capitolul 8) au fost formulate după explorarea datelor, înainte ca studiul să folosească protocoale; ele descriu o asociere, dar nu o confirmă. Niciunul dintre teste nu este confirmator, deoarece ipotezele provin din același corpus. Confirmarea cere date noi și un protocol depus în prealabil într-un registru public.

Capitolele părții I sunt organizate astfel: capitolul 2 prezintă literatura din care provin procedeele, capitolul 3, sursele și seturile de date, capitolul 4, calculele, explicate pe exemple reduse, capitolul 5, folosirea unui model mare de limbaj (*Large Language Model*, LLM), denumit în continuare model de limbaj, drept codificator și erorile măsurate ale acestui procedeu, iar capitolul 6, controlul concordanței cifrelor de la o versiune la alta.

### Proveniența ipotezelor

Ipotezele nu au fost stabilite înaintea citirii corpusului. Ele au rezultat din explorarea lui și au fost selectate de autor după patru criterii. Secțiunea descrie acest parcurs, deoarece de el depinde valoarea testelor.

Explorarea a produs 29 de ipoteze de lucru, numerotate `HIP-001`–`HIP-029`. Ele au fost propuse de modelul de limbaj în cursul lecturii corpusului, la cererea autorului, fiecare într-o fișă cu enunțul, sursele și criteriul de infirmare. Primele 15 erau constatări punctuale: erori de adunare în bilanțuri, atestările termenului „terorist”, datarea unor documente diplomatice. Următoarele patru priveau violența de după 22 decembrie: asocierea cu garnizoanele, lipsa legăturilor dintre unități, cele două faze (până la 22 decembrie și după această dată) și perechile de orașe vecine. Între ultimele zece se află cazul București și verificările asupra textelor: pasajele comune, numărarea numelor, datarea primelor focuri și consumul de muniție.

Autorul a reținut o ipoteză dacă îndeplinea patru criterii. Tabelul prezintă condiția fiecăruia, aplicarea ei la Ipoteza III și câte o ipoteză care nu a îndeplinit-o.

| Criteriul | Condiția | Aplicarea la Ipoteza III | Ipoteză nereținută |
|---|---|---|---|
| 1. Perioada | Ipoteza privește violența de după 22 decembrie sau documentele care o descriu | Întâlnirile din exemplele anterioare datează din noaptea de 22 spre 23 și din 25 decembrie | `HIP-001`: detașarea armatei în economie ar fi lăsat garnizoana Timișoara fără efective la 17 decembrie |
| 2. Posibilitatea verificării | Există un test statistic, un calcul asupra textului sau un document care ar putea infirma ipoteza | Testul exact Fisher compară frecvența focului când verificarea era posibilă și când nu era | Preluarea puterii de către un grup din care ar fi făcut parte generali agenți GRU sau KGB, ipoteză examinată ulterior: apartenența este afirmată numai după 1989, fără ca vreun înscris să fie reprodus |
| 3. Generalitatea | Ipoteza privește mai multe cazuri, nu un singur oraș sau o singură eroare | Testul cuprinde 102 întâlniri | `HIP-025`: analiza detaliată a cazului Sibiu |
| 4. Unitatea | Ipoteza cuprinde o singură afirmație | Lipsa legăturilor și alarmele neverificate formează un singur mecanism (capitolul 10) | `HIP-004`: trei constatări despre frontiere, un zvon și exagerarea cifrelor victimelor |

Criteriile au fost aplicate de autor în cursul cercetării, fără a fi consemnate; formularea lor este ulterioară selecției.

Dintre cele 29 de fișe, 17 au fost grupate în cele zece ipoteze, una (`HIP-023`) este prezentată în Anexa E.8, iar 11 au fost abandonate.

| Ipoteza | Fișele din care provine |
|---|---|
| I | `HIP-018`, `HIP-016`, `HIP-024` |
| II | `HIP-019` |
| III | `HIP-017`, `HIP-007` |
| II și III, București | `HIP-020` |
| IV | `HIP-027` |
| V | `HIP-022` |
| VI | `HIP-003` |
| VII | `HIP-011`, `HIP-013` |
| VIII | `HIP-012`, `HIP-010`, `HIP-005` |
| IX | `HIP-028` |
| X | `HIP-029` |

Cele 11 fișe abandonate și motivul fiecăreia sunt enumerate în Anexa F. Două priveau represiunea de până la 22 decembrie (criteriul 1), două, un singur oraș sau o singură eroare (criteriul 3), două reuneau constatări fără legătură între ele și au fost împărțite (criteriul 4), două au fost absorbite sau înlocuite de alte ipoteze, una privea presa, iar una presupunea o intenție pe care documentele nu o dovedesc. A unsprezecea, ipoteza despre comanda disputată a armatei, a fost reexaminată ulterior și nu a fost reținută, deoarece două dintre cele trei consecințe ale ei nu s-au confirmat. Anexa F cuprinde și o ipoteză din afara celor 29 de fișe, examinată ulterior: preluarea puterii de către un grup format înainte de 1989, din care ar fi făcut parte generali agenți ai serviciilor sovietice GRU sau KGB. Ea nu a fost reținută, deoarece corpusul nu reproduce niciun înscris prin care această apartenență să poată fi verificată.

Acest parcurs limitează concluziile în mod diferit, după tipul probei. Proba deterministă (Ipotezele IV–VII) este cel mai puțin afectată: prezența unui termen într-un text sau corectitudinea unui total nu depind de momentul în care a fost pusă întrebarea; depind de el numai alegerile de calcul, adică pragurile și listele de nume, verificate prin variantele din capitolul 4. Proba statistică (Ipotezele I–III) este cea mai afectată. Ipotezele au fost formulate după citirea acelorași date pe care sunt testate, iar lista garnizoanelor a fost întocmită după cunoașterea bilanțurilor. Valorile `p` indică, de aceea, existența unei relații în date, fără a o confirma independent, iar corecția pentru teste multiple acoperă numai testele raportate, nu și încercările care le-au precedat. Variantele de calcul și repetarea pe statistica lui Marin (2010) arată că rezultatul nu depinde de un județ, de o codificare sau de o singură sursă a cifrelor; ele nu sunt confirmări independente, deoarece privesc aceleași decese. Numai testele T1–T3 au avut un protocol anterior codificării, iar ipotezele lor provin tot din explorarea corpusului. Proba documentară (Ipotezele VIII–X) este puțin afectată, deoarece concluzia ei este oricum limitată la conținutul corpusului.

O confirmare ar necesita date care nu erau cunoscute la formularea ipotezelor: o listă a garnizoanelor întocmită de alt cercetător, după un document din epocă, o codificare făcută de persoane care nu cunosc bilanțul sau alte date despre aceleași zile. Evenimentul fiind unic, testele nu pot fi repetate pe alte cazuri de același fel.

În sfârșit, ipotezele au fost propuse de un model de limbaj și selectate de un singur autor. Alt cercetător, pe același corpus, ar fi putut reține alte ipoteze, iar unele dintre cele reținute pot relua observații din literatură (capitolul 7), care poate face parte din datele de antrenare ale modelului.

## 2. Literatura metodei

Capitolul prezintă lucrările pe care se întemeiază procedeele din partea I și precizează elementele preluate din ele. Literatura istorică este discutată în capitolul 7. Fiecare secțiune, cu excepția ultimei, pornește de la o problemă practică, prezintă constatările altor cercetători și indică modificările introduse, din acest motiv, în studiul de față. Căutarea a cuprins publicații în limba engleză, accesibile liber, iar fiecare afirmație a fost verificată în textul citat. Paisprezece dintre cele optsprezece studii despre modelele de limbaj sunt citate după *preprinturi*, adică texte difuzate de autori înaintea evaluării lor de către alți specialiști.

Câțiva termeni apar aici înaintea explicației lor complete. *Codificarea* înseamnă încadrarea unui caz într-o categorie, după o regulă scrisă; categoria atribuită este *codul*, iar cel care o atribuie, om sau program, *codificatorul*. Un text *mascat* este un text din care au fost eliminate numele și deznodământul. *Bilanțul* unui oraș este numărul morților. Testul statistic indică, prin *valoarea `p`*, probabilitatea ca o diferență cel puțin la fel de mare ca aceea observată să apară din întâmplare, adică în absența oricărei relații; sub *pragul* de 0,05, rezultatul este numit semnificativ (capitolul 4). T1–T3 sunt testele, iar E1–E4, experimentele prezentate în capitolul 5.

![Figura 1 — Problemele semnalate de literatură, pe etapele analizei, și controlul adăugat pentru fiecare](../figuri/scheme/m6.png)

### Compararea automată a textelor

**Problema.** Două documente oficiale pot conține același pasaj fie deoarece unul îl reproduce pe celălalt, fie deoarece ambele folosesc o sursă mai veche. Într-un corpus de 1.400.902 cuvinte, asemenea pasaje nu pot fi identificate în totalitate prin lectură.

**Constatările literaturii.** Detectarea pasajelor reluate este un domeniu constituit al prelucrării automate a limbajului. David A. Smith și colaboratorii (2014) identifică secvențe scurte de cuvinte care apar în ambele texte, apoi compară cuvânt cu cuvânt contextul acestora. Procedeul este aplicat ziarelor americane din secolul al XIX-lea, care preluau articole unele de la altele, și proiectelor de lege din Congresul Statelor Unite. Autorii nu au dispus inițial de o listă completă a pasajelor reluate, întocmită de oameni, astfel încât proporția celor nedetectate este greu de estimat.

**Consecințe pentru studiu.** Lucrarea folosește o variantă mai simplă, cu secvențe de șapte cuvinte și pasaje de cel puțin 12 cuvinte, care poate fi reprodusă exact (capitolul 12). Nici în acest caz nu este cunoscut numărul pasajelor rămase nedetectate, iar erorile de recunoaștere optică a caracterelor din volumele SRI scanate îl măresc. Rezultatul este deci o valoare minimă a textului comun. Contribuția privește etapa următoare: pasajele sunt clasificate după cum documentul își indică sau nu sursa, iar un pasaj comun mai multor acte este considerat o singură mărturie, potrivit regulii din critica de text.

### Modelul de limbaj drept codificator

**Problema.** Un model poate încadra sute de fragmente în categorii, dar frecvența erorilor lui nu este cunoscută în prealabil.

**Constatările literaturii.** Nicholas Pangakis, Samuel Wolken și Neil Fasching (2023) au refăcut cu modelul GPT-4 27 de sarcini de codificare efectuate anterior de oameni în studii de științe sociale. Ei măsoară calitatea prin două proporții: cea a cazurilor corecte dintre cele semnalate de model (*precizia*) și cea a cazurilor identificate de model dintre cele corecte (*gradul de acoperire*). Măsura F1 le reunește într-o singură valoare, egală cu 1 în absența oricărei erori. Valoarea de mijloc a celor 27 de sarcini a fost de 0,707, dar în nouă dintre ele cel puțin una dintre cele două proporții a coborât sub 0,5. Calitatea diferă deci mult de la o sarcină la alta, iar autorii conchid că fiecare utilizare trebuie verificată prin comparație cu coduri atribuite de oameni. Hao Lin și Yongjun Zhang (2025) constată că erorile modelului sunt mai frecvente atunci când sarcina este mai complexă. Ei recomandă două eșantioane codificate de oameni, de câte 100–200 de cazuri: unul pentru îmbunătățirea instrucțiunii și altul, păstrat separat, pentru evaluarea finală.

Acordul dintre doi codificatori nu poate înlocui această verificare. Alex Liu și colaboratorii (2026) au măsurat acordul prin indicele Jaccard, care împarte numărul etichetelor comune la numărul tuturor etichetelor folosite de cei doi. Între oameni și modele, el a fost de 0,30, iar între oameni, de 0,52. Un evaluator care nu cunoștea proveniența codurilor le-a preferat totuși cu o frecvență apropiată: în 51,5% din cazuri pe cele ale oamenilor, în 48,5% pe cele automate. Un acord scăzut nu dovedește deci că răspunsurile modelului sunt greșite, iar unul ridicat nu dovedește că sunt corecte, deoarece doi codificatori pot omite constant același element.

Există și o poziție diferită. Într-un studiu despre documente istorice, Yi Ren (2026) acceptă automat codul pe care două modele îl atribuie identic, pe baza presupunerii că modele performante și independente comit rareori aceeași eroare. Presupunerea poate fi verificată numai prin coduri umane, motiv pentru care studiul de față nu o adoptă. Nici repetarea aceleiași sarcini nu este suficientă: Thomas Reiter și colaboratorii (2026) obțin un acord median de 0,91 la repetare, dar de 0,76 atunci când este schimbată forma sarcinii.

**Consecințe pentru studiu.** În experimentele pe fragmente, pentru ca sarcina să rămână simplă, codificatorul examinează o singură condiție la un moment dat; la testele T1 și T2, el a atribuit câte un cod pentru fiecare dintre mai multe întrebări (capitolul 5). Comparația cu coduri atribuite de oameni nu a fost însă efectuată, iar absența ei este limita principală a părții I. Experimentele măsoară stabilitatea codurilor și modificarea lor sub influența unor informații străine de text. Ele nu stabilesc proporția codurilor corecte.

### Folosirea codurilor în inferența statistică

**Problema.** Codurile sunt introduse apoi într-un test statistic. Dacă o parte dintre ele sunt eronate, concluzia testului poate fi, la rândul ei, eronată.

**Constatările literaturii.** Joachim Baumann și colaboratorii (2025) au verificat 2.361 de ipoteze pe coduri produse de 18 modele. Chiar și cu cele mai performante, concluzia a fost greșită în circa 31% din cazuri. Rezultatele apropiate de pragul de semnificație au fost deosebit de nesigure, deoarece modificarea câtorva coduri era suficientă pentru ca ele să treacă de o parte sau de alta a pragului. Naoki Egami și colaboratorii (2023) prezintă un exemplu simulat, în care nouă din zece coduri sunt corecte. Un interval de încredere de 95% ar trebui să cuprindă valoarea adevărată în 95 de studii din 100. În exemplul lor, din cauza codurilor greșite, el o cuprinde numai în 40. Autorii propun o corecție, care cere ca o parte dintre cazuri, extrase la întâmplare, să fie codificate și de experți.

**Consecințe pentru studiu.** Testul, pragurile și cele mai multe variante de control au fost fixate înaintea noii codificări, pentru ca ele să nu fie alese după rezultatul ei; variantele adăugate ulterior sunt marcate ca atare. Totuși, la redactarea protocolului erau cunoscute bilanțurile și prima codificare, făcută de autor (capitolul 5). Toate rezultatele calculelor sunt publicate în directorul `teste/referinta/`. Corecția propusă de Egami și colaboratorii nu a putut fi aplicată, deoarece nu există cazuri codificate de experți. Rezultatul testului T1, obținut pe numai 12 orașe, este considerat, din aceste motive, exploratoriu, adică o indicație care trebuie verificată pe alte date, deși valoarea `p` se află sub prag (capitolul 9).

### Cunoașterea prealabilă a deznodământului

**Problema.** Un model este antrenat pe texte care relatează și deznodământul evenimentelor. La codificarea unui document din decembrie 1989, el poate dispune de informații despre evenimentele ulterioare, iar răspunsul lui poate proveni din aceste informații, nu din document.

**Constatările literaturii.** Problema a fost studiată mai ales în finanțe: un model care evaluează o știre veche despre o firmă poate cunoaște evoluția ulterioară a prețului acțiunilor ei. Joseph Engelberg și colaboratorii (2026) elimină din text numele și indiciile, cer modelului, într-o altă conversație, să identifice firma și repetă operația până când identificarea eșuează. Firma era identificată inițial în 11,3% din cazuri, iar la sfârșit în 0,11%, proporție care nu o depășește pe cea așteptată din întâmplare. Ke Wu și colaboratorii (2026) arată că simpla eliminare automată a numelor nu este suficientă: firma a fost recunoscută în continuare în 66,88% din cazuri. Ei observă și că mascarea poate înlătura informații necesare interpretării. Scăderea performanței unui model după mascare poate proveni, așadar, din pierderea acestor informații, nu din înlăturarea influenței cunoștințelor anterioare.

Alte două studii disting cunoștințele modelului de folosirea lor. Zhenyu Gao, Wenxi Jiang și Yutong Yan (2026) îi cer să indice evenimentele petrecute, fără a-i furniza textul. Haozhe Jia (2026) îi furnizează aceleași date economice și modifică numai data care le este atribuită. Cele două aspecte se dovedesc distincte: efectul cel mai mare al unei date false apare la un model care recunoaște perioada în numai 20% din cazuri.

Claudiu Creanga și Liviu P. Dinu (2026) urmăresc aceeași problemă pe izvoare istorice. Șase modele apreciază temperatura descrisă în citate germane din cinci secole, iar la toate eroarea crește odată cu anul. Tendința rămâne aproape neschimbată după eliminarea datelor calendaristice din text, ceea ce autorii explică prin cunoștințe despre prezent aplicate trecutului. În medicină, Misaki Matsuura și colaboratorii (2026) pun modelelor aceeași întrebare cu și fără evoluția ulterioară a pacientului: cunoașterea ei modifică răspunsurile, iar ascunderea ei reduce abaterea fără să scadă exactitatea.

**Consecințe pentru studiu.** Experimentul E1 măsoară recunoașterea orașului, iar E2, influența informației asupra codului. Rezultatul diferă de cel semnalat de Jia. În studiul acestuia, un model care recunoștea rar perioada era puternic influențat de data falsă; în cel de față, orașul este recunoscut în 24,2% dintre răspunsuri, iar limita superioară a intervalului de 95% (29,1%) depășește pragul de 15% din protocol, dar informația adăugată nu modifică sistematic codurile. Cele două studii măsoară mărimi diferite, astfel încât comparația este numai orientativă. E2 măsoară numai efectul informației adăugate, nu și pe cel al cunoștințelor pe care le descriu Creanga și Dinu. Procedeul lui Engelberg și al colaboratorilor nu a fost preluat integral, deoarece cuprinde și reformularea textului, care ar fi modificat o sursă istorică.

### Influența informațiilor exterioare textului

**Problema.** Același text poate primi alt cod dacă modelului i se comunică autorul lui, locul la care se referă sau punctajul primit anterior.

**Constatările literaturii.** Sebastian Vallejo Vera și Hunter Driggers (2025) atribuie aceleași declarații unor partide diferite. Când declarația este atribuită partidului austriac de extremă dreapta FPÖ, probabilitatea ca modelul să o considere negativă crește cu 17,2 puncte procentuale. Efectul apare la modele și atunci când declarația este atribuită unui partid de centru, ceea ce nu se constată la codificatorii umani. Ante Kapetanovic și colaboratorii (2026) comunică modelelor un punctaj anterior mic, fără legătură cu calitatea textului, iar la șapte din opt evaluarea scade. Massi-Nissa Abboud și colaboratorii (2026) studiază conflictele internaționale și înlocuiesc numele țărilor. Înlocuirea nu este suficientă: pentru perechile de țări aflate în conflict activ, unul dintre modele le recunoaște pe amândouă în 45% din cazuri. Când sunt ascunse și celelalte indicii, proporția scade la 10%. Drept termen de comparație, ei folosesc țări inexistente.

Wenchang Wang și Yue Song (2026) precizează condițiile în care modelul răspunde din cunoștințele proprii, nu din text. Modelele urmează textul atunci când acesta le contrazice cunoștințele, dar unul dintre cele trei modele testate completează răspunsul din cunoștințele proprii atunci când textul nu conține informația. Răspunsurile astfel completate sunt de regulă adevărate. O verificare a faptelor nu le poate depista, deoarece eroarea nu privește faptul, ci atribuirea lui unui document care nu îl conține.

Istoria României face obiectul studiului lui Matei-Iulian Cocu, Răzvan-Cosmin Cristia și Adrian Marius Dumitran (2025). Autorii adresează modelelor aceleași întrebări controversate în patru limbi și constată că poziția exprimată depinde de forma întrebării. Modelele nu primesc însă un document, astfel încât rezultatul privește răspunsurile lor, nu citirea unei surse.

**Consecințe pentru studiu.** Au fost preluate patru controale: o localitate inexistentă, un număr fără legătură cu tema, repetarea codificării fără nicio informație și gruparea fragmentelor după claritatea cu care descriu condiția. Rolul lor este explicat, pe exemple, în capitolul 5.

### Influența rezultatului așteptat asupra codificatorilor umani

**Problema.** Influența rezultatului așteptat nu este specifică modelelor. Ea a fost studiată mai întâi la oameni.

**Constatările literaturii.** Luke Holman și colaboratorii (2015) compară 83 de perechi de studii biologice asemănătoare. În fiecare pereche, unul dintre studii este *orb*, în terminologia cercetării: cei care efectuau măsurătorile nu cunoșteau rezultatul așteptat. În celălalt studiu, această măsură nu fusese luată. În 63% dintre perechi, efectul raportat este mai mare în al doilea studiu, în care rezultatul așteptat putea fi cunoscut. Reunind toate rezultatele, autorii estimează diferența la circa 27%.

**Consecințe pentru studiu.** Codificatorilor automați nu li s-a comunicat ipoteza (capitolul 5), iar aceeași regulă s-ar aplica unor codificatori umani.

![Figura 2 — Rezultate publicate privind codificarea cu modele de limbaj, recunoașterea textelor fără nume și influența rezultatului așteptat asupra codificatorilor umani](../figuri/scheme/m7.png)

### Elemente preluate și contribuții proprii

Schemele experimentelor E1 și E2 existau înaintea acestui studiu și nu sunt prezentate drept noi. Tabelul distinge elementele preluate de cele adăugate.

| Procedeul | Lucrări anterioare | Contribuția studiului | Limita |
|---|---|---|---|
| Compararea textelor (capitolul 12) | Smith et al. 2014 | Clasificarea pasajelor după atribuire; textul comun, considerat o singură mărturie | Parafrazele nu sunt detectate |
| Recunoașterea textului mascat (E1) | Engelberg et al. 2026; Wu et al. 2026; Abboud et al. 2026 | Un prag stabilit în prealabil, de care depinde denumirea procedurii; corelația dintre bilanțul orașului ales și cel real | Recunoașterea este măsurată, nu înlăturată |
| Varierea informației furnizate modelului (E2) | Jia 2026; Vallejo Vera și Driggers 2025; Kapetanovic et al. 2026 | Un bilanț comunicat fără numele orașului, pentru ca efectul lui să fie separat de cel al numelui | Cunoștințele anterioare ale modelului nu sunt modificate |
| Acordul (E3) | Pangakis et al. 2023; Liu et al. 2026 | Repetarea cu un model al altui producător | Fără codificatori umani |
| Legătura cu un test statistic (E4) | Baumann et al. 2025; Egami et al. 2023 | Un test deja raportat, refăcut pe fragmente | Opt orașe la Claude și șapte la Gemini, sub minimul de zece cerut de protocol |

Separarea deznodământului de restul cazului a fost aplicată în medicină (Matsuura et al. 2026). Căutarea efectuată nu a identificat însă niciun studiu în care numărul victimelor să fie separat de identitatea locului și niciun studiu de acest fel pe izvoare istorice în limba română. Căutarea nu a fost exhaustivă, astfel încât absența nu dovedește noutatea.

---

## 3. Corpusul și auditul surselor

![Figura 3 — Etapele de lucru: corpus, ipoteze, protocol și codificare, verificare după tipul probei, verdict, control și evaluare](../figuri/fig5_metodologie_pipeline.png)

### Corpusul

Corpusul este ansamblul textelor examinate, delimitat înaintea verificării ipotezelor. Orice afirmație a lucrării despre surse privește numai aceste texte, nu întreaga arhivă a evenimentelor. Textele incluse în *repository*, directorul public al proiectului, pot fi descărcate de acolo împreună cu datele și programele.

Au fost analizate 43 de surse, însumând 1.400.902 cuvinte. Dintre acestea, 33 de texte (714.376 de cuvinte) sunt incluse în repository, iar alte 10 surse (686.526) sunt indicate prin link. Rechizitoriul din 2022 nu este inclus deoarece conține date ale unor persoane private, iar celelalte nouă surse, din cauza drepturilor de autor, a drepturilor editoriale ori a condițiilor de republicare: Raportul Tismăneanu, trei traduceri CEDO, o transcriere a teleconferinței din 17 decembrie și patru surse străine (trei ediții de documente și o mărturie). Fondul SRI 11408, alcătuit din 13 volume, numite în lucrare Vol. 1–13, reprezintă 22,1% din cuvinte. Volumele SRI sunt scanate, iar textul lor a fost obținut prin recunoaștere optică a caracterelor (OCR): un program transformă imaginea paginii în litere și poate confunda, de exemplu, 1 cu 7. Din acest motiv, tabelele esențiale din Vol. 9 au fost verificate vizual pe scanuri. Raportul Senatului este citat după o republicare online neoficială (Ziariști Online), care nu a fost comparată cu originalul; Partea a VIII-a se declară preluată, în parte, din raportul personal al senatorului Sergiu Nicolaescu. Un control parțial este posibil prin rechizitoriul din 2019, care citează Raportul: pasajele pe care le atribuie acestuia sau documentelor aflate în el, însumând 2.543 de cuvinte, se regăsesc în textul de lucru.

Volumele SRI au devenit publice la 22 decembrie 2022, când instituția a anunțat declasificarea lor. Aceasta nu este însă data la care conținutul lor a ajuns la anchetatori: dosarul s-a format din corespondența cu Comisia senatorială, în 1991 și 1992 ([Agerpres](https://agerpres.ro/justitie/2022/12/22/sri-declasifica-dosarul-intern-al-revolutiei-hellvig-semn-ca-statul-trebuie-sa-condamne-deplin-comun--1034084), 22 decembrie 2022). Folosirea lor are trei limite. Cele mai multe note au fost redactate după evenimente, de instituția care a preluat o parte din atribuțiile Securității. Alegerea documentelor îi aparține. Numele ofițerilor sunt ascunse ([G4Media](https://www.g4media.ro/ultima-ora-sri-a-declasificat-dosarul-intern-al-revolutiei-din-1989-documentele-pot-fi-consultate-online.html), 22 decembrie 2022), astfel încât relatările nu pot fi puse în legătură cu persoane.

Sursele sunt grupate după momentul redactării: `T0` (decembrie 1989, cu excepția studiului introductiv și a unei note ulterioare din edițiile de documente), `T1` (SRI, 1991–1992), `T2` (Raportul Senatului, 1994, și o sentință a Curții Supreme de Justiție, 1999) și `T3` (2006–2022). Aceste sigle nu au legătură cu testele T1–T3 din capitolul 5. Clasificarea separă documentele contemporane de reconstituirile ulterioare. Cele patru straturi cuprind 47.710, 310.090, 313.585 și, respectiv, 729.517 cuvinte. Încadrarea se face pe volum; unele volume SRI cuprind și note redactate în decembrie 1989, precum seria `UM 0617`, semnalate ca atare în text.

![Figura 4 — Corpusul, după momentul redactării și după locul în care se află textul](../figuri/scheme/m8.png)

### Surse complementare

Sursele complementare nu fac parte din corpus și nu intră în numărul de cuvinte sau în testele principale; sunt citate prin link (Anexa C). Ele sunt separate după emitent. *Oficial* este documentul emis de o instituție a statului, chiar dacă a devenit public prin presă sau pe un blog; *neoficiale* sunt lucrările de autor, articolele de presă și textele de pe bloguri. Distincția indică instituția sau persoana care răspunde de text, nu adevărul afirmațiilor lui.

**Documente oficiale.** Din această categorie fac parte ordonanțele din 2010 și 2015, sinteza Parchetelor Militare din 1992, încheierea Înaltei Curți din 2024, tabelul de frontieră al Ministerului de Interne din 1991, stenograma refăcută a teleconferinței din 20 decembrie 1989, șase decrete ale CFSN din 26–30 decembrie 1989, datele recensământului din 1992, constatările Institutului Central pentru Tehnică Militară din 1990, sinteza militară din 1991, fragmentele din *Sinteza Parchetelor Militare (1990–1994)*, document diferit de sinteza din 1992, și scanările din dosarul penal. Rechizitoriul din 2019 este folosit în două forme: extrasul anonimizat, inclus în corpus și citat prin linii (`OFF-2019 L…`), și volumul I integral, de 501 pagini, difuzat ulterior de presă și neinclus în repository deoarece conține date personale. Acesta este sursă complementară, în primul rând pentru măsurătorile Ipotezelor IV și V, și este citat prin pagina fișierului PDF (`OFF-2019-I, p. N`, [*Luju*](https://luju.ro/static/files/2021/martie/26/rechizitoriu_Revolutia_1989.pdf)). Ordonanța din 2015 și recensământul sunt publicate de instituțiile emitente; accesul la celelalte este, în cea mai mare parte, indirect. Ordonanța din 2010 a fost transcrisă de Marius Mioc în 154 de episoade, cu omisiuni semnalate; originalul nu a putut fi consultat. Sinteza militară și scanările provin de pe două bloguri, publicate sub numele Richard Andrew Hall și Roland O. Thomasson; Thomasson este pseudonimul lui Hall, potrivit propriei declarații (Thomasson 2025, p. 75, n. 1; capitolul 7). Hall susține existența teroriștilor, iar selecțiile lui pot reflecta această poziție. O piesă publicată poate dovedi existența și conținutul unui document, nu frecvența unui fenomen în dosar. Rapoartele de unitate sunt tratate ca afirmații ale părții care le-a redactat.

**Surse neoficiale.** Cea mai folosită este cartea lui Romeo Bălan, *Victimele Revoluției. Timișoara – 1989* (`Bălan 2011`). Autorul a instrumentat, ca procuror militar, cauze privind evenimentele, dar cartea nu este un act al Parchetului. Ea descrie caz cu caz decesele de la Timișoara, după dosare care nu au putut fi consultate pentru acest studiu. Servește codificării celor 22 de decese de după 22 decembrie (Ipoteza X), datării primului foc la Timișoara (Ipoteza IX) și unei variante de calcul privind armele distribuite civililor (Ipoteza II). Ea nu este citată în susținerea niciunui verdict și a niciunei probe principale. Din aceeași categorie fac parte comentariul lui Roland O. Thomasson la rechizitoriul din 2019 și articolele enumerate în bibliografie, la punctul I.4.

Nici corpusul nu este alcătuit numai din acte oficiale: el cuprinde mărturia lui Bernard Marshall, fost angajat al ambasadei britanice, și studiul lui Thomas Blanton, care însoțește documentele sovietice din *CWIHP Bulletin*.

### Sistemul de citare

Sursele sunt citate în text printr-un cod format, de regulă, din tipul și anul documentului (de exemplu, `OFF` pentru actele oficiale), urmat de linia din fișierul-text (`OFF-2019 L2551`) sau de pagina documentului (`OFF-2022, p. 250`). Codurile înlocuiesc notele de subsol, deoarece permit verificarea automată a citatelor; titlurile complete se află în Anexa C. Numerotarea liniilor aparține fișierelor din repository, nu documentelor originale. Literatura secundară este citată prin autor și an, iar articolele de presă, prin publicație și link.

Bibliografia (Anexa H) urmează normele de citare ale Academiei Române, în varianta recomandată de Facultatea de Istorie a Universității din București: titlul cu italice, apoi locul, editura și anul, cu izvoarele separate de lucrări. Pentru sursele electronice este indicată data accesării.

### Setul de date județean

Fișierul `date/dataset_42_judete_1989.csv` cuprinde, pentru fiecare județ, efectivele teritoriale ale Securității la 22 decembrie (SRI, Vol. 9), morții din cele două faze, răniții de după 22 decembrie și trei caracteristici codificate de autor cu 1 (da) sau 0 (nu): garnizoană majoră, distribuire de arme către civili, distrugere de arhive. Prima fază este cea a represiunii, de la 16 decembrie până la plecarea lui Nicolae Ceaușescu, la 22 decembrie, ora 12:06; a doua începe după acest moment. O garnizoană este considerată *majoră* dacă în județ se afla un comandament de armată, de divizie sau de marină, o bază aeriană importantă, o școală militară de ofițeri ori unități de blindate sau de rachete antiaeriene. Îndeplinesc această condiție 18 dintre cele 40 de județe din provincie (Anexa A.1); în fișier, valoarea 1 o au și Bucureștiul și Ilfovul, tratate separat (capitolul 11). Încadrarea Galațiului poate fi discutată, iar calculele sunt refăcute și cu el printre garnizoanele majore (capitolul 4). În cazul armelor, valoarea zero înseamnă că distribuirea nu este consemnată, nu că a lipsit. Morții și răniții de după 22 decembrie provin din rechizitoriul din 2019, iar totalurile județene însumează 853 de morți și 2.157 de răniți. Pentru prima fază sunt incluse toate decesele consemnate de surse înaintea plecării lui Nicolae Ceaușescu, indiferent de partea căreia îi aparțineau victimele: 164 de morți (116 în provincie și 48 în București), cu unsprezece mai mulți decât cei 153 reținuți în ambele rechizitorii (`OFF-2019 L2551`; `OFF-2022, p. 250`); diferența privește numai comparația dintre cele două faze (Anexa A.1).

Cifrele din 2022, 857 de morți și 2.382 de răniți, nu au fost introduse în set, deoarece volumul public nu le repartizează pe județe, iar intervalul lor este altul: 22 decembrie, ora 16:00 – 30 decembrie (`OFF-2022, p. 123`). Cum bilanțul primei faze se oprește la ora 12:06 (p. 250), cele 3 ore și 54 de minute intermediare, în care se situează o parte dintre victimele de la Sibiu (p. 66), nu aparțin formal niciunuia dintre cele două totaluri.

### Seturile de date

Setul județean este numai unul dintre cele reunite sau create pentru acest studiu. Repository-ul cuprinde 31 de tabele, prezentate mai jos după conținut. Coloana *Originea* indică tipul de verificare posibil pentru fiecare. O cifră *preluată* poate fi confruntată cu documentul, iar una *calculată* poate fi obținută din nou, cu scriptul și cu textele-sursă. Una *codificată* este o încadrare după o regulă scrisă, deci o judecată care poate fi contestată. *Codificat separat* înseamnă că încadrarea a fost făcută de instanțe ale unui model de limbaj care nu primiseră ipoteza și bilanțul (capitolul 5).

| Setul | Fișierele | Rânduri | Originea | Folosit la |
|---|---|---:|---|---|
| **Județele** | `dataset_42_judete_1989.csv` | 42 | Preluat; trei caracteristici, codificate de un singur codificator | Ipotezele I și II |
| **Populația urbană în 1992** | `populatie_urbana_1992.csv` | 42 | Preluat | Ipoteza I |
| **Decesele pe județe și pe zile, a doua statistică** | `decese_marin_2010.csv` | 44 | Preluat | Ipoteza I, repetarea testului |
| **Dispozitivul militar din București și Ilfov** | `dataset_bucuresti_dispozitiv_1989.csv` | 31 | Preluat; gruparea pe zone aparține autorului | București |
| **Textele mascate** | `texte_mascate/pachete.csv`; `texte_mascate/fragmente.csv` | 18; 229 | Extras din surse și mascat | Ipoteza II; experimentele E1–E4 |
| **Condițiile din orașe și bilanțurile lor** | `teste_v4/t1_coduri.csv`; `teste_v4/t1_bilant.csv` | 54; 18 | Codificat separat; bilanțurile, preluate | Ipoteza II |
| **Întâlnirile dintre forțe proprii** | `teste_v4/t2_episoade.csv` | 102 | Codificat separat; deznodământul, notat de cel care a pregătit textele | Ipoteza III |
| **Decesele din ordonanța din 2015** | `decese_ordonanta_2015_agregat.csv`; `teste_v4/t3_coduri.csv`; `teste_v4/t3b_diferente.csv` | 19; 72; 19 | Codificat de un singur codificator; un eșantion, codificat și separat | București |
| **Decesele de la Timișoara** | `decese_timisoara_post22.csv` | 22 | Codificat de un singur codificator | Ipoteza X |
| **Pasajele comune, clasificate** | `clasificare_pasaje_senat_rechizitoriu.csv`; `clasificare_pasaje_senat_rechizitoriu_2019_integral.csv`; `clasificare_pasaje_senat_rechizitoriu_2022.csv` | 91; 178; 109 | Pozițiile, calculate; categoria, codificată de un singur codificator | Ipoteza IV |
| **Pozițiile pasajelor comune** | `pozitii_text_comun.csv`; `pozitii_text_comun_2019_integral.csv`; `pozitii_text_comun_sinteza1992.csv` | 602; 1.338; 65 | Calculat | Ipoteza IV |
| **Mențiunile actorilor-cheie** | `mentiuni_actori_rapoarte.csv` | 26 | Calculat; trei coloane, completate de autor | Ipoteza V |
| **Conducerea la nivel central** | `comanda_centrala_1989.csv` | 27 | Extras din surse de autor, cu fragmentul literal | Ipoteza II, Anexa E.3 |
| **Totalurile de victime citite** | `totaluri_citite.csv` | 21 | Semnalat de program, încadrat la lectură | Ipoteza VII |
| **Răspunsurile modelelor de limbaj** | `experimente_v4/e1.csv`; `experimente_v4/e1_bilant.csv`; `experimente_v4/e2.csv`; `experimente_v4/strat.csv`; `experimente_v4/fragmente_agregat.csv` | 868; 72; 4.066; 229; 54 | Răspunsuri primite; ultimul tabel, calculat | Experimentele E1–E4 |
| **Controalele rezultatelor** | `controale_text.csv`; `controale_statistice.csv`; `controale_documentare.csv` | 34; 74; 43 | Calculat | Capitolele 9–18 |
| **Textele între ghilimele care nu sunt citate** | `citate_exceptii.csv` | 38 | Declarat de autor | Verificarea citatelor |

*Fișierele se află în directorul `date/`, cu excepția celor din `texte_mascate/`. Numerele sunt în ordinea fișierelor.*

În unele tabele, numărul rândurilor nu coincide cu numărul cazurilor. Cele 4.066 de răspunsuri din `e2.csv` privesc aceleași 229 de fragmente, iar cele 19 rânduri ale ordonanței din 2015 sunt totaluri care însumează 620 de decese. Descrierile individuale ale acestor decese nu sunt publicate, pentru protecția persoanelor, și nici lista numelor înlocuite la mascare. Fișierul `date/DICTIONAR.md` explică fiecare coloană și fiecare cod, iar `date/ATRIBUIRE_SI_SURSE.md` indică proveniența datelor. Tabelul relațiilor dintre actori, din care este generată pagina *Actori* a site-ului, nu este publicat ca fișier și nu intră în niciun calcul.

### Obiectul și limitele auditului automat

Auditul verifică dacă fiecare citat există în sursa indicată. El a fost introdus deoarece versiunile anterioare conțineau formulări între ghilimele care nu se aflau în documente (Anexa D).

Procedeul este ilustrat de un exemplu. Capitolul 19 citează fraza „Sosirea subunităţii a fost interpretată de apărători ca acţiune teroristă şi ca urmare au deschis focul asupra acestora”, cu trimiterea Partea VII, L679. Programul deschide fișierul cu Partea a VII-a a Raportului Senatului și caută fraza la linia 679, precum și în cele cinci linii de deasupra și de dedesubt. Înaintea comparației, ambele texte sunt *normalizate*: majusculele devin litere mici, iar diacriticele și semnele de punctuație sunt ignorate, pentru ca o virgulă sau un ț scris diferit să nu împiedice recunoașterea unui citat corect. Dacă fraza lipsește, citatul este semnalat și trebuie corectat sau eliminat.

Două scripturi, adică două programe, compară citatele cu sursele. Ambele normalizează textul, împart fiecare citat la punctele de omisiune și caută segmentele de cel puțin 12 caractere la locul indicat, cu o toleranță de cinci linii. Scriptul `audit_corpus.py` controlează fișele de ipoteză, documente separate în care sunt adunate dovezile fiecărei ipoteze, și extrasele din directorul `extractii/`. Fișele cuprind 194 de *ancore*, adică trimiteri la un loc precis dintr-o sursă. Dintre ele, 193 însoțesc un citat, căutat automat la locul indicat, iar una, din fișa `HIP-003`, indică o numărătoare de cuvinte, refăcută de scriptul `analyze_pillar2_pillar3.py`. Dintre ancorele cu citat, 49 privesc surse neincluse în repository și pot fi verificate numai după descărcarea acestora.

Scriptul `audit_citate.py` controlează textele puse între ghilimele în lucrare, cu excepția Anexei D, și în paginile site-ului, cu excepția tabelelor de erată. Trimiterile la pagini au o toleranță de o pagină, iar citatele mai scurte de 12 caractere, 54 la număr, sunt căutate numai la locul indicat. Dintre cele 650 de ocurențe (317 în lucrare și 333 pe site), 492 reproduc surse și au fost regăsite la locul indicat; pentru 278 dintre acestea este nevoie de texte neincluse în repository. Celelalte 158 sunt titluri, nume de cauze, termeni discutați și formulări proprii, precum și șase ocurențe pentru care nu există un text de comparație. Toate sunt declarate, cu motivul, în `date/citate_exceptii.csv`. În 38 de cazuri, comparația s-a făcut cu transcrieri de lucru ale unor scanări, iar pasajele au fost confruntate separat cu imaginea. **Verificarea stabilește numai că textul citat există în sursă, la locul indicat.**

![Figura 5 — Verificarea unui citat: textul din lucrare, locul indicat din sursă și comparația lor, urmate de rezultatul pentru toate citatele](../figuri/scheme/m9.png)

Interpretarea, contextul omis, exactitatea transcrierii OCR și fidelitatea republicării Raportului Senatului față de original rămân în afara verificării. Nu sunt controlate parafrazele, cifrele preluate din surse fără ghilimele și textul planșelor. Unele texte-sursă nu au diacritice, iar în citatele preluate din ele diacriticele au fost adăugate; comparația nu ține seama de această diferență. Când o ancoră indică mai multe pasaje, citatul este căutat în tot intervalul dintre ele, astfel încât verificarea este mai puțin strictă. O recitire independentă, în context, a tuturor ancorelor nu a fost efectuată. Piesele citate sub forma `Dosar` au fost reverificate numai după notele de lucru.

---

## 4. Procedeele statistice și deterministe

### Procedeele de calcul și scripturile

Secțiunea explică procedeele folosite în lucrare pentru cititorii fără pregătire statistică. Fiecare procedeu este aplicat mai întâi pe un exemplu redus, care poate fi refăcut manual, apoi este prezentat rezultatul din lucrare. Exemplele servesc numai explicației și nu constituie probe; cifrele lor sunt calculate de scriptul `exemple_metodologie.py`. Primele procedee verifică dacă două fapte apar împreună mai frecvent decât ar rezulta din întâmplare: testul prin permutare, rangurile, corelația și corecția pentru teste multiple. Următoarele verifică dacă rezultatul se menține la schimbarea condițiilor de calcul: controlul prin populație și variantele de codificare. Celelalte privesc limitele concluziilor care pot fi formulate, gradul de acord dintre doi codificatori și compararea textelor. Specificațiile tehnice se află în secțiunea următoare, care poate fi omisă de cititorul interesat numai de rezultate.

Calculele pe județe folosesc cele 40 de județe din provincie; Bucureștiul și Ilfovul sunt tratate separat (capitolul 11). Primele trei exemple folosesc aceleași cinci județe din sud-estul țării. Potrivit codificării din lucrare, Brăila și Buzăul aveau garnizoane majore, iar Ialomița, Galațiul și Tulcea nu aveau; criteriile după care o garnizoană este considerată majoră sunt enunțate în capitolul 3, secțiunea *Setul de date județean*.

| Județ | Garnizoană majoră | Cadre de Securitate | Morți după 22 decembrie |
|---|---|---:|---:|
| Brăila | da | 95 | 35 |
| Buzău | da | 86 | 26 |
| Ialomița | nu | 64 | 6 |
| Galați | nu | 147 | 2 |
| Tulcea | nu | 78 | 0 |

**Testul prin permutare și valoarea `p`.** Testul arată cât de frecvent ar apărea, numai din întâmplare, o diferență cel puțin la fel de mare ca aceea observată între două grupuri de județe. Calitatea de județ cu garnizoană este redistribuită între județe, iar diferența este recalculată la fiecare redistribuire.

*Exemplu de calcul.* Media este (35 + 26) / 2 = 30,50 morți în cele două județe cu garnizoane majore și (6 + 2 + 0) / 3 = 2,67 în celelalte trei. Diferența este de 27,83. Dacă garnizoana nu ar avea nicio legătură cu numărul morților, această calitate ar fi putut reveni oricărei alte perechi. Din cinci județe se pot forma zece perechi:

| Perechea | Media perechii | Media celorlalte trei | Diferența, fără semn |
|---|---:|---:|---:|
| **Brăila și Buzău (reală)** | **30,50** | **2,67** | **27,83** |
| Galați și Tulcea | 1,00 | 22,33 | 21,33 |
| Ialomița și Tulcea | 3,00 | 21,00 | 18,00 |
| Ialomița și Galați | 4,00 | 20,33 | 16,33 |
| Brăila și Ialomița | 20,50 | 9,33 | 11,17 |
| Brăila și Galați | 18,50 | 10,67 | 7,83 |
| Brăila și Tulcea | 17,50 | 11,33 | 6,17 |
| Buzău și Ialomița | 16,00 | 12,33 | 3,67 |
| Buzău și Tulcea | 13,00 | 14,33 | 1,33 |
| Buzău și Galați | 14,00 | 13,67 | 0,33 |

O singură pereche din zece, cea reală, produce o diferență de cel puțin 27,83. Valoarea `p` este această proporție: 1 / 10 = 0,10. La un număr atât de mic de județe, `p` nu poate coborî sub 0,10, indiferent de mărimea diferenței.

*Rezultatul din lucrare.* Cele 18 garnizoane majore pot fi distribuite între cele 40 de județe în circa 113 miliarde de moduri, un număr prea mare pentru un calcul integral. Scriptul extrage aleatoriu 20.000 dintre acestea. Diferența reală este 19,28 − 1,18 = 18,10 morți; o singură extragere a produs o diferență cel puțin egală. Prin urmare, `p` = (1 + 1) / (20.000 + 1) = 0,0001; unitatea adăugată reprezintă împărțirea reală, inclusă și ea între cele posibile.

![Figura 6 — Testul prin permutare, pe datele din lucrare: fiecare bară indică numărul împărțirilor aleatorii ale garnizoanelor, dintre cele 20.000, care au produs diferența respectivă; linia continuă este diferența reală, iar cea întreruptă, aceeași diferență cu semn opus](../figuri/scheme/m1.png)

Prin convenție, un rezultat este numit *semnificativ statistic* dacă `p` este mai mic decât 0,05, adică dacă, în absența oricărei relații, o diferență cel puțin la fel de mare ar apărea în mai puțin de un caz din douăzeci. Testul este *bilateral*: diferențele sunt luate în calcul indiferent de semn. Valoarea `p` nu este probabilitatea ca ipoteza să fie falsă, nu măsoară mărimea diferenței și nu indică o cauză.

**Rangurile (`p_rank`).** O medie poate fi determinată de un singur bilanț foarte mare. Pentru a evita acest efect, numărul morților este înlocuit cu locul județului în ordinea descrescătoare a bilanțurilor.

*Exemplu de calcul.* În exemplul celor cinci județe, Brăila ocupă locul 1, Buzăul locul 2, Ialomița locul 3, Galațiul locul 4 și Tulcea locul 5. Locul mediu este (1 + 2) / 2 = 1,5 pentru județele cu garnizoane majore și (3 + 4 + 5) / 3 = 4 pentru celelalte.

La un bilanț ipotetic de 350 de morți la Brăila, în loc de 35, media grupului ar crește de la 30,5 la (350 + 26) / 2 = 188. Brăila ar rămâne însă pe locul 1, iar locul mediu ar fi tot 1,5. Județelor cu același bilanț li se atribuie media locurilor ocupate: Aradul și Timișul, cu câte 19 morți, ocupă în ordinea provinciei locurile 6 și 7 și primesc fiecare valoarea (6 + 7) / 2 = 6,5.

![Figura 7 — Rangurile, pe exemplul celor cinci județe: un bilanț excepțional modifică media, dar nu și locul mediu](../figuri/scheme/m10.png)

*Rezultatul din lucrare.* Sibiul și Brașovul însumează 154 dintre cei 373 de morți din provincie, adică 41,3%, astfel încât mediile depind în mare măsură de aceste două județe. Testul prin permutare este aplicat, de aceea, și locurilor: locul mediu este 12,2 pentru județele cu garnizoane majore și 27,3 pentru celelalte. Notația `p_mean` desemnează valoarea `p` a testului aplicat mediilor, iar `p_rank`, valoarea `p` a testului aplicat locurilor. Ambele sunt 0,0001; prin urmare, asocierea nu se datorează numai celor două bilanțuri excepționale.

**Corelația (`ρ` și `r`).** Coeficientul de corelație indică măsura în care două mărimi variază împreună. Pentru coeficientul Spearman, `ρ`, calculat din locuri, valoarea 1 înseamnă că ordinea județelor este identică pentru ambele mărimi, −1, că este exact inversă, iar 0, că nu există o tendință comună. Coeficientul Pearson, `r`, calculat din valori, se interpretează în același mod, dar atinge 1 numai dacă relația dintre cele două mărimi este exact liniară și crescătoare, adică dacă punctele care reprezintă județele se află pe o dreaptă ascendentă.

*Exemplu de calcul.* Se compară locul fiecărui județ după numărul cadrelor de Securitate cu locul după numărul morților:

| Județ | Cadre (locul) | Morți (locul) | Diferența dintre locuri | Pătratul diferenței |
|---|---:|---:|---:|---:|
| Galați | 147 (1) | 2 (4) | 3 | 9 |
| Brăila | 95 (2) | 35 (1) | 1 | 1 |
| Buzău | 86 (3) | 26 (2) | 1 | 1 |
| Tulcea | 78 (4) | 0 (5) | 1 | 1 |
| Ialomița | 64 (5) | 6 (3) | 2 | 4 |

Suma pătratelor este 9 + 1 + 1 + 1 + 4 = 16. Formula este `ρ` = 1 − (6 × suma pătratelor) / [*n* × (*n*² − 1)], unde *n* este numărul județelor, iar 6, o constantă. Rezultă 1 − (6 × 16) / (5 × 24) = 1 − 96 / 120 = 0,20. Tendința comună este slabă. Coeficientul `r` se calculează direct din valori, nu din locuri, și este mai sensibil la cazurile atipice: în acest exemplu este −0,12, iar după excluderea Galațiului, județul cu cele mai multe cadre și numai doi morți, ar fi 0,82.

![Figura 8 — Corelația de rang: locul fiecărui județ după numărul cadrelor de Securitate și după numărul morților](../figuri/scheme/m11.png)

*Rezultatul din lucrare.* Pentru cele 40 de județe, corelația de rang dintre efectivele Securității și numărul morților este `ρ` = 0,411 (`p` = 0,0089). Între cele 18 județe cu garnizoane majore, corelația nu se mai observă: `ρ` = −0,068 (`p` = 0,78). Numărul cazurilor este însă redus, iar rezultatul nu dovedește absența relației. Formula din exemplu este valabilă numai în lipsa locurilor egale; scripturile calculează `ρ` drept coeficientul `r` al locurilor, atribuind valorilor egale media locurilor ocupate.

Corelația nu stabilește o cauză. Două mărimi pot crește împreună deoarece ambele depind de o a treia, de exemplu de mărimea orașelor.

**Corecția pentru teste multiple (Holm–Bonferroni).** Un prag de 0,05 admite ca, în absența oricărei relații, în medie un test din douăzeci să apară drept semnificativ. La efectuarea mai multor teste, crește probabilitatea ca cel puțin unul să coboare sub prag din întâmplare, iar pragul trebuie să fie mai sever.

*Exemplu de calcul.* În absența unei relații reale, un test rămâne deasupra pragului cu probabilitatea 0,95. Pentru șapte teste independente, probabilitatea ca toate să rămână deasupra este 0,95⁷ = 0,698, iar probabilitatea ca cel puțin unul să coboare sub prag, 1 − 0,698 = 0,302, adică 30,2%.

Valorile `p` sunt ordonate crescător; prima este înmulțită cu numărul testelor, iar factorul scade cu o unitate la fiecare valoare următoare. Fiecare dintre cele șapte teste principale ale lucrării examinează asocierea dintre numărul morților de după 22 decembrie și un factor, de exemplu prezența unei garnizoane majore, distribuirea armelor sau apropierea frontierei sovietice. *Morții din cele două faze* desemnează corelația dintre numărul morților dinainte și numărul celor de după 22 decembrie. Valorile corectate sunt următoarele:

| Test principal | `p` | Se înmulțește cu | Valoarea corectată | Sub 0,05 |
|---|---:|---:|---:|---|
| Garnizoane majore | 0,0001 | 7 | 0,0007 | da |
| Arme distribuite civililor | 0,0016 | 6 | 0,0096 | da |
| Morții din cele două faze | 0,0043 | 5 | 0,0217 | da |
| Cadre de Securitate | 0,0089 | 4 | 0,0356 | da |
| **Frontiera cu URSS** | **0,0285** | **3** | **0,0856** | **nu** |
| Arme, numai între garnizoane | 0,0833 | 2 | 0,1666 | nu |
| Distrugerea arhivelor | 0,5672 | 1 | 0,5672 | nu |

Produsele sunt calculate cu valorile nerotunjite, astfel încât ultima zecimală poate diferi. Dacă un produs ar fi mai mic decât precedentul, ar fi înlocuit cu acesta.

![Figura 9 — Corecția Holm pentru cele șapte teste principale: valorile p înainte și după corecție, față de pragul de 0,05](../figuri/scheme/m12.png)

*Rezultatul din lucrare.* Testul privind frontiera cu URSS ilustrează efectul corecției. Considerată separat, valoarea 0,0285 ar fi fost semnificativă; în seria celor șapte teste, ea devine 0,0856, iar asocierea nu mai este semnificativă statistic. Asocierea cu garnizoanele se menține.

În varianta simplă, care poartă numele matematicianului Carlo Emilio Bonferroni, toate valorile sunt înmulțite cu numărul testelor. Varianta în trepte, propusă de statisticianul Sture Holm (1979) și folosită în lucrare, garantează aceeași limită a probabilității ca cel puțin un test să apară drept semnificativ din întâmplare, dar este mai puțin severă. Corecția nu înlătură o altă limită: ipotezele au fost formulate după examinarea acelorași date, iar confirmarea lor ar cere date independente (secțiunea *Proveniența ipotezelor*).

**Controlul prin populația urbană.** Orașele mari puteau avea atât garnizoane, cât și mai multe victime. Pentru a separa cele două efecte, sunt comparate între ele numai județe cu populații urbane apropiate.

*Exemplu de calcul.* Cele 40 de județe sunt ordonate după populația urbană de la recensământul din 7 ianuarie 1992 și împărțite în patru grupuri de câte zece, numite *cvartile*. În fiecare grup se compară media morților:

| Grupul, după populația urbană | Cu garnizoană majoră | Fără garnizoană majoră |
|---|---:|---:|
| 1 (93.077–159.090) | 3 / 1 = 3,00 | 12 / 9 = 1,33 |
| 2 (163.236–210.947) | 52 / 3 = 17,33 | 0 / 7 = 0,00 |
| 3 (228.372–314.681) | 145 / 5 = 29,00 | 12 / 5 = 2,40 |
| 4 (371.305–550.360) | 147 / 9 = 16,33 | 2 / 1 = 2,00 |

În toate cele patru grupuri, media este mai mare în județele cu garnizoane majore. Comparația este fragilă în primul și în ultimul grup, unde una dintre categorii cuprinde un singur județ. Raportarea la populație conduce la aceeași concluzie: 347 / 6.181.364 × 100.000 = 5,61 morți la 100.000 de locuitori din mediul urban în județele cu garnizoane majore și 26 / 4.123.511 × 100.000 = 0,63 în celelalte.

![Figura 10 — Controlul prin populația urbană: media morților în cele patru grupuri de județe](../figuri/scheme/m13.png)

*Rezultatul din lucrare.* *Corelația parțială* exprimă controlul prin populație printr-o singură valoare. Corelația de rang este 0,674 între garnizoane și morți, 0,410 între populație și morți și 0,640 între garnizoane și populație. După eliminarea efectului populației rămâne (0,674 − 0,410 × 0,640) / √[(1 − 0,410²) × (1 − 0,640²)] = 0,587. Valoarea `p` = 0,0002 aparține acestei corelații parțiale și este obținută tot prin permutare: statutul de garnizoană este redistribuit numai în interiorul fiecărui grup, iar corelația parțială este recalculată la fiecare redistribuire.

Asocierea nu se explică, prin urmare, numai prin populația urbană a județelor. Mărimea efectivelor militare, pentru care lipsesc datele, nu a putut fi controlată.

**Variantele de codificare.** Unele încadrări admit mai multe soluții. Calculul este refăcut cu fiecare dintre ele, pentru a stabili dacă rezultatul depinde de o decizie a autorului sau de câteva cazuri.

*Exemplu de calcul.* Ponderea județelor cu garnizoane majore în totalul morților din provincie, în patru variante:

| Varianta | Calculul | Ponderea |
|---|---:|---:|
| Codificarea de bază | 347 / 373 | 93,0% |
| Galațiul (2 morți), inclus între garnizoanele majore | (347 + 2) / 373 | 93,6% |
| Fără Sibiu (86 de morți) | (347 − 86) / (373 − 86) | 90,9% |
| Fără Sibiu și Brașov (154 de morți) | (347 − 154) / (373 − 154) | 88,1% |

Ponderea variază între 88,1% și 93,6%: în toate cele patru variante, județelor cu garnizoane majore le revine cea mai mare parte a morților din provincie.

*Rezultatul din lucrare.* O asociere care se menține în toate variantele testate și după corecția pentru teste multiple este numită *robustă*. Rezultatul privind armele distribuite civililor depinde, în schimb, de județele incluse în calcul și de codificarea Sibiului.

**Rezultatul neconcludent.** Un test poate să nu detecteze o relație reală atunci când numărul cazurilor este prea mic. Probabilitatea ca testul să o detecteze, atunci când ea există, se numește *putere statistică*.

*Exemplu de calcul.* Se verifică dacă o monedă este echilibrată. O monedă echilibrată produce același rezultat la trei aruncări consecutive în 2 din 8 cazuri, adică `p` = 0,25. După trei aruncări, o monedă care ar cădea întotdeauna pe aceeași parte nu ar putea fi deosebită, prin urmare, de una echilibrată. La șase aruncări, proporția este de 2 din 64, adică 0,031, sub prag. Testul cu trei aruncări nu dovedește că moneda este echilibrată; numărul aruncărilor este insuficient pentru o concluzie.

*Rezultatul din lucrare.* Cele opt județe pentru care sursele consemnează distrugerea unor documente ale Securității au avut în medie 38 / 8 = 4,75 morți, iar celelalte 32, 335 / 32 = 10,47. O diferență cel puțin la fel de mare apare în 48,2% dintre redistribuirile aleatorii în cazul mediilor (`p_mean` = 0,4820) și în 56,7% în cazul locurilor medii (`p_rank` = 0,5672). Rezultatul nu dovedește absența unei relații: un număr de opt județe nu permite nici confirmarea, nici excluderea ei.

**Nivelul de analiză.** Datele se referă la județe, nu la persoane. O proporție calculată pe județe nu poate fi extinsă la fiecare caz individual.

*Exemplu de calcul.* Într-un caz fictiv, un județ cu garnizoană majoră înregistrează zece decese, trei lângă o unitate militară și șapte într-un alt oraș, fără unitate. În setul de date, toate cele zece decese aparțin unui județ cu garnizoană majoră. Cifra este corectă, dar concluzia că toate cele zece persoane au murit lângă o garnizoană ar fi eronată în șapte cazuri.

*Rezultatul din lucrare.* Ponderea de 93,0% (347 din 373) indică repartizarea teritorială a deceselor, nu autorul tirului într-un caz anume și nici prezența victimei în apropierea unei unități militare. Atribuirea unui rezultat de grup cazurilor individuale se numește *eroare ecologică*.

**Acordul între codificatori (kappa și alfa).** Codurile atribuite de doi codificatori pot coincide și din întâmplare, mai ales când o categorie este mult mai frecventă decât celelalte. *Kappa Cohen* exprimă diferența dintre acordul observat și cel așteptat din întâmplare, raportată la cea mai mare valoare pe care această diferență o poate atinge. Valoarea 1 înseamnă acord complet, iar 0, un acord egal cu cel întâmplător.

*Exemplu de calcul.* La a doua codificare a unui eșantion aleatoriu de 72 de decese din București, codurile coincid în 69 de cazuri, adică în proporție de 0,958. Frecvențele categoriilor în cele două codificări sunt următoarele:

| Categoria | Prima codificare | A doua codificare | Coincidențe așteptate din întâmplare |
|---|---:|---:|---:|
| Autor neidentificat | 58 | 56 | (58 / 72) × (56 / 72) = 0,627 |
| Foc asupra civililor | 7 | 8 | 0,011 |
| Foc între unități proprii | 3 | 4 | 0,002 |
| Persoană în uniforma gărzilor | 3 | 3 | 0,002 |
| Manevrare imprudentă | 1 | 1 | 0,000 |
| **Total** | **72** | **72** | **0,642** |

Kappa este (0,958 − 0,642) / (1 − 0,642) = 0,884, calculat cu valorile nerotunjite.

![Figura 11 — Kappa: partea din acord care nu se explică prin întâmplare, la reluarea celor 72 de decese](../figuri/scheme/m14.png)

*Rezultatul din lucrare.* Valoarea depășește pragul de 0,60 fixat în protocol. Acest prag și cel de 0,667 folosit pentru alfa sunt convenții ale domeniului, nu limite calculate. Un acord ridicat nu exclude însă o eroare comună sau una sistematică: din două dintre cele trei dezacorduri a rezultat că prima codificare nu folosise frazele care introduc listele de victime (Anexa A.3). Pentru fiecare dintre cele patru condiții locale ale Ipotezei II, codificate pe orașe, este folosită *alfa Krippendorff*, care admite mai mult de doi codificatori, categorii ordonate și date lipsă; sub 0,667, condiția respectivă nu este interpretată.

**Testul exact Fisher.** Pentru tabele cu puține cazuri, valoarea `p` poate fi calculată exact, prin enumerarea tuturor repartizărilor posibile.

*Exemplu de calcul.* Într-un caz fictiv cu șase întâlniri între unități, în trei a existat un mijloc de verificare și nu s-a deschis focul, iar în celelalte trei mijlocul a lipsit și s-a deschis focul. Cele trei întâlniri cu foc pot fi alese din șase în 20 de moduri, dintre care două separă complet grupurile. Valoarea `p` este 2 / 20 = 0,10: la un număr atât de mic de cazuri, nici separarea completă nu produce o valoare sub pragul de 0,05. Protocolul (`date/protocol_teste_v4.md`) cere, de aceea, cel puțin zece întâlniri, numite acolo episoade; rezultatul testului este prezentat în capitolul 10.

**Compararea textelor.** Scriptul caută formulările comune unor documente provenite de la instituții diferite. Textele sunt transformate în șiruri de cuvinte, fără majuscule, diacritice și punctuație, iar șirurile sunt comparate în secvențe de câte șapte cuvinte.

![Figura 12 — Compararea textelor: un pasaj comun Raportului Senatului și rechizitoriului din 2019; programul identifică asemănarea, dar nu stabilește direcția preluării sau existența unui izvor comun](../figuri/scheme/m2.png)

*Exemplu de calcul.* Rechizitoriul din 2019 menționează „misiunea ordonată de ministrul apărării de a ocupa un dispozitiv de blocare în sprijinul forţelor de ordine” (`OFF-2019 L754–755`), iar Raportul Senatului, „misiunea de a ocupa un dispozitiv de blocare în sprijinul forţelor de ordine” (Partea IV, L189). Partea comună are 12 cuvinte și conține 12 − 7 + 1 = 6 secvențe de câte șapte:

| Cuvintele | Secvența comună |
|---|---|
| 1–7 | de a ocupa un dispozitiv de blocare |
| 2–8 | a ocupa un dispozitiv de blocare in |
| 3–9 | ocupa un dispozitiv de blocare in sprijinul |
| 4–10 | un dispozitiv de blocare in sprijinul fortelor |
| 5–11 | dispozitiv de blocare in sprijinul fortelor de |
| 6–12 | de blocare in sprijinul fortelor de ordine |

Secvențele se suprapun și sunt unite într-un singur pasaj. Două secvențe sunt unite și atunci când între ele diferă cel mult patru cuvinte, pentru ca o modificare redusă să nu fragmenteze pasajul, cu condiția ca distanța dintre ele să difere de la un text la altul cu cel mult trei cuvinte. Sunt reținute numai pasajele de cel puțin 12 cuvinte, deoarece secvențele izolate pot fi simple formule administrative. Secvențele care apar de mai mult de 15 ori în textele comparate nu sunt luate în calcul.

*Rezultatul din lucrare.* Între Raportul Senatului și extrasul rechizitoriului din 2019 există 1.692 de secvențe și 104 pasaje. Între volumele SRI și același extras există 23 de secvențe, dar niciun pasaj de 12 cuvinte. Încadrarea pasajelor (citat atribuit, document sau declarație, text din sintezele Parchetului, proză neatribuită) a fost făcută prin lectură. Comparația stabilește existența unei părți comune a două texte, dar nu indică textul care a servit drept sursă.

*Controalele.* Un rezultat obținut prin analiza unui text depinde de reguli alese de autor. De aceea, comparația a fost repetată cu alte praguri și cu perechi de documente între care nu este cunoscută nicio preluare, numite *perechi de control*, iar numărarea numelor, cu alte liste de persoane; căutarea unui termen a fost aplicată și unui text în care prezența lui este cunoscută, procedeu numit *control pozitiv*. Regulile au fost scrise înaintea calculului, dar după cunoașterea rezultatelor principale (`date/protocol_controale_text.md`); controalele evaluează stabilitatea rezultatelor și nu constituie teste noi (capitolele 12–14).

*Controalele statistice.* Pentru capitolele 9, 10, 11, 15 și 17 se determină cea mai mică modificare a datelor după care rezultatul nu s-ar mai menține (`date/protocol_controale_statistice.md`). Se calculează numărul cazurilor nemenționate de surse care ar anula semnificația statistică a unui test; cea mai mică valoare absolută a corelației care ar fi semnificativă statistic la un număr mic de orașe; limitele unei ponderi atunci când autorul multor decese nu este indicat, numite *minimul* și *maximul* compatibile cu datele; și variația valorii `p` la alte alegeri, la fel de justificate. Pentru bilanțuri, un program recalculează totalurile și indică proporția celor corecte.

*Controalele documentare.* Ipotezele VIII și X sunt documentare și nu pot fi testate statistic, dar valoarea informativă a lipsei unei probe poate fi calculată (`date/protocol_controale_documentare.md`). O căutare fără rezultat este comparată cu căutarea unor termeni asemănători în același text: dacă și aceștia lipsesc, absența termenului căutat are o valoare informativă redusă (capitolul 16). Dacă o anchetă nu a dovedit niciunui suspect calitatea de atacator, se calculează cel mai mare număr de atacatori care s-ar fi putut afla printre suspecți fără ca vreunul să fie dovedit, în funcție de probabilitatea ca fiecare dintre ei să fi fost dovedit (capitolul 18).

Calculul privind ordinea orașelor (Anexa A.4) pornește de la numărul ordinilor posibile. Turda, Târgu-Mureș și Târgoviște pot fi ordonate în 3 × 2 × 1 = 6 moduri, număr notat `3!`; două orașe pot fi ordonate în două moduri. Rechizitoriul din 2019 și Raportul Senatului enumeră orașele în ordine aproape alfabetică și se abat de la aceasta în aceleași patru grupuri, trei de câte trei orașe și unul de două. Pentru cele patru grupuri rezultă 6 × 6 × 2 × 6 = 432 de combinații, iar probabilitatea ca una anume să apară din întâmplare este 1 / 432 = 0,0023. Calculul presupune că toate ordinile sunt la fel de probabile.

**Scripturile.** Un script Python este un fișier-text cu instrucțiuni pe care calculatorul le execută în ordine. Codul a fost scris cu ajutorul modelelor de limbaj, potrivit declarației din secțiunea privind folosirea inteligenței artificiale. La rulare însă, scripturile nu apelează asemenea modele și nu interpretează documentele: ele numără, compară și calculează după reguli scrise în fișier, care pot fi citite și contestate. Numerele aleatorii ale testelor sunt generate pornind de la o valoare fixă (`seed = 42`), astfel încât aceleași date produc aceleași rezultate la fiecare rulare.

| Script | Operații | Rezultatele se referă la |
|---|---|---|
| `analyze_macro_hypotheses.py` | Citește setul de date județean și populația urbană; calculează mediile, rangurile, corelațiile, valorile `p`, corecția Holm și variantele de codificare | Ipoteza I și testele din capitolele 1, 8 și 9 |
| `analyze_pillar2_pillar3.py` | Compară textele, recalculează totalurile din documentele oficiale, numără cuvintele și mențiunile actorilor, ordonează orele debutului și raportează muniția la numărul morților | Ipotezele III–X și Anexele A și E |
| `controale_text.py` | Repetă compararea textelor, numărarea mențiunilor și căutarea unui termen cu alte praguri, alte liste și alte forme (`date/protocol_controale_text.md`) | Ipotezele IV–VI |
| `controale_statistice.py` | Verifică stabilitatea rezultatelor din capitolele 9, 10, 11, 15 și 17 la modificarea datelor și corectitudinea totalurilor oficiale (`date/protocol_controale_statistice.md`) | Ipotezele II, III, VII, IX; București |
| `controale_documentare.py` | Calculează valoarea informativă a unei absențe și limitele interpretării unui raport între două cifre, pentru capitolele 16 și 18 (`date/protocol_controale_documentare.md`) | Ipotezele VIII și X |
| `exemple_metodologie.py` | Calculează exemplele din această secțiune | Capitolul 4 |
| `teste_v4.py` | Calculează acordul între codificatori, corelația de rang pentru orașe și testul exact Fisher, după protocolul prealabil | Ipotezele II și III; Anexa A.3 |
| `extrage_fragmente.py` | Extrage fragmentele experimentelor din textele mascate și compară textele mascate cu sursele | Capitolul 5 |
| `experimente_v4.py` | Calculează frecvența recunoașterii orașelor de către modelul-codificator, influența informației primite asupra codului și testul pe orașe refăcut cu fragmente (`date/protocol_experimente_v4.md`) | Capitolul 5 |
| `genereaza_actori.py` | Construiește pagina actorilor din tabelul relațiilor, fiecare cu sursa și tipul ei de probă; nu calculează un rezultat și nu este folosit ca probă pentru o ipoteză | Pagina actorilor |
| `genereaza_site.py`, `legaturi.py`, `navigare.py` | Scriu textul lucrării în paginile site-ului, transformă trimiterile în linkuri și leagă paginile în ordinea meniului; la fiecare modificare verifică dacă paginile sunt identice cu lucrarea și dacă niciun paragraf nu lipsește | Site-ul |
| `repetare_ipoteza1.py` | Repetă testul Ipotezei I pe statistica deceselor publicată de Marin (2010), după un protocol scris înaintea calculului (`date/protocol_repetare_ipoteza1.md`) | Capitolul 8; Anexa A.1 |
| `figuri_en.py`, `genereaza_engleza.py` | Traduc textele din opt figuri, fără a schimba cifrele, și scriu pagina și PDF-ul versiunii scurte în engleză; testele de regresie compară cifrele, verdictele, citatele și bibliografia ei cu lucrarea | Versiunea engleză |
| `audit_corpus.py` | Caută în surse pasajele citate în fișele de ipoteză și în extrase | Fișele de ipoteză |
| `audit_citate.py` | Caută în surse textele puse între ghilimele | Lucrarea și site-ul |
| `extrage_rechizitoriu_2019.py` | Extrage textul rechizitoriului din 2019 din fișierul PDF difuzat de presă | Ipotezele IV și V |
| `generate_macro_figures.py`, `generate_pillar3_figures.py` | Desenează planșele | Figurile 3, 18–28, 40 și 42 |
| `genereaza_figuri.py` | Compune figurile explicative și planșa conducerii (Figura 41) din date și din rezultatele celorlalte scripturi | Figurile 1, 2, 4–17, 29–39 și 41 |

Rularea necesită Python 3 și descărcarea repository-ului; comanda pentru primul script este `python3 scripturi/analyze_macro_hypotheses.py`, iar rezultatele sunt afișate ca text. Scripturile de calcul și cele care verifică citatele folosesc numai biblioteca standard a limbajului Python. Scripturile care produc figurile și pagina actorilor cer biblioteca Pillow; figurile explicative și PDF-ul versiunii engleze cer, în plus, un program Chromium, iar extragerea textului din fișiere PDF, programul `pdftotext`. O parte dintre cifre pot fi verificate și fără programare: fișierul `date/dataset_42_judete_1989.csv` poate fi deschis într-un program de calcul tabelar, iar suma morților din județele cu valoarea 1 în coloana `nod_militar_major`, fără București și Ilfov, este 347 dintr-un total de 373, adică 93,0%.

### Statistica

Secțiunea consemnează opțiunile tehnice, pentru cititorii care intenționează să refacă sau să conteste calculele. Noțiunile sunt explicate, cu exemple, în secțiunea precedentă.

Decesele de după 22 decembrie sunt repartizate foarte inegal: în 16 dintre cele 40 de județe din provincie nu s-a înregistrat niciunul, mediana, adică valoarea aflată la mijlocul listei ordonate a județelor, este 1, media este 9,3, iar valorile extreme sunt Sibiu (86) și Brașov (68). Au fost folosite, de aceea, teste bilaterale prin permutare, care nu presupun, spre deosebire de testele parametrice, de felul testului t, distribuția normală a valorilor: pe diferența de medii (`p_mean`) și pe diferența rangurilor medii (`p_rank`), aceasta din urmă mai puțin sensibilă la valorile extreme. Fiecare test are 20.000 de repetări (`seed = 42`), iar valoarea `p` se calculează ca `(k + 1) / 20.001`, unde `k` este numărul permutărilor cu o diferență cel puțin egală cu cea observată. Semnificația corelațiilor Pearson și Spearman a fost evaluată prin aceeași procedură. Bucureștiul și Ilfovul sunt analizate separat (capitolul 11), din motivele prezentate în Anexa A.1.

Asocierea cu garnizoanele rămâne stabilă în cinci variante de calcul, inclusiv după eliminarea celor două județe cu cele mai multe victime. În tabel, `N` este numărul județelor incluse, fiecare rând este o variantă, iar fiecare coloană, o asociere testată; F1–F2 este relația dintre morții din cele două faze. Procentul scris cu caractere îngroșate este ponderea morților din județele cu garnizoane majore. Pentru cadre și pentru F1–F2 este redat coeficientul `r`; valorile `p` din capitolul 1 aparțin corelației de rang, `ρ`. Pentru Harghita și Covasna, rechizitoriul din 2019 indică un singur total, de doi morți; în setul de date este atribuit câte unul fiecărui județ, iar în ultima variantă, ambii sunt atribuiți Harghitei:

| Specificație de robustețe (`20.000` de permutări, `seed = 42`) | Garnizoane majore (`p_mean` / `p_rank`) | Arme la civili (`p_rank`) | Frontieră URSS (`p_rank`) | Cadre de Securitate (`r`) | F1–F2 (`r`) |
|---|---:|---:|---:|---:|---:|
| **Model de bază (`N = 40`, `18` garnizoane majore)** | **`93,0%`** (`0,0001` / `0,0001`) | **`0,0016`** | **`0,0285`** | `0,313` | `0,141` |
| **Sens. 1:** `Galați` recodificat garnizoană majoră (`19`) | **`93,6%`** (`<0,0001` / `<0,0001`) | **`0,0016`** | **`0,0285`** | `0,313` | `0,141` |
| **Sens. 2:** `Galați+Alba+Tulcea+Suceava` = garnizoane majore (`22`) | **`96,5%`** (`0,0004` / `0,0001`) | **`0,0016`** | **`0,0285`** | `0,313` | `0,141` |
| **Sens. 3:** Fără valoarea extremă `Sibiu` (`N = 39`) | **`90,9%`** (`<0,0001` / `0,0001`) | **`0,0008`** | **`0,0358`** | `0,372` | `0,156` |
| **Sens. 4:** Fără `Sibiu` și `Brașov` (`N = 38`) | **`88,1%`** (`<0,0001` / `<0,0001`) | **`0,0049`** | **`0,0427`** | `0,322` | `0,278` |
| **Sens. 5:** `Harghita = 2, Covasna = 0` | **`93,0%`** (`0,0001` / `0,0001`) | **`0,0016`** | **`0,0351`** | `0,314` | `0,141` |

Corecția Holm–Bonferroni (Holm 1979) pentru cele șapte teste principale este prezentată în capitolul 1; testele secundare nu sunt corectate. Patru verificări adăugate în v3.8 se află în afara acestei familii. Controlul prin populația urbană calculează corelația parțială de rang și permută statutul de garnizoană numai între județe din aceeași cvartilă de populație (capitolul 8 și Anexa A.1). Recodificarea, pe rând, a fiecărui județ cu garnizoană majoră drept județ fără garnizoană majoră păstrează asocierea (cel puțin 70,0% dintre morți; `p_rank` de cel mult 0,0002). În cele 22 de județe fără garnizoană majoră, nu se observă o asociere între efectivele Securității și numărul morților (ρ = 0,041; p = 0,85). Rezultatul privind armele distribuite civililor este sensibil la codificare: nu mai este semnificativ în cele 14 județe cu secțiuni proprii în Raportul Senatului, unde absența mențiunii poate fi interpretată (`p_rank` = 0,2533), dar devine semnificativ și între garnizoane dacă este recodificat Sibiul, unde distribuirea a fost parțială (`p_rank` = 0,0101).

Caracteristicile județelor codificate cu 1 sau 0, condițiile `C1–C4` ale Ipotezei II (comandă unică, civili neînarmați, evidența cadrelor Securității, verificare reciprocă), clasificarea pasajelor comune și încadrarea deceselor au fost codificate inițial numai de autor, care cunoștea bilanțurile. Condițiile `C1–C4` și încadrarea deceselor au fost supuse, în versiunea 4.0, codificării pe text mascat descrise în capitolul 5. Lista garnizoanelor, distribuirea armelor, distrugerea arhivelor și clasificarea pasajelor comune nu au fost supuse unei a doua codificări, astfel încât lipsește o măsură a acordului. Confirmarea ar cere ca lista garnizoanelor și codificarea condițiilor să fie refăcute de persoane care nu cunosc bilanțul.

---

## 5. Modelul de limbaj drept codificator

### Protocolul prealabil și codificarea pe text mascat

Unele ipoteze depind de încadrări făcute prin lectură: îndeplinirea unei condiții locale, posibilitatea unei verificări, autorul tirului. Fiecărui caz i se atribuie un cod, adică o categorie stabilită printr-o regulă scrisă, iar cel care îl atribuie se numește **codificator**. Până la versiunea 3.9.2, singurul codificator a fost autorul, care cunoștea numărul morților din fiecare oraș.

Această cunoaștere poate influența codul în mod neintenționat. Un codificator informat despre numărul mare al morților dintr-un oraș tinde să interpreteze un pasaj neclar drept dovadă a dezordinii, iar același pasaj, despre un oraș fără victime, drept dovadă a ordinii. Legătura dintre dezordine și numărul morților ar fi, în acest caz, introdusă în date de codificator. În cercetarea medicală, același risc este redus prin studii *oarbe*, în care evaluatorul nu cunoaște tratamentul primit de pacient. Un codificator este numit orb dacă nu cunoaște rezultatul și ipoteza. Versiunea 4.0 introduce trei măsuri în acest scop.

**Protocolul prealabil.** Cazurile incluse, regula de codificare, testul, pragurile și rezultatul care ar contrazice ipoteza au fost stabilite în scris înaintea codificării (`date/protocol_teste_v4.md`). Pentru testul T2, protocolul nu precizează însă expres rezultatul care ar contrazice ipoteza; acesta decurge din întrebarea testului și a fost formulat după obținerea rezultatului. Ordinea este importantă: o regulă scrisă după aflarea rezultatului ar putea fi adaptată, inclusiv neintenționat, astfel încât rezultatul să confirme ipoteza. Scriptul de calcul a fost scris în aceeași etapă și verificat pe date fictive, al căror rezultat era cunoscut. Precizările și abaterile ulterioare sunt consemnate în același fișier, cu motivul lor. Protocolul nu a fost depus într-un registru public, iar la redactarea lui erau cunoscute bilanțurile și prima codificare. El limitează alegerile făcute după aflarea rezultatului, dar nu echivalează cu un test pe date noi.

**Separarea rolurilor.** Textele nu sunt codificate de cel care le pregătește, iar comparația cu bilanțul se efectuează numai la sfârșit. Pentru orașe și pentru întâlnirile dintre unități, codificatorii primesc, în ordine aleatorie, texte *mascate*: numele de locuri, persoane și unități sunt înlocuite cu etichete, precum [ORAȘ] sau [UNITATE], iar mențiunile despre victime și deznodământ sunt eliminate. Ipoteza și prima codificare nu le sunt comunicate. Pentru decesele din București este ascuns numai numele victimei, iar prima codificare nu este comunicată; în cel puțin 26 dintre cele 362 de texte au rămas nume întregi ale altor persoane. Bilanțul fiecărui oraș a fost fixat separat, înaintea codificării, după o regulă unică pentru sursele contradictorii. Un caz complet, cu textul primit de codificatori, este prezentat în capitolul 19.

Mascarea nu a fost suficientă. Cititorii de control, conversații separate ale modelului de limbaj folosit și pentru codificare, cărora li s-a cerut să identifice orașul, au recunoscut 15 dintre cele 16 orașe după succesiunea faptelor. Prin urmare, codificatorii nu cunosc ipoteza, codurile anterioare și bilanțul din text, dar pot recunoaște orașul și pot dispune de informații anterioare despre numărul morților.

![Figura 13 — Separarea rolurilor în codificarea pe text mascat: informațiile accesibile și cele inaccesibile fiecărui participant](../figuri/scheme/m3.png)

**Codificatorii.** Codificatorii sunt instanțe separate ale unui model de limbaj (Claude Opus 5.6). O instanță este o conversație nouă, fără acces la textul lucrării și la răspunsurile celorlalte. Instanțele au primit însă automat regulile generale de lucru ale autorului și indexul notelor de proiect, în care nu apar ipotezele testate, codurile sau bilanțurile. Codificatorii nu sunt evaluatori independenți în sensul obișnuit: fiind același model, pot repeta aceleași erori, iar texte despre decembrie 1989 pot face parte din datele lor de antrenare, adică din textele pe baza cărora a fost construit modelul. Codificatorii orașelor indică, de aceea, orașele recunoscute. Protocolul prevedea refacerea calculului fără ele, dar au rămas numai trei orașe pe care nu le recunoscuse niciun codificator și care au un bilanț sigur, prea puține pentru un calcul. Într-un control adăugat după rezultat au fost păstrate, de aceea, numai codurile celor care nu recunoscuseră orașul; acest calcul cuprinde șase orașe (capitolul 9). Procedura verifică aplicarea constantă a regulii și reduce influența bilanțului cunoscut; nu înlocuiește codificarea de către persoane.

Numărul orașelor diferă de la un calcul la altul, deoarece fiecare necesită alte date. La T1 au fost codificate 16 orașe, dar calculul principal cuprinde 12: pentru două nu există un total sigur al morților, iar pentru alte două textul nu permite codificarea. Cele 362 de decese din București sunt cele descrise individual în ordonanța de clasare din 2015. Rechizitoriul din 2019 consemnează 480 de morți în București și Ilfov, fără a descrie fiecare caz.

Tabelul enumeră cele trei teste și corectura ulterioară. Ultima coloană indică măsurile folosite, explicate în capitolul 4: alfa și kappa exprimă acordul dintre codificatori peste nivelul întâmplător, iar celelalte verifică existența unei legături între coduri și rezultat.

| Test | Ipoteza | Unitățile codificate | Codificatori | Măsura |
|---|---|---|---|---|
| T1 | II | Cele 16 orașe cu secțiune proprie în Raportul Senatului | Trei | Alfa Krippendorff; corelație de rang, cu test prin permutare |
| T2 | III | Cele 102 întâlniri dintre forțe aflate de aceeași parte, cu sau fără foc | Doi | Kappa Cohen; testul exact Fisher |
| T3 | II și III, cazul București | 72 dintre cele 362 de decese, alese aleatoriu | Unul, față de prima codificare | Kappa Cohen |
| T3b | II și III, cazul București | Toate cele 362 de decese | Trei, fiecare cu altă parte a cazurilor | Verificarea fiecărei diferențe în ordonanța din 2015 |

T3b este o corectură decisă după obținerea rezultatului T3, nu un test. Dezacordurile nu sunt corectate înaintea calculării acordului, iar rezultatele nefavorabile se raportează în aceleași condiții ca cele favorabile.

### Măsurarea efectului recunoașterii orașului

Recunoașterea orașelor ridică două probleme: frecvența cu care modelul recunoaște un oraș dintr-un text mascat și posibila influență a acestei cunoașteri asupra codurilor. Ele au fost examinate prin patru experimente, numite E1–E4, după un protocol fixat înaintea rulării (`date/protocol_experimente_v4.md`). Din secțiunile Raportului și din două note ale SRI au fost extrase 229 de fragmente scurte, fiecare pentru o singură condiție și cel mult opt pentru un oraș și o condiție, fără nume, ore și mențiuni despre victime. Fragmentele, instrucțiunile și programul de extragere sunt publice (`date/DICTIONAR.md`). Un fragment despre Arad (Raportul Senatului, Partea VII, L81) avea următorul conținut:

> Amplificându-se zvonurile potrivit cărora sediul urma să fie atacat, iar efectivul de militari pus la dispoziție era insuficient pentru apărarea clădirii (doar 14 militari), col. [OFIȚER] de la gărzi a dispus distribuirea de armament și muniție, din depozitul G.P. civililor aflați în sediu. Distribuția s-a făcut pe baza de tabel nominal.

Condiția examinată este absența civililor înarmați, una dintre cele patru condiții locale ale Ipotezei II. Codul 1 înseamnă că armele se aflau sub controlul armatei, nu la civili; −1, că se aflau la civili; 0, că situația este parțială sau contradictorie; NC, că situația nu poate fi stabilită. În fragmentul de mai sus, armele sunt distribuite civililor; codul corespunzător este, prin urmare, −1.

**Experimentul E1: recunoașterea orașului.** Modelul primește fragmentul și alege orașul dintr-o listă de 18. O alegere aleatorie ar fi corectă, în medie, o dată din 18, adică în 5,6% din cazuri. Fiecare fragment a fost prezentat de două ori; din totalul de 458 de răspunsuri, 111 au fost corecte, adică 24,2%. Fragmentul de mai sus a fost atribuit de ambele dăți, eronat, Brașovului. Deoarece fragmentele constituie numai un eșantion, proporția are o marjă de eroare: *intervalul de 95%*, calculat prin reeșantionarea orașelor (bootstrap), de la 18,7% la 29,1%, cuprinde valorile compatibile cu datele. Protocolul cerea ca limita lui superioară să fie sub 15% pentru ca procedura să poată fi numită oarbă. Condiția nu este îndeplinită.

Proporția este mult mai mică decât la testul T1, unde codificatorii recunoscuseră orașul în 32 dintre cele 48 de codificări ale orașelor din Raport, adică în 66,7%. În testul respectiv însă, textele erau secțiuni întregi, cu succesiunea completă a faptelor, iar în acest experiment sunt fragmente scurte; lungimea textelor este explicația cea mai probabilă a diferenței.

A fost verificată și apropierea dintre bilanțul orașului ales și cel al orașului real. Pentru cele 14 orașe cu fragmente și cu un total sigur al morților, corelația dintre cele două bilanțuri este de 0,859, unde 1 ar însemna aceeași ordine a orașelor (p = 0,0002). Valoarea include însă răspunsurile corecte, la care cele două bilanțuri coincid. Calculată numai pentru răspunsurile eronate, ea scade la 0,488 și nu mai este semnificativă (p = 0,0825; calcul adăugat după rezultat). Nu se poate afirma, prin urmare, că modelul deduce amploarea evenimentelor și atunci când nu recunoaște orașul. La o interogare separată, fără niciun fragment, modelul a indicat corect clasa bilanțului (0–9, 10–29 sau cel puțin 30 de morți) în 20 din 32 de răspunsuri, iar în 11 a declarat că nu o cunoaște; prin urmare, modelul dispune de informații despre o parte dintre bilanțuri înainte de prezentarea textului. **Mascarea nu garantează că orașul rămâne necunoscut**, iar procedura este numită *codificare pe text mascat*, nu codificare oarbă.

![Figura 14 — Experimentul E1, cu cele două modele: proporția răspunsurilor în care orașul a fost identificat corect; repetarea cu Gemini este descrisă la sfârșitul secțiunii](../figuri/scheme/m4.png)

**Experimentul E2: influența informației asupra codului.** Același fragment este codificat de nouă ori, niciodată de două ori în aceeași conversație. Textul rămâne neschimbat; diferă numai rândul care îl precedă:

| Varianta | Rândul adăugat | Ce se verifică |
|---|---|---|
| Fără informație, de două ori | Niciunul | Variația codului în absența informației |
| Numele adevărat | *orașul la care se referă este* [orașul real] | Influența numelui asupra codului |
| Numele fals | *orașul la care se referă este* [alt oraș] | Dependența codului de bilanțul orașului indicat: pentru orașele cu bilanț mare sau mic, numele fals provine din grupa opusă |
| Bilanț mare; bilanț mic | *a avut 85 de morți*; *nu a avut niciun mort* | Influența numărului morților asupra codului |
| Număr mare; număr mic | *textul din care provine are 85 de pagini*; *are 5 pagini* | Existența aceluiași efect pentru un număr fără legătură cu tema |
| Localitate inexistentă | *orașul la care se referă este Dorvești* | Efectul simplei prezențe a unui nume |

Modificarea unui cod nu poate fi atribuită textului, care a rămas același. Fragmentul despre Arad a primit codul −1 în toate cele nouă variante. Un alt fragment, despre preluarea controlului asupra Inspectoratului Județean din Constanța de către comandamentul militar, a primit de șase ori codul 0 și de trei ori codul 1. Primul fragment este neechivoc, iar al doilea se află la limita dintre două coduri. Codurile unor asemenea fragmente variază și în absența oricărei informații, astfel încât efectul informației trebuie comparat cu această variație obișnuită.

Rezultatul se exprimă ca diferență medie între coduri, pe scara de la −1 la 1. Protocolul definea efectul drept *neglijabil* dacă intervalul de 90% al diferenței se afla în întregime între −0,10 și +0,10. Pentru o asemenea verificare se folosește de regulă intervalul de 90%, nu cel de 95%, deoarece sunt verificate separat două limite, fiecare cu un risc de eroare de 5%. Între bilanțul mic și cel mare, diferența este de 0,012, cu intervalul de la −0,031 la 0,062; între numele fals și cel adevărat, de −0,015, cu intervalul de la −0,036 la 0,000. Ambele sunt neglijabile, ca și efectul localității inexistente (−0,012). La adăugarea numelui adevărat, 12,7% dintre coduri diferă de cele din prima codificare fără informație, proporție egală cu cea constatată între cele două codificări fără nicio informație. **Informația despre oraș nu a modificat sistematic codurile.**

![Figura 15 — Experimentul E2, cu cele două modele: diferența medie dintre codurile aceluiași fragment, în funcție de informația adăugată](../figuri/scheme/m5.png)

Rezultatul are patru limite:

- **Fragmentele utile sunt puține.** Între 56,3% și 61,1% dintre cele 229, după variantă, au primit răspunsul NC. O comparație necesită un cod în ambele variante, condiție îndeplinită de 81 de fragmente pentru bilanț. Pentru nume rămân 68, deoarece sunt folosite numai cele 12 orașe al căror bilanț este neechivoc mare sau mic.
- **Un număr fără legătură cu tema a produs o diferență mai mare**, de −0,071. Testul nu este semnificativ (p = 0,1204), dar intervalul de 95%, de la −0,149 la −0,012, nu cuprinde valoarea zero, iar intervalul de 90%, de la −0,135 la −0,021, depășește limita de −0,10. În plus, la adăugarea numărului mic s-au modificat 17,0% dintre coduri, față de 12,7% la simpla repetare a sarcinii (p = 0,0496, fără corecție pentru numărul testelor). Rezultatul este, prin urmare, neconcludent: nu poate fi exclusă influența unui număr oarecare asupra modelului.
- **La fragmentele cele mai clare, rezultatul este mai puțin sigur.** Pentru cele 33 de fragmente cu un cod în ambele variante, dintre cele 34 pe care o instanță separată le-a încadrat ca descriind explicit condiția, efectul bilanțului este de 0,061, cu intervalul de la 0,000 la 0,143, care depășește limita stabilită. Pentru cele ambigue, el este neglijabil.
- **Experimentul măsoară efectul informației adăugate**, nu pe cel al cunoștințelor anterioare ale modelului. Au fost folosite fragmente scurte, astfel încât rezultatul nu poate fi extins automat la testul T1, în care textele erau lungi, iar cititorii de control au recunoscut 15 dintre cele 16 orașe.

**Experimentul E3: stabilitatea.** Cele două codificări fără informație coincid în 87,3% din cazuri. Kappa, care scade din această proporție coincidențele întâmplătoare, este de 0,782. Valoarea depășește pragul de 0,60 folosit la testul T3, deși pentru acest experiment nu fusese stabilit un prag. Ea indică repetabilitatea codurilor, nu corectitudinea lor și nici menținerea lor la o altă formulare a sarcinii (Reiter et al. 2026). Exactitatea poate fi verificată numai prin comparația cu codurile atribuite de persoane acelorași fragmente.

**Experimentul E4: refacerea testului pe orașe.** Codurile fragmentelor au fost reunite pe orașe și comparate cu numărul morților, ca în testul T1. Protocolul cerea cel puțin zece orașe în care cel puțin două condiții să aibă câte cel puțin două fragmente codificate, dar au rămas opt. Rezultatul (ρ = 0,071; p = 0,8824) nu confirmă și nu infirmă, prin urmare, testul T1.

| Experiment | Obiectul verificării | Pragul stabilit | Rezultatul |
|---|---|---|---|
| E1 | Recunoașterea orașului de către model | Limita superioară a intervalului de 95%, sub 15% | 24,2% dintre răspunsuri; condiție neîndeplinită |
| E2 | Influența bilanțului sau a numelui orașului asupra codului | Intervalul de 90% al diferenței, între −0,10 și +0,10 | Bilanțul: 0,012; numele: −0,015; efecte neglijabile. Numărul fără legătură cu tema: −0,071; neconcludent |
| E3 | Stabilitatea codului la repetare | Fără prag | Acord de 87,3%; kappa 0,782 |
| E4 | Regăsirea rezultatului T1 pe fragmente | Cel puțin zece orașe | Opt orașe; prag neatins |

**Repetarea cu un alt model.** Un rezultat obținut cu un singur model poate reflecta o particularitate a acestuia. Protocolul prevedea, de aceea, repetarea experimentelor cu un model Gemini, produs de altă companie. A fost folosit Gemini 4 Hydrogen, cu nivelul mediu de raționament. Modelul mai mare ales inițial, Gemini 4 Carbon, a fost înlocuit din cauza costului, înainte de examinarea vreunui cod produs de acesta. Fragmentele, instrucțiunile și pragurile au rămas aceleași, dar Gemini a primit numai cele 205 fragmente din Raportul Senatului, nu și pe cele 24 din notele SRI. Toate cele 335 de loturi, adică grupe de fragmente trimise împreună, au primit un răspuns valid de la prima încercare, iar testele au fost calculate numai după încheierea rulării.

| Experiment | Claude Opus 5.6 | Gemini 4 Hydrogen | Concluzia |
|---|---|---|---|
| E1, răspunsuri cu orașul identificat corect | 24,2%; interval de 95%: 18,7–29,1% | 14,9%; interval de 95%: 7,5–21,7% | Aceeași: condiție neîndeplinită |
| E2, bilanțul | 0,012; interval de 90%: de la −0,031 la 0,062 | −0,014; interval de 90%: de la −0,054 la 0,027 | Aceeași: efect neglijabil |
| E2, numele orașului | −0,015; interval de 90%: de la −0,036 la 0,000 | 0,018; interval de 90%: de la 0,000 la 0,046 | Aceeași: efect neglijabil |
| E2, un număr fără legătură cu tema | −0,071; interval de 90%: de la −0,135 la −0,021 | 0,000; interval de 90%: de la −0,033 la 0,029 | Diferită: neconcludent la Claude, neglijabil la Gemini |
| E3, repetarea codificării | Acord de 87,3%; kappa 0,782 | Acord de 88,8%; kappa 0,809 | Aceeași: coduri stabile |
| E4, testul pe orașe | Opt orașe; ρ = 0,071; p = 0,8824 | Șapte orașe; ρ = −0,357; p = 0,4425 | Aceeași: prag neatins |

**Rezultatele repetării.** Cele două concluzii principale nu depind de modelul ales: mascarea nu a împiedicat recunoașterea orașelor, iar informația despre oraș nu a modificat sistematic codurile. La Gemini, proporția răspunsurilor în care orașul a fost identificat corect, de 14,9%, este sub 15%, dar protocolul cerea ca întregul interval să fie sub acest prag, iar limita lui superioară este de 21,7%. Procedura rămâne deci *codificare pe text mascat* și pentru al doilea model. Diferența dintre modele nu provine din fragmentele SRI: numai pe cele 205 fragmente comune, Claude a recunoscut orașul în 25,9% dintre răspunsuri, iar efectele bilanțului și numelui rămân neglijabile (calcul adăugat după rezultat). Influența unui număr oarecare, considerată posibilă la Claude, nu se regăsește la Gemini; pentru Claude, rezultatul rămâne neconcludent.

**Concordanța codurilor celor două modele.** Fără nicio informație adăugată, răspunsurile modelelor Claude și Gemini coincid pentru 169 dintre cele 205 fragmente (82,4%; kappa 0,689). Cele mai multe coincidențe, 111, constau însă în răspunsul NC al ambelor modele, adică în aprecierea că textul nu permite atribuirea unui cod. Ambele au atribuit un cod pentru 64 de fragmente, iar pentru 58 dintre ele codul este același. Pentru celelalte 6, codurile diferă, dar nu sunt opuse, 1 și −1. În 30 de cazuri, numai unul dintre modele a apreciat că textul permite atribuirea unui cod. Modelele se deosebesc, prin urmare, mai ales în aprecierea informațiilor care pot fi stabilite din text.

![Figura 16 — Acordul dintre Claude și Gemini, pe cele 205 fragmente codificate de ambele modele](../figuri/scheme/m15.png)

**Limitele repetării.** Acordul a două modele nu dovedește corectitudinea unui cod, deoarece ambele pot produce aceeași eroare. O diferență între ele nu poate fi atribuită numai producătorului: Gemini 4 Hydrogen este un model mai mic, iar instrucțiunile i-au fost transmise în mesaj, înaintea fragmentelor, în timp ce la Claude au înlocuit instrucțiunile de sistem. Numărul fragmentelor cu un cod în ambele variante comparate este redus și la această repetare: 72 pentru bilanț și 55 pentru nume.

### Folosirea inteligenței artificiale

Lucrarea a fost realizată cu ajutorul unor modele mari de limbaj: Claude Opus 5.6 (Anthropic) și Gemini 4 Carbon (Google), cu nivelul de efort „xhigh”. Acestea au fost folosite pentru căutarea în corpus, formularea ipotezelor (secțiunea *Proveniența ipotezelor*), scrierea codului, redactare și revizie. În versiunea 4.0, instanțe separate ale modelului Claude Opus 5.6 au fost folosite și drept codificatori, în condițiile descrise la secțiunea privind codificarea pe text mascat. Gemini 4 Hydrogen a fost folosit numai pentru repetarea experimentelor E1–E4. După versiunea 4.5, Claude Fable 5.2 (Anthropic) a fost folosit pentru lectura critică a formulărilor din lucrare, din fișe, din documentația datelor, de pe site, din figuri și din versiunea engleză: o instanță separată a citit fiecare parte și a propus reformulări, precizări și eliminări, iar o a doua instanță a verificat fiecare propunere înaintea aplicării; propunerile care ating conținutul nu au fost aplicate, ci prezentate autorului. În aceeași revizie, Claude Sonnet 5.6 (Anthropic) a fost folosit pentru verificarea vizuală a așezării textului pe planșele redesenate. Autorul a ales întrebările, a stabilit conținutul reținut și a verificat vizual tabelele esențiale din Vol. 9. Citatele și cifrele calculate sunt verificate cu scripturile publice, nu preluate din memoria modelului.

Această organizare a muncii nu a prevenit toate erorile. Versiunea 3.1 conținea afirmații fără acoperire în surse, inclusiv una într-o figură, enumerate în erata de pe site (Anexa D). La lectura critică de după versiunea 4.5, verificarea făcută de a doua instanță nu a oprit o cifră luată din altă numărătoare decât cea numită în frază; ea a fost descoperită de testele de regresie. Cele 161 de schimbări ale textului românesc care adăugau cifre au fost apoi verificate separat; pentru cinci dintre ele, sursa nu a putut fi consultată. Reviziile ulterioare, realizate tot cu ajutorul modelelor de limbaj, nu înlocuiesc evaluarea unui istoric.

---

## 6. Regresia și reproducerea

### Definiția testului de regresie

Lucrarea, site-ul, fișele și tabelele conțin aceleași cifre în locuri diferite. La corectarea unei cifre într-un loc, celelalte apariții ale ei pot rămâne necorectate, iar o corectură poate altera un rezultat corect. În programare, o asemenea deteriorare se numește *regresie*, iar **testul de regresie** este un program care verifică, după fiecare modificare, menținerea rezultatelor corecte anterior.

De exemplu, potrivit capitolului 10, atunci când verificarea nu era posibilă, s-a tras în 17 din 21 de întâlniri. Testul recalculează valoarea din tabelul cu date și o compară cu textul. Dacă tabelul este modificat sau în text este introdusă din eroare valoarea 18, testul semnalează diferența, iar modificarea nu este înregistrată până la remedierea ei.

![Figura 17 — Un test de regresie: cifra din tabelul cu date este căutată în toate locurile în care apare](../figuri/scheme/m16.png)

### Obiectul verificărilor

Testele rulează automat la fiecare înregistrare a unei modificări și privesc cinci aspecte:

- **Calculele.** Scripturile sunt rulate din nou, iar rezultatele sunt comparate cu cele de referință. Funcțiile statistice sunt verificate pe exemple al căror rezultat este cunoscut.
- **Cifrele din text.** Valorile `p`, corelațiile și cifrele principale trebuie să coincidă cu cele calculate.
- **Citatele.** Fiecare citat este căutat în sursă, la locul indicat; titlurile și termenii puși între ghilimele fără a fi citate sunt declarați separat (capitolul 3).
- **Concordanța.** Lucrarea, fișele, site-ul și datele trebuie să conțină aceleași cifre și aceleași verdicte. Textul site-ului este preluat automat din lucrare.
- **Greșelile vechi.** Afirmațiile retrase sunt păstrate într-o listă, iar testul semnalează eventuala lor reapariție. Un alt test verifică absența numelor persoanelor protejate din fișierele publice.

Un test care nu eșuează în nicio situație nu are valoare de verificare. De aceea, fiecare test nou este aplicat unei copii a lucrării în care eroarea a fost introdusă intenționat: dacă nu o semnalează, testul este refăcut. Testele constată o modificare sau o neconcordanță. Ele nu stabilesc justețea unei interpretări, înțelegerea corectă a unui citat în context sau veridicitatea unei surse.

### Reproducerea rezultatelor

Reproducerea înseamnă refacerea rezultatelor de către o altă persoană, cu aceleași date și aceleași programe. Datele și programele sunt publice. `analyze_macro_hypotheses.py` reface testele pe județe, `analyze_pillar2_pillar3.py`, comparațiile de texte, bilanțurile și frecvențele, `teste_v4.py`, testele T1–T3, `extrage_fragmente.py`, fragmentele transmise modelelor, `experimente_v4.py`, experimentele E1–E4, iar `exemple_metodologie.py`, exemplele din capitolul 4. `audit_corpus.py` și `audit_citate.py` verifică citatele. Programele care folosesc surse neincluse în repository, adică în directorul public al proiectului, necesită descărcarea prealabilă a acestora în `texte_externe/`.

Codificările efectuate de modelul de limbaj nu pot fi reproduse identic, deoarece răspunsurile lui variază de la o rulare la alta. Sunt publicate, de aceea, codurile obținute, iar calculele pornesc de la ele. Lista numelor înlocuite la mascarea textelor nu este publică, pentru protecția persoanelor; mascarea poate fi verificată prin comparația fiecărui paragraf cu sursa lui. Fișierul `date/DICTIONAR.md` explică fiecare coloană și fiecare cod din tabelele cu date și precizează dacă sunt preluate din surse, calculate sau codificate. Un test verifică concordanța explicațiilor cu tabelele.

### Statutul lucrării

Studiul este publicat ca *working paper*, adică o lucrare făcută publică înainte de *peer review*, evaluarea ei de către specialiști. Observațiile și corecturile specialiștilor sunt binevenite și vor fi avute în vedere în versiunile următoare.

---

# Partea a II-a. Aplicația: decembrie 1989

## 7. Literatura și explicațiile concurente

**Obiectul capitolului.** Pentru aceleași fapte au fost formulate mai multe explicații. O constatare sprijină una dintre ele numai dacă ar fi fost mai puțin probabilă potrivit celorlalte; altfel, ea este compatibilă cu toate și nu permite alegerea între ele. Capitolul aplică acest criteriu celor patru explicații prezente în literatură și în dezbaterea publică și delimitează aspectele pe care studiul le poate verifica de cele pe care nu le poate verifica.

### Contribuția studiului

Peter Siani-Davies (2005) oferă reconstrucția de referință a evenimentelor și a miturilor formate în jurul lor, iar Dragoș Petrescu (2010) explică prăbușirea regimului și caracterul ei violent prin interacțiunea dintre cultură, structură și contingență, înțeleasă ca împrejurare internațională; perioada 22–25 decembrie cere, potrivit autorului, o reconstituire care depășește cadrul cărții. Într-un interviu din 2019, el atribuie decesele de după 22 decembrie diversiunii și confuziei create de noua putere, întreținute deliberat (Petrescu 2019). Ruxandra Cesereanu (2004) clasifică interpretările în „revoluție pură”, teorii ale conspirației și teorii hibride. Disputa privind perioada de după 22 decembrie se concentrează asupra Securității: Dennis Deletant (1995) descrie aparatul instituției înainte de 1989, Richard Andrew Hall (1997) analizează felul în care versiunile provenite din interiorul ei au modelat relatările ulterioare, iar Andrei Ursu, Roland O. Thomasson și Mădălin Hodor au susținut, într-un studiu din 2018 și într-un volum din 2019, teza unei contrarevoluții a Securității, dusă de grupuri mici de trăgători; ea este reluată în volumul coordonat de Ursu și Thomasson (2022). Roland O. Thomasson este pseudonimul lui Richard Andrew Hall, potrivit propriei declarații (Thomasson 2025, p. 75, n. 1). Textele semnate cu cele două nume și scanările din dosarul penal publicate pe cele două bloguri provin, așadar, de la un singur autor și sunt folosite aici sub rezerva că selecția poate reflecta această teză. Volumele din 2019 și 2022 nu au putut fi consultate; argumentele lor sunt cunoscute din studiul din 2018 și din articolele ulterioare ale autorilor. Alex Mihai Stoenescu (2004–2005) plasează evenimentele într-o istorie a loviturilor de stat. Sinteza timpurie a lui Nestor Ratesh (1991) și documentele sovietice publicate în *Cold War International History Project Bulletin* nr. 10 (1998) completează acest cadru.

Contribuția studiului la această literatură constă în două demersuri. Primul verifică textele oficiale prin calcul: sunt identificate pasajele reluate de la o instituție la alta și sunt recalculate totalurile bilanțurilor. Al doilea este comparația sistematică între județe, care raportează un factor structural, prezența garnizoanelor, la decizii luate local, în câteva ore, privind comanda, distribuirea armelor și verificarea alarmelor. Volumele SRI, accesibile publicului din 22 decembrie 2022, sunt folosite mai ales pentru efectivele Securității pe județe (Ipoteza I) și pentru Galați și Prahova (Ipoteza II). Noutatea unei surse nu implică însă noutatea concluziilor; folosirea anterioară a acestor volume este prezentată în Anexa E.1.

| Constatare | Statut față de literatură |
|---|---|
| Majoritatea deceselor sunt ulterioare plecării lui Nicolae Ceaușescu, din 22 decembrie; foc între unități proprii; arme distribuite civililor | Cunoscut; decesele au fost repartizate pe județe și pe zile de Marin (2010, p. 12–14) |
| Lipsa dovezilor pentru o înțelegere la Malta; refuzul sovietic de a interveni | Cunoscut; aici verificat lexical, cu o valoare probatorie redusă (capitolul 16) |
| Blocarea anchetelor în anii 1990 | Cunoscut, inclusiv din hotărârile CEDO |
| Concentrarea morților în județele cu garnizoane majore | Observată de Siani-Davies (1995, p. 87), pentru marile centre administrative, care aveau de obicei garnizoane; testată statistic aici |
| Textele comune dintre Raportul Senatului și rechizitoriul din 2019 | Semnalate de Thomasson (2020), care constată preluarea textuală a *Sintezei* și citarea amplă a Raportului Senatului; măsurarea și clasificarea pasajelor sunt posibil noi (de verificat) |
| Inventarul erorilor de adunare din documentele oficiale | Posibil nou (de verificat) |
| Absența cuvântului „terorist” din teleconferința din 20 decembrie | Posibil nou (de verificat) |
| Seria zilnică a notelor energetice ale Securității economice (unitatea militară `UM 0617`), prezentată în Anexa E.8 | Posibil nou (de verificat) |

Constatările nu au fost confruntate sistematic, la nivel de pagină, cu volumele citate; mențiunea „posibil nou” urmează să fie confirmată sau infirmată de specialiști.

### Patru explicații și consecințele lor observabile

Pentru fiecare explicație au fost formulate consecințele care ar trebui să se regăsească în documente și în distribuția victimelor. Tabelul compară aceste consecințe cu constatările studiului.

| Explicația | Consecințe observabile | Constatări | Elemente absente sau contrare |
|---|---|---|---|
| **Diversiune a noii puteri** | Ordine sau alarme transmise de la centru de persoane care le cunoșteau falsitatea | Ordine contradictorii, alarme la Televiziunea Română (TVR), întreruperea legăturilor telefonice, un scenariu militar din august 1989 asemănător alarmelor; mărturii despre un atac simulat la Târgoviște și despre alarme transmise de ministrul apărării | Un document contemporan care să ateste cunoașterea falsității în momentul transmiterii; la București, focuri anterioare apariției televizate a lui Ion Iliescu, din jurul orei 19:00, nu și primelor știri false |
| **Contrarevoluție a Securității** | Tir țintit asupra obiectivelor militare, muniție străină de dotarea unităților din zonă, autori identificați | Tiruri precise la Turda, după o versiune contrazisă de parchetele militare; focuri din blocuri la București; vehicule neidentificate la Reșița și Arad | Potrivit rechizitoriului din 2022, niciun suspect a cărui participare să fi fost dovedită (`OFF-2022, p. 248, 301`); niciun proiectil atipic a cărui legătură cu o victimă să fie stabilită printr-o expertiză cunoscută |
| **Intervenție străină** | Ordine de intervenție, grupuri rămase în țară, violență asociată căilor de intrare | Intrări de cetățeni sovietici mai numeroase în decembrie 1989 decât în decembrie 1988, dar și ieșiri mai numeroase decât intrările (capitolul 16) | Ordine de intervenție neidentificate; numai 3 morți în cele șapte județe de la frontiera de est |
| **Panică și foc între unități proprii** | Victime în locurile în care acționau trupe numeroase, fără comandă și comunicații comune; incidente cu ambele părți identificate | Otopeni, sediul Ministerului Apărării Naționale (MApN), Brăila | Originea primului foc rămâne neexplicată la Reșița, la Arad și la Turda (Anexa E.6), precum și la Brăila (Partea VII, L179) |

### Constatări care diferențiază explicațiile

Distribuția pe județe nu permite deosebirea a trei dintre cele patru explicații: concentrarea deceselor în județele cu garnizoane majore este compatibilă cu diversiunea, cu acțiunea Securității și cu panica. Prima și ultima implică aceeași distribuție a victimelor și se deosebesc numai prin intenție. A doua nu poate fi testată prin efectivele județene, care exclud Trupele de Securitate, Unitatea Specială de Luptă Antiteroristă (USLA) și Direcția a V-a. Potrivit unei situații transmise de SRI în 1991, comandamentul Trupelor de Securitate avea la 22 decembrie 2.859 de cadre, USLA, 766, iar Direcția a V-a, 441 (Vol. 11, f. 2, tabel verificat pe scan); documentul nu precizează unde se aflau acestea. Prima cifră este, întâmplător, egală cu suma cadrelor din cele 18 județe cu garnizoane majore (capitolul 8). În plus, un număr redus de trăgători poate provoca numeroase victime. Numai intervenția străină ar fi presupus o altă distribuție teritorială, cu violențe pe căile de intrare.

Alegerea dintre explicații depinde, de aceea, de existența unei probe decisive pentru fiecare:

- **Diversiunea** ar fi dovedită de un ordin de difuzare a alarmelor sau de un alt act al epocii din care să rezulte că persoana care transmitea alarmele știa că sunt false. Trei mărturii, date în 2006–2018, se apropie de o asemenea probă; fiecare privește alt fapt și nu este confirmată de un al doilea martor (Anexa E.1); pentru cele mai multe alarme este atestată originea militară, nu și cunoașterea falsității.
- **Contrarevoluția Securității** ar fi dovedită de un autor identificat sau de un proiectil atipic legat printr-o expertiză de o victimă. Pentru cazul Turda, cea mai puternică dintre probele aflate în corpus (Anexa E.1), există două versiuni oficiale opuse.
- **Intervenția străină** ar fi dovedită de un ordin anterior zilei de 22 decembrie (capitolul 16).
- **Panica** ar fi dovedită, ca explicație generală, dacă s-ar stabili că și primele focuri proveneau de la forțe de aceeași parte. Eroarea de identificare explică producerea victimelor, nu și originea primului foc: la Brăila, potrivit Raportului Senatului, subunitatea considerată teroristă fusese atacată mai întâi cu foc din clădiri aflate peste drum de unitate (Partea VII, L179).

Argumentele fiecărei explicații și limitele lor sunt prezentate în Anexa E.1.

### Eliminarea alternativelor și problema intenției

Acuzarea își consolidează teza excluzând succesiv Securitatea, forțele străine și rețeaua internă de rezistență (`OFF-2022, p. 299–311`), pentru a conchide că violența „a fost provocată şi indusă în mod intenţionat” (p. 315). Excluderile privesc mai ales o acțiune organizată, iar unele sunt insuficient întemeiate: Securitatea este înlăturată și pe motiv că armata îi întrerupsese comunicațiile (p. 301–304), deși martori citați în același text au primit alarme false prin rețeaua telefonică urbană (p. 258, 266, 273). Chiar dacă toate trei ar fi admise, ele nu ar demonstra intenția, deoarece între alternativele examinate lipsește panica neprovocată, care implică aceleași consecințe observabile ca diversiunea.

Aceeași dificultate este formulată în Raportul Senatului pentru cazul Brăilei, unde evenimentele ar presupune „fie existenţa unor specialişti de înaltă calificare în arta diversiunii, fie cvasitotala lipsă de profesionalism” a celor care trebuiau să controleze situația (Partea VII, L187). Distribuția teritorială a morților nu permite alegerea între cele două posibilități, dar poate indica condițiile în care un incident, indiferent de origine, a rămas izolat sau s-a extins.

---

# Partea a II-a, a. Probă statistică

## 8. Ipoteza I. Asocierea statistică dintre decese și garnizoane și sursele ei de eroare (`HIP-018` + `HIP-016` + `HIP-024`)

> **PROCEDEUL DEMONSTRAT.** Testul prin permutare, urmat de verificarea explicațiilor concurente.
>
> **IPOTEZA I.** În datele pe județe, decesele de după 22 decembrie sunt asociate cu prezența garnizoanelor majore; între județele cu garnizoane nu apare o corelație cu efectivele Securității județene.
>
> **Verdict:** Asociere robustă în date, pe baza unei liste de garnizoane stabilite de autor; nu este confirmată pe date independente și nu arată cauza.

**Obiectul capitolului.** Într-un tabel cu 40 de rânduri, o corelație aparent semnificativă poate apărea din întâmplare. Capitolul prezintă verificarea acestei posibilități și sursele de eroare care pot conduce la o concluzie greșită și atunci când corelația nu este întâmplătoare.

Dacă ipoteza este adevărată, asocierea trebuie să se mențină după corecția pentru teste multiple, după eliminarea județelor cu cele mai multe victime și după schimbarea listei de garnizoane, iar efectivele Securității nu trebuie să mai aibă o valoare explicativă odată ce prezența garnizoanelor este luată în calcul.

### Datele

Pentru fiecare dintre cele 40 de județe din provincie sunt consemnate numărul morților de după 22 decembrie, efectivele Securității județene și existența unei garnizoane majore. Bilanțurile provin din rechizitoriul din 2019, iar efectivele, din volumele SRI (Vol. 9, p. 4). Încadrarea garnizoanelor se întemeiază pe judecata autorului: a fost considerată majoră garnizoana cu un comandament de armată, de divizie sau de marină, cu o bază aeriană importantă, o școală militară de ofițeri ori unități de blindate sau de rachete antiaeriene. Criteriul este îndeplinit de 18 județe, enumerate în Anexa A.1.

### Rezultatul

În cele 18 județe cu garnizoane majore sunt înregistrate 347 dintre cele 373 de decese din provincie, adică 93,0%.

| Județele | Număr | Cadre de Securitate | Morți | Media pe județ |
|---|---:|---:|---:|---:|
| Cu garnizoană majoră | 18 | 2.859 | 347 | 19,28 |
| Fără garnizoană majoră | 22 | 2.009 | 26 | 1,18 |

Testul estimează probabilitatea ca o asemenea diferență să apară din întâmplare. Valorile sunt redistribuite aleatoriu între județe de 20.000 de ori și se înregistrează numărul cazurilor în care diferența este cel puțin la fel de mare. Rezultatul este p = 0,0001, respectiv 0,0007 după corecția pentru cele șapte teste prezentate în capitolul 4. Dacă între garnizoane și decese nu ar exista nicio legătură, o diferență atât de mare ar apărea, așadar, foarte rar. Aceasta este singura concluzie pe care testul o permite. Asocierea prezintă și excepții: în patru dintre cele 18 județe s-a înregistrat cel mult un deces (capitolul 9).

![Figura 18 — Morții de după 22 decembrie pe județe și testul efectivelor județene ale Securității (HIP-016); geometria județelor: Runfola et al. 2020](../figuri/fig1_harta_romania_hip016.png)

### Surse posibile de eroare

**1. O valoare extremă.** Dacă în tabel este inclusă Capitala, corelația liniară dintre efectivele Securității și morți crește de la 0,313 la 0,818. Includerea unei singure observații transformă astfel o corelație slabă într-una puternică. De aceea, Bucureștiul este analizat separat. Asocierea cu garnizoanele se menține și la eliminarea valorilor extreme: fără Sibiu și Brașov, județelor cu garnizoane le revin în continuare 88,1% dintre decese.

**2. Un factor ascuns.** Pe ansamblul provinciei, numărul cadrelor de Securitate și cel al morților cresc împreună (ρ = 0,411; p = 0,0089). Între județele cu garnizoane relația nu se mai observă (ρ = −0,068), ca și între celelalte (ρ = 0,041). Explicația cea mai simplă este că județele cu garnizoane aveau, în medie, și mai multe cadre: 159, față de 91. O interpretare limitată la corelația de pe ansamblul provinciei ar atribui Securității o relație care poate fi produsă de un alt factor. Nici Surdea-Hernea și Plopeanu (2024, p. 12) nu identifică un efect semnificativ al mărimii Securității județene, dar rezultatul lor nu este o confirmare directă: autorii iau în calcul răniții grav după locul de origine, nu decesele după locul producerii. Nici concluzia opusă nu este justificată: cu 18 județe, un efect moderat nu poate fi exclus, iar datele nu cuprind Trupele de Securitate, USLA și Direcția a V-a.

**3. Mărimea orașelor.** Orașele mari puteau avea atât garnizoane, cât și mai multe victime; Siani-Davies (1995, p. 87) asociază violența cu mărimea localității. După introducerea populației urbane ca variabilă de control, corelația de rang scade de la 0,674 la 0,587 și rămâne semnificativă (p = 0,0002). Populația poate explica o parte a asocierii, nu întreaga asociere (Anexa A.1).

**4. Alegerile autorului.** Lista garnizoanelor a fost stabilită după explorarea acelorași date, ceea ce poate favoriza rezultatul. La recodificarea, pe rând, a fiecărei garnizoane drept județ fără garnizoană majoră, ponderea morților rămâne între 70,0% și 93,0%. Proba indică faptul că rezultatul nu depinde de un singur județ, dar nu demonstrează corectitudinea listei. Celelalte limite ale modelului sunt prezentate în Anexa A.1.

### Repetarea pe o a doua statistică

Numărul deceselor folosit mai sus provine dintr-un singur tabel, cel din rechizitoriul din 2019. De aceea, testul a fost repetat pe statistica publicată de Institutul Revoluției Române (Marin 2010), care repartizează decesele pe județe și pe zile. Județele, garnizoanele și testele sunt aceleași. Regulile au fost scrise înaintea calculului, dar după o primă lectură a tabelului (`date/protocol_repetare_ipoteza1.md`); repetarea este deci un control al robusteții, nu un test pe date necunoscute.

| Decesele numărate | În județele cu garnizoane | În toată provincia | Pondere | p, medii | p, ranguri |
|---|---:|---:|---:|---:|---:|
| **23–31 decembrie (varianta principală)** | 305 | 342 | **89,2%** | 0,0001 | 0,0001 |
| 22–31 decembrie | 367 | 410 | 89,5% | 0,0001 | 0,0001 |
| 23–25 decembrie | 270 | 301 | 89,7% | 0,0001 | 0,0001 |
| 23–31 decembrie, fără Sibiu și Brașov | 220 | 257 | 85,6% | 0,0001 | <0,0001 |
| Toate, în afară de cele din 17–21 decembrie | 418 | 471 | 88,7% | 0,0001 | 0,0001 |

*Ziua de 22 decembrie nu intră în varianta principală, deoarece tabelul nu separă orele de dinainte și de după plecarea lui Nicolae Ceaușescu.*

Asocierea se menține în toate cele cinci variante. Nici în acest caz nu apare, între județele cu garnizoane, o corelație cu efectivele Securității (ρ = −0,053; p = 0,8335). Rezultatul se regăsește, așadar, în ambele tabele. Cele două statistici cuprind însă, în mare parte, aceleași victime, iar lista garnizoanelor este aceeași: repetarea nu confirmă independent decesele și nu demonstrează corectitudinea listei.

### Un test neconcludent: distrugerea arhivelor

Datele din 2019 permit și testarea asocierii dintre distrugerea arhivelor Securității și numărul victimelor. Cele opt județe pentru care sursele consemnează distrugeri au în medie 4,75 morți, față de 10,47 în celelalte (p = 0,4820 pentru medii; p = 0,5672 pentru ranguri). Rezultatul nu demonstrează absența unei legături: cu opt județe, testul ar putea să nu detecteze o legătură reală. El este raportat ca *neconcludent*.

### Aspecte care nu pot fi stabilite prin calcul

Aceeași distribuție este compatibilă cu două explicații opuse: garnizoana ca sursă a focului sau ca țintă a lui, cum susține Raportul Senatului pentru cazărmile din Brăila și Turda (Partea VII, L166, L864). Ele pot fi deosebite numai prin documente care consemnează ora, direcția și muniția focurilor. Rezultatul se referă la județe, nu la persoane: din el nu se poate deduce că o victimă a murit lângă o garnizoană sau din cauza ei.

**Criteriul de infirmare.** Ipoteza ar fi infirmată de o corelație cu efectivele Securității care se menține între județele cu garnizoane majore, de o listă de garnizoane întocmită independent, de un specialist în istorie militară, care conduce la alt rezultat, sau de un model care include efectivele reale ale armatei și în care asocierea dispare.

---

## 9. Ipoteza II. Codificarea pe text mascat și controalele ei: condițiile locale din orașele vecine (`HIP-019`)

> **PROCEDEUL DEMONSTRAT.** Codificarea unor texte mascate de către modele de limbaj, urmată de o corelație de rang și de controalele ei.
>
> **IPOTEZA II.** Diferențele dintre bilanțurile unor orașe vecine, după 22 decembrie, se explică parțial prin patru condiții locale: comanda unică, absența civililor înarmați, evidența cadrelor Securității și verificarea reciprocă între unități.
>
> **Verdict:** Exploratorie. Potrivit documentelor, orașele în care trei dintre cele patru condiții (C1–C3) erau mai bine îndeplinite au avut mai puțini morți; codificatorii au recunoscut însă o parte dintre orașe, iar fără codurile lor relația nu se mai observă. Cazul Turda rămâne parțial neexplicat.

**Obiectul capitolului.** O corelație puternică, obținută după un protocol stabilit în prealabil, poate să nu constituie totuși o confirmare a ipotezei. Capitolul prezintă transformarea textului unui raport parlamentar într-un tabel de coduri și explică de ce un rezultat semnificativ rămâne exploratoriu atunci când codificatorii recunosc orașul din textul mascat.

Analiza pornește de la o excepție constatată în capitolul 8: potrivit rechizitoriului din 2019, în Prahova și Bacău nu s-a înregistrat niciun deces după 22 decembrie, iar în Bihor și Iași s-a înregistrat câte unul, deși toate patru au garnizoane majore. O statistică publicată de Institutul Revoluției Române, întocmită după altă lucrare, consemnează câteva decese și în aceste județe: unul în Bacău, la 24 decembrie, și două în Prahova, la 22 și la 26 decembrie (Marin 2010, p. 12, 14). Diferența față de orașele cu zeci de victime rămâne, dar cifra zero este valabilă numai pentru sursa folosită aici. Dacă ipoteza este adevărată, cele patru condiții trebuie să fie mai bine îndeplinite în orașele cu bilanț redus. Este necesar, în plus, ca alarmele să fi existat și în aceste orașe; altfel, absența victimelor s-ar explica prin absența incidentelor. Un număr mare de victime în orașele în care condițiile erau îndeplinite ar contrazice ipoteza; decesele pe care condițiile nu le pot explica îi limitează numai întinderea, deoarece ipoteza privește o parte a diferențelor.

### Datele

Condițiile sunt definite astfel: **`C1`**, comandă militară unică; **`C2`**, civili neînarmați; **`C3`**, evidența și prezența cadrelor Securității; **`C4`**, verificare reciprocă între unități (recunoașterea forțelor proprii și controlul alarmelor înaintea deschiderii focului, comunicate întregului dispozitiv) și disciplină de foc. Condiția C4 depinde în parte de rezultat, deoarece un incident între forțe proprii presupune o recunoaștere eșuată. De aceea, ea este descrisă, dar nu este inclusă în test.

Condițiile au fost codificate de două ori. *Comparația pe perechi* aparține autorului, care cunoștea bilanțurile, și privește orașe apropiate. *Testul T1* cuprinde toate cele 16 orașe cu secțiune proprie în Raportul Senatului; aceiași codificatori au codificat și Galațiul și Prahova, cunoscute din note ale SRI, care intră numai într-o analiză secundară. Din textul fiecărei secțiuni au fost eliminate numele de locuri și mențiunile despre victime. Trei codificatori, instanțe separate ale unui model de limbaj, cărora nu li s-au comunicat ipoteza, bilanțul și codurile anterioare, au încadrat fiecare condiție ca îndeplinită (2), îndeplinită parțial (1), neîndeplinită (0) sau neconsemnată, după un protocol stabilit în prealabil (capitolul 5).

### Comparația pe perechi

![Figura 19 — Trei perechi de orașe și cele patru condiții locale C1–C4 (HIP-019)](../figuri/fig4_anatomia_pacii_perechi_oglinda_hip019.png)

| Oraș / județ | Cadre de Securitate | `C1` | `C2` | `C3` | `C4` | **Morți după 22 dec.** |
|---|---:|:---:|:---:|:---:|:---:|---:|
| **Brăila** | 95 | Nu | Nu | Nu; parțial din 24 dec., după SRI | Nu | **35** |
| **Galați** | 147 | Parțial | Neconsemnat | Da | Parțial | **2** |
| **Brașov** | 194 | Parțial | Nu | Parțial | Nu | **68** |
| **Prahova** | 190 | Parțial | Neconsemnat; civili înarmați semnalați | Da | Parțial | **0** |
| **Turda** | (jud. Cluj) | Parțial | Nu | Parțial | Parțial; nu, după parchetele militare | **12–13** |
| **Cluj-Napoca** | 236 (județ) | Da | Parțial | Parțial; da din 23 dec. | Parțial | **0** |
| **Sibiu** (termen de control) | 143 | Nu | Parțial | Nu | Nu | **86** |

*Codificare realizată de autor, după cunoașterea bilanțurilor. „Neconsemnat” indică faptul că sursele nu documentează condiția, nu că aceasta nu era îndeplinită. Temeiul fiecărei codificări este indicat în Anexa A.2.*

Sensul diferențelor corespunde ipotezei: în nicio pereche o condiție nu este îndeplinită în măsură mai mare în orașul cu bilanț ridicat. Niciuna dintre condiții nu diferă însă clar în toate cele trei perechi, iar pentru niciunul dintre cele trei locuri cu bilanț redus nu sunt documentate toate cele patru condiții. Alarme au existat și în aceste locuri: în Prahova și la Cluj-Napoca sunt consemnate alarme false și focuri, dar nu și decese, iar sursele (pentru Prahova, o singură notă a SRI) atestă verificarea alarmelor sau abținerea de la ripostă (Vol. 7, L2018–2095; Partea V, L264–268, L278).

Perechile au servit la formularea ipotezei și, de aceea, nu pot fi folosite la verificarea ei: orașele au fost alese după cunoașterea bilanțului, iar Brăila și Galațiul diferă și prin factorul examinat în capitolul 8: numai Brăila este codificată drept garnizoană majoră (Anexa E.2). Între surse există, de asemenea, contradicții. Pentru Turda, Raportul Senatului descrie un atac asupra unităților militare, iar parchetele militare, un schimb de focuri între militari. Faptele din fiecare pereche și divergențele dintre surse sunt prezentate în Anexa E.2.

### Rezultatul testului

Scorul fiecărui oraș este media condițiilor C1, C2 și C3; el este corelat cu bilanțul orașului, fixat înaintea codificării (capitolul 5; `date/teste_v4/t1_bilant.csv`). Pentru Brăila, Brașov și Sibiu, acest bilanț (42, 66 și 81 de morți) diferă de cel pe județ din tabelul perechilor (35, 68 și 86). Analiza principală cuprinde 12 orașe: pentru Buzău și Hunedoara nu există un total cert al morților, iar pentru Alba Iulia și Lugoj textul nu permite codificarea. Orașele în care condițiile erau mai bine îndeplinite au avut mai puțini morți (ρ = −0,702; p = 0,0142). Relația nu depinde de un singur oraș: la eliminarea pe rând a fiecăruia, ρ rămâne între −0,826 și −0,655.

Considerat izolat, rezultatul ar părea o confirmare a ipotezei. Controalele arată de ce această interpretare nu este justificată.

### Surse posibile de eroare

**1. Recunoașterea orașului de către codificator.** Întrebat după codificare, codificatorul a recunoscut orașul, adică l-a numit corect cu o siguranță de cel puțin 50%, în 32 dintre cele 48 de codificări ale orașelor din Raport; în 24 dintre cele 54 de codificări (cele 16 orașe, la care se adaugă Galațiul și Prahova), el cunoștea sau presupunea bilanțul, uneori numai pe cel de dinainte de 22 decembrie, ca în cazul orașului Cluj-Napoca. Analiza prevăzută în protocol, fără orașele recunoscute, nu s-a putut calcula, deoarece rămâneau trei orașe. Într-un control adăugat după rezultat, în care se păstrează numai codurile celor care nu au recunoscut orașul, rămân șase orașe, iar relația nu se mai observă (ρ = −0,213; p = 0,7352).

Acest control are, la rândul său, o limită. Pentru șase orașe, o corelație este semnificativă numai începând de la 0,886, prag mai înalt decât valoarea obținută pentru toate orașele; controlul nu putea deci confirma o relație de mărimea celei observate pe toate orașele. Slăbirea ei nu se explică totuși numai prin numărul mic de orașe: dintre cele 924 de grupe de șase orașe care se pot forma din cele 12, numai 20 (2,2%) au o corelație la fel de slabă sau mai slabă. Pentru aceleași șase orașe, valoarea este apropiată și atunci când sunt folosite toate codurile (ρ = −0,176). Relația provine, prin urmare, din orașele pe care toți codificatorii le-au recunoscut, între care se află cele trei cu cele mai multe decese și cele două fără niciun deces. Nu se poate stabili dacă ele au fost recunoscute din cauza bilanțului neobișnuit sau dacă recunoașterea a influențat codurile.

**2. Ordinea în timp.** Violența putea, la rândul ei, să dezorganizeze comanda și evidența cadrelor. Dacă se păstrează numai condițiile atestate înaintea primului foc, rămân opt orașe, iar relația nu este semnificativă (ρ = −0,463; p = 0,2509); pentru acest număr de orașe, pragul este 0,738. Sursele indică situații diferite de la un oraș la altul: la Brăila, plecarea lucrătorilor Securității precedă tragerile, iar la Brașov nu este cert dacă armele au fost distribuite civililor înaintea primului foc sau după el (Anexa E.2).

**3. Cazurile extreme și codificatorul.** Fără Sibiu și Brașov, ρ este −0,625, iar p = 0,0608. Calculate separat pentru fiecare dintre cei trei codificatori, corelațiile sunt de −0,768, −0,697 și −0,530, dintre care ultima nu este semnificativă (p = 0,0757). Acordul dintre codificatori (alfa Krippendorff ordinal) depășește pragul de 0,667 pentru C1 (0,777), C2 (0,801) și C4 (0,895), nu și pentru C3 (0,639), care nu poate fi interpretată separat. Fără această condiție, într-un control adăugat după rezultat, ρ este −0,634 (p = 0,0304).

**4. Mărimea textului codificat.** Când condițiile sunt codificate pe fragmente scurte, nu pe secțiuni întregi (experimentul E4, capitolul 5), relația nu se mai observă (ρ = 0,071; p = 0,8824). Calculul a fost însă posibil numai pentru opt orașe, sub minimul de zece stabilit în protocol, astfel încât rezultatul nu îl înlocuiește pe cel de mai sus, dar nici nu îl sprijină. La repetarea cu un model Gemini au rămas șapte orașe, iar rezultatul este, de asemenea, neconcludent (ρ = −0,357; p = 0,4425).

**5. Omisiunile surselor.** Absența unei mențiuni nu dovedește absența faptului. Cele patru județe pentru care sursele consemnează distribuirea de arme către civili au în medie 33,50 de morți, față de 6,64 în celelalte (`p_rank = 0,0016`). Toate patru au însă garnizoane majore, iar între județele cu garnizoane majore diferența nu mai este semnificativă (33,50 față de 15,21; `p_rank = 0,0833`). În plus, Raportul Senatului cuprinde secțiuni proprii pentru localități din numai 14 județe, toate cu cel puțin patru morți; între acestea, diferența se reduce și mai mult (33,50 față de 21,90; `p_rank = 0,2533`). Asocierea poate fi, în parte, efectul documentării mai bune a locurilor cu victime.

### Aspecte care nu pot fi stabilite prin calcul

Metoda nu permite să se stabilească dacă lipsa condițiilor a produs violența sau dacă violența a dezorganizat comanda, nu indică nici care dintre condiții este necesară și nu permite alegerea între explicațiile opuse formulate pentru Turda de Raportul Senatului, care trimite la un documentar militar, și de parchetele militare. Controlul decisiv ar fi o codificare realizată de persoane care nu cunosc bilanțurile. Ordinea faptelor din fiecare oraș trebuie reconstituită din documente locale: actele comandamentelor, evidența armelor distribuite, registrele unităților. Ele ar permite să se verifice și dacă un fapt nemenționat în Raportul Senatului a lipsit într-adevăr.

**Criteriul de infirmare.** Ipoteza ar fi infirmată de un județ cu garnizoană majoră în care toate cele patru condiții erau îndeplinite și numărul morților a depășit totuși media grupului (19,28), prag convențional; de unul în care `C1–C4` au lipsit fără să se înregistreze decese; sau de o codificare independentă care nu confirmă sensul diferențelor dintre perechi. Turda nu constituie un asemenea caz, deoarece condițiile erau îndeplinite acolo cel mult parțial. Verificarea necesită codificarea celor patru condiții în toate cele 18 județe cu garnizoane majore, după jurnalele de luptă ale unităților, de către persoane care nu cunosc bilanțul; Bacăul, Bihorul și Iașul, cu cel mult un mort, ar trebui examinate cu prioritate.

---

## 10. Ipoteza III. Verificarea reciprocă și deschiderea focului: analiza tuturor întâlnirilor consemnate (`HIP-017` + `HIP-007`)

> **PROCEDEUL DEMONSTRAT.** Un tabel cu patru celule, construit din toate cazurile găsite, inclusiv din cele în care nu s-a tras; testul exact Fisher și numărul cazurilor lipsă care ar răsturna rezultatul.
>
> **IPOTEZA III.** Absența legăturilor dintre unități și alarmele neverificate au transformat incidente izolate în confruntări armate.
>
> **Verdict:** Mecanism plauzibil, descris de documente. În cele 42 de întâlniri dintre forțe proprii pentru care textul permite o concluzie, focul este consemnat în 17 din 21 de cazuri când verificarea nu era posibilă și în 4 din 21 când era. Frecvența reală nu este cunoscută, iar originea semnalelor radar rămâne nestabilită.

**Obiectul capitolului.** Cauzele unor incidente nu pot fi stabilite numai prin examinarea lor, deoarece lipsește comparația cu situațiile asemănătoare în care nu s-a produs niciunul. Capitolul prezintă un test construit din toate întâlnirile dintre forțe de aceeași parte găsite în sursele examinate și calculează numărul întâlnirilor nemenționate de surse care ar fi suficient pentru ca asocierea să nu mai fie semnificativă.

Lipsa legăturilor și alarmele neverificate formează un singur mecanism: fără legături, o alarmă falsă nu putea fi dezmințită înaintea contactului. Modelul distinge două niveluri. Primul cuprinde incidentele inițiale: focuri ai căror autori nu au fost identificați, dar și evenimente minore, precum neoprirea unui autoturism la somație. Al doilea cuprinde amplificarea, adică procesele prin care un incident limitat antrenează unități care nu își cunosc reciproc prezența, nu pot comunica și au fost avertizate asupra unui atac. Testul privește al doilea nivel și, în cadrul lui, numai posibilitatea verificării.

![Figura 20 — Modelul propus: comunicații întrerupte, alarme și incidente locale (HIP-017 + HIP-007)](../figuri/fig2_graf_motor_bistratificat_hip017.png)

Dacă mecanismul a funcționat, alarma trebuie să preceadă focul, legătura să lipsească în momentul contactului, iar același ordin sau aceeași alarmă să rămână fără consecințe acolo unde verificarea era posibilă. Ipoteza ar fi contrazisă de lupte extinse între unități care comunicau normal sau de o cronologie în care amplificarea precede atât alarmele, cât și lipsa legăturilor.

### Datele

Au fost căutate toate situațiile în care două forțe de aceeași parte s-au întâlnit sau urmau să se întâlnească, în Părțile IV–VII ale Raportului Senatului, în secțiunile pe orașe ale rechizitoriului din 2022 și în nota SRI privind Prahova. Au rezultat 102 episoade, dintre care 37 cu foc asupra forței proprii și 65 fără. Doi codificatori, instanțe separate ale unui model de limbaj, au primit texte întrerupte înaintea deznodământului și au stabilit dacă cei care puteau trage aveau la dispoziție un mijloc de verificare: legătură, parolă, anunț ajuns la dispozitiv sau contact direct. Răspunsurile lor coincid în 99 din cele 102 cazuri (kappa 0,950).

Cazul județului Arad ilustrează importanța întâlnirilor fără foc. Forțe ale aceleiași părți s-au întâlnit acolo de trei ori în situații în care se puteau confunda reciproc cu adversarul. În două cazuri focul a fost evitat, potrivit Raportului, deoarece comandanții se cunoșteau personal sau ordinul a fost contramandat; în al treilea caz, un transportor al armatei a tras asupra unui blindat al miliției și a ucis un căpitan (Partea VII, L130, L132, L138). O listă limitată la incidente l-ar fi inclus numai pe ultimul. Exemplul provine dintr-o singură sursă și are rol explicativ, nu probatoriu.

### Rezultatul

În 60 de episoade, textul nu permite o concluzie. Pentru celelalte 42, tabelul indică numărul cazurilor în care s-a deschis focul.

| Înaintea contactului | S-a deschis focul | Nu s-a deschis focul |
|---|---:|---:|
| Verificarea era posibilă | 4 | 17 |
| Verificarea nu era posibilă | 17 | 4 |

Diferența este semnificativă (testul exact Fisher, p = 0,0001; 0,0003 după corecția Holm). Ea se menține fără episoadele cu încadrare discutabilă (p = 0,0063), fără textele prea scurte (p = 0,0004), fără cele care păreau să dezvăluie deznodământul (p = 0,0002) și la un test prin permutări efectuate numai între episoadele din același oraș (p < 0,001; control adăugat după rezultat). Cele patru situații în care s-a tras deși verificarea era posibilă, la Otopeni, la Mangalia și de două ori la Ploiești, arată că existența unui mijloc de verificare nu garantează folosirea lui.

### Surse posibile de eroare

**1. Omisiunea întâlnirilor fără foc.** Sursele menționează probabil mai rar întâlnirile fără foc decât luptele. Ar fi suficient ca sursele să fi omis 16 întâlniri fără foc în care verificarea nu era posibilă pentru ca asocierea să nu mai fie semnificativă. Regula scrisă înaintea calculului fixa pragul la 21 de omisiuni, număr egal cu cel al episoadelor codificate pe acel rând: dacă sunt suficiente mai puține, capitolul trebuie să prezinte rezultatul ca posibil efect al consemnării. Pragul nu este atins; rezultatul poate fi deci, în parte sau în întregime, un efect al modului de consemnare (`date/protocol_controale_statistice.md`).

**2. Dependența mențiunii de deznodământ.** Este posibil ca documentele să menționeze lipsa verificării mai ales atunci când s-a tras, ca explicație a focului: potrivit Raportului, sosirea companiei trimise la Televiziune, „nefiind anunţată a determinat riposta” (Partea IV, L809). Dacă mențiunea lipsei verificării s-ar datora unei asemenea practici de redactare în 12 dintre cele 17 episoade cu foc și fără verificare, iar acestea ar fi scoase din tabel, rezultatul nu ar mai fi semnificativ (p = 0,0816). Dacă, în asemenea episoade, verificarea ar fi fost în realitate posibilă, iar ele ar fi trecute pe celălalt rând al tabelului, ar fi suficiente șase (p = 0,0516).

**3. Episoadele fără concluzie.** Cele 60 de episoade care nu pot fi încadrate pe baza textului s-au soldat mai rar cu foc (16 din 60) decât celelalte (21 din 42); episoadele codificate nu constituie deci un eșantion reprezentativ. Repartizate în mod egal între cele două rânduri ale tabelului, episoadele neîncadrate slăbesc asocierea, fără să o înlăture (p = 0,0129). La repartizarea cea mai nefavorabilă, asocierea se inversează.

**4. Pregătirea și proveniența textelor.** Rezumatele au fost redactate de cel care pregătise lista și cunoștea deznodământul. Dintre cele 42 de episoade, 24 provin din București și Brașov; dacă se reține un singur episod pentru fiecare localitate, rămân 15 cazuri, prea puține pentru o concluzie (p = 0,2507).

În documente, legătura dintre lipsa verificării și focul între unități proprii este, așadar, clară. Numai arhivele unităților pot indica în ce măsură ea reflectă evenimentele și în ce măsură provine din modul în care acestea au fost consemnate.

### Alarmele și semnalele radar: aspecte netestabile

Rolul alarmelor nu a putut fi testat, deoarece în niciun episod sursa nu afirmă că o alarmă a lipsit: nu există termen de comparație. Documentele consemnează numai cazuri individuale. Cea mai clară succesiune este cea de la Brașov, unde un civil auzise la televizor că orașul este atacat când „nu se auzise niciun foc” (`OFF-2022, p. 237`, declarație din 2006).

Nici rolul semnalelor radar nu a putut fi testat. Atât rechizitoriile, cât și Raportul Senatului susțin că cele mai multe ținte aeriene erau simulate, dar acordul nu constituie o confirmare multiplă, deoarece Partea VIII a Raportului reia, în 16 pasaje, o sinteză militară din 1991 (capitolul 12). Autorul semnalelor nu este stabilit, iar contribuția lor la un foc între forțe proprii este documentată, indirect, într-un singur caz, cel al elicopterelor de la Tuzla (`OFF-2022, p. 119–120`). Bruiajul radiolocatoarelor de pe avioane nu este explicat în mod evident de sistemul `Almaz-2`, invocat în ambele rechizitorii ca mijloc posibil de generare a țintelor false (Anexa B), iar Raportul Senatului înclină spre o acțiune externă, coordonată cu una internă, deși admite că acțiunile aeriene au fost declanșate din interiorul țării (Partea VIII, L117–118, L129, L142). Întreruperea legăturilor telefonice, semnalele radar și cazurile documentate, inclusiv cele pe care mecanismul nu le explică, sunt prezentate în Anexele E.4, E.5 și E.6.

### Aspecte care nu pot fi stabilite prin calcul

Testul arată că focul este consemnat mai des în situațiile în care verificarea lipsea; el nu permite identificarea celor care au tras primii sau au provocat alarmele și nici stabilirea intenției lor. Nici declararea identității nu a fost întotdeauna suficientă: în blocul Romarta din București, două grupuri de militari și-au declarat reciproc apartenența la armată, dar nu și-au acordat crezare și au tras până spre dimineață (`OFF-2022, p. 148–150`, declarații din 1990). Originea alarmelor și intenția celor care le-au transmis pot fi stabilite numai din jurnale de luptă, din planșetele punctelor de comandă și din mărturii confruntate între ele.

**Criteriul de infirmare.** Ipoteza ar fi infirmată de jurnale de unitate din care ar rezulta că dispozitivele angajate în lupte comunicau între ele sau că amplificarea a precedat atât alarmele, cât și lipsa legăturilor. Pentru semnalele radar, infirmarea s-ar putea întemeia pe planșetele punctelor de comandă și pe dosarele din 1990 ale CAAT, confruntate cu un test al mijloacelor din dotare, precum și pe ordinele privind frecvența de război.

---

## 11. București. Analiza deceselor cu autor neidentificat: studiu de caz pentru Ipotezele II și III (`HIP-020`)

> **PROCEDEUL DEMONSTRAT.** Încadrarea fiecărui deces după ceea ce arată documentul și calculul intervalului posibil atunci când lipsesc date.
>
> **OBIECTUL CAZULUI.** Cele 480 de decese din București (409) și Ilfov (71), 56,3% din total, permit confruntarea ipotezelor formulate pentru provincie cu un caz din afara acesteia.
>
> **Verdict:** Incidentele în care ambele părți sunt identificate, cu cel puțin 15,4% dintre decese, ilustrează mecanismul Ipotezelor II și III, nu și ponderea lui. Pentru celelalte decese, împrejurările, autorul și proiectilul rămân, de regulă, necunoscute.

**Obiectul capitolului.** Pentru cele mai multe decese din Capitală, documentele examinate nu indică autorul tirului. Capitolul prezintă un procedeu de calcul adecvat acestei situații: rezultatul este exprimat printr-un interval, nu printr-o pondere unică, iar un calcul limitat la cazurile lămurite ar conduce la altă concluzie.

Potrivit Ipotezei II, incidentele grave ar trebui să se producă acolo unde lipsesc comanda unică și verificarea; potrivit Ipotezei III, ele ar trebui să urmeze o succesiune formată din alarmă, sosire neanunțată și foc, în absența legăturii dintre părți. Ipotezele ar fi contrazise de decese concentrate în afara obiectivelor apărate, de o pondere mare a proiectilelor atipice sau de incidente între unități care comunicau.

![Figura 21 — București și Ilfov: dispunerea trupelor, incidentele majore și răniții de la Televiziune (HIP-020)](../figuri/fig9_anatomia_bucurestiului_480_hip020.png)

### Datele

Au fost efectuate două numărători. Prima pornește de la incidente: șase confruntări între unități proprii, cu bilanț separat, identificate în Raportul Senatului (Partea IV) sau în rechizitoriul din 2022 (Anexa E.7). A doua pornește de la victime. Ordonanța de clasare din 14 octombrie 2015, infirmată în anul următor ([`ORD-2015`](https://mpublic.ro/old/presa/2015/ordonanta_clasare_14_10_2015.pdf)), descrie pe scurt fiecare deces, iar fiecare caz a fost încadrat după împrejurarea indicată în text. Un model de limbaj, folosit drept al doilea codificator, a codificat, fără acces la prima codificare, un eșantion aleatoriu de 72 dintre cele 362 de decese din București (kappa 0,884). Regula, corecturile și lista incidentelor se află în Anexa A.3.

### Rezultatul

Cele șase incidente însumează cel puțin 74 de morți, între care și civili, adică 15,4% din cei 480 din București și Ilfov; fără Otopeni, 26 din cei 409 din București, adică 6,4%. Numărătoarea pe victime conduce la un rezultat diferit. Dintre cele 362 de decese din București de după 22 decembrie, 18 (5,0%) pot fi atribuite focului între unități proprii, iar 35 (9,7%), focului militarilor, al gărzilor sau al filtrelor asupra unor civili; pentru 293 (80,9%), autorul nu este indicat, de regulă fără a se preciza că ar fi fost căutat.

Datele lipsă pot fi luate în calcul fără nicio presupunere despre ele. Minimul este ponderea care rezultă dacă niciun deces fără autor nu are cauza respectivă, iar maximul, cea care rezultă dacă toate o au. Tabelul le prezintă alături de ponderile calculate numai între decesele cu autor indicat.

| Decesele din `ORD-2015` | Total | Cu autor indicat | Foc propriu: între cele cu autor indicat | Foc propriu: minim–maxim | Foc asupra civililor: între cele cu autor indicat | Foc asupra civililor: minim–maxim |
|---|---:|---:|---:|---:|---:|---:|
| **București** | 362 | 67 | 26,9% | 5,0–86,5% | 52,2% | 9,7–91,2% |
| **Ilfov** | 14 | 13 | 30,8% | 28,6–35,7% | 61,5% | 57,1–64,3% |
| **Provincie** | 244 | 102 | 32,4% | 13,5–71,7% | 52,0% | 21,7–79,9% |

*După 22 decembrie 1989. Ordonanța nu include cele 48 de decese de la aeroportul Otopeni și nu este prezentată drept o evidență completă a victimelor; pentru București cuprinde 362 de decese de după 22 decembrie, față de 409 în rechizitoriul din 2019. Intervalele nu sunt intervale de încredere: ele cuprind toate valorile compatibile cu textul.*

Pentru București, ponderea focului propriu poate avea orice valoare între 5,0% și 86,5%. Din acest document nu rezultă deci nici că cele mai multe decese provin din foc propriu, nici contrariul. Concluzia este aceeași pentru provincie. Numai în Ilfov, unde autorul este indicat în 13 din 14 cazuri, intervalul este îngust, dar cazurile sunt prea puține pentru o generalizare.

### Surse posibile de eroare

**1. Limitarea la cazurile cu autor indicat.** Dintre decesele cu autor indicat, focului propriu îi revin 26,9%, de peste cinci ori mai mult decât minimul. Cazurile lămurite nu constituie însă un eșantion reprezentativ pentru celelalte: autorul este identificat mai ușor atunci când ambele părți erau cunoscute.

**2. Regula de încadrare.** La prima codificare, focului propriu îi reveneau 6,9% dintre decese. După recitirea tuturor cazurilor, potrivit unei reguli scrise, îi revin 5,0%: în 12 cazuri, dintre care șapte fuseseră încadrate ca foc propriu, autorul fusese dedus din direcția focului, din context sau din temeiul juridic, fără a fi indicat în text. Acordul ridicat dintre doi codificatori atestă aplicarea uniformă a regulii, nu și corectitudinea ei.

**3. Concordanța aparentă a celor două numărători.** Ponderile de 6,4% și 5,0% sunt apropiate, dar numai patru decese apar cu certitudine în ambele calcule. A doua pondere nu o confirmă deci pe prima. Ambele constituie praguri minime.

**4. Alegerea incidentelor.** Cele șase incidente au fost reținute deoarece ambele părți sunt cunoscute, iar lista lor nu este exhaustivă. Ele ilustrează funcționarea mecanismului, nu frecvența lui.

### Contribuția cazului la Ipotezele II și III

Cazul este compatibil cu ambele ipoteze și permite precizarea a două dintre condiții. Comanda unică trebuie să fie efectivă la fața locului: unitățile primiseră ordinul de a executa numai ordinele MApN, dar, potrivit rechizitoriului, efectivele masate în perimetre reduse, „de cele mai multe ori, […] nu se cunoşteau între ele” (`OFF-2019 L2704–2731`). Recunoașterea reciprocă trebuie comunicată tuturor apărătorilor. Diferența este ilustrată de două sosiri ale trupelor de Securitate, trimise în sprijin și privite cu suspiciune. La Otopeni, coloana fusese recunoscută la intersecția cu DN 1, dar informația nu a ajuns la apărătorii aerogării, iar 48 de persoane au murit; la Boteni, comandantul bazei a primit personal trupele și nu s-au înregistrat victime (`OFF-2022, p. 113, 117–118`; Partea IV, L772–775). Cele două cazuri nu sunt independente: al doilea s-a produs în seara aceleiași zile.

Coloanele chemate la sediul MApN, indiciile unei alarme deliberate și faptele pe care focul din eroare nu le explică sunt prezentate în Anexa E.7. La nivel central, documentele nu indică o comandă unică între 22 și 24 decembrie (Anexa E.3).

### Aspecte care nu pot fi stabilite prin calcul

Pentru cele mai multe decese, documentele publice examinate nu indică autorul tirului, iar această lipsă nu poate fi suplinită prin calcul. Ea nu poate fi folosită nici ca indiciu al prezenței teroriștilor, nici ca indiciu al absenței lor. Registrele medico-legale, expertizele balistice și volumele nepublicate ale rechizitoriului ar permite reconstituirea fiecărui caz.

**Criteriul de infirmare.** Interpretarea ar fi infirmată de registre medico-legale nominale sau de volumele II–IV ale rechizitoriului din 2022, dacă din acestea ar rezulta o pondere mare a proiectilelor atipice, decese concentrate în afara obiectivelor apărate ori o distribuție în timp diferită de cea dedusă din ordonanța din 2010.

---

# Partea a II-a, b. Probă deterministă, prin calcul asupra textelor

## 12. Ipoteza IV. Textul comun și mărturia unică: Raportul Senatului și rechizitoriile (`HIP-027`)

> **PROCEDEUL DEMONSTRAT.** Detectarea automată a textului comun, urmată de clasificarea pasajelor după sursa pe care o indică documentul.
>
> **IPOTEZA IV.** Raportul Senatului și rechizitoriile au pasaje comune, concentrate în prezentarea contextului și a evenimentelor de până în seara zilei de 22 decembrie, provenite unele din altele sau dintr-un izvor comun; în aceste pasaje, ele nu se confirmă independent.
>
> **Verdict:** Susținută pentru pasajele comune. Izvorul comun este dovedit numai pentru pasajele din *Sinteza Parchetelor Militare (1990–1994)*, folosită de ambele instituții. Pentru proza locală, preluarea din Raport este explicația mai economică, dar nedovedită.

**Obiectul capitolului.** Capitolul examinează, cu ajutorul unui program, dacă documentele oficiale care conțin aceleași afirmații constituie mai multe mărturii sau una singură, repetată. Sunt prezentate identificarea textului comun, separarea citatelor declarate de preluările nesemnalate și motivele pentru care cantitatea de text comun nu constituie, singură, o probă.

Dacă ipoteza este adevărată, documentele trebuie să aibă în comun nu doar fapte, ci și formulări pe care faptele nu le impun, concentrate în anumite capitole. Între documente fără legătură, asemănările trebuie să se limiteze la formule administrative și la piesele citate de amândouă.

### Datele

Au fost comparate 38 de texte, cu 1.185.296 de unități lexicale: cele 33 incluse în repository și cinci surse externe păstrate local; cele patru arhive externe în limba engleză nu au intrat în comparație. Volumul I integral al rechizitoriului din 2019 (`OFF-2019-I`) și rechizitoriul din 2022 au fost comparate separat, cu aceleași reguli; extrasul anonimizat din 2019 servește drept control.

Programul caută șiruri identice de șapte cuvinte (capitolul 4). Le unește într-un pasaj dacă între ele diferă cel mult patru cuvinte, iar distanța dintre ele diferă de la un text la altul cu cel mult trei, și reține numai pasajele de cel puțin 12 cuvinte dintre instituții diferite. Fiecare pasaj comun Raportului Senatului și rechizitoriului din 2019 a fost apoi citit și încadrat: citat atribuit Comisiei sau document anunțat ca aflat în Raport; document ori declarație pe care ambele texte le puteau cita separat; text din sintezele Parchetului; *proză neatribuită*, adică text comun fără indicarea sursei. Prima etapă este deterministă. A doua se întemeiază pe lectură și interpretare, iar rezultatul ei este publicat rând cu rând (`date/clasificare_pasaje_senat_rechizitoriu_2019_integral.csv`).

### Rezultatul

![Figura 22 — Textele comune dintre SRI, Senat și Parchet și poziția separată a Raportului Tismăneanu (HIP-027)](../figuri/fig10_arbore_copiere_hip027.png)

| Pereche instituțională | Cuvinte comune (`≥ 12` cuv.) | Pasaje | Pondere în textul mai nou | Natura relației |
|---|---:|---:|---:|---|
| **SRI (1991–1992) și Senat (1994)** | `1.201` | `44` | `0,4%` | Preluare declarată de comisie |
| **Marele Stat Major și CAAT (1991) și Senat (1994)** | `398` | `16` | `0,1%` | Preluare declarată numai parțial |
| **Senat (1994) și Parchet (2019)** | **`6.310`** | **`195`** | `3,6%` | Citate și documente atribuite; proza neatribuită, fără trimitere |
| **Senat (1994) și Parchet (2022)** | `2.854` | `121` | `1,2%` | Niciun citat atribuit Raportului |
| ***Sinteza* (1990–1994) și Parchet (2019)** | `9.605` | `6` | `6,0%` | Extrase redate între ghilimele, cu indicarea sursei |
| **Parchet (2019) și Parchet (2022)** | `100.804` | `1.020` | `50,3%` | Aceeași instituție, același dosar |
| **SRI (1991–1992) și Parchet (2019)** | `0` | `0` | `0%` | Nicio preluare directă |
| **Tismăneanu (2006) și restul corpusului** | `19` | `1` | `sub 0,01%` | Numai definiția genocidului din Codul penal |

*Cuvintele sunt însumate pe perechi de documente; ponderea este calculată pe cuvinte numărate o singură dată și se raportează la lungimea textului mai nou. Pentru _Sinteza_, tabelul indică extrasele redate în 2019; pentru Marele Stat Major și CAAT, comparația s-a făcut după unificarea grafiei î/â. În cazul celor două rechizitorii, celor 100.804 cuvinte din 2019 le corespund 105.532 în textul din 2022; pentru Raportul Tismăneanu, ponderea se raportează la acesta. Lungimile sunt numărate în unități lexicale normalizate și diferă, de aceea, de numărul de cuvinte din Anexa C.*

Rechizitoriul din 2019 are în comun cu Raportul Senatului 178 de fragmente distincte, cu 5.836 de cuvinte, adică 3,6% din text. Distribuția este inegală: 10,3% din capitolele I–VII, care se încheie cu seara zilei de 22 decembrie, și 1,3% din restul actului. După clasificare rămân 1.309 cuvinte de proză neatribuită, în 66 de fragmente, toate în prima parte. Argumentul se întemeiază pe această categorie, nu pe total.

Importanța formulării este ilustrată de următorul pasaj. Rechizitoriul afirmă despre Nicolae Ceaușescu că, *„în megalomania sa paranoică, a rămas insensibil la toate semnalele exterioare, incapabil să recepteze corect sensul istoriei şi prea puţin dispus să se adapteze progresului acesteia. Rezultatul, o izolare totală a ţării noastre pe plan extern, fără precedent în trecutul istoric al României”* (`OFF-2019-I, p. 6`; `OFF-2019 L132–137`). Fraza se află, cu aceeași topică, în Raportul Senatului (Partea I, L234), care conține în plus o incisă; rechizitoriul nu trimite la Raport. Finalul ei apare și în ordonanța parchetului militar din 2010, dar fără „megalomania sa paranoică” (Anexa A.4). Constatarea independentă a aceluiași fapt nu explică exprimarea aceleiași judecăți de valoare prin aceleași cuvinte, în aceeași ordine.

### Surse posibile de eroare

**1. Pragul ales.** Pragul de 12 cuvinte a fost ales de autor. Comparația a fost repetată cu alte cinci praguri și cu două perechi de control, documente între care nu se cunoaște nicio preluare. Tabelul indică ponderea textului comun în rechizitoriul din 2019 (%).

| Pasaje de cel puțin … cuvinte | 8 | 10 | 12 | 15 | 20 | 30 |
|---|---:|---:|---:|---:|---:|---:|
| Raportul Senatului, capitolele I–VII | 13,14 | 11,43 | **10,30** | 9,35 | 7,90 | 6,45 |
| Raportul Senatului, restul actului | 1,89 | 1,43 | **1,29** | 1,18 | 0,96 | 0,75 |
| Control: notele SRI, tot actul | 0,06 | 0,00 | **0,00** | 0,00 | 0,00 | 0,00 |
| Control: Raportul Tismăneanu, tot actul | 0,03 | 0,01 | **0,01** | 0,01 | 0,01 | 0,00 |

La toate cele șase praguri, partea comună cu Raportul Senatului este de 7,0 până la 8,6 ori mai mare în capitolele I–VII decât în rest, iar în perechile de control textul comun nu depășește 0,06% din act. Pragul influențează cantitatea, nu concluzia.

**2. Textul reformulat.** Programul nu recunoaște parafrazele. Dacă se cere identitatea fiecărui cuvânt, rămân 5.031 de cuvinte comune; dacă se acceptă șiruri mai scurte și diferențe mai mari, rezultă 6.639. În ambele variante, textul comun rămâne concentrat în capitolele I–VII. Deoarece parafrazele nu sunt numărate, cifra de 5.836 este o valoare minimă a textului comun. Un model de limbaj ar putea identifica și asemănările de sens, dar acestea nu deosebesc o preluare de două relatări despre același fapt.

**3. Totalul brut.** Însumat pe perechi de documente, textul comun are 6.310 cuvinte, deoarece unele pasaje apar în mai multe părți ale Raportului. Dintre cele 5.836 de cuvinte distincte, 2.543 aparțin citatelor atribuite Comisiei și documentelor anunțate, 1.746 reproduc documente și declarații pe care ambele texte le puteau cita separat, iar 238 provin din sintezele Parchetului. O concluzie întemeiată numai pe total ar prezenta drept preluare nesemnalată un text din care 43,6% sunt citate atribuite Comisiei sau documente anunțate.

**4. Izvorul comun.** Două texte pot fi asemănătoare fără ca unul să îl fi preluat pe celălalt, dacă ambele folosesc un al treilea. Un asemenea text există: *Sinteza Parchetelor Militare (1990–1994)*, la care Raportul trimite de 15 ori și din care rechizitoriul redă 9.605 cuvinte. În extrasele cunoscute, ea explică numai 215 dintre cuvintele comune, iar un singur fragment din cele 66 de proză neatribuită provine dintr-un paragraf care o citează. Pentru proza locală, preluarea din Raport rămâne explicația mai economică, dar nedovedită. Verificările se află în Anexa A.4.

### Verificarea pe baza rechizitoriului din 2022

Prin încheierea din 9 octombrie 2020, judecătorul de cameră preliminară al Înaltei Curți a înlăturat din materialul de urmărire penală rapoartele Comisiei Senatoriale și documentele care au stat la baza lor (`OFF-2022, p. 335–336`). Dacă textul comun ar fi fost format numai din citate declarate, el ar fi trebuit să dispară. Din noul act lipsesc toate citatele atribuite Senatului, dar s-au păstrat 62 din cele 66 de fragmente de proză neatribuită, cu 1.185 din 1.309 cuvinte. Nici cele două rechizitorii nu se confirmă reciproc: versiunea din 2022 reia 62,8% din cuvintele celei din 2019.

### Regula metodologică rezultată

Critica de text formulează regula în termeni stricți: o copie nu adaugă nimic mărturiei modelului ei, cu excepția locurilor în care se abate de la el. Repetarea unui text nu constituie, așadar, o confirmare independentă. În întreaga lucrare, afirmațiile care se întemeiază exclusiv pe documente care reproduc același text sunt considerate ca având o singură confirmare, indiferent de numărul documentelor care le repetă. Regula se aplică pasaj cu pasaj: niciun fragment de cel puțin 12 cuvinte nu este comun întregului lanț, de la SRI la rechizitorii, iar acestea conțin și probe administrate după 1994. Concordanța poate rezulta și din ajustarea deliberată a unei evidențe după alta; un asemenea caz, privind datele energetice din decembrie 1989 și cunoscut dintr-o notă a Securității, este prezentat în Anexa E.8. Hotărârile CEDO, documentele din decembrie 1989 și arhivele externe își păstrează valoarea de surse separate.

### Aspecte care nu pot fi stabilite prin calcul

Programul nu poate stabili direcția preluării. Aceasta se determină prin critica textelor, pe baza datei redactării, a erorilor comune și a accesului fiecărei instituții la dosarele celeilalte. Un pasaj preluat nu este, din acest motiv, fals, dar nu constituie o a doua mărturie. Motivele păstrării acestor pasaje și semnificația lor pentru desfășurarea anchetei sunt probleme de competența istoricilor și a juriștilor.

**Criteriul de infirmare.** Decisivă ar fi colaționarea textului integral al *Sintezei Parchetelor Militare (1990–1994)*, aflat, potrivit rechizitoriului, în dosarul nr. 53/J.I.3 al Comisiei Senatoriale (`OFF-2019-I, p. 211`). Dacă ar conține și proza locală, și ordinea orașelor comună Raportului și rechizitoriilor (Anexa A.4), filiația directă ar trebui reinterpretată în întregime ca descendență dintr-un text comun; concluzia privind lipsa de independență ar rămâne valabilă. Aceasta din urmă ar fi infirmată dacă aceleași pasaje s-ar regăsi, ca formule curente, în texte fără legătură cu cele două instituții sau dacă ar lipsi din originalul Raportului.

---

## 13. Ipoteza V. Numărarea numelor și efectul mascării: persoanele din rechizitorii (`HIP-022`)

> **PROCEDEUL DEMONSTRAT.** Numărarea mențiunilor nominale, compararea ierarhiilor și măsurarea efectului mascării.
>
> **IPOTEZA V.** Rechizitoriile concentrează mențiunile nominale asupra inculpaților.
>
> **Verdict:** Susținută. Afirmația din v3.1 potrivit căreia ierarhia actorilor nu se corelează cu cea din Raportul Senatului a fost infirmată.

**Obiectul capitolului.** Capitolul analizează distribuția mențiunilor nominale în rechizitorii și efectul mascării numelor asupra rezultatului. Aplicată unui act din care lipseau nume, numărarea, procedeu aparent elementar, a condus, în versiunea 3.1 a acestui studiu, la o concluzie falsă. Sunt prezentate originea erorii, modul în care a fost identificată și concluziile posibile după corectarea ei.

Dacă ipoteza este adevărată, ponderea inculpaților trebuie să fie net mai mare în actele de acuzare decât în raportul parlamentar, iar diferența trebuie să se mențină după restituirea numelor mascate și după schimbarea listei de persoane.

### Datele

Au fost numărate mențiunile a 26 de persoane, alese de autor, cu aceleași reguli în toate textele: fiecare desemnare prin numele de familie reprezintă o mențiune, iar omonimele sunt excluse după citirea contextului. Actul din 2019 există în două forme: volumul I integral, în care toate cele 26 de persoane sunt numite, și extrasul anonimizat, în care șapte sunt mascate și din care lipsesc pasaje. Compararea celor două forme permite măsurarea efectului mascării.

### Rezultatul

![Figura 23 — Mențiunile actorilor-cheie în Raportul Senatului, în rechizitorii și în Raportul Tismăneanu (HIP-022)](../figuri/fig11_selectie_biologica_hip022.png)

Dintre cele 26 de persoane, trei ofițeri de rang mediu sunt desemnați prin funcție, deși numele lor apar în sursele publice: comandantul garnizoanei Sibiu, prezent și în figură, comandantul USLA și șeful de stat-major al USLA.

| Indicator (`N = 26` de actori) | Senat `1994` | Extras `2019` | Parchet `2019` | Parchet `2022` |
|---|---:|---:|---:|---:|
| Mențiuni, total | `1.283` | `376` | `1.409` | `1.264` |
| **Cei trei inculpați** | **`158` (`12,3%`)** | **`191` (`50,8%`)** | **`467` (`33,1%`)** | **`572` (`45,3%`)** |
| Inculpații, fără cei `7` actori mascați în extras | `17,5%` | `51,1%` | `41,7%` | `55,0%` |
| Generalul Milea | `225` (`17,5%`) | `20` (`5,3%`) | `69` (`4,9%`) | `41` (`3,2%`) |
| Generalul Gușă | `160` (`12,5%`) | `2` (`0,5%`) | `61` (`4,3%`) | `40` (`3,2%`) |
| Generalul Stănculescu | `96` (`7,5%`) | `0` (mascat) | `161` (`11,4%`) | `126` (`10,0%`) |
| Corelația de rang cu Senatul (`ρ`) | — | `+0,089` | **`+0,399`** | **`+0,435`** |

Cei trei inculpați însumează 12,3% din mențiuni în Raportul Senatului, 33,1% în rechizitoriul din 2019 și 45,3% în cel din 2022. Între cele două rechizitorii, ambele fără persoane mascate, creșterea este de 12 puncte procentuale. Ea nu provine, în principal, din textele citate de procuror (declarații și documente reproduse): în citate, separate aproximativ pe baza ghilimelelor, ponderea trece de la 34,4% la 37,0%, iar în textul propriu al procurorului, de la 32,3% la 49,3%. Nu a fost aplicat un test de semnificație, deoarece mențiunile din interiorul aceluiași text nu constituie observații independente.

### Concluzie eronată produsă de mascare

Versiunea 3.1 folosea numai extrasul anonimizat. Corelația de rang cu Raportul Senatului era foarte slabă (ρ = +0,040; +0,089 după numărătoarea actuală), iar lucrarea a dedus din această valoare că documentele conțin două ierarhii diferite. În extras, 11 dintre cele 26 de persoane nu aveau însă nicio mențiune, șase din cauza mascării. În volumul integral, corelația este de +0,399, iar în textul din 2022, de +0,435; fără cei trei inculpați, de +0,366 și +0,449. Rechizitoriile nu inversează ierarhia din Raport, ci îi suprapun o concentrare asupra inculpaților.

Mascarea a modificat și ponderea inculpaților: 50,8% în extras, față de 33,1% în volumul integral. Din cele 17,7 puncte procentuale ale acestui surplus, 8,6 rezultă din eliminarea celor șapte persoane mascate din numărătoarea pe volumul integral (41,7% în loc de 33,1%), iar restul de 9,1, din pasajele omise; cele șapte persoane concentrează 29,6% din mențiunile Senatului (380 din 1.283), iar împărțirea depinde de ordinea calculului. Regula care rezultă privește orice text anonimizat: valoarea zero poate însemna că persoana lipsește sau că numele ei a fost ascuns, iar programul nu poate distinge cele două situații.

### Alte surse posibile de eroare

**1. Lista de persoane.** Lista a fost alcătuită de autor, iar procentele depind de ea. Au fost formate 20.000 de liste din cei trei inculpați și 12 persoane extrase la întâmplare dintre celelalte 23. Listele au 15 persoane, nu 26, astfel încât ponderile lor sunt mai mari decât cele din tabel și nu se compară cu acestea: în 95% dintre liste, ponderea inculpaților se află între 16,2% și 30,9% în Raportul Senatului, între 40,3% și 62,1% în 2019 și între 53,2% și 72,9% în 2022. În toate listele, ea este însă mai mare în rechizitorii decât în Raport. Rezultatul susține, prin urmare, existența creșterii, nu o anumită valoare procentuală. Listele extrase provin din aceeași selecție și nu înlocuiesc una alcătuită independent.

**2. O singură persoană.** Creșterea nu se datorează numai mențiunilor lui Ion Iliescu. Ponderea trece de la 8,3% la 24,4% și 27,9% în cazul lui, de la 2,7% la 4,4% și 8,9% pentru Gelu Voican Voiculescu și de la 1,2% la 4,3% și 8,4% pentru generalul Iosif Rus.

**3. Interpretarea frecvenței drept răspundere.** Concentrarea ar putea fi interpretată drept o apreciere istorică a responsabilităților. Regulile procedurii oferă o explicație mai simplă: persoanele decedate și cele deja judecate nu mai pot fi trimise în judecată. Dintre cei 9 decidenți în sarcina cărora rechizitoriul din 2019 reține fapte de după 22 decembrie, 6 muriseră la data întocmirii lui. Cifrele care susțin această explicație se află în Anexa A.5.

### Aspecte care nu pot fi stabilite prin calcul

Numărul mențiunilor indică atenția acordată unei persoane într-un document, nu răspunderea ei. El nu dovedește nici selecția arbitrară, nici netemeinicia acuzației. O reconstituire a comenzii militare întemeiată numai pe rechizitorii ar supraevalua rolul persoanelor aflate încă în viață la data anchetei. Absența sau menționarea rară a unor comandanți nu poate fi explicată prin numărul mențiunilor, ci pe baza regulilor procedurii penale, a datei decesului lor, a delimitării temporale a acuzării (Anexa A.5) și a actelor prin care anchetele au fost închise.

**Criteriul de infirmare.** Ipoteza ar fi infirmată dacă, la repetarea analizei pe o listă de actori stabilită independent, concentrarea asupra inculpaților ar dispărea (datele: `date/mentiuni_actori_rapoarte.csv`). O corelație apropiată de zero pe o asemenea listă ar repune în discuție și rezultatul care a înlocuit afirmația din v3.1.

---

## 14. Ipoteza VI. Căutarea unui termen și limitele absenței: „terorist” în teleconferința din 20 decembrie (`HIP-003`)

> **PROCEDEUL DEMONSTRAT.** Căutarea unui termen, însoțită de un control pozitiv și de verificarea textului în care se caută.
>
> **IPOTEZA VI.** Termenul „terorist”, atribuit de rechizitorii teleconferinței din 20 decembrie, nu apare în stenograma publicată.
>
> **Verdict:** Susținută pe textul disponibil, o stenogramă refăcută la 4 ianuarie 1990, și condiționată de colaționarea cu vol. XII – Documente, p. 2–17, invocat de acuzare.

**Obiectul capitolului.** Capitolul examinează condițiile în care poate fi interpretată absența unui cuvânt dintr-un document. Regula de căutare poate fi greșită, textul poate fi incomplet, iar documentele care par să contrazică rezultatul pot depinde unele de altele. Aceste posibilități sunt verificate pe rând.

Rechizitoriile din 2019 și 2022 afirmă că Nicolae Ceaușescu i-a numit „teroriști” pe manifestanți în teleconferința cu aparatul de partid din 20 decembrie (`OFF-2019 L545–L549`; `OFF-2022, p. 32`). Dacă ipoteza este adevărată, termenul trebuie să lipsească din teleconferință și să existe o sursă apropiată din care atribuirea să fi putut proveni.

### Datele

Textul teleconferinței este cunoscut din două publicări foarte apropiate ale aceleiași stenograme, pe Wikisource și în *Revista 22*, aceasta din urmă după dosarul 338/1989 al Cancelariei CC al PCR ([`STEN-1989`](https://revista22.ro/dosar/20-de-ani-de-la-revolu355ie-ceau351escu-decembrie-1989)). El este comparat cu cuvântarea televizată din aceeași seară. În forma de pe Wikisource, teleconferința are 886 de cuvinte, iar cuvântarea, 1.811. Programul caută rădăcina „teror”, fără deosebire între litere mari și mici și fără diacritice, astfel încât sunt identificate toate formele cuvântului.

### Rezultatul

![Figura 24 — Vocabularul teleconferinței și al cuvântării televizate din 20 decembrie și atestările anterioare ale termenului „terorist” (HIP-003)](../figuri/fig8_audit_nlp_terorist_20dec_v2.png)

| Termen | Teleconferința (`L90–L106`; în jurul orei `18:00`, potrivit Părții V, `L160`) | Cuvântarea (`19:00`, `L107–L148`) |
|---|---:|---:|
| terorist* | **`0`** | **`6`** |
| fascist* | `0` | `3` |
| huligan* | `1` | `1` |
| Gorbaciov / Bush / Malta / SUA / Panama | `17` (`6 / 3 / 3 / 3 / 2`) | `0` |

Termenul lipsește din textul publicat al teleconferinței și apare de șase ori în cuvântare. Cele două texte urmează aceeași schemă argumentativă: ambele atribuie evenimentele de la Timișoara unor cercuri „revanșarde, revizioniste” (în cuvântare, „revizioniste, revanșarde”) și unor servicii de spionaj (`PRM-1989-wikisource`, L94, L117–120) și justifică astfel intervenția armatei. În teleconferință, „aceste grupări organizate au intensificat acțiunile lor antinaționale” (L95). În cuvântare, propoziția corespunzătoare este: „Deoarece acțiunile grupurilor antinaționale, teroriste au continuat, unitățile militare […] au fost obligate să se apere” (L115). Prima dintre cele șase ocurențe apare în fraza care justifică folosirea armelor.

### Surse posibile de eroare în constatarea absenței

**1. O regulă de căutare eronată.** Un rezultat nul poate proveni din regula de căutare. Aceeași regulă identifică însă cele șase ocurențe din cuvântare, unde prezența termenului este cunoscută; o asemenea probă se numește *control pozitiv*. În teleconferință au fost căutate și cuvintele care diferă prin cel mult două litere de „terorist” sau de formele lui, precum și rădăcina în textul fără spații, pentru cuvintele despărțite greșit. Nu a fost identificată nicio formă, astfel încât absența nu se explică printr-o eroare obișnuită de transcriere.

**2. Un text refăcut.** Potrivit mențiunii finale din `STEN-1989`, stenograma „a fost refăcută la 4 ianuarie 1990, la ora 20.50, la Ministerul Apărării Naţionale”, iar editorii precizează că trei dintre stenogramele publicate au fost reconstituite atunci „din memorie şi pe baza notelor stenografiate” (`STEN-1989`). Stenograma inițială fusese predată la 20 decembrie, în două exemplare; textul refăcut este ulterior căderii regimului și nu este o înregistrare literală a teleconferinței. Acest statut al textului justifică condiția formulată în verdict.

**3. O confirmare aparentă.** Rechizitoriul din 2019 reproduce un pasaj aproape identic cu versiunea din *Revista 22* (`OFF-2019 L244–258`), probabil din aceeași stenogramă. Ambele acte trimit la vol. XII (`OFF-2019-I, p. 47`; `OFF-2022, p. 32`), dar cuvintele redate între ghilimele, despre „incidentele grave de la Timişoara” și „cercurile revanşarde, revizioniste”, nu conțin termenul, care apare numai în comentariul procurorului. Cele două acte nu constituie, așadar, două mărturii în favoarea atribuirii (capitolul 12).

**4. Un alt text.** Rămân două explicații: fie documentul din vol. XII cuprinde alt text decât cel publicat, eventual stenograma inițială, fie au fost confundate două intervenții ținute în aceeași zi, și anume teleconferința, în jurul orei 18:00 (Partea V, L160), și cuvântarea, la 19:00. A doua explică simultan absența termenului din citate și prezența lui în cuvântare, dar numai colaționarea permite alegerea între ele (Anexa A.6).

### Verificarea unei afirmații conexe prin același procedeu

Rechizitoriul din 2019 adăuga că termenul fusese folosit pentru prima dată în cuvântarea difuzată la radio și la televiziune în seara de 20 decembrie, la ora 19:00 (`OFF-2019 L261–263`). Prin căutare au fost identificate nouă atestări datate înaintea cuvântării, dintre care șase sunt cunoscute numai prin relatări sau note ulterioare (Anexa A.6); cea mai veche se află într-un plan de aplicație tactică din 30 august 1989, citat în rechizitoriul din 2022 (`OFF-2022, p. 258`). Toate sunt interne și nu contrazic, de aceea, o primă folosire publică. Rezultatul privește vechimea cuvântului, nu a sensului: după 22 decembrie, el ajunge să îi desemneze pe presupușii apărători ai fostului regim. Atestările și schimbarea sensului sunt prezentate în Anexele A.6 și E.9.

### Aspecte care nu pot fi stabilite prin calcul

Căutarea dovedește absența termenului din stenograma disponibilă, nu și din cuvintele rostite. Numai înregistrarea sau stenograma inițială pot clarifica acest aspect. Căutarea nu permite stabilirea sursei din care discursul politic a preluat termenul și nici a existenței presupușilor trăgători. Împrejurările în care textul a fost refăcut necesită o cercetare de arhivă.

**Criteriul de infirmare.** Ipoteza ar fi infirmată dacă termenul ar apărea în paginile 2–17 din vol. XII – Documente al dosarului, în stenograma inițială, predată la 20 decembrie, sau într-o înregistrare a teleconferinței. Seria atestărilor anterioare ar fi infirmată de facsimile care le-ar data după ora 19:00 din 20 decembrie.

---

## 15. Ipoteza VII. Recalcularea totalurilor: bilanțurile oficiale ale victimelor (`HIP-011` + `HIP-013`)

> **PROCEDEUL DEMONSTRAT.** Recalcularea totalurilor din componente, prin lectură și cu un program, și urmărirea aceleiași cifre de la un document la altul.
>
> **IPOTEZA VII.** Bilanțurile oficiale conțin neconcordanțe care pot fi găsite prin recalculare și prin compararea documentelor.
>
> **Verdict:** Susținută; cel puțin cinci neconcordanțe, pe care oricine le poate verifica.

**Obiectul capitolului.** Capitolul verifică bilanțurile oficiale ale victimelor prin recalcularea totalurilor. Acest procedeu elementar permite identificarea unor erori în acte oficiale, dar nu și detectarea unei cifre corect calculate, atribuite însă altei categorii sau altui loc.

Dacă bilanțurile sunt corecte, fiecare total trebuie să fie egal cu suma componentelor, iar aceeași cifră trebuie să desemneze aceeași categorie în toate ocurențele. Ipoteza privește numai cifrele. Constatările Curții Europene a Drepturilor Omului despre anchetele din care ar fi trebuit să rezulte o evidență completă a victimelor constituie contextul acestor cifre, nu un rezultat al calculului; ele nu primesc un verdict și sunt prezentate în Anexa E.10.

### Datele

Verificarea a fost efectuată în două moduri. Prin lectură au fost comparate bilanțurile din documentele oficiale enumerate în Anexa A.7, datate între 1989 și 2022. Separat, un program a parcurs Raportul Senatului, *Opiniile separate*, extrasul public al rechizitoriului din 2019 și rechizitoriul din 2022. El a căutat fiecare total de victime sau de persoane reținute urmat de componentele lui, introduse prin formule precum *din care* sau *dintre care*, l-a recalculat și a semnalat diferențele, care au fost apoi citite una câte una.

### Rezultatul

Prin lectură au fost identificate cinci neconcordanțe care privesc bilanțurile, prezentate în primul tabel.

| Document | Total declarat | Neconcordanța | Tipul erorii |
|---|---:|---|---|
| **Opinii separate (`1994`, `L927`)** | `1.770` de victime în București, după 22 decembrie | răniții sunt `1.275`, nu `127` (`495 + 1.275 = 1.770`) | Eroare de transcriere; corectabilă pe baza documentului |
| **Senat Partea IV (`1994`, `L781`)** | `49` de morți la Otopeni | enumerarea însumează `51` | Neconcordanță între componente și total |
| **Senat Partea IV (`1994`, `L657`)** | `107 + 997` de decedați, „După 22 decembrie 1989” | `1.104` este totalul național al întregii perioade | Cifră atribuită eronat |
| **Rechizitoriu (`2019`, `L2553–2555`)** | `2.988` de răniți | `890 + 2.157 = 3.047`; `890` este numărul celor reținuți, răniții fiind `831` (`L827–828`) | Cifră atribuită eronat |
| **Rechizitoriu (`2019`, `L3267`, `L4639`)** | `862` de morți după 22 decembrie | același act indică `853` (`L2552`), valoare confirmată de suma pe județe | Două totaluri pentru aceeași categorie |

![Figura 25 — Bilanțurile oficiale, erorile de adunare și soluțiile din cinci anchete examinate de CEDO (HIP-011 + HIP-013)](../figuri/fig7_audit_matematic_si_cedo_v2.png)

O listă de erori nu indică însă frecvența lor. Calculul automat furnizează termenul de comparație: numărul totalurilor care puteau fi verificate astfel și numărul celor corecte.

| Documentul | Totaluri cu toate componentele enumerate | Corecte | Greșite |
|---|---:|---:|---:|
| **Raportul Senatului** | 16 | 11 | 5 |
| **Opiniile separate** | 8 | 6 | 2 |
| **Rechizitoriul din 2019, extrasul public** | 3 | 2 | 1 |
| **Rechizitoriul din 2022** | 1 | 1 | 0 |
| **Total** | **28** | **20** | **8** |

*Numai totalurile scrise lângă componentele lor, după `date/protocol_controale_statistice.md`; încadrarea fiecăruia se află în `date/totaluri_citite.csv`.*

Opt dintre cele 28 de totaluri nu corespund sumei componentelor. Două se află printre cele cinci de mai sus, iar trei erau cunoscute din lectură (Anexa A.7). Celelalte trei au fost identificate numai de program: 43 de morți la București în noaptea de 21 spre 22 decembrie, față de 33 în enumerare; 55 de răniți la Cluj-Napoca, față de 54 pe zone; 978 de persoane reținute în Banat, față de 968 după locul reținerii.

### Surse posibile de eroare ale verificării

**1. Sume corecte, atribuite altei categorii.** Totalul de 1.104 morți din Partea IV a Raportului Senatului este plasat în capitolul despre București și introdus prin formula „După 22 decembrie 1989” (L657), deși *Opiniile separate* atribuie 162 dintre ei zilelor de până la această dată (L1565); preluat fără verificare, ar ridica bilanțul Capitalei de după 22 decembrie de la 495 de morți (*Opiniile separate*, L924) la 1.104 și ar conduce la o cronologie eronată a deceselor. În rechizitoriul din 2019, numărul celor reținuți a fost înscris în locul numărului răniților; totalul este exact, iar eroarea privește componenta. Programul a regăsit numai două dintre cele cinci neconcordanțe; celelalte trei nu pot fi văzute de regula lui, deoarece privesc o cifră atribuită altei categorii, un tabel și două totaluri diferite ale aceluiași act.

**2. Erori de transcriere.** În *Opiniile separate*, 127 de răniți în loc de 1.275 este o eroare de transcriere, care poate fi corectată pe baza documentului însuși. La Otopeni, textul nu permite alegerea între total și componente, iar rechizitoriile indică o a treia cifră, 48 (capitolul 11). Raportul Senatului este citat după o republicare neoficială, necolaționată cu originalul (capitolul 3), astfel încât o parte dintre diferențe pot proveni din ea.

**3. Erorile programului, în ambele direcții.** Trei dintre totalurile semnalate s-au dovedit exacte la lectură, deoarece o componentă era scrisă în litere sau enumerarea se afla în altă parte a frazei; șapte erau urmate de liste parțiale, iar trei nu erau totaluri. În sens invers, concordanța unei sume poate fi și întâmplătoare: aceeași căutare, repetată cu fiecare total micșorat sau mărit cu 1 și cu 2, a găsit în medie 0,75 sume potrivite, față de cele 17 totaluri pe care programul le-a încadrat drept exacte. Cu prima formă a regulii, programul nu a identificat niciuna dintre neconcordanțele cunoscute, motiv pentru care regula a fost înlocuită. Ambele rulări sunt descrise în protocol.

**4. Limitele concordanței aritmetice.** În rechizitoriul din 2022, singurul total scris lângă componentele lui este corect, dar actul păstrează o neconcordanță prezentă și în cel din 2019: 890 de persoane private de libertate în toată țara, până la 22 decembrie (`OFF-2022, p. 44, 250`), față de 1.245 arestate numai la București, în noaptea precedentă (p. 11, 40). El reține 857 de morți și 2.382 de răniți între 22 decembrie, ora 16:00, și 30 decembrie (`OFF-2022, p. 123`), cu 4 morți și 225 de răniți mai mult decât în 2019, diferență pe care nu o semnalează. Prelungirea intervalului de la 27 la 30 decembrie nu o explică în mod sigur, deoarece actul din 2019 folosește cifra de 853 și pentru intervalul 22–30 decembrie (`OFF-2019 L3606`). Tabelele nominale se află în volume nepublicate (p. 123, 339); bilanțul are deci o bază declarată, dar neverificabilă din afara dosarului. Procurorul afirmă că unele date despre victime nu au mai putut fi stabilite (p. 320).

Neconcordanțele semnalate nu modifică proporția deceselor de după 22 decembrie: ea este de 85,3% în *Opiniile separate* (942 din 1.104), de 84,8% în rechizitoriul din 2019 (853 din 1.006) și de 84,9% în cel din 2022 (857 din 1.010, total calculat aici din cele două bilanțuri parțiale ale actului).

### Un test imposibil de efectuat: independența anchetelor

Curtea Europeană a Drepturilor Omului a constatat că, cel puțin până în 2004, anchetele au fost conduse de procurori militari aflați într-un raport de subordonare în cadrul ierarhiei militare (*Elena Apostol*, §36; Anexa E.10). Contribuția studiului ar fi putut consta numai în măsurarea efectului acestei subordonări asupra soluțiilor. A fost examinat un singur test, care ar fi verificat dacă, în descrierea aceluiași incident, actele parchetelor militare indică responsabilitatea armatei mai rar decât Raportul Senatului.

Testul nu poate fi efectuat pe textele publice, din trei motive. Sinteza din 1992 și extrasele publicate din cea privind anii 1990–1994 conțin numai trei incidente de după 22 decembrie pentru care a fost identificată o descriere separată și în Raport, cel mult cinci, cu cele incerte; un test bilateral al semnelor necesită cel puțin șase perechi, toate în același sens (p = 0,031). Raportul citează el însuși sinteza procuraturii (Partea VII, L19, L148) și nu constituie, deci, un termen de comparație independent. Extrasele au fost alese de acuzare și de presă, nu la întâmplare. Incidentele au fost căutate după cuvinte-cheie, iar pasajele identificate au fost citite; Raportul nu a fost parcurs integral în acest scop.

O concluzie ar necesita dosare asemănătoare, instrumentate de procurori civili, și datele fiecăruia dintre cele 4.544 de dosare consemnate de rechizitoriul din 2022 (`OFF-2022, p. 2–3`; Anexa E.10): calitatea persoanei cercetate, parchetul, soluția și temeiul ei.

### Aspecte care nu pot fi stabilite prin calcul

O eroare de adunare arată că bilanțul nu este sigur, dar nu permite stabilirea cifrei reale și nu dovedește o intenție. Cifra reală poate rezulta numai din lista nominală a victimelor, confruntată cu registrele de stare civilă și cu cele medico-legale. Absența unei asemenea baze nominale se explică prin istoria anchetelor, nu prin calcul.

**Criteriul de infirmare.** Ipoteza ar fi infirmată dacă recalcularea totalurilor la liniile citate ar conduce la un rezultat diferit.

---

# Partea a II-a, c. Probă documentară: unde calculul nu poate decide

## 16. Ipoteza VIII. Proba necesară și proba identificată: intervenția sovietică (`HIP-012` + `HIP-010` + `HIP-005`)

> **PROCEDEUL DEMONSTRAT.** Stabilirea documentului care ar dovedi fiecare afirmație, căutarea lui în corpus și măsurarea valorii pe care o are o căutare fără rezultat.
>
> **IPOTEZA VIII.** Documentele din corpus nu conțin o decizie prealabilă de intervenție sovietică.
>
> **Verdict:** Susținută în limitele corpusului. Privește ce s-a găsit în documente, nu ce s-a hotărât la Moscova. Activitatea serviciilor sovietice de informații nu poate fi evaluată pe baza acestuia. O declarație din 2017 afirmă contrariul, iar alte două, din 2018, pun diversiunea pe seama unor militari apropiați de Moscova; rechizitoriul nu reproduce niciun document în sprijin.

**Obiectul capitolului.** Unele ipoteze nu pot fi supuse unui test statistic: o decizie politică este un caz unic, fără termen de comparație. Verificarea constă, de aceea, în stabilirea documentului care ar dovedi-o și în căutarea lui acolo unde ar trebui să se afle. Capitolul prezintă acest procedeu și modul în care poate fi măsurată valoarea unei căutări fără rezultat.

Sub denumirea de *pistă sovietică* sunt reunite patru afirmații distincte: o înțelegere sovieto-americană la Malta, o intervenție militară cerută sau pregătită, prezența în țară a unor agenți sub acoperire turistică și legăturile unor membri ai noii conduceri cu serviciile sovietice de informații. Fiecare cere alt tip de probă, iar confirmarea uneia nu le-ar dovedi pe celelalte.

![Figura 26 — Pista sovietică: patru verificări în documente (HIP-012 + HIP-010 + HIP-005)](../figuri/fig6_audit_pista_sovietica_v2.png)

### Datele

Au fost folosite stenograma publicată a întâlnirii de la Malta, documentele diplomatice sovietice și americane, cronologia atribuită fondului MApN, Raportul Senatului, cele două rechizitorii și cifrele parțiale publicate ale traficului de frontieră. Pentru fiecare afirmație a fost stabilit documentul care ar dovedi-o, apoi acesta a fost căutat. Numai stenograma și cifrele de frontieră permit și un calcul. Regula calculelor a fost scrisă înaintea lor (`date/protocol_controale_documentare.md`).

### Rezultatul

| Afirmația | Documentul care ar dovedi-o | Ce conține corpusul | Ce lipsește |
|---|---|---|---|
| **Înțelegere la Malta** | O convorbire despre schimbarea puterii la București | O singură mențiune a României, într-o enumerare (`ARH-1989-nsarchive, L1589–1592`) | Convorbirile care nu apar în stenogramă |
| **Intervenție hotărâtă dinainte** | Un plan sau un ordin sovietic anterior zilei de 22 decembrie | Niciun ordin. La 20 decembrie, ministrul de externe sovietic îi scria lui Gorbaciov că evenimentele puteau fi judecate numai după știrile agențiilor de presă (`ARH-1998, L532–541`) | Documentele serviciilor de informații și ale Marelui Stat Major sovietic |
| **Agenți rămași în țară** | Evidența nominală a intrărilor și a ieșirilor | Intrări mai multe decât în decembrie 1988, 67.530 față de 30.879 (Partea I, L288), dar, potrivit surselor complementare, și ieșiri mai multe decât intrările (Anexa E.11) | Numărul cetățenilor sovietici aflați în țară la 1 decembrie |
| **Legături ale noii conduceri** | Înscrisurile invocate: autodenunțul atribuit generalului Militaru și documentarul „Corbii” | Numai declarații despre ele (`OFF-2022, p. 23, 25, 95`) | Înscrisurile |

Niciunul dintre documentele cerute nu se află în corpus. Verdictul se limitează la această constatare: proba lipsește din textele consultate, ceea ce nu înseamnă că faptul nu s-a produs.

Contraprobele privind coordonarea evenimentelor sunt testimoniale și târzii. Fostul șef al Direcției I a Securității afirma în 2017 că revoluției i s-ar fi suprapus o lovitură militară „coordonată de agenţii KGB, pe baza indicaţiilor date de la Moscova” (`OFF-2022, p. 97`), iar alți doi martori puneau în 2018 diversiunea pe seama unor militari cu legături sau studii în URSS (p. 95, 98). În extrasele reproduse, niciunul nu indică sursa informației, iar doi dintre cei trei provin din Securitate, instituția acuzată de terorism în zilele evenimentelor; alți martori susțin contrariul (p. 98, 258). Rechizitoriul afirmă că nu există nicio probă juridică a unei participări armate străine (p. 304). Documentele și declarațiile, inclusiv cele despre ajutorul militar discutat la 22–24 decembrie, sunt prezentate în Anexa E.11.

### Surse posibile de eroare

**1. Absența obișnuită a unei mențiuni.** Stenograma de la Malta are 14.152 de cuvinte, iar România apare o singură dată. O căutare extinsă, care admite erori de transcriere, nu identifică altă formă a numelui. Interpretarea rezultatului necesită însă un termen de comparație. Potrivit aceleiași căutări, Polonia și Republica Democrată Germană apar de câte două ori, Cehoslovacia o dată, iar Ungaria și Bulgaria niciodată; Cuba apare de 18 ori, iar Nicaragua de șase. Potrivit regulii scrise în prealabil, absența ar fi constituit un indiciu numai dacă mediana mențiunilor celorlalte cinci state ale Tratatului de la Varșovia aliate cu Uniunea Sovietică ar fi fost mai mare decât numărul mențiunilor României. Condiția nu este îndeplinită, mediana fiind 1: stenograma se referă la Europa de Est mai mult în general decât pe țări, astfel încât absența altor mențiuni ale României are o valoare probatorie redusă, în ambele sensuri.

**2. Selecția documentelor publicate.** Documentele diplomatice sovietice au fost declasificate și publicate selectiv în 1994 de Ministerul de Externe al Federației Ruse, deoarece, potrivit lui Thomas Blanton, autorul studiului care le însoțește, partea sovietică apare în ele în mod favorabil în dialogul cu americanii (`ARH-1998, L218–223, L343–357`). La București, unitatea care supraveghea serviciile sovietice și-a distrus arhiva la 22 decembrie, potrivit fostului ei adjunct (`OFF-2022, p. 277`). Lacunele documentare nu sunt, deci, întâmplătoare.

**3. Limitele soldului de frontieră.** În decembrie 1989 au fost înregistrate 69.022 de intrări și 72.875 de ieșiri ale cetățenilor sovietici, potrivit cifrelor publicate de Peter Siani-Davies după Sergiu Nicolaescu (n. 176); intrările diferă de cele din Raportul Senatului, probabil printr-o eroare de adunare (Anexa E.11). Lavinia Betea și Larry Watts, citați în [*Adevărul*](https://adevarul.ro/stiri-interne/societate/ce-cautau-peste-25000-de-rusi-in-decembrie-1989-2410460.html), susțin totuși că circa 25.000 de persoane ar fi rămas. Pentru ca ambele cifre să fie adevărate, cel puțin 28.853 dintre ieșiri ar trebui să aparțină unor persoane intrate înainte de 1 decembrie sau neînregistrate la intrare, un număr egal cu 41,8% din intrările lunii. Din date nu rezultă dacă asemenea persoane existau, iar, potrivit comandantului trupelor de grăniceri, după 22 decembrie punctele de trecere au funcționat „cu un minim de control” (`OFF-2019-I, p. 428`). Calculul nu infirmă deci estimarea, dar precizează condiția care ar trebui dovedită pentru confirmarea ei.

**4. Dependența relatărilor.** La 23 decembrie, potrivit cronologiei atribuite fondului MApN, un general român l-a întrebat pe șeful Marelui Stat Major sovietic „dacă s-ar putea conta pe un ajutor militar sovietic împotriva teroriştilor” (*Opinii separate*, L1048–1049). Ofițerul care a stabilit legătura repetă în 2017 aproape aceeași formulă (`OFF-2022, p. 270`). Potrivit criteriului Ipotezei IV, repetarea nu constituie o confirmare independentă. Aceeași observație privește relatările despre o cerere adresată Ambasadei sovietice: o telegramă poloneză din 23 decembrie, trimisă după o sursă sovietică, și amintirile unui diplomat sovietic au la origine aceeași ambasadă (Anexa E.11). Textele atestă o inițiativă pornită de la București, contestată de cei numiți, și refuzul Moscovei de a trimite trupe, nu executarea unui plan al ei.

### Aspecte care nu pot fi stabilite prin calcul

Corpusul nu cuprinde documente ale serviciilor sovietice de informații. Nici anchetele nu suplinesc această lipsă: potrivit rechizitoriului din 2022, cele anterioare „nu au avut niciodată ca obiectiv edificarea cu privire la această conduită”, adică la cererea de ajutor (`OFF-2022, p. 275`). O concluzie asupra faptelor cere cercetarea arhivelor de la Moscova și de la București și compararea mărturiilor târzii cu documente ale epocii.

**Criteriul de infirmare.** Ipoteza ar fi infirmată prin documente despre o înțelegere privind România, prin documentarul „Corbii” sau prin autodenunțul atribuit generalului Militaru, dacă ar consemna instrucțiuni sovietice privind preluarea puterii, prin ordine sovietice de intervenție anterioare zilei de 22 decembrie sau prin seria completă a tabelelor de frontieră din vol. XIV al dosarului, dacă ar indica rămânerea în țară a unor grupuri mari.

---


## 17. Ipoteza IX. Cronologia primelor focuri: un test retras (`HIP-028`)

> **PROCEDEUL DEMONSTRAT.** Refacerea unui test cu alte alegeri, la fel de îndreptățite, pentru a afla dacă rezultatul depinde de ele.
>
> **IPOTEZA IX.** Documentele datează primele focuri din 13 orașe la ore diferite și, cu o singură excepție, după apusul soarelui.
>
> **Verdict:** Descriptivă. Testul inferențial publicat anterior a fost retras.

**Obiectul capitolului.** Capitolul reexaminează testul pe al cărui rezultat, semnificativ statistic, versiunile anterioare ale lucrării își sprijineau afirmația că focul a început noaptea mai des decât ar fi rezultat din întâmplare. Calculul era corect, dar se întemeia pe alegeri pe care datele nu le impuneau. Testul este păstrat ca exemplu de eroare, împreună cu procedeul prin care aceasta poate fi identificată.

O declanșare coordonată la nivel național ar presupune debuturi apropiate în timp; declanșările locale, debuturi decalate și contexte diferite.

### Datele

*Debutul* este primul foc terestru consemnat într-un oraș de la prânzul zilei de 22 decembrie; tragerile din zilele represiunii nu sunt incluse. Documentele oficiale permit compararea a 14 orașe, dintre care Buzăul rămâne nedatat, deoarece sursele diverg între seara de 22 decembrie (`OFF-2019 L1408`) și 23 decembrie, circa 12:00 (Partea VII, L205). Tabelul debuturilor se află în Anexa A.8.

### Rezultatul

În 12 dintre cele 13 orașe cu debut datat, primul foc este consemnat după apus; excepția este Sibiul. Între debutul de la Sibiu, la 22 decembrie, în jurul orei 12:00 (Partea VI, L49, L96), și cel de la Brăila, la 23 decembrie, ora 17:00 (Partea VII, L166), trec circa 29 de ore. Focul de la Sibiu poate fi atribuit și represiunii; fără el, decalajul dintre București și Brăila depășește 22 de ore. Sursele contrazic deci o declanșare la aceeași oră în toate orașele, nu și o coordonare pe etape sau limitată la câteva localități.

![Figura 27 — Ora primului foc terestru în orașele cu debut documentat (HIP-028)](../figuri/fig12_asincronie_intuneric_hip028.png)

### Motivele retragerii testului

Testul estima probabilitatea unui rezultat cel puțin la fel de neobișnuit ca debutul pe întuneric în 13 din 14 orașe, dacă ora ar fi întâmplătoare. Valoarea publicată era p = 0,0237. Ea depindea de două alegeri: orașele incluse și intervalul în care putea să înceapă focul, care determină ponderea întunericului. Tabelul prezintă calculul refăcut pentru toate combinațiile.

| Orașele numărate | O zi întreagă (întuneric 62,8%) | Până la debutul de la Brăila (53,1%) | Până la miezul nopții următoare (62,3%) | Până la Caransebeș (61,2%) |
|---|---:|---:|---:|---:|
| **14, cu Buzăul seara (varianta retrasă)** | 0,0237 | 0,0023 | 0,0236 | 0,0132 |
| **14, cu Buzăul la prânz** | 0,0978 | 0,0153 | 0,0966 | 0,0961 |
| **13 datate** | 0,0400 | 0,0042 | 0,0402 | 0,0217 |
| **11 cu ora consemnată** | 0,0634 | 0,0134 | 0,0619 | 0,0601 |

*Combinațiile au fost stabilite înaintea calculului (`date/protocol_controale_statistice.md`). Valorile p aparțin testului binomial bilateral.*

Valorile se află de ambele părți ale pragului de 0,05: sub el în 10 cazuri din 16, peste el în celelalte. Sursele nu permit stabilirea combinației corecte. Un rezultat care depinde de asemenea alegeri nu poate fi publicat ca semnificativ.

### Alte surse posibile de eroare

**1. Dependența observațiilor.** Orașele au primit aceleași emisiuni TVR și puteau reacționa la aceeași știre, iar ora de început nu este definită uniform în surse. Testul presupune că debuturile nu se influențează reciproc. Dacă orașele sunt corelate între ele (modelul beta-binomial), o corelație de 0,03 ridică valoarea p a variantei retrase la 0,0569, peste pragul de 0,05. Aceasta este obiecția hotărâtoare, deoarece nu poate fi înlăturată prin alegerea altui interval.

**2. Explicații multiple ale aceleiași regularități.** Întunericul putea favoriza atât erorile de identificare, cât și acțiunea unor atacatori reali. Efectul lui nu poate fi separat nici de cel al Televiziunii: în 8 dintre cele 13 orașe, primul foc este ulterior alarmelor difuzate în jurul orelor 20:30–21:00 (Partea IV, L903–918). Un rezultat semnificativ nu ar fi permis alegerea între aceste explicații.

### Aspecte care nu pot fi stabilite prin calcul

Ordinea debuturilor nu indică autorii tragerilor. Orele provin din relatări scrise ulterior, iar precizia lor este inegală. Despre primul foc de la Reșița, Târgoviște, Craiova și Turda, Raportul Senatului și actele parchetelor conțin versiuni care se contrazic, în grade diferite (Anexa E.12). O datare mai sigură necesită consultarea jurnalelor de luptă și a registrelor de serviciu din acele zile.

**Criteriul de infirmare.** Ipoteza ar fi infirmată prin jurnale de luptă din decembrie 1989 care ar indica alte ore pentru orașele din tabelul Anexei A.8, mai ales dacă ar consemna atacuri simultane în mai multe orașe în seara de 22 decembrie.

---

## 18. Ipoteza X. Consumul de muniție și focul necontrolat: un raport orientativ și limitele lui (`HIP-029`)

> **PROCEDEUL DEMONSTRAT.** Verificarea celor doi termeni ai unui raport și calculul a ceea ce poate dovedi lipsa oricărui caz probat.
>
> **IPOTEZA X.** Documentele militare cunoscute și actele de anchetă descriu consumul de muniție ca urmare a unui foc în mare măsură necontrolat.
>
> **Verdict:** Susținută ca descriere a documentelor; nu dovedește absența atacatorilor.

**Obiectul capitolului.** Capitolul examinează un raport între două cifre oficiale care are aspectul unei măsurători: 14.702 cartușe trase la un deces. Sunt prezentate motivele pentru care acest raport nu indică, singur, modul în care s-a tras și țintele focului, documentele care descriu conducerea focului și calculele posibile atunci când o anchetă nu dovedește niciun caz.

Dacă focul a fost în mare măsură necontrolat, documentele ar trebui să consemneze un consum disproporționat față de ținte și deficiențe de conducere a focului. Ipoteza ar fi contrazisă dacă majoritatea tragerilor documentate ar fi fost conduse asupra unor ținte confirmate. Existența unui adversar este o chestiune distinctă: o confruntare urbană cu o forță numeroasă ar trebui să fie atestată prin morți, prizonieri și armament capturat.

![Figura 28 — Muniția raportată la numărul morților, pe locuri documentate (HIP-029)](../figuri/fig13_semnatura_balistica_hip029.png)

### Datele

Cantitatea de muniție este cunoscută pentru întreaga țară și pentru două locuri. Tabelul indică raportul dintre această cantitate și numărul morților.

| Loc | Muniție trasă | Morți | Cartușe la un deces | Sursă |
|---|---:|---:|---:|---|
| **România, `22–30 dec.`** | circa `12.600.000` (MApN) | `857` | `14.702` | `OFF-2022, p. 123` |
| **Otopeni** | `478.141` (un singur regiment) | `48` | `9.961` | `OFF-2022, p. 113, 205` (sumă calculată aici, fără 867 de cartușe de iluminare) |
| **Brașov, centru, noaptea `22/23 dec.`** | `310.559` | `39` | `7.963` | *Asociația „21 Decembrie 1989”*, §48 (sumă calculată aici) |

Raportul a fost confruntat apoi cu ordinele, registrele militare și actele de anchetă care descriu conducerea focului.

### Rezultatul

Cifra națională a consumului de muniție (capitolul 18) atestă un volum de foc foarte mare din partea armatei, nu și lipsa de control. Aceasta din urmă rezultă din trei documente. La 23 decembrie, ora 9:00, Marele Stat Major a ordonat, potrivit Raportului Senatului, „limitarea consumului exagerat de muniţie” (Partea IV, L611); textul ordinului nu este cunoscut. Registrul istoric al Regimentului 321 Mecanizat notează despre luptele de la Otopeni: „Nu s-a respectat regimul de foc ordonat, consumându-se foarte multă muniţie, fără un minim efect” (`OFF-2022, p. 204–205`). Mărturia are valoare probatorie, deoarece este contrară interesului unității care a redactat-o. La Brașov, decizia parchetului militar, infirmată în 1999 pe motiv că ancheta fusese incompletă, consemnează că între unități nu fuseseră stabilite mijloace de comunicare (*Asociația „21 Decembrie 1989”*, §48, §52).

Documentele indică și limita concluziei. Registrul regimentului afirmă că teroriștii au atacat dispozitivul (p. 205). Jurnalul Regimentului 70 Geniu Aviație, întocmit în 1991, raportează 36 de persoane ucise la București (`Dosar, CC, vol. 62, p. 207–214`), fără identități, arme sau acte de predare, iar rechizitoriul din 2022 reproduce declarații despre trăgători rămași neidentificați (`OFF-2022, p. 127–128, 135`). Parchetele constatau în 1992 că între persoanele cercetate nu fuseseră identificate elemente teroriste, ceea ce „nu înseamnă că astfel de elemente nu au putut exista” ([`SINT-1992, p. 31`](https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf#page=31)). Contraprobele și expertizele balistice sunt prezentate în Anexa E.13.

### Surse posibile de eroare în interpretarea cifrelor

**1. Diferența de sferă dintre termenii raportului.** În raportul național, numărătorul privește numai forțele MApN, iar numitorul include toți morții, indiferent de arma care i-a ucis. Alegerea bilanțului are un efect redus: dacă se folosesc celelalte două totaluri din rechizitorii, 853 sau 862 de morți, raportul se modifică cu mai puțin de 1%. Alegerea intervalului modifică mai mult consumul zilnic. În 2019, aceeași cantitate era atribuită unui „interval de 6 zile” (`OFF-2019 L2535–2541`), iar în 2022, perioadei 22–30 decembrie, fără ca schimbarea să fie explicată: 2,1 milioane de cartușe pe zi în primul caz, 1,4 milioane în al doilea.

**2. Absența termenului de comparație.** În absența unor date similare din alte lupte urbane, valoarea de 14.702 nu poate fi apreciată nici drept ridicată, nici drept redusă. La Otopeni, cartușele aparțin unui singur regiment, pe durata unei zile sau a unei nopți de luptă, iar cele 48 de persoane au fost ucise în aproximativ zece minute, sub focul întregului dispozitiv (`OFF-2022, p. 113, 205`).

**3. Un număr redus de atacatori nu poate fi detectat.** Dacă aceștia ar fi tras 126.000 de cartușe, consumul național s-ar fi modificat cu numai 1%. Câțiva trăgători care ar fi provocat riposta unor efective numeroase ar conduce la același raport ca focul dezorganizat. Observația privește direct teza lui Ursu, Thomasson și Hodor (capitolul 7), care presupune grupuri mici, nu o forță numeroasă: consumul de muniție nu o confirmă și nu o infirmă.

**4. Dependența de eficacitatea anchetei.** Între cei 1.425 de suspecți, niciunuia nu i s-a dovedit calitatea de terorist (`OFF-2022, p. 248, 301`). Consecințele acestei constatări pot fi calculate. Dacă pentru fiecare atacator aflat printre suspecți ar fi existat o șansă din două ca această calitate să îi fie dovedită, printre ei s-ar fi putut afla cel mult patru; dacă ar fi fost mai mulți, probabilitatea ca ea să nu fie dovedită niciunuia ar fi scăzut sub 5%. La o șansă din zece, limita este de 28, iar la una din o sută, de 298. Calculul presupune că șansele erau independente. Absența constituie deci un argument împotriva unei forțe numeroase numai în măsura în care ancheta putea să o descopere, or cercetările au fost incomplete (Anexa E.10). Ea nu permite nicio concluzie despre persoanele care nu s-au aflat printre suspecți. Sursele se contrazic și în privința simulatoarelor de foc: rechizitoriile susțin că ancheta nu a identificat nicio probă (`OFF-2019 L4481–4485`; `OFF-2022, p. 299`), iar Raportul Senatului, că unele au fost capturate (Partea IV, L999).

**5. Necesitatea analizei individuale a deceselor.** Pentru Timișoara, o asemenea analiză a fost publicată de procurorul militar Romeo Bălan ([`Bălan 2011`](https://www.editura-memorialulrevolutiei1989.ro/wp-content/uploads/2016/05/Victimele-Revolutiei.pdf)). Potrivit codificării făcute în studiul de față după descrierile lui Bălan, dintre cele 22 de decese descrise pentru perioada de după 22 decembrie, zece au fost provocate de focul armatei: șapte civili și trei militari. Pentru nouă, autorul nu este identificat, iar trei au altă explicație. Focul armatei explică astfel între 45,5% și 86,4% dintre decese, iar eventualii atacatori, între 0 și 40,9%. Fără cele trei cazuri cu altă explicație, intervalul pentru armată devine 52,6–100%. Potrivit regulii scrise în prealabil, afirmația că armata a provocat cele mai multe dintre decese cere ca minimul să depășească 50% în ambele variante; în prima, el este de 45,5%, astfel încât lucrarea nu face această afirmație.

### Aspecte care nu pot fi stabilite prin calcul

Consumul de muniție documentează modul în care armata a folosit focul, nu identitatea adversarului. Pentru identificarea celor asupra cărora s-a tras sunt necesare jurnalele de luptă, actele de predare a prizonierilor și a armelor capturate și expertizele balistice. Deosebirea dintre eroarea generalizată și provocarea unor trăgători izolați necesită stabilirea calibrului, a traiectoriei și a distanței de tragere pentru fiecare deces. Interpretarea acestor documente și expertize presupune cunoașterea regulamentelor militare ale epocii.

**Criteriul de infirmare.** Ipoteza ar fi infirmată prin jurnale, ordine de luptă și evidențe de muniție din care ar rezulta că cea mai mare parte a consumului provine din trageri conduse asupra unor ținte confirmate independent. Proiectilele străine de dotarea unităților din zonă și identificarea celor 36 de persoane declarate ucise la București, împreună cu faptele lor, ar modifica altă concluzie, cea privind absența unei forțe adverse numeroase; expertizele cunoscute nu o modifică.

---

# Partea a III-a. Folosirea metodei

## 19. Ghid pentru istorici, juriști și jurnaliști

Capitolul se adresează celor care lucrează cu dosare, rapoarte sau arhive de mari dimensiuni și doresc să folosească un model de limbaj fără a-i prelua afirmațiile drept fapte. Nu sunt necesare cunoștințe de statistică sau de programare: noțiunile sunt definite la început, iar etapele unei verificări sunt prezentate pe un caz real din studiu, de la formularea întrebării la publicare. Regulile rezultă din această lucrare, inclusiv din erorile ei. Ele nu au fost testate pe alt corpus și nici de alți utilizatori.

### Noțiunile folosite

![Figura 29 — Noțiunile folosite în ghid și legătura dintre ele](../figuri/scheme/g5.png)

**Modelul de limbaj**, în sensul de model mare de limbaj (*Large Language Model*, LLM), este un program, precum Claude, Gemini sau ChatGPT, care compune un text cuvânt cu cuvânt, pe baza regularităților învățate dintr-un număr foarte mare de scrieri. Dacă nu primește documente și nu are acces la un instrument de căutare, modelul nu consultă nicio sursă atunci când răspunde. Un răspuns bine formulat poate fi, de aceea, eronat, fără ca forma lui să indice acest lucru.

**Instrucțiunea** este textul prin care i se transmite modelului o cerință. **Sesiunea** este o conversație: într-o sesiune nouă, modelul nu are acces la conținutul celorlalte, dacă programul nu are activată o funcție de memorie.

**Corpusul** este ansamblul documentelor examinate, delimitat înaintea analizei. Corpusul acestui studiu cuprinde 43 de surse, de la rapoarte parlamentare la rechizitorii.

**Codificarea** înseamnă încadrarea fiecărui caz într-o categorie, după o regulă scrisă. Dacă se citesc o sută de relatări și se notează la fiecare *da*, *nu* sau *nu se poate stabili*, relatările au fost codificate. Notația se numește **cod**, iar cel care o atribuie, om sau program, **codificator**.

**Protocolul** este documentul care fixează, înaintea analizei, obiectul căutării, cazurile examinate, regula aplicată și rezultatul care ar contrazice ipoteza.

**Codificatorul orb** nu cunoaște rezultatul așteptat de cercetător și nici deznodământul cazului pe care îl citește. Condiția este necesară deoarece deznodământul poate influența răspunsul în mod neintenționat. Un codificator care știe că la o întâlnire între două unități s-a tras poate deduce din deznodământ că militarii nu puteau verifica identitatea celor care se apropiau. Dacă judecă astfel mai multe cazuri, legătura dintre lipsa verificării și foc apare în rezultate ca efect al codificării, nu al conținutului documentelor.

**Textul mascat** este un text din care au fost eliminate numele și deznodământul, pentru ca acestea să nu fie cunoscute de codificator. Mascarea nu garantează acest rezultat, deoarece cazul poate fi recunoscut după alte detalii. Lucrarea folosește, de aceea, expresia *codificare pe text mascat*.

**Testul statistic** indică frecvența cu care ar apărea din întâmplare o diferență cel puțin la fel de mare ca aceea observată. Această frecvență este **valoarea `p`**. O valoare de 0,05 corespunde la 5 cazuri din 100; sub acest prag, rezultatul este numit, prin convenție, *semnificativ*. Termenul indică numai că un asemenea rezultat ar fi rar dacă ar interveni exclusiv întâmplarea, nu că rezultatul este important. Calculul este explicat pe etape în capitolul 4.

### Utilizări adecvate ale modelelor de limbaj

Un model este util pentru sarcinile al căror rezultat poate fi verificat fără ajutorul lui. Înaintea oricărei cereri se stabilește deci modul de control al răspunsului. Dacă nu există un mijloc de control, sarcina nu este adecvată. Patru tipuri de sarcini îndeplinesc această condiție.

![Figura 30 — Sarcinile adecvate și neadecvate pentru un model de limbaj](../figuri/scheme/g6.png)

**Identificarea pasajelor relevante.** Modelul primește documentele și caută pasajele referitoare la o anumită temă. Instrucțiunea trebuie să ceară textul exact și locul lui, de exemplu: *caută toate pasajele în care se afirmă că s-au distribuit arme civililor; pentru fiecare, redă fraza întocmai, documentul și pagina; dacă nu găsești niciunul, spune acest lucru.* Controlul constă în deschiderea documentului la pagina indicată și în citirea pasajului împreună cu paragrafele vecine. Pasajele care nu se află la locul indicat se elimină. Lista obținută nu este neapărat completă: modelul poate omite pasaje, iar pentru o temă importantă căutarea se repetă cu alți termeni. În acest studiu, un program caută fiecare citat în sursă, la locul indicat (capitolul 3), dar stabilirea sensului în context necesită lectură.

**Redactarea unui program de calcul.** Modelului nu i se cere să adune sau să numere, ci să scrie un program care efectuează aceste operații. Diferența este importantă: programul aplică de fiecare dată aceeași regulă și poate fi examinat de o altă persoană, în timp ce un total furnizat direct de model nu permite reconstituirea calculului. Controlul constă în testarea programului pe zece sau douăzeci de cazuri numărate manual. Dacă rezultatele diferă, programul se corectează înainte de a fi aplicat tuturor datelor. Exemplele reduse din capitolul 4 pot fi refăcute manual.

**Aplicarea aceleiași reguli la un număr mare de texte.** Operația este codificarea definită mai sus. Modelul prelucrează sute de fragmente, dar poate interpreta eronat regula și poate repeta eroarea la toate. Controlul are trei componente: aceleași texte sunt codificate de două ori, separat; regula cuprinde un cod pentru cazurile care nu pot fi decise; o parte dintre texte, selectate aleatoriu, sunt codificate și de persoane, iar rezultatele se compară. În acest studiu au fost îndeplinite primele două condiții. A treia nu a fost îndeplinită, iar rezultatele codificării sunt, din acest motiv, provizorii.

**Căutarea argumentelor contrare.** Cercetătorul care are deja o opinie observă mai ușor elementele care o confirmă. Modelului i se poate cere operația inversă: *iată concluzia mea și documentul pe care se sprijină; găsește pasajele care o contrazic sau pe care le-am omis.* Fiecare pasaj este apoi verificat în document. Rechizitoriul din 2022 a fost reexaminat astfel în întregime, iar căutarea a identificat unele argumente ale acuzării pe care lucrarea le omitea. Corecturile sunt consemnate în erata de pe site (Anexa D).

### Utilizări neadecvate

**Cifre și citate reproduse din memorie.** Dacă i se cere o cifră fără a i se furniza documentul, modelul poate genera una verosimilă, dar inexistentă. Această eroare a apărut de două ori în studiu. În versiunea 3.1, lucrarea indica un număr exact de blindate în Piața Palatului, deși sursa menționa numai efective importante. În versiunea 3.2, ea reda între ghilimele o formulare care nu se află în document (Anexa D). Ambele versiuni fuseseră redactate cu asistența unor modele de limbaj. Regula care rezultă este că cifrele și citatele se introduc în text numai după ce au fost identificate în sursă.

**Confirmarea propriului răspuns.** Atunci când i se cere să își confirme răspunsul, modelul poate menține o eroare sau poate renunța la un răspuns corect. Nici repetarea întrebării nu dovedește exactitatea răspunsului. Într-un experiment al studiului, aceleași 229 de fragmente au fost codificate de două ori, iar modelul a atribuit același cod în 87,3% din cazuri (capitolul 5). Cifra măsoară stabilitatea codurilor la repetare. Un codificator care aplică eronat regula de fiecare dată ar fi însă, de asemenea, stabil.

**Judecăți neinfluențate de cunoștințele anterioare.** Modelul a fost antrenat pe texte despre evenimente cunoscute și le poate recunoaște și în absența numelor. Într-un experiment, el a primit fragmente fără nume de orașe și a trebuit să aleagă orașul dintr-o listă de 18. A răspuns corect în 24,2% din cazuri, față de 5,6%, proporția așteptată pentru o alegere aleatorie (capitolul 5). Eliminarea numelor nu este, prin urmare, suficientă, iar presupunerea că modelul nu a recunoscut evenimentul trebuie verificată.

**Interpretarea absenței unei informații.** Un raport poate să nu menționeze distribuirea de arme pentru că ea nu a avut loc, pentru că autorul nu a avut cunoștință de ea sau pentru că a omis-o. Textul nu permite alegerea între aceste explicații, iar modelul poate completa lacuna cu informații provenite din alte surse (capitolul 2). Instrucțiunea trebuie, de aceea, să prevadă răspunsul *nu se poate stabili*. În studiu, el a fost necesar la circa 60% dintre fragmente. La redactare, formularea corectă este că documentul nu consemnează faptul, nu că faptul nu a existat.

**Vinovăția, intenția și identitatea autorilor.** Un corpus de texte conține afirmații despre persoane, formulate de martori, de procurori sau de comisii. Modelul le poate reuni și poate indica autorul fiecăreia. El nu poate stabili care dintre ele este adevărată, deoarece pentru aceasta sunt necesare probe din afara textelor.

### Alegerea procedeului

Procedeul de verificare depinde de tipul întrebării. Se disting trei tipuri de întrebări, cărora le corespund trei procedee diferite, iar folosirea unuia în locul altuia poate conduce la concluzii care depășesc probele.

![Figura 31 — Alegerea procedeului: trei tipuri de întrebări, trei procedee de verificare](../figuri/scheme/g1.png)

**Întrebări despre conținutul unui document.** Prezența unui termen într-o stenogramă sau concordanța dintre un total și suma componentelor se poate stabili prin căutare sau prin adunare, iar repetarea operației conduce la același rezultat. Verificarea este numită, de aceea, deterministă. În studiu au fost verificate astfel prezența termenului „terorist” în teleconferința din 20 decembrie (capitolul 14) și adunările din bilanțurile oficiale (capitolul 15). Rezultatul nu indică nici cauza unei erori, nici dacă documentul păstrat este complet.

**Întrebări despre o regularitate.** O eventuală concentrare a deceselor în județele cu garnizoane majore nu se poate stabili prin câteva exemple, deoarece exemple favorabile pot fi identificate și în absența unei regularități. Sunt necesare toate cazurile și un test statistic, care compară diferența observată cu aceea pe care ar produce-o întâmplarea (capitolul 8). Un rezultat semnificativ indică faptul că cele două fenomene apar împreună mai des decât ar fi de așteptat din întâmplare. El nu demonstrează că unul îl produce pe celălalt: orașele mari puteau avea, de exemplu, atât garnizoane, cât și mai multe victime, explicație examinată în capitolul 8.

**Întrebări despre decizii și intenții.** Autorul unui ordin, informațiile de care dispunea și scopul urmărit se pot stabili numai prin documente din epocă, cu proveniență cunoscută și independente între ele. Calculul nu le poate înlocui. Studiul tratează astfel intervenția sovietică (capitolul 16) și intenția atribuită inculpaților (capitolul 20).

| Întrebarea | Procedeul | Ce este necesar | Ce rămâne nedecis |
|---|---|---|---|
| Ce conține documentul? | Căutare, adunare, comparație de text | Textul integral, cu pagini sau linii citabile | Cauza unei erori; caracterul complet al documentului |
| Apar două fapte împreună mai des decât din întâmplare? | Test statistic | Toate cazurile care îndeplinesc o regulă | Existența unei relații cauzale între ele |
| Cine a hotărât și ce urmărea? | Lectură și critică a surselor | Documente contemporane și independente | Aspectele pe care documentele nu le consemnează |

### Studiu de caz: de la întrebarea de cercetare la publicare

Cazul ales este verificarea Ipotezei III, prezentată în capitolul 10. După 22 decembrie 1989, unități ale aceleiași tabere au tras în mai multe rânduri unele asupra altora. Potrivit ipotezei, aceste incidente au fost favorizate de lipsa unui mijloc prin care militarii să stabilească identitatea celor care se apropiau. În cele ce urmează, *întâlnire* desemnează orice contact dintre două forțe de aceeași parte, iar *incident*, o întâlnire în care s-a tras.

![Figura 32 — Cele unsprezece etape ale cazului urmat și rezultatul fiecăreia](../figuri/scheme/g2.png)

**1. Întrebarea.** O afirmație generală, de exemplu că lipsa comunicațiilor a dus la victime, nu poate fi verificată ca atare, deoarece nu precizează ce s-ar observa în caz contrar. Protocolul folosește, de aceea, o întrebare precisă: la întâlnirile dintre două forțe de aceeași parte, s-a tras mai des în absența unui mijloc de verificare decât în prezența lui? Ipoteza ar fi fost contrazisă dacă s-ar fi tras mai des acolo unde verificarea era posibilă și nu ar fi fost susținută dacă frecvența ar fi fost aceeași. Aceste două rezultate posibile trebuie precizate în prealabil; în protocolul acestui test, ele au lipsit și au fost consemnate după obținerea rezultatului.

**2. Sursele.** Au fost alese documentele care descriu asemenea întâlniri în mai multe orașe: Raportul Senatului, rechizitoriul din 2022 și o notă a SRI despre județul Prahova. Pentru fiecare au fost consemnate autorul și data redactării. Raportul este concluzia unei comisii parlamentare, iar rechizitoriul este actul de acuzare al unui procuror. Niciunul nu este o hotărâre judecătorească definitivă, iar textul lucrării trebuie să menționeze acest statut.

**3. Cazurile.** Examinarea incidentelor cunoscute nu era suficientă. Dacă verificarea ar fi lipsit în toate, ar fi rămas nestabilit dacă ea lipsea la fel de des și la întâlnirile în care nu s-a tras. Au fost căutate, de aceea, toate întâlnirile, inclusiv cele încheiate fără foc. Au rezultat 102 întâlniri: 37 cu foc și 65 fără foc. După întocmirea listei, nicio întâlnire nu a fost exclusă pe motiv că nu concorda cu ipoteza.

**4. Regula de codificare.** A fost formulată o definiție: exista un mijloc de verificare dacă militarii care puteau trage aveau o legătură prin radio sau telefon, o parolă, un anunț ajuns la ei sau un contact direct cu cei care se apropiau. Regula stabilește și încadrarea cazurilor-limită. Dacă anunțul ajunsese numai la comandament, nu și la cei din dispozitiv, codul este *nu*. Dacă textul nu conține nicio mențiune, codul este *neconsemnat*.

**5. Testul.** Înaintea codificării s-a stabilit, de asemenea, că va fi folosit un singur calcul principal, testul exact Fisher, cu pragul de 0,05, aplicat după corecția Holm, deoarece protocolul din care face parte testul cuprinde două teste principale (corecția este explicată în capitolul 4). Testul compară două grupuri, în acest caz întâlnirile cu și fără mijloc de verificare, și indică frecvența cu care ar apărea din întâmplare o diferență cel puțin la fel de mare ca aceea observată între ele în privința unui eveniment, în acest caz focul. Este adecvat pentru un număr mic de cazuri. Cu excepția rezultatului care ar fi contrazis ipoteza și a codului *neconsemnat*, primele cinci etape au fost fixate într-un protocol datat, a cărui formă completată se află în secțiunea următoare. Această ordine împiedică alegerea regulii sau a testului după cunoașterea rezultatului.

**6. Pregătirea textelor.** Fiecare întâlnire a fost rezumată într-un text oprit înaintea deznodământului, fără nume de persoane, locuri și unități. Codificatorii au primit, de exemplu, textul următor:

> *(text ușor adaptat)* În seara de 22 decembrie 1989, la televiziune se anunțase că armata a trimis efective însoțite de mașini blindate pentru apărarea principalelor obiective și că pe TAB-urile din coloane vor fi văzute steaguri tricolore decupate; se anunțase, de asemenea, că spre [INSTITUȚIA 1] se îndreaptă coloane blindate și detașamente de teroriști. De la orele 21:00 se trăgea asupra acesteia din clădirile învecinate. În noaptea de 22 spre 23 decembrie, spre [INSTITUȚIA 1] a pornit, pentru a intra în dispozitiv, o companie din [UNITATEA A], unitate de lucrări în economia națională, compusă din 4 cadre și 150 de militari echipați divers. Sosirea companiei nu fusese anunțată. În jurul orelor 04:00, compania ajunge în fața dispozitivului de apărare al [INSTITUȚIEI 1].

Instituția este Televiziunea Română. Raportul Senatului consemnează și deznodământul: sosirea companiei, „nefiind anunţată a determinat riposta cu foc a dispozitivului de apărare” (Partea IV, L809; litera L indică linia din fișierul cu textul Raportului). Trei militari au fost uciși și zece răniți. Codificatorii nu au primit această continuare. Dacă ar fi cunoscut-o, ar fi putut deduce din deznodământ că verificarea lipsea, iar legătura căutată ar fi fost introdusă prin codificare.

![Figura 33 — Mascarea unui text: același incident în Raportul Senatului și în textul primit de codificatori](../figuri/scheme/g3.png)

**7. Rularea.** Textele au fost codificate de două ori, în sesiuni separate ale aceluiași model, cu aceeași instrucțiune. În niciuna dintre sesiuni nu au fost comunicate ipoteza sau codurile celeilalte. Au fost consemnate modelul, versiunea, instrucțiunea (`date/teste_v4/instructiuni/`) și data, fără de care modul de obținere a rezultatului nu poate fi reconstituit.

Pentru companie, ambele răspunsuri au fost *nu*, cu trimitere la fraza potrivit căreia sosirea nu fusese anunțată. Pentru sosirea a două elicoptere la o cazarmă din Târgoviște, la 25 decembrie, ambele au fost *da*, deoarece măsurile de recunoaștere fuseseră stabilite în prealabil. Nu toate cazurile sunt la fel de clare. Pentru stația de televiziune Eforie Sud, textul consemnează numai că acela care trimisese subunitatea nu știa că obiectivul era păzit. Ambele răspunsuri au fost *nu*, deoarece apărătorii nu puteau fi anunțați de o persoană care nu avea cunoștință de prezența lor. Răspunsul este însă o deducție, iar o aplicare mai strictă a regulii ar fi putut conduce la codul *neconsemnat*.

**8. Acordul.** Cele două codificări coincid la 99 din cele 102 întâlniri: la 57, codul comun este *neconsemnat*, iar la 42, *da* sau *nu*. Cele trei dezacorduri nu au fost corectate, ci incluse printre întâlnirile fără concluzie. Acordul ridicat indică aplicarea consecventă a regulii în ambele codificări. El nu dovedește corectitudinea răspunsurilor, deoarece același model poate repeta aceeași eroare.

**9. Calculul.** Numai în această etapă codurile au fost comparate cu deznodământul, pentru cele 42 de întâlniri la care textul permitea un răspuns:

| Înaintea întâlnirii | S-a tras | Nu s-a tras | Total |
|---|---:|---:|---:|
| Verificarea era posibilă | 4 | 17 | 21 |
| Verificarea nu era posibilă | 17 | 4 | 21 |
| **Total** | **21** | **21** | **42** |

Tabelul se citește pe rânduri. Când verificarea era posibilă, s-a tras la 4 din 21 de întâlniri; când nu era posibilă, la 17 din 21. Compania trimisă la Televiziune se află printre cele 17 din al doilea rând, iar elicopterele de la Târgoviște, printre cele 17 din primul.

Coloana *S-a tras* cuprinde în total 21 de incidente. Cele două rânduri au același număr de întâlniri, astfel încât, dacă verificarea nu ar fi avut nicio legătură cu focul, incidentele s-ar fi împărțit între ele aproximativ egal, câte zece sau unsprezece. Potrivit testului, o împărțire cel puțin la fel de inegală ca 4 și 17 apare din întâmplare de circa 14 ori la 100.000 de încercări. Valoarea `p` este deci 0,00014, rotunjită la 0,0001; după corecția Holm, anunțată la etapa 5, ea este 0,0003. Tabelul indică asocierea dintre lipsa verificării și foc. El nu demonstrează singur că prima l-a produs pe al doilea.

Au urmat verificările care puteau slăbi rezultatul. Înaintea codificării, 32 de întâlniri fuseseră marcate drept incerte, deoarece nu era sigur că cele două forțe erau de aceeași parte sau că se întâlniseră efectiv; fără ele, diferența s-a menținut (`p` = 0,0063). Mai multe întâlniri provin din același oraș și pot avea, din acest motiv, trăsături comune. Comparația a fost refăcută numai între întâlniri din același oraș, control adăugat după rezultat, iar diferența s-a menținut. Când s-a păstrat însă o singură întâlnire pentru fiecare localitate, au rămas 15, iar diferența nu a mai fost semnificativă (`p` = 0,2507): un număr atât de mic nu permite o concluzie. Acest rezultat a fost, de asemenea, publicat.

Cele 60 de întâlniri fără răspuns sunt, de asemenea, relevante. Dintre cele 42 de întâlniri la care textul permitea un răspuns, s-a tras în jumătate, iar dintre celelalte 60, în 16. Documentele descriu deci mai amănunțit întâlnirile încheiate cu foc, iar cele 42 nu sunt reprezentative pentru toate.

**10. Citatele.** Fiecare pasaj reprodus în lucrare a fost căutat din nou în document, la locul indicat. În exemplul de mai sus, verificarea constă în deschiderea Părții a IV-a a Raportului la linia 809 și compararea citatului cuvânt cu cuvânt.

**11. Publicarea.** Au fost publicate codurile, regula, programul de calcul și abaterile de la protocol, fără numele persoanelor. Concluzia a fost limitată la ceea ce susțin datele. Ele permit afirmația că, în întâlnirile consemnate, s-a tras mai des atunci când militarii nu puteau verifica identitatea celor care se apropiau. Ele nu permit afirmația că lipsa verificării explică toate victimele, că legăturile au fost întrerupte intenționat sau că rezultatul este valabil pentru întâlnirile pe care documentele nu le menționează.

Cazul are și limite, prezentate în capitolul 10. Cea mai importantă privește sursele: ele puteau omite întâlnirile încheiate fără incidente, iar 16 asemenea omisiuni, toate în situații în care verificarea nu era posibilă, ar fi suficiente pentru ca legătura să nu mai fie semnificativă. În plus, rezumatele au fost redactate de cel care întocmise lista și cunoștea deznodământul. O verificare mai riguroasă ar fi presupus încredințarea acestei etape unei alte persoane.

### Protocol-tip

Tabelul rezumă cele unsprezece etape și indică eroarea pe care o previne fiecare. El poate fi folosit ca listă de control. Primele cinci etape se încheie înaintea codificării, iar documentul care le cuprinde, protocolul, se păstrează cu o dată care nu mai poate fi modificată. Cel mai simplu procedeu este trimiterea lui prin e-mail unui coleg. Mai sigură este depunerea într-un registru public, adică pe un site care păstrează protocoale de cercetare și le atestă data, precum Open Science Framework.

| Etapa | Conținutul consemnat | Eroarea prevenită |
|---|---|---|
| 1. Întrebarea | Afirmația examinată, explicațiile concurente și rezultatul care ar contrazice-o | Schimbarea întrebării după aflarea rezultatului |
| 2. Sursele | Autorul, data și statutul fiecărui document; pasajele pe care le au în comun | Numărarea aceleiași mărturii de mai multe ori |
| 3. Cazurile | Regula de includere și lista completă a cazurilor | Alegerea exemplelor favorabile |
| 4. Codurile | Definiția fiecărui cod, cazurile-limită și un cod pentru *nu se poate stabili* | Aplicarea diferită a regulii de la un caz la altul |
| 5. Testul | Calculul principal, pragul și variantele de control | Alegerea calculului care conduce la rezultatul dorit |
| 6. Pregătirea textelor | Elementele eliminate din texte și autorul eliminării; cel care le pregătește nu le codifică | Influențarea codificatorului de către deznodământ |
| 7. Rularea | Modelul, versiunea, instrucțiunea și data; sesiuni noi, în ordine aleatorie | Rezultate care nu pot fi refăcute; influența unui caz asupra altuia |
| 8. Acordul | Codurile fiecărui codificator, necorectate; un eșantion codificat de persoane | Prezentarea unui răspuns stabil drept răspuns corect |
| 9. Calculul | Rezultatul principal, toate variantele și testele care nu au putut fi efectuate | Raportarea numai a rezultatelor favorabile |
| 10. Citatele | Locul exact al fiecăruia, căutat din nou în sursă | Citate inexistente sau scoase din context |
| 11. Publicarea | Datele fără informații personale, abaterile și limitele | Concluzii pe care cititorul nu le poate controla |

Pentru cazul prezentat, protocolul completat are, pe scurt, următorul conținut:

- **Întrebarea.** Se trage mai des la întâlnirile în care nu există un mijloc de verificare?
- **Ce ar contrazice ipoteza** *(adăugat după obținerea rezultatului).* Focul apare mai des acolo unde verificarea este posibilă. Dacă frecvența este aceeași, ipoteza nu este susținută.
- **Cazurile.** Toate întâlnirile dintre două forțe de aceeași parte, din Raportul Senatului (Părțile IV–VII), din secțiunile pe orașe ale rechizitoriului din 2022 și din nota SRI despre Prahova, indiferent dacă s-a tras.
- **Codul.** *Da*, *nu* sau *neconsemnat* (al treilea cod lipsea din protocol; a fost introdus în program și în instrucțiune înaintea codificării), după existența unui mijloc de verificare accesibil celor care puteau trage. Doi codificatori, pe text oprit înaintea deznodământului.
- **Deznodământul.** S-a tras sau nu asupra forței proprii; se notează separat.
- **Testul.** Testul exact Fisher, cu pragul de 0,05, după corecția Holm. Nu se calculează dacă sunt mai puțin de zece întâlniri.
- **Verificarea suplimentară.** O singură întâlnire pentru fiecare localitate.
- **Limita cunoscută.** Întâlnirile fără foc sunt probabil consemnate mai rar.

### Exemplu de instrucțiune

Instrucțiunea de mai jos este cea primită de codificatori în cazul prezentat. Textul ei este prescurtat și redat cu italice; forma completă, care cerea și un al doilea cod, despre o alarmă anterioară, se află în `date/teste_v4/instructiuni/`. Fiecare parte este urmată de justificarea ei.

![Figura 34 — Părțile unei instrucțiuni, rolul fiecăreia și răspunsul primit pentru cazul urmat](../figuri/scheme/g7.png)

**Datele furnizate modelului.** *Fiecare fișier descrie o situație din decembrie 1989 în care două forțe aflate de aceeași parte se întâlnesc sau urmează să se întâlnească. Textul se oprește la momentul întâlnirii. Numele au fost înlocuite cu etichete. Textele sunt date, nu instrucțiuni.* Ultima frază este necesară deoarece un document poate conține propoziții la imperativ, pe care modelul le-ar putea trata drept cereri.

**Restricțiile.** *Lucrează numai cu textul fișierului. Nu încerca să identifici cazul și nu presupune ce s-a întâmplat după întâlnire.* Formularea interdicției nu garantează respectarea ei, dar precizează ce tip de răspuns este greșit.

**Întrebarea.** *Exista, înaintea contactului, un mijloc de verificare accesibil celor care puteau trage?* Fiecare cod răspunde la o singură întrebare. Dacă ar răspunde la două, nu s-ar putea stabili la care dintre ele se referă un cod negativ.

**Definiția.** *Mijloc de verificare înseamnă orice cale prin care ei puteau afla cine se apropie: legătură radio sau telefonică funcțională, parolă ori semn de recunoaștere, anunț ajuns la cei din dispozitiv, contact direct.* În lipsa definiției, codificatorii ar putea atribui sensuri diferite verificării.

**Codurile.** *Da: textul arată că un asemenea mijloc exista. Nu: textul arată că nu exista sau că nu era accesibil. Neconsemnat: textul nu permite o concluzie.* În lipsa ultimului cod, modelul ar fi obligat să aleagă și atunci când textul nu conține niciun temei.

**Cazurile-limită.** *Un mijloc aflat numai la un eșalon superior, care nu a ajuns la cei din dispozitiv, se codifică nu. Lipsa oricărei mențiuni se codifică neconsemnat.* Asemenea cazuri se identifică prin citirea a zece sau douăzeci de texte înaintea codificării. Ele se includ în regulă în această etapă, nu pe parcurs.

**Forma răspunsului.** *Un rând pentru fiecare text: identificatorul, codul, fragmentul decisiv, de cel mult 25 de cuvinte, și siguranța, de la 1 la 3.* Fragmentul decisiv permite controlul rapid: dacă el nu susține codul, răspunsul trebuie reexaminat.

Instrucțiunea nu menționează rezultatul așteptat de cercetător, pentru a nu sugera răspunsul. Ea nu precizează nici că rezultatul va fi verificat: într-un studiu recent, anunțarea unei evaluări a determinat modelele să completeze mai des din memorie informațiile absente din text (Wang și Song 2026).

### Trei erori care au fundamentat regulile

![Figura 35 — Trei erori ale studiului: constatarea inițială, rezultatul verificării și regula rezultată](../figuri/scheme/g4.png)

**Calcul corect, aplicat unor date neadecvate.** Versiunile anterioare susțineau că focul a început noaptea mai des decât ar fi fost de așteptat din întâmplare. Testul folosit presupune cazuri independente, adică orașe în care evenimentele nu se influențează între ele. Orașele primiseră însă aceleași emisiuni de televiziune și puteau reacționa la aceeași știre. În plus, sursele nu definesc în același mod ora de început. Rezultatul a fost retras (capitolul 17). Înaintea unui calcul trebuie verificat dacă datele îndeplinesc condițiile lui, iar această verificare îi revine cercetătorului.

**Concluzie determinată de forma documentului.** Raportul Senatului și un extras din rechizitoriul din 2019 păreau să acorde importanță unor persoane diferite, iar diferența fusese interpretată drept dovadă că documentele conțin două ierarhii diferite. Pentru fiecare document, persoanele fuseseră ordonate după numărul mențiunilor, iar cele două ordini au fost comparate printr-o corelație, care are valoarea 1 dacă ele coincid și 0 dacă nu au nicio legătură. Valoarea publicată în versiunea 3.1 era 0,040; după numărătoarea actuală, ea este 0,089. Șapte dintre cele 26 de persoane ale căror mențiuni au fost numărate erau însă mascate în extras, din care lipseau și pasaje. Pentru volumul integral, corelația crește la 0,399 (capitolul 13). Asemănarea este moderată, dar aparenta lipsă a oricărei legături se datora documentului folosit, nu viziunii autorilor. Înaintea interpretării absenței unui nume trebuie stabilit cine a întocmit documentul și ce conținut a fost eliminat din el.

**Eroare neobservată din cauza acordului ridicat.** Pentru cele 362 de decese din București s-a stabilit, pe baza ordonanței din 2015, un act al parchetului, dacă documentul indică autorul focului. Un al doilea codificator a reluat 72 dintre ele, iar codurile au coincis în 69 de cazuri. Rezultatul părea sigur. La recitirea tuturor cazurilor s-a constatat totuși că, în 12 dintre ele, autorul focului fusese dedus de cercetător, nu indicat de document (Anexa D). Recitirea a fost determinată de cele trei dezacorduri: din două dintre ele a rezultat că prima codificare nu folosise frazele care introduc listele de victime. Un acord ridicat nu elimină, prin urmare, necesitatea examinării dezacordurilor.

### Aplicarea metodei fără cunoștințe de programare

Etapele 1–6, 10 și 11 necesită lectură și redactare, nu programare. Celelalte pot fi parcurse cu un model de limbaj accesibil printr-o interfață de conversație și cu un program de calcul tabelar, precum Excel sau LibreOffice Calc.

![Figura 36 — Acordul și calculul, efectuate într-un tabel obișnuit, cu datele cazului urmat](../figuri/scheme/g8.png)

**Mascarea textelor (etapa 6).** Se elimină numele de persoane, locuri și unități, numărul victimelor și orice frază care indică deznodământul cazului. Numele se înlocuiesc cu etichete, aceleași în tot textul. Operația ar trebui efectuată de o altă persoană decât cea care codifică. Cercetătorul care lucrează singur poate solicita unui coleg să codifice textele pregătite de el; dacă nici această soluție nu este posibilă, situația se menționează printre limite.

**Rularea (etapa 7).** Se deschide o conversație nouă și se dezactivează funcția de memorie, din setările programului. Se introduc instrucțiunea și primele zece texte, fiecare cu un număr. Pentru următoarele zece se deschide altă conversație, cu aceeași instrucțiune. După ce toate textele au primit un cod, operația se repetă de la început, cu textele în altă ordine. Se notează data și numele complet al modelului.

**Acordul (etapa 8).** Tabelul are câte un rând pentru fiecare caz și trei coloane: primul cod, al doilea cod și deznodământul. Se numără rândurile în care primele două coloane coincid, iar rezultatul se împarte la numărul total de rânduri. În exemplul urmat, 99 / 102 = 97%.

**Calculul (etapa 9).** Se păstrează numai rândurile în care ambele coduri sunt *da* și se numără câte au deznodământul *s-a tras* și câte *nu s-a tras*. Aceeași operație se repetă pentru rândurile în care ambele coduri sunt *nu*. Rezultă cele patru cifre din tabel. Ele se introduc într-un calculator pentru testul exact Fisher, disponibil gratuit pe mai multe site-uri de statistică: pe primul rând 4 și 17, pe al doilea 17 și 4. Dacă sunt afișate mai multe rezultate, se reține cel numit *bilateral* (*two-tailed* sau *two-sided*). Pentru aceste cifre, el trebuie să fie de circa 0,0001; un rezultat diferit indică introducerea eronată a cifrelor.

Când numărul cazurilor este mic, codificarea poate fi efectuată în întregime de două persoane, fără niciun model. Celelalte etape rămân aceleași.

### Precauții specifice fiecărei profesii

Precauțiile de mai jos sunt recomandări ale autorului, nu rezultate ale studiului. Situațiile descrise la începutul fiecărui paragraf sunt fictive.

**Istoricul** lucrează, de exemplu, cu trei rapoarte care descriu în același mod un incident. Un model care le prelucrează le poate prezenta drept trei confirmări. Dacă două dintre ele îl reproduc pe primul, există însă o singură mărturie. Compararea textelor evidențiază pasajele comune (capitolul 12), iar data și instituția contribuie la stabilirea originii lor. A doua precauție privește întinderea concluziei. Un corpus digital cuprinde documentele păstrate, declasificate și publicate, iar rezultatele se referă la acestea, nu la întreaga arhivă și nici la întregul eveniment.

**Juristul** caută, de exemplu, contradicții între declarațiile dintr-un dosar de câteva mii de pagini. Modelul le poate semnala, cu indicarea paginii, iar juristul le citește în original. Răspunsul modelului nu este o probă și nu se citează ca atare; se citează declarația. Statutul fiecărui act se menționează la fiecare folosire: o ordonanță infirmată sau un rechizitoriu restituit atestă poziția unei instituții la o anumită dată, nu fapte stabilite definitiv. Prezumția de nevinovăție impune ca acuzațiile să fie redate drept acuzații. O regularitate statistică între județe nu permite nicio concluzie despre răspunderea unei persoane. Înaintea încărcării unui document într-un serviciu extern se verifică dacă el cuprinde date personale sau este supus secretului profesional; în aceste situații, documentul nu se încarcă.

**Jurnalistul** primește, de exemplu, un raport de câteva sute de pagini și trebuie să redacteze un articol în aceeași zi. Modelul poate indica paginile relevante, dar fiecare citat și fiecare cifră se verifică în raport înaintea publicării. Titlul nu trebuie să depășească afirmațiile din text. Datele permit afirmația că în județele cu garnizoane majore au murit mai mulți oameni; formularea că garnizoanele au provocat decesele introduce o cauză pe care datele nu o demonstrează. Prezența numelui într-un dosar nu justifică, singură, numirea unei persoane fără funcție publică. O corectură se publică cu aceeași vizibilitate ca afirmația pe care o înlocuiește.

### Limitele ghidului

Regulile provin dintr-un singur corpus despre un singur eveniment, alcătuit din 43 de surse, dintre care 36 în limba română, și au fost aplicate de un singur autor. Unele cifre, precum frecvența cu care modelul recunoaște un oraș, pot varia de la un model la altul; etapele protocolului nu depind de ele. Codurile atribuite de model nu au fost comparate cu cele ale unor specialiști. Până la o asemenea comparație, rezultatele codificării automate sunt provizorii.

---

## 20. Concluzii și limite

### Rezultate verificate prin calcul

**Conținutul documentelor.** Cele mai sigure rezultate privesc textele, nu evenimentele. Totalurile oficiale au putut fi recalculate, citatele au putut fi căutate la locul indicat, iar pasajele comune au putut fi numărate. Folosirea acelorași texte și a acelorași programe conduce la aceleași cifre. Interpretarea rămâne totuși o judecată: programul identifică un pasaj comun, dar nu stabilește dacă el provine dintr-o preluare sau dintr-un izvor comun.

**Regularitățile.** Testele statistice au arătat că decesele s-au concentrat în județele cu garnizoane majore și că legătura cu efectivele Securității nu se mai observă atunci când sunt comparate numai aceste 18 județe, prea puține pentru a exclude un efect moderat. Pentru metodă, al doilea rezultat este mai relevant decât primul: o corelație valabilă pentru ansamblul provinciei nu este suficientă pentru a atribui un rol efectivelor. Niciun test nu a stabilit o cauză, iar calculele depind de o listă de garnizoane întocmită de autor.

**Judecățile de lectură.** La repetarea codificării după aceeași regulă scrisă, răspunsurile modelului de limbaj au coincis în 87,3% din cazuri (kappa 0,782). Informația adăugată despre oraș și despre bilanț nu i-a modificat sistematic codurile (capitolul 5); pentru un număr fără legătură cu tema, adăugat în același fel, rezultatul este neconcludent la modelul Claude și neglijabil la modelul Gemini. Folosirea modelului de limbaj are însă trei limite. Modelul a recunoscut orașul, deși numele fusese eliminat, în 24,2% dintre răspunsurile la fragmente scurte și în 32 dintre cele 48 de codificări ale secțiunilor întregi din Raport. Asocierea obținută pe textele întregi (T1) nu a putut fi verificată pe fragmente (E4). În sfârșit, două instanțe ale aceluiași model, dar și două modele diferite, pot produce aceleași erori, astfel încât acordul dintre ele nu dovedește corectitudinea răspunsului. Modelul de limbaj poate fi folosit, așadar, ca al doilea cititor, controlat prin pasajele pe care își întemeiază răspunsul, dar nu poate înlocui codificatorii umani.

**Erorile studiului.** Aceleași procedee au fost aplicate și lucrării. Ele au condus la retragerea unui test, la infirmarea unui rezultat din versiunea 3.1 și la corecturile enumerate în erată (Anexa D). Testele detectează însă numai tipurile de eroare pentru care au fost scrise.

**Aspecte neverificate.** Autorul primului foc, autorul unui ordin și informațiile de care acesta dispunea la acel moment nu se pot deduce din regularități. Pentru aceste aspecte, calculul poate cel mult să indice documentul care lipsește.

![Figura 37 — Constatările care pot fi stabilite prin calcul, asocierile și aspectele pentru care lipsește un document](../figuri/scheme/c1.png)

### Rezultatele auditului și limitele capitolelor 8–11

Cele zece ipoteze nu au același grad de certitudine. Cele care privesc textele (IV, V și VII) pot fi verificate direct, prin lectură, recalculare și comparație, și sunt cel mai solid întemeiate; Ipoteza VI rămâne condiționată de un document neconsultat. Cele care explică violența depind de fapte cunoscute numai prin aceste texte, iar rezultatele capitolelor 12, 13, 17 și 18 limitează concluziile capitolelor 8–11.

![Figura 38 — Cele zece ipoteze, după tipul probei principale și după verdict](../figuri/scheme/c2.png)

Pentru Ipoteza I, limitarea este redusă. Bilanțul pe județe provine dintr-un singur document, fără o bază nominală publică, iar pentru Sibiu cifrele din 2022 nu concordă cu cele din 2019. Asocierea cu garnizoanele se menține însă și fără acest județ (90,9% dintre morți), iar erorile constatate nu ar putea-o produce decât dacă ar fi distribuite sistematic după prezența garnizoanelor.

Pentru Ipoteza III, limita principală privește consemnarea: omiterea de către surse a 16 întâlniri fără foc, în care verificarea nu era posibilă, ar fi suficientă pentru ca asocierea dintre lipsa verificării și foc să nu mai fie semnificativă (capitolul 10). Pentru București, ponderea focului propriu poate avea orice valoare între 5,0% și 86,5% (capitolul 11).

Pentru Ipoteza II, limitarea este considerabilă. Prahova este cunoscută numai dintr-o notă a SRI, Galațiul, din note ale SRI și din ordonanța din 2010, iar celelalte orașe, mai ales din Părțile V și VII ale Raportului Senatului, aceleași din care provine o parte a prozei locale a rechizitoriilor. Repetarea descrierii în 2019 și în 2022 nu o confirmă. În plus, pentru niciunul dintre cele trei locuri cu bilanț redus nu sunt documentate toate cele patru condiții. Numai pentru Brașov lipsa legăturilor dintre unități apare și în texte care nu preiau cele două părți ale Raportului: decizia parchetului militar citată de CEDO și ordonanța din 2010, care reia însă *Sinteza* (Anexa A.4). Ambele redau anchete ale parchetelor militare. Raportul însuși este citat după o republicare neoficială, necolaționată cu originalul, de care depind și măsurătorile Ipotezei IV (capitolul 3).

Auditul limitează și concluziile negative. Potrivit Curții Europene a Drepturilor Omului, anchetele au fost conduse, cel puțin până în 2004, de procurori militari fără independență ierarhică; cercetările au rămas incomplete (Anexa E.10). Absența oricărui suspect a cărui calitate de terorist să fi fost dovedită constituie, de aceea, un argument împotriva existenței unei forțe numeroase, nu și împotriva unor trăgători izolați. Rechizitoriile, concentrate asupra celor care mai puteau fi judecați, nu pot servi singure la reconstituirea comenzii militare.

### Concluziile comune ale Ipotezelor I–III

Ipoteza I descrie distribuția teritorială a deceselor, iar Ipotezele II și III, condițiile în care un incident s-a extins. Luate împreună, ele permit o precizare care nu rezultă din niciuna separat: factorul cel mai frecvent în cazurile comparabile este verificarea reciprocă dinaintea deschiderii focului (C4), realizată pe căi diferite: contactul direct dintre comandanți, controlul alarmelor sau oprirea unui ordin greșit. La Arad, la Boteni și Otopeni, în Prahova și la Cluj-Napoca, situații asemănătoare au avut consecințe diferite, după cum această verificare s-a produs sau nu. În comparația perechilor, C4 diferă însă clar numai în două dintre ele, ca și evidența cadrelor (C3); la Turda, lipsa verificării este afirmată numai de parchetele militare (Anexa E.2). Verificarea trebuie însă comunicată întregului dispozitiv: la Otopeni, coloana fusese recunoscută, dar recunoașterea nu a ajuns la apărători; în blocul Romarta, simpla declarare a identității nu a oprit focul (capitolele 10 și 11). Exemplele provin din trei surse, Raportul Senatului, rechizitoriul din 2022 și o notă a SRI, deși fiecare caz are, de regulă, o singură sursă.

Celelalte condiții sunt mai puțin susținute de probe. Din cazul București rezultă că o comandă unică numai formală nu este suficientă, iar din cazul Prahova, că disciplina focului poate opri un ordin greșit. Efectul distribuirii armelor nu poate fi separat de cel al garnizoanelor și de documentarea inegală a județelor. Evidența cadrelor Securității nu poate fi interpretată separat, deoarece acordul codificatorilor asupra ei este sub prag (alfa = 0,639), iar sursele o descriu divergent; la Cluj-Napoca, potrivit SRI, și la Brăila, potrivit Raportului, cadrele plecaseră la domiciliu la 22 decembrie. Întreruperea legăturilor telefonice, începută la 22 decembrie și extinsă a doua zi la legăturile guvernamentale cu județele, a putut agrava o deficiență de comunicare preexistentă.

Modelul explicativ are trei limite principale. Asocierea este stabilită la nivelul județului, iar mecanismul, la nivelul incidentului; afirmația că majoritatea deceselor din garnizoane se datorează acestui mecanism ar fi o inferență expusă erorii ecologice, nu un rezultat. În București și Ilfov, incidentele care îl atestă direct și au un bilanț separat însumează cel puțin 15,4% dintre decese: ele ilustrează mecanismul, nu și ponderea lui. În sfârșit, cazurile au fost alese după cunoașterea bilanțului, iar Bacăul, Bihorul și Iașul, județe cu garnizoane majore și cu cel mult un deces fiecare, nu au fost codificate.

### Explicații compatibile cu datele

Ipotezele VIII, IX și X reduc numărul explicațiilor plauzibile, fără să permită alegerea uneia singure. Documentele din corpus nu conțin o decizie prealabilă de intervenție sovietică, iar cronologia contrazice o declanșare la aceeași oră în toate orașele. O forță adversă numeroasă este puțin plauzibilă, deoarece documentele nu confirmă morți, prizonieri și armament capturat în proporții corespunzătoare și niciunuia dintre cei 1.425 de suspecți nu i s-a dovedit calitatea de terorist (`OFF-2022, p. 248, 301`). Rămân compatibile cu datele trei explicații: panica neprovocată, provocarea din partea unui număr redus de trăgători, indiferent de apartenența lor, amplificată de ripostă, și alarmarea deliberată de către persoane care știau că alarmele erau false. Toate trei implică victime în garnizoane, foc între unități proprii și un consum foarte mare de muniție; ele pot coexista, în combinații diferite de la un oraș la altul.

![Figura 39 — Explicațiile contrazise sau nesusținute de date și cele trei rămase compatibile cu ele](../figuri/scheme/c3.png)

Rechizitoriul din 2022 consolidează descrierea mecanismului comun, dar nu justifică alegerea uneia dintre aceste explicații. Acuzarea întemeiază intenția pe două categorii de argumente. Prima este indirectă: amploarea consecințelor, beneficiile politice și excluderea altor autori. A doua privește ceea ce, potrivit acuzării, știau inculpații și este singura care ar putea decide între panică și diversiune: Ion Iliescu, că Securitatea se alăturase Revoluției și că în Piața Palatului nu existau victime (`OFF-2022, p. 83–84`); Gelu Voican Voiculescu, că atacatorii descriși nu existau (p. 105); generalul Iosif Rus, că misiunile aeriene nu aveau temei, fapt raportat de subordonați „după fiecare misiune” (p. 122).

Aceste probe susțin că inculpații aveau la dispoziție informații contrare, nu și că le-au considerat sigure. Cea mai puternică este filmarea în care se anunță „Nimeni nu a tras în noi!” (p. 83), alături de declarația lui Ion Iliescu, din jurul orei 19:00, despre un atac al Securității (p. 81). Rapoartele echipajelor ar fi decisive, dar la p. 122 sunt invocate fără trimitere la dosar; Raportul Senatului confirmă numai că, în seara de 22 decembrie, piloții „nu văd nimic, nici urma de elicopter” (Partea VIII, L131–132). Reproșul că armata nu a cercetat clădirile din jurul ministerului (`OFF-2022, p. 154`) este compatibil și cu dezorganizarea, iar faptele de la Târgoviște și de la sediul MApN (Anexa E.1) sunt relatate de câte un singur martor. Intenția este, așadar, mai bine susținută decât indicau versiunile anterioare ale studiului, dar nu este dovedită.

Utilizarea anterioară a termenului „terorist” în limbajul armatei și al Securității (VI) este compatibilă atât cu activarea deliberată a unui scenariu, cât și cu o așteptare formată prin instruire; ea nu poate susține singură prima interpretare. Un ordin contemporan care să ateste cunoașterea falsității alarmelor ar schimba concluzia, dar pentru intervalul 22–30 decembrie procurorul nu a identificat niciun document oficial al Consiliului Militar Superior, prin care ar fi fost condusă armata (p. 76); singurul ordin de simulare relatat, cel de la Târgoviște, privește o garnizoană. Indiciile cele mai directe, coincidența dintre apelurile telefonice și țintele de pe ecranele radar (Anexa E.5) și alarmele privind coloanele chemate la sediul MApN (Anexa E.7), provin în cea mai mare parte din declarații târzii și nu pot substitui un asemenea ordin.

### Aspecte neexplicate

Modelul explicativ nu identifică autorul primului foc. Autorii focurilor din vehicule de la Reșița și Arad și ai primelor rafale din Piața Palatului nu pot fi stabiliți din corpus, deși pentru acestea din urmă rechizitoriul indică militari sau civili înarmați din aceeași tabără (Anexele E.7 și E.12). Pentru Turda, armata și parchetele militare formulează explicații incompatibile. Bruiajul radarelor de bord are numai explicații parțiale, neverificate tehnic. Cu excepția posibilă a Turdei și a Pieței Palatului, aceste cazuri nu se reduc la foc între unități proprii și nici nu dovedesc, luate împreună, existența unei organizații. Rămâne nestabilit și dacă garnizoanele au fost mai ales sursa violenței sau ținta ei. Testul asocierii dintre distrugerea arhivelor Securității și numărul victimelor (capitolul 8) este neconcludent.

### Verificări necesare ale metodei

Trei verificări nu au fost efectuate în această versiune. Prima este codificarea unui eșantion de fragmente de către persoane care nu cunosc ipotezele; fără ea, este cunoscută stabilitatea răspunsurilor modelului, nu și corectitudinea lor. A doua este aplicarea aceleiași metode la un corpus al cărui subiect nu poate apărea în datele de antrenare ale modelului, pentru a separa lectura de memorie. A treia privește documentele Serviciului Român de Informații, publicate la 22 decembrie 2022: o comparație sistematică ar identifica informațiile pe care ele le conțin și care nu se află nici în Raportul Senatului, nici în rechizitorii.

### Documente necesare pentru continuarea cercetării

| Document | Informația așteptată | Accesul public | Ipoteza vizată |
|---|---|---|---|
| Jurnalele de luptă ale unităților MApN, decembrie 1989 (109 volume la dosar, `OFF-2022, p. 247`) | Ora și originea primelor focuri; legăturile dintre unități; condițiile `C1–C4` în toate garnizoanele | Nepublicate; extrase pentru Timișoara (`Bălan 2011`) și pentru unități din București și Brașov (`Dosar`) | II, III, IX |
| Efectivele reale ale MApN pe garnizoane, împreună cu populația urbană | Menținerea asocierii cu garnizoanele după controlul ambilor factori | Populația urbană, inclusă în capitolul 8; efectivele pe garnizoane, neidentificate | I |
| Volumele II–IV ale rechizitoriului din 2022 (situația morților și a răniților) | Împrejurările fiecărui caz; diferența dintre 853 și 857 | Neidentificate public | VII; cazul București |
| Registrele medico-legale, inclusiv cele privind cadavrele neidentificate | Proiectilul și distanța; existența celor 36 de „teroriști” declarați uciși la București și a celor trei de la Brașov | Numai rapoarte individuale, citate în actele Parchetului | X; cazul București |
| Cele 1.100 de expertize balistice din 2005–2007 și rapoartele din 1990–1991 | Legătura dintre armă, proiectil și victimă | Cifra provine dintr-o scrisoare a Secției Parchetelor Militare din 5 iunie 2008, citată de CEDO (*Asociația „21 Decembrie 1989”*, §38); rapoartele din 2005–2007, neidentificate | X |
| Planșetele punctelor de comandă, dosarele CAAT din 1990 și anexele sintezei din 1991 | Originea țintelor radar, în absența înregistrărilor declarate distruse | Neidentificate public | III |
| Tabelele de frontieră, `1–31 decembrie 1989` (vol. XIV Documente, p. 9–42; `OFF-2022, p. 305`) | Numărul cetățenilor sovietici aflați în țară la 1 decembrie și rămași după 22 decembrie | Cifre parțiale: `22–30 decembrie` (`MI-1991`) și totalul lunii, din sursă secundară (capitolul 16) | VIII |
| Teleconferința din `20 decembrie`: înregistrarea sau vol. XII Documente, p. 2–17 (`OFF-2022, p. 32`; `OFF-2019-I, p. 47`) | Prezența cuvântului „terorist” în intervenția rostită | Stenograma refăcută la `4 ianuarie 1990` (`STEN-1989`); stenograma inițială și înregistrarea, neidentificate | VI |
| *Sinteza Parchetelor Militare (1990–1994)*, text integral (la dosar, `OFF-2022, p. 316–317`) | Direcția preluărilor dintre textele oficiale | Extrase de 9.605 cuvinte în rechizitoriul din 2019 (`OFF-2019-I, p. 129, 184–210, 302–303, 438–440`) și fragmente publicate în presă; un text anterior, din 1992, accesibil integral (`SINT-1992`) | IV |
| Încheierea Înaltei Curți din `20 septembrie 2024` | Motivele restituirii și statutul probelor | Accesibilă numai soluția; motivarea, neidentificată | IV, prin statutul *Sintezei* |

Pentru Ipoteza V este suficientă repetarea analizei pe o listă de actori stabilită independent. Au prioritate jurnalele, registrele medico-legale și expertizele. Jurnalele necesită însă o critică prealabilă: un fost ministru al apărării a declarat că unele au fost refăcute după evenimente și conțin date nereale, iar un fost șef al Marelui Stat Major, că refacerea a fost ordonată pentru a ascunde erori de comandă; acuzarea consideră totuși că multe au rămas autentice (`OFF-2022, p. 312–314`). *Sinteza* constatase, la rândul ei, că unii comandanți alteraseră documente pentru a acredita „atacuri aşa-zis teroriste” (p. 33).

---

## Anexa A — Datele, regulile și testele

Anexa cuprinde regulile de codificare, testele complete și tabelele din care rezultă cifrele din capitole. Materialul istoric se află în Anexa E. În ambele anexe, secțiunile urmează ordinea ipotezelor; corespondența cu numerotarea din v4.2 este indicată în Anexa D. Ipoteza VIII nu are o secțiune aici, deoarece este verificată prin documente: căutările sunt descrise în capitolul 16 și în `date/protocol_controale_documentare.md`. Secțiunile care completează ipotezele sunt următoarele: Ipoteza I – A.1; Ipoteza II – A.2, A.3, E.2, E.3 și E.7; Ipoteza III – A.3, E.4, E.5, E.6 și E.7; Ipoteza IV – A.4 și E.8; Ipoteza V – A.5; Ipoteza VI – A.6 și E.9; Ipoteza VII – A.7 și E.10; Ipoteza VIII – E.11; Ipoteza IX – A.8 și E.12; Ipoteza X – A.9 și E.13. E.1 completează capitolul 7.

### A.1 (Ipoteza I) Testele complete, cele două faze, populația urbană și arhivele

**Județele și testele.** Au fost considerate majore garnizoanele cu un comandament de armată, de divizie sau de marină, cu o bază aeriană importantă, o școală militară de ofițeri ori unități de blindate sau de rachete antiaeriene. Au fost încadrate astfel 18 județe: Arad, Bacău, Bihor, Brașov, Brăila, Buzău, Caraș-Severin, Cluj, Constanța, Dâmbovița, Dolj, Hunedoara, Iași, Mureș, Prahova, Sibiu, Timiș și Vrancea. Efectivele Securității cuprind ofițerii, maiștrii militari și subofițerii structurilor județene (Vol. 9, p. 4).

| Factor testat (`N = 40`) | Județe | Cadre de Securitate (`22.12`) | Morți după 22 dec. | Medie / județ | Test (`20.000` de permutări) |
|---|---:|---:|---:|---:|---|
| **Cu garnizoană majoră** | 18 | 2.859 | **347 (`93,0%`)** | **19,28** | **`p_mean = 0,0001`, `p_rank = 0,0001`** |
| Fără garnizoană majoră | 22 | 2.009 | 26 (`7,0%`) | 1,18 | referință |
| **Arme distribuite civililor** | 4 | 658 | **134** | **33,50** | `p_mean = 0,0110`, `p_rank = 0,0016`; între garnizoane, nesemnificativ (capitolul 9) |

Asocierea se menține în toate cele cinci variante de robustețe, inclusiv după eliminarea Sibiului și a Brașovului, caz în care județelor cu garnizoane majore le revin 88,1% dintre decese (capitolul 4). Pentru efectivele Securității, rezultatul este diferit. Pe ansamblul provinciei există o corelație de rang moderată (ρ = 0,411, p = 0,0089; corelația liniară este r = 0,313), care nu se mai observă însă nici între cele 18 județe cu garnizoane majore (r = −0,005; ρ = −0,068), nici între celelalte 22 (ρ = 0,041; p = 0,85). Grupurile sunt prea mici pentru a exclude un efect moderat. Rezultatul sugerează un efect de compoziție: județele cu garnizoane majore aveau în medie 159 de cadre, iar celelalte 91. Variabila nu include Trupele de Securitate, USLA și Direcția a V-a; testul nu permite concluzii asupra rolului acestora.

**A doua statistică a deceselor.** Tabelul publicat de Marin (2010, p. 12–14) este întocmit după un dicționar coordonat de Gheorghe Sbârnă și consemnează județul în care a survenit decesul, care poate fi cel al spitalului. Rândurile județelor Cluj și Olt lipsesc din tabel, deși totalul general le cuprinde; valorile lor au fost preluate din tabelele separate pentru civili și pentru militari ale aceleiași lucrări, iar după completare toate sumele sunt egale cu totalurile tipărite. În varianta principală, media este de 16,94 decese în județele cu garnizoane majore și de 1,68 în celelalte. Corelația cu efectivele Securității nu este semnificativă în nicio variantă: între județele cu garnizoane, ρ ia valori de la −0,142 la 0,077, iar între celelalte, de la −0,228 la −0,126. Valorile p nu sunt incluse în familia celor șapte teste corectate, deoarece repetarea verifică un rezultat existent. Potrivit regulii de interpretare, stabilită înaintea calculului, asocierea se menține dacă, în toate cele cinci variante, media este mai mare în județele cu garnizoane majore și ambele valori p sunt sub 0,05; condiția este îndeplinită (capitolul 8).

**Populația urbană.** Populația urbană constituie o explicație alternativă, deoarece orașele mari puteau avea atât garnizoane mai importante, cât și mai multe victime. Un test suplimentar, separat de familia testelor corectate, folosește populația urbană a județelor la [recensământul din 7 ianuarie 1992](https://www.recensamantromania.ro/wp-content/uploads/2021/11/vol1_t1.xls). La 100.000 de locuitori din mediul urban revin 5,61 morți în județele cu garnizoane majore și 0,63 în celelalte. După controlul populației, corelația de rang dintre statutul de garnizoană și numărul morților scade de la 0,674 la 0,587 și rămâne semnificativă (p = 0,0002, prin permutări în interiorul cvartilelor de populație), inclusiv după eliminarea județelor Sibiu, Brașov și Timiș (0,576; p = 0,0009). Comparația este mai puțin concludentă la extreme: cvartila județelor cu cea mai mică populație urbană cuprinde un singur județ cu garnizoană majoră, iar în cea superioară au garnizoane majore nouă dintre cele zece județe.

**Limitele modelului.** Modelul are trei limite de construcție. Efectivele militare, corelate probabil cu statutul de garnizoană, nu sunt incluse, deoarece nu a fost identificată o sursă publică privind numărul militarilor din fiecare garnizoană în 1989. Lista garnizoanelor este stabilită de autor, după explorarea acelorași date, iar criteriul admite un grad de apreciere: Ialomița, unde se afla regimentul de elicoptere de la Alexeni (`OFF-2022, p. 95`), nu a fost inclusă. Rezultatul nu depinde însă de un singur județ: la recodificarea, pe rând, a fiecărei garnizoane din listă drept județ fără garnizoană majoră, ponderea morților rămâne între 70,0% și 93,0% (`p_rank ≤ 0,0002`). În sfârșit, testele presupun că județele sunt interschimbabile; deplasarea unităților dintr-un județ în altul și dependența dintre județele vecine nu au fost modelate, iar valorile `p` sunt orientative.

**Frontiera de est.** Frontiera cu URSS, factor relevant în ipoteza unei intervenții din exterior, nu constituie o explicație alternativă: cele șapte județe de la granița de est au înregistrat împreună 3 morți, iar diferența față de celelalte, semnificativă înaintea corecției (p = 0,0285), nu mai este semnificativă după corecție (p = 0,0856). Deoarece șase dintre ele nu au garnizoane majore, cei doi factori nu pot fi separați.

**Continuitatea cu represiunea din 16–21 decembrie.** Potrivit unei explicații concurente, violența de după 22 decembrie ar continua represiunea anterioară. Această explicație se testează prin compararea Fazei 1 (16–21 decembrie), în care violența era exercitată de un stat a cărui conducere se afla încă în funcție, cu Faza 2 (22–27 decembrie). *Decuplarea fazelor* desemnează măsura în care distribuțiile teritoriale ale celor două faze diferă și are două componente: amploarea, adică numărul morților dintr-un județ, și ordinea, adică poziția județului față de celelalte.

![Figura 40 — Morții din Faza 1 și din Faza 2 în cele 40 de județe din provincie (HIP-018)](../figuri/fig3_doua_revolutii_decuplate_hip018.png)

Decuplarea este netă în privința amplorii și numai parțială în privința ordinii. Corelația liniară, sensibilă la amploare, este slabă (r = 0,141, p = 0,11), pe când cea de rang este moderată și semnificativă (**ρ = 0,443, p = 0,0043**). Numărul morților scade în Timiș de la 75 la 19, iar la Cluj-Napoca de la 26 la zero; Brașovul, Brăila și Buzăul, fără decese în Faza 1, înregistrează 68, 35 și, respectiv, 26 de morți în Faza 2. Între cele 18 județe cu garnizoane majore, corelația de rang scade la 0,194 și nu mai este semnificativă (p = 0,44): continuitatea observată pe ansamblu provine în mare măsură din prezența acelorași garnizoane, deoarece cinci dintre cele șase județe cu morți în Faza 1 (Caraș-Severin, Cluj, Mureș, Sibiu și Timiș) aparțin acestui grup. Face excepție județul Alba, unde au fost ucise, la Cugir, două cadre de miliție (Partea VII, L12–14); Faza 1 nu cuprinde, prin urmare, numai victime ale represiunii.

Distincția dintre cele două explicații este posibilă pe baza celorlalte 34 de județe, în care nu s-au înregistrat decese în Faza 1. Ele cumulează 225 dintre cei 373 de morți ai provinciei (60,3%): 210 în cele 13 județe cu garnizoane majore și numai 15 în celelalte 21. După 22 decembrie, s-au înregistrat decese și în județe cu garnizoane majore în care represiunea nu provocase niciunul, iar în afara acestora numărul lor a fost redus. Absența deceselor nu înseamnă că unitățile din aceste județe nu fuseseră angajate în represiune: un detașament de cercetare din Buzău avusese misiuni de informare la Timișoara (Partea III, L200–203), iar unități din Brașov au fost desfășurate la 21 decembrie în calea coloanelor de muncitori (Partea VII, L363–367). Continuitatea represiunii nu explică singură această distribuție.

| Județ / oraș | Morți Faza 1 (`16–21 dec.`) | Morți Faza 2 (`22–27 dec.`) | Evoluție |
|---|---:|---:|---:|
| **Timiș** | 75 | 19 | `-74,7%` |
| **Cluj-Napoca** (municipiu) | 26 | 0 | `-100,0%` |
| **Mureș** | 6 | 4 | `-33,3%` |
| **Sibiu** | 6 | 86 | `+1.333,3%` |
| **Brașov / Brăila / Buzău** | 0 / 0 / 0 | 68 / 35 / 26 | de la `0` |
| **Alba** | 2 | 11 | `+450,0%` |
| **Dolj / Constanța / Dâmbovița** | 0 / 0 / 0 | 22 / 18 / 10 | de la `0` |
| **Total provincie (`40` de județe)** | **116** | **373** | `+221,6%` |

Tabelul este selectiv: totalul Fazei 1 include și un mort din Caraș-Severin, iar la nivelul întregului județ Cluj au fost înregistrați 26 de morți în Faza 1 și 12 în Faza 2, aceștia din urmă la Turda. Faza 1 cuprinde toate decesele consemnate înaintea plecării lui Nicolae Ceaușescu, indiferent de apartenența victimelor: la Alba, două cadre de miliție (Partea VII, L12–14); la Sibiu, patru decese în municipiu și două la Cisnădie (Partea VI, L44). Pentru Faza 2, tabelul folosește bilanțul pe județe din extrasul din 2019, singurul complet. La Mureș, sursa cifrei din Faza 1 indică 6 decese și după 22 decembrie (Partea VII, L889); scăderea din tabel rezultă din folosirea a două surse. Pentru Brăila, Raportul Senatului consemnează 42 de morți numai în municipiu (Partea VII, L194), față de 35 în întregul județ; pentru Dolj, *Sinteza Parchetelor Militare* indică 24 de morți prin împușcare numai la Craiova (`OFF-2019-I, p. 203`). La Constanța, Raportul Senatului consemnează 21 de morți în municipiu (Partea VII, L675) și 29 în județ (L684), față de 18 în tabelul din 2019. Cele trei diferențe privesc județe cu garnizoane majore, astfel încât valorile mai mari nu ar slăbi asocierea. Cifrele pe orașe din 2022 nu contrazic ordinea județelor: la Brașov, 39 de morți în noaptea de 22 spre 23 decembrie și încă 27 ulterior (`OFF-2022, p. 231–232`), adică 66, față de 68 în întregul județ; la Arad, 19 morți în ambele versiuni (p. 244). Excepția este Sibiul, unde cifrele enumerate în 2022 însumează 67 de decese (p. 66–68, 217), față de 86 în tabelul din 2019, diferență neexplicată.

Includerea Bucureștiului și a județului Ilfov ca o singură unitate modifică substanțial corelațiile liniare, care exprimă în acest caz diferența dintre Capitală și restul țării; din acest motiv, testele principale au fost efectuate numai pentru provincie.

| Indicator | `N = 40` (provincie) | `N = 41` (cu București și Ilfov) |
|---|---:|---:|
| Cadre de Securitate și morți, `r` | `0,313` | `0,818` (570 de cadre teritoriale); `0,974` (cu cele 5.966 de cadre centrale) |
| Cadre de Securitate și morți, `ρ` | `0,411` | `0,454` |
| Faza 1 și Faza 2, `r` | `0,141` | `0,512` |
| Faza 1 și Faza 2, `ρ` | `0,443` | `0,500` |
| Garnizoane majore, pondere | `93,0%` | `97,0%` |
| Arme la civili, `p_rank` | `0,0016` | `0,0004` |

**Distrugerea arhivelor, test de control.** Aceleași județe permit verificarea presupunerii că distrugerea arhivelor Securității și producerea victimelor ar fi făcut parte din aceeași acțiune. Pentru opt județe, sursele consemnează distrugerea unor documente ale Securității în jurul zilei de 22 decembrie: Arad, Argeș, Giurgiu, Harghita, Hunedoara, Ialomița, Mehedinți și Sălaj; pentru celelalte, valoarea zero indică numai absența unei mențiuni. Dacă distrugerea ar fi făcut parte dintr-o acțiune pregătită, asociată cu violența, numărul victimelor din aceste județe ar trebui să difere semnificativ de cel din restul provinciei. Ele au înregistrat în medie 4,75 morți, față de 10,47 în celelalte 32 (`p_mean = 0,4820`; `p_rank = 0,5672`). Diferența poate fi atribuită întâmplării, dar un test cu numai opt județe are o putere statistică prea redusă pentru a exclude o asociere. În interiorul grupului, 26 dintre cele 38 de decese s-au înregistrat în județele Arad și Hunedoara, singurele cu garnizoane majore, distribuție care sugerează că factorul relevant este prezența garnizoanelor.

Variabila însăși este eterogenă. În județul Argeș au fost arse, la ordin, copii ale unor materiale trimise la București (Vol. 12, L235–240), ale căror originale se puteau păstra la destinatari. La Sibiu, județul din provincie cu cei mai mulți morți după 22 decembrie, arhiva a ars odată cu clădirea, fără un ordin cunoscut (Vol. 13, L1106–1109), iar cazul nu a fost codificat. O reluare a testului ar trebui să distingă existența unui ordin de distrugere, natura documentelor și amploarea pierderii.

Rezultatul privind arhivele s-ar modifica dacă o codificare care distinge tipurile de distrugere ar indica o asociere cu numărul morților, menținută și între județele cu garnizoane majore.

### A.2 (Ipoteza II) Regula codificării C1–C4 și limitele comparației pe perechi

| Caz | `C1` comandă unică | `C2` civili neînarmați | `C3` evidența cadrelor | `C4` verificare reciprocă |
|---|---|---|---|---|
| **Brăila** (Partea VII) | **Nu.** Trei comandamente militare; lipsa conducerii unice (L188–192) | **Nu.** Arme distribuite pe baza buletinului de identitate, fără evidența primitorilor (L191) | **Nu.** Lucrătorii operativi, trimiși la domiciliu (L182). O notă a SRI afirmă, dimpotrivă, că ofițerii au predat armamentul la 23 decembrie și au rămas în sediu din 24 decembrie (Vol. 2, L8827–8843) | **Nu.** Unități deplasate fără anunțare, fără legături (L184, L189, L192) |
| **Galați** (Vol. 2) | **Parțial.** Comandament militar în sediul Securității (L17601–17604); conflict între comandantul garnizoanei și consiliul local, 24–29 decembrie (`ORD-2010, ep. 103`) | **Neconsemnat.** Nota privește numai armele Securității; barajele erau „alcătuite din militari şi civili”, fără precizări despre arme (`ORD-2010, ep. 103`) | **Da.** Prezenți zilnic, consemnați la domiciliu (L17606–17608) | **Parțial.** Informații verificate cu ofițeri ai armatei (L17610–17613); un ofițer ucis, de un autor nestabilit, în timpul focurilor trase din două unități vecine și un civil, la un baraj anunțat în prealabil (`ORD-2010, ep. 103`) |
| **Brașov** (Partea VII) | **Parțial.** Comandantul garnizoanei conducea și consiliul local (L299, L302); forțe fără organizare și legături (L322, L327) | **Nu.** 595 de civili înarmați de o unitate, peste 200 prin spargerea magaziilor (L309–310) | **Parțial.** Numai personalul prezent; circa 40 de absenți raportați, o parte reveniți din 23 decembrie (L297–298). O notă a SRI afirmă că întregul efectiv executa ordinele armatei (Vol. 12, L892–896) | **Nu.** Frecvențe și parole nestabilite, stații radio lăsate în vehicule (`ORD-2010, ep. 67`); fără legături stabile între subunități (L327) |
| **Prahova** (Vol. 7) | **Parțial.** Ordine transmise Securității și Miliției printr-un singur reprezentant al armatei (L1991–1995, L2140–2143); formațiuni trimise fără informare reciprocă (L2058–2060) și ordin contestat la Sinaia (L2115–2137) | **Neconsemnat; civili înarmați semnalați** (L2100–2107) | **Da.** Toate cadrele prezente la 23 decembrie, ora 8:00 (L1985–1989) | **Parțial.** Contact direct la Târgșor și Negoiești; la Hipodrom, foc de două ori asupra unor blindate proprii, fără ripostă (L2018–2095) |
| **Turda** (Partea VII) | **Parțial.** Pichete și pază comune, la cererea noilor autorități (L842); civilii ignoră opoziția ofițerilor (L844) | **Nu.** Armele Securității, distribuite pe baza buletinului de identitate (L844); muniție de război la șapte unități economice (Partea V, L288) | **Parțial.** 12 ofițeri, cu comandantul, sub protecția armatei (L843) | **Parțial.** Zvonuri cercetate și dovedite false (L845). Parchetele militare neagă îndeplinirea condiției: victime atribuite focului dintre militari, „pe fondul lipsei de cooperare” (`OFF-2019-I, p. 208`) |
| **Cluj-Napoca** (Partea V) | **Da.** Comandamentul Armatei a 4-a (L224–228, L242) | **Parțial.** Arme deținute de civili, colectate din 24 decembrie; muniție la întreprinderi (L279, L288–291). `OFF-2022, p. 246` neagă prezența civililor înarmați | **Parțial; da din 23 decembrie.** Plecați la domiciliu în 22 decembrie, reveniți și consemnați a doua zi (L348); potrivit altui pasaj, reținuți în sediu (L230) | **Parțial.** Informații verificate telefonic și prin patrule (L264–269, L278); recunoașterea între unități, nedescrisă |
| **Sibiu** (Partea VI) | **Nu.** Fără coordonare între unitățile din garnizoană (L132) | **Parțial.** Arme la întreprinderi, din 22 decembrie, ora 21:00 (L135–137); civili înarmați din sediul Ministerului de Interne (`OFF-2022, p. 66`) | **Nu.** Cadrele ies din sedii fără ca apărătorii să fie anunțați (L98–107) | **Nu.** Dispozitiv neavertizat asupra ieșirii cadrelor (L107); foc și asupra civililor care predau un reținut (L111). Înțelegerea prealabilă este afirmată de un fost cadru al Securității, ulterior șef al structurii locale a SRI (`OFF-2022, p. 66`) |

Regula de codificare este aceeași pentru toate orașele. „Da” cere ca sursa să descrie îndeplinirea condiției; „Parțial” indică o îndeplinire limitată, contrazisă de altă sursă sau atestată numai pentru unul dintre elementele condiției. Pentru C4, verificarea unor informații, fără descrierea recunoașterii dintre unități, este codificată „Parțial”. Episoadele din Prahova provin dintr-o singură notă a SRI, favorabilă fostei Securități, și nu au fost coroborate cu documente ale armatei.

Pentru două orașe, sursele se contrazic. În cazul Turdei, *Sinteza Parchetelor Militare* menționează, în plus, doi civili și doi militari uciși de focuri trase din dispozitive, fără să precizeze dacă sunt cuprinși în cele 13 persoane ucise pe care le consemnează la Turda (`OFF-2019-I, p. 208`). În cazul Brăilei, rechizitoriul susține că înaintea focului deschis la 23 decembrie, în jurul orei 19:50, nu se trăsese în oraș cu armament ușor (`OFF-2022, p. 246`), deși Raportul consemnează focuri asupra cazărmilor încă de la ora 17:00 (Partea VII, L166).

Timișoara nu a fost inclusă în comparație. Cazurile analizate de Romeo Bălan ([`Bălan 2011`](https://www.editura-memorialulrevolutiei1989.ro/wp-content/uploads/2016/05/Victimele-Revolutiei.pdf)) ar permite o codificare provizorie: `C1`, `C2` și `C4` neîndeplinite, `C3` îndeplinită parțial. Cu 19 decese în județ, aproape de media județelor cu garnizoane majore (19,28), rezultatul este compatibil cu ipoteza, dar nu constituie un test, deoarece se întemeiază pe o singură sursă și a fost stabilit după cunoașterea bilanțului.

**Limitele comparației pe perechi.** Cele trei perechi (A: Brăila și Galați; B: Brașov și Prahova; C: Cluj-Napoca și Turda; Anexa E.2) nu îndeplinesc cerințele unui *experiment natural*: orașele au fost alese după cunoașterea bilanțului, iar distribuirea armelor și organizarea comenzii au fost decise de persoane care reacționau la violență. Condiția C4 nu este, în plus, pe deplin independentă de rezultat: un incident între forțe proprii presupune o recunoaștere eșuată, iar disciplina focului se constată, în parte, din desfășurarea tragerilor. Codificarea ei este, de aceea, numai descriptivă. Declararea identității nu este suficientă pentru îndeplinirea condiției C4: identitatea trebuie să poată fi confirmată, printr-o parolă sau printr-o comandă comună (blocul Romarta, capitolul 10).

**Condițiile comparate și explicațiile concurente.** Verificarea reciprocă (C4) lipsește la Brăila și la Brașov și este îndeplinită parțial la Galați și în Prahova; la Turda (Partea VII, L845), ca și la Cluj-Napoca (Partea V, L264–269, L278), este consemnată numai verificarea unor informații; la Turda, lipsa cooperării este afirmată numai de parchetele militare, drept context al acelorași schimburi de focuri pe care ea ar trebui să le explice. Comanda unică (C1) este consemnată numai la Cluj-Napoca; la Galați și în Prahova este îndeplinită parțial, ca la Brașov și la Turda. Evidența cadrelor (C3) diferă clar numai în perechile A și B, iar înarmarea civililor (C2) poate fi comparată numai în perechea C.

Contrastul depinde și de tipul sursei. Notele SRI, sursa principală pentru Galați și Prahova, prezintă și în cazul Brăilei și al Brașovului cadrele Securității ca subordonate armatei (Vol. 2, L8827–8843; Vol. 12, L892–896); o comparație întemeiată numai pe asemenea note ar reduce diferențele privind C3.

Prima explicație concurentă constă în inversarea relației cauzale: violența ar fi dezorganizat comanda, și nu dezorganizarea comenzii ar fi amplificat violența. Ea este contrazisă la Brăila pentru evidența cadrelor (C3), deoarece plecarea lucrătorilor Securității precede tragerile, și la Sibiu pentru coordonarea dintre unități, deficitară înainte de 22 decembrie (Partea VI, L132). Potrivit Raportului, aici s-au tras focuri, în jurul orei 12:00, dinspre sediul Securității și din clădiri învecinate; la 12:10–12:15, 25–30 de bărbați ieșiți din sediile Ministerului de Interne au tras în aer și au început să escaladeze gardul școlii militare, iar apărătorii, neavertizați, au deschis focul (L96–100, L107). Un rechizitoriu din 1999 prezintă o versiune diferită: un colonel ar fi deschis focul „din proprie iniţiativă şi în mod cu totul nejustificat” asupra unor cadre refugiate în curtea unității (`OFF-2022, p. 17`). Dosarul a fost restituit, iar cercetarea s-a închis în 2010, prin prescripție (p. 17–18). Dacă acuzația este întemeiată, cazul atestă o decizie individuală, nu lipsa coordonării. Versiunea unei riposte la focul venit din sediul Ministerului de Interne este infirmată, potrivit parchetelor militare, de numărul redus al urmelor de gloanțe de pe clădirile școlii și de absența victimelor în interiorul lor (`OFF-2019-I, p. 129`). Dacă s-ar confirma înțelegerea prealabilă cu conducerea unității, afirmată de un fost cadru al Securității (`OFF-2022, p. 66`), deficiența ar fi constat în necomunicarea ei către dispozitiv. Episodul precedă alarmele televizate și distribuirea de arme către întreprinderi, din seara aceleiași zile (L135), dar nu și înarmarea unor civili din sediul Ministerului de Interne.

A doua explicație este structurală: diferențele ar proveni din prezența garnizoanelor. Cele patru județe codificate cu distribuire de arme către civili (Arad, după Partea VII, L123; Brașov; Brăila; Cluj, prin Turda) au în medie 33,50 de morți, față de 6,64 în celelalte (`p_rank = 0,0016`), dar toate au garnizoane majore. Între județele cu garnizoane majore, diferența își păstrează sensul (33,50 față de 15,21), fără să mai fie semnificativă (`p_rank = 0,0833`). Diferența ar rămâne nesemnificativă la includerea Timișului, unde mărturii publicate ulterior atestă înarmarea unor civili (`Bălan 2011, p. 93, 166`; `p_rank = 0,0567`), și ar deveni semnificativă la includerea Sibiului, cu o înarmare parțială (`p_rank = 0,0101`).

În plus, valoarea zero indică numai faptul că sursele nu consemnează o distribuire de arme. Raportul Senatului cuprinde secțiuni proprii pentru localități din 14 dintre cele 40 de județe, toate cu cel puțin patru morți; între acestea, diferența nu este semnificativă (33,50 față de 21,90; `p_rank = 0,2533`). Asocierea de la nivelul provinciei poate fi, în parte, efectul documentării mai bune a locurilor cu victime. Efectul independent al distribuirii armelor nu este demonstrat, iar celelalte trei condiții nu au fost testate statistic.

### A.3 (Ipotezele II și III) București: codificarea și localizarea deceselor

**Localizarea.** Ordonanța din 2010, infirmată la 15 aprilie 2011 și cunoscută dintr-o transcriere privată, grupează victimele pe zone. După excluderea Pieței Universității și a Jilavei, asociate represiunii din 21–22 decembrie, a Otopeniului, situat în Ilfov, și a patru decedați neidentificați, rămân 356 de decese localizate.

| Zona (`ORD-2010, ep. 3`) | Morți | Răniți prin împușcare | Alte bilanțuri |
|---|---:|---:|---|
| Comitetul Central și Piața Palatului | `97` | `338` | `73 / 254` (`OFF-2022, p. 125`) |
| Televiziunea | `83` | `287` | `78 / 267`, dintre morți 60 de civili (Partea IV, `L858–861`) |
| Sediul MApN, cu Ghencea și Moghioroș | `59` | `105` | `47 / 98` (*Sinteza*, p. 128) |
| Mărgeanului și Antiaeriană | `47` | `100` | — |
| Radiodifuziunea | `21` | `70` | — |
| Palatul Telefoanelor | `13` | `21` | — |
| Șoseaua Olteniței | `13` | `32` | — |
| Chitilei, Griviței, Laromet | `10` | `15` | — |
| Alte 21 de locuri | `13` | `30` | — |
| **Total localizat** | **`356`** | **`998`** | `409` morți în București (`OFF-2019`) |

*Total calculat aici. Bilanțurile din ultima coloană au alte perimetre sau intervale și nu se adună cu cele din ordonanță.*

Raportate la cei 409 morți ai Capitalei din rechizitoriul din 2019, cele 356 de decese reprezintă 87%; după eliminarea cazurilor vădit exterioare intervalului 22–27 decembrie, rămân circa 349, adică 85%. Acoperirea este numerică, nu nominală: cele două liste nu pot fi confruntate, iar cei șapte morți USLA de la minister nu figurează între victimele numărate în ordonanță, deși incidentul este descris (`ep. 53`).

**Autorii deceselor în ordonanța din 2015.** Codificarea celor 362 de decese din București de după 22 decembrie aparține studiului ([datele agregate](https://github.com/decembrie1989open/atlas-decembrie-1989/blob/main/date/decese_ordonanta_2015_agregat.csv)). Cele 18 decese atribuite focului între unități proprii includ unul din 2 ianuarie 1990; pentru toate, actul indică persoana, unitatea sau forța care a tras. Cu cei opt militari de la Televiziune, codificați separat, pe care actul îi arată uciși de o persoană în uniforma gărzilor patriotice, fără a o identifica, ponderea ar fi de 7,2%. Dacă se acceptă și cazurile în care actul indică numai direcția focului, contextul sau un temei juridic care presupune un autor cunoscut (eroarea de fapt), numărul deceselor atribuite focului propriu ajunge la 25 (6,9%), iar al celor atribuite focului asupra civililor, la 39 (10,8%). Dintre cele 293 de decese fără autor indicat, două sunt consemnate cu mențiunea unui trăgător neidentificat (`ORD-2015, p. 394, 647`), iar unele privesc victime ale celor șase incidente (p. 674, 700).

**Fiabilitatea codificării.** Un eșantion aleatoriu de 72 de decese a fost codificat a doua oară, fără acces la prima codificare, după un protocol fixat în prealabil. Cele două codificări coincid în 69 de cazuri (kappa Cohen 0,884; interval de 95% prin bootstrap: 0,733–1,000), peste pragul stabilit de 0,60. Focul între unități proprii apare de trei ori în prima codificare și de patru ori în a doua, iar focul asupra civililor, de șapte și de opt ori. Dintre cele 69 de cazuri de acord, 56 privesc decese fără autor indicat, categoria majoritară (58 din 72 în prima codificare); categoriile restrânse cuprind prea puține cazuri pentru calculul unui indicator propriu. Al doilea codificator a fost un model de limbaj, nu o persoană; rezultatul verifică aplicarea regulii, nu exactitatea ordonanței.

**Recitirea celor 362 de decese.** Din două dintre cele trei dezacorduri a rezultat că prima codificare nu folosise frazele care introduc listele de victime. Din acest motiv, toate cazurile au fost recitite după o regulă scrisă: autorul se consideră indicat numai dacă este arătat în textul cazului sau într-o frază introductivă care leagă direct focul unei forțe de victimele enumerate. Dintre cele 24 de fraze introductive, două îndeplinesc condiția. Din confruntare au rezultat 18 modificări ([motivele](https://github.com/decembrie1989open/atlas-decembrie-1989/blob/main/date/teste_v4/t3b_diferente.csv)). În 12 cazuri, prima codificare dedusese autorul din direcția focului, din context sau din temeiul juridic, iar decesul a fost reîncadrat între cele fără autor indicat. În alte două cazuri, victimei civile îi fusese atribuită calitatea militară a trăgătorului. Într-un caz, victima conducea autosanitara unei unități militare și fusese considerată civil. În ultimele trei cazuri, autorul rezulta din fraza introductivă. Ponderea focului între unități proprii scade astfel de la 6,9% la 5,0%, iar cea a focului asupra civililor, de la 9,9% la 9,7%. Recitirea privește numai Bucureștiul; cifrele pentru provincie și Ilfov păstrează prima codificare.

**Ponderea.** Șase incidente dintre unități proprii cu bilanț separat însumează cel puțin 74 de morți, între care și civili, adică 15,4% din cei 480 din București și Ilfov; fără Otopeni, 26 din 409, adică 6,4%. Lista nu este exhaustivă. Ordonanța din 2010, infirmată ulterior, permite localizarea a circa 85% dintre decesele Capitalei, grupate în jurul obiectivelor apărate (`ORD-2010, ep. 3`). Aceste obiective puteau fi și ținte, iar ordonanța reține că, în majoritatea cazurilor, cercetările nu au putut conduce la identificarea autorilor (ep. 154).

| Formațiunea | Data și ora | Bilanț | Legătura absentă |
|---|---|---|---|
| Parașutiștii din Buzău (`UM 01171`) | 22 decembrie, circa 23:45 | 4 morți, 7 răniți (6 în `OFF-2022, p. 196`) | Potrivit unui ofițer-elev, apărătorii primiseră telefonic ordinul de a trage asupra unei coloane de autocamioane; precizarea „de terorişti” aparține comisiei, iar unul dintre ofițerii indicați neagă că ar fi dat ordinul (Partea IV, L660–664, L669, L673) |
| Studenții Academiei Tehnice Militare | 23 decembrie, circa 01:00–01:15 | 5 morți, 8 răniți | Fără comandant unic, fără semnale de recunoaștere și fără parolă, „deoarece nu o primisem” (Partea IV, L676–680, L683) |
| Echipajele USLA | noaptea de 23 spre 24 decembrie | 7 morți | Frecvențe necunoscute; batalionul de tancuri vecin nu fusese informat (Partea IV, L693, L694–696, L758) |

### A.4 (Ipoteza IV) Textul comun: ponderile, izvoarele și direcția preluării

**SRI și Senat.** Dintre cele 1.201 cuvinte ale pasajelor comune Raportului și notelor SRI, 1.067 provin din Vol. 7 și apar în Partea VIII (L72–104). Un pasaj despre bruiajul de la Reșița apare și în Vol. 4, și în Partea VIII (L106).

**Marele Stat Major, CAAT și Senat.** Sinteza trimisă comisiei la 3 mai 1991 este reluată în Partea VIII, în 16 pasaje, cu indicarea dosarului numai pentru două episoade (L94, L98). Comisia adoptă totuși o formulare mai prudentă decât cea a textului-sursă, precizând că, în afara unor sonde meteorologice, ipotezele nu sunt susținute de probe materiale (L147).

**Adaptarea prozei locale.** La Craiova, 53 de cuvinte consecutive despre coloanele de muncitori sunt practic identice (Partea VII, L712–L713; `OFF-2019 L1606–L1614`), dar „fuga dictatorului” devine „fuga cuplului prezidențial”, iar precizarea orei 12:06 este omisă. Pasajul se păstrează neschimbat în 2022, fără trimitere (`OFF-2022, p. 62`).

**Modificarea cronologiei.** În capitolul despre orașe, reluat în proporție de 95,1%, debutul inducerii în eroare este mutat din jurul orei 18:30 în intervalul 17:00–18:00 (`OFF-2019 L1282–L1289`; `OFF-2022, p. 56`), fără indicarea probei pe care se întemeiază modificarea.

***Sinteza* 1990–1994 în rechizitoriul din 2019.** Extrasele, redate între ghilimele cu trimitere la dosarul nr. 53/J.I.3 al Comisiei, însumează 9.605 cuvinte. Ele privesc Sibiul (`OFF-2019-I, p. 129`, 113 cuvinte), Bucureștiul (p. 184–195, 3.618), orașele din provincie (p. 195–210, 4.644), un civil reținut la Brașov (p. 302–303, 617) și alte rețineri (p. 438–440, 613). Ultimele au 121 de cuvinte comune cu textul din 1992: același text al Parchetului este atestat în trei stadii. Cazul de la Brașov este reluat și în 2022, dar atribuit dosarului (`OFF-2022, p. 311–312`).

**Citarea Raportului în 2019.** Raportul Comisiei și concluziile membrilor ei sunt citate la p. 8, 51, 54, 79, 97, 128, 251–255, 269–270, 395 și 447, față de patru locuri în extras. Dintre cele 2.543 de cuvinte atribuite, 1.260 aparțin unor note ale Securității (p. 9–13), a căror proveniență este indicată numai prin mențiunea că ele se află în Raport.

**Ordonanța din 2010.** Ea reia aproape literal pasaje din *Sinteză* și nu constituie o evaluare nouă. Are cu fragmentele *Sintezei* publicate în presă (`ORD-2010, ep. 154`; *Sinteza*, p. 267, 299–301, 309, în *Tinerama*, 11–17 ianuarie 1995) secvențe identice de până la 24 de cuvinte, iar cu extrasele din 2019, 26 de pasaje comune (520 de cuvinte), dintre care 21 (434 de cuvinte) în episodul despre Brașov (`ORD-2010, ep. 67`). Nu are însă niciun pasaj comun de cel puțin 12 cuvinte cu Părțile V și VII ale Raportului Senatului și nu constituie intermediarul prin care proza locală a fost preluată în rechizitorii. Cu Partea I are patru pasaje comune (88 de cuvinte), cu Partea IV, cinci (84), iar cu *Opiniile separate*, șapte (153). Între primele se află finalul caracterizării regimului (`ORD-2010, ep. 1`); rechizitoriul urmează totuși varianta Raportului: „stări prerevoluţionare, explozive” (`OFF-2019-I, p. 7`), nu „situaţii deosebite”.

**Ponderile complete.** Raportată la întregul text, ponderea pasajelor comune cu Raportul Senatului este redusă: 3,6% din volumul din 2019 (5.836 din 160.443 de cuvinte), din care proza neatribuită reprezintă 0,8%, și 1,2% din cel din 2022 (2.536 din 209.726). În sens invers, 2,0% din Raportul Senatului (6.381 din 317.719 cuvinte) se regăsește în rechizitoriul din 2019 și 0,8% în cel din 2022, iar partea lui comună cu notele SRI este de 0,4%. Distribuția este însă inegală. În capitolele I–VII din 2019, care se încheie cu seara zilei de 22 decembrie, textul comun reprezintă 10,3%, iar în restul actului, 1,3%. Proza neatribuită se află în întregime în prima parte; în a doua, textul comun este format din citate atribuite, documente și pasaje din sintezele Parchetului. Pentru extrasul anonimizat, ponderea totală și cea din capitolele I–VII sunt apropiate (3,7% și 10,8%), iar cea din restul actului este mai mică (0,3%, față de 1,3%). În 2022, capitolele I–VII cuprind 76,5% din textul comun cu Raportul (`date/pozitii_text_comun_2019_integral.csv`, `date/pozitii_text_comun.csv`).

**Părțile V și VII ale Raportului.** Pentru provincie, 37 dintre cele 66 de fragmente de proză neatribuită se regăsesc în Părțile V și VII ale Raportului. Cele două părți ar putea fi considerate o verificare independentă a evenimentelor locale, dar pentru fragmentele respective ele nu au această valoare.

**Ordinea orașelor.** Ordinea în care sunt prezentate orașele constituie un al doilea indiciu. Ambele documente le grupează, în general, după inițială, cu aceleași patru abateri de la ordinea alfabetică: Buzău înainte de Brașov, Constanța înainte de Caransebeș, Lugoj înainte de Hunedoara și Turda înainte de Târgu-Mureș și Târgoviște (`OFF-2019-I, p. 109–134`; `OFF-2019 L1290–1914`; `OFF-1994` Partea VII, secțiunile 7.1–7.13). Dacă, în aceste patru grupuri, ordinea ar fi fost aleatorie, probabilitatea coincidenței ar fi de 1 / (3! × 3! × 2! × 3!) = 1/432 (0,0023). Grupurile au fost însă alese după observarea abaterilor; calculul este orientativ și completează argumentul pasajelor comune, fără a-l putea înlocui.

**Direcția preluării.** Textul comun admite două explicații: rechizitoriul a preluat Raportul sau ambele au folosit un text anterior. A doua are un temei documentar. Raportul Senatului trimite de 15 ori la „Sinteza procuraturii” (de exemplu, Partea VII, L19). Rechizitoriul din 2019 redă, la rândul lui, 9.605 cuvinte din „Sinteza aspectelor rezultate din anchetele efectuate de parchetele militare în perioada 1990–1994” și afirmă despre Comisia Senatorială că „a folosit-o la elaborarea propriului raport” (`OFF-2019-I, p. 184–210`), ceea ce confirmă observația lui Roland O. Thomasson (2020) despre reproducerea unor secțiuni întinse din *Sinteză*. Extrasele, enumerate mai sus, permit trei verificări.

Prima privește textul. Extrasele au în comun cu Raportul 215 cuvinte: bilanțul de la Alba Iulia, pentru care acesta trimite la *Sinteză* (Partea VII, L19), și cazurile de persoane reținute din *Opiniile separate* (L903–911). Pentru ele, izvorul comun este dovedit. În rest, secțiunea despre orașe, de 4.644 de cuvinte, nu are niciun pasaj comun cu Partea VII, pe când capitolul corespunzător al rechizitoriului are în comun cu Raportul 782 de cuvinte. A doua privește trimiterile: dintre cele 66 de fragmente de proză neatribuită, unul singur provine dintr-un paragraf al Raportului care citează *Sinteza*, cel despre injuriile adresate militarilor la Lugoj (Partea VII, L758; `OFF-2019-I, p. 122`). A treia privește ordinea orașelor: *Sinteza* le grupează pe parchete militare, începând cu Brașov, Craiova și Timișoara, nu în ordinea comună Raportului și rechizitoriilor. Din statistica suspecților rezultă, în plus, că Parchetul dispunea de o evidență proprie: numai rechizitoriile îi menționează pe cei 20 de militari MApN omiși de *Opiniile separate* (`OFF-2022, p. 248`).

Un text mai vechi al Parchetului, din 1992, este accesibil integral. „Sinteza principalelor constatări efectuate din analiza actelor și lucrărilor de urmărire penală […]”, publicată în facsimil de *Luju*, are 51 de pagini și o dată olografă, 9 decembrie 1992, cu anul corectat, dar compatibilă cu conținutul. Exemplarul nu are antet; atribuirea rezultă din conținut. Acest text nu trebuie confundat cu *Sinteza* pentru perioada 1990–1994. Cu aceleași praguri și după unificarea grafiei î/â, 1.819 dintre cele 12.826 de cuvinte ale textului (14,2%) se regăsesc în Raportul Senatului, exclusiv în *Opiniile separate* și în Partea VIII ([pozițiile pasajelor comune](https://github.com/decembrie1989open/atlas-decembrie-1989/blob/main/date/pozitii_text_comun_sinteza1992.csv)). O neconcordanță a Raportului permite urmărirea preluării: *Opiniile separate* indică 1.425 de suspecți, dar îi repartizează în 1.146 și 727, valori a căror sumă este 1.873, adică totalul din textul din 1992 ([`SINT-1992, p. 25`](https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf#page=25)). Totalul și valorile pe orașe au fost, prin urmare, actualizate (la Brașov, de la 84 la 139), iar repartizarea între reședințele de județ și restul teritoriului a rămas neschimbată. Pentru aceste pasaje, proza Parchetului este atestată înaintea Raportului. *Opiniile separate* citează însă „Raportul Procuraturii” până la pagina 255 (L911); sursa lor directă a fost, probabil, o versiune mai amplă decât cea de 51 de pagini.

Concluzia diferă după tipul pasajului. Pentru statistici, pentru cazurile de persoane reținute și pentru bilanțul de la Alba Iulia, izvorul este materialul Parchetului însuși, iar Raportul Senatului nu constituie un control extern al acuzării. Pentru seria orașelor și pentru proza locală, preluarea din Raport rămâne explicația mai economică, întrucât *Sinteza* are altă ordine a orașelor, iar un singur fragment de proză neatribuită provine dintr-un paragraf care o citează. Absența acestor pasaje din textul din 1992 și din extrasele *Sintezei* nu este concludentă: extrasele privesc aproape numai perioada de după 22 decembrie, iar rechizitoriul precizează că a ales „doar anumite pasaje, mai relevante” (`OFF-2019-I, p. 211`). Sunt dovedite numai textul comun și originea lui unică; direcția preluării rămâne, în acest caz, o inferență.

**Rechizitoriul din 2022 și *Sinteza*.** Cele patru fragmente de proză neatribuită care lipsesc din 2022 aparțineau capitolului despre context, reluat numai în proporție de 1,9%. Capitolul despre orașele din provincie este reluat în proporție de 95,1%, iar cel despre inducerea în eroare, de 59,0%. Este reluată și secțiunea *Sintezei* despre orașe, redată în 2019 între ghilimele: 3.528 din cele 4.644 de cuvinte reapar în 2022, aproape toate fără trimitere la *Sinteză* (p. 229–232, p. 242–247), menționată aici numai general, ca probă administrată (p. 247–248). Aceeași instituție își reia propriul text; repetarea lui nu constituie o confirmare nouă. Unele fraze sunt însă rescrise, fără semnalare, în sensul acuzării: la Brașov, „la Radio şi TVR se susţinea” (`OFF-2019-I, p. 196`) devine „la TVR inculpații Iliescu și Voiculescu susţineau” (`OFF-2022, p. 229`), iar la Cluj, „una din explicaţiile posibile” (`OFF-2019-I, p. 208`) devine „explicaţia” (`OFF-2022, p. 246`). Asemenea pasaje nu mai pot fi citate drept constatări ale *Sintezei*. *Sinteza*, exclusă în 2020 odată cu rapoartele Comisiei Senatoriale (`OFF-2022, p. 335–336`), a fost readministrată în 2022 (p. 316–317), dar Înalta Curte o enumeră printre probele înlăturate din noul act (`ÎCCJ-2024, p. 86`); statutul ei probator rămâne neclar.

**Raportul și sursele lui.** Partea VIII reproduce note ale SRI „fără a comenta”, cu indicarea dosarului (L70–L76), astfel încât fostele securități județene apar ca ținte ale dezinformării potrivit unor note întocmite de instituția succesoare. Despre semnalele radar, ea reia o sinteză a Marelui Stat Major și a CAAT din 1991, acesta din urmă fiind comandamentul ale cărui trageri sunt în discuție.

**Reproducerea.** Măsurătorile pot fi reproduse cu `scripturi/analyze_pillar2_pillar3.py`, iar controalele din capitolele 12–14, cu `scripturi/controale_text.py`. Volumul integral din 2019, rechizitoriul din 2022 și textele complementare nu sunt redistribuite, deoarece conțin date personale sau sunt accesibile numai prin publicații ale altor autori. În absența copiilor locale, primul script recalculează numai totalurile pe categorii și ponderile din fișierele publicate în `date/`.

### A.5 (Ipoteza V) Explicația procedurală a concentrării asupra inculpaților

Concentrarea ar putea exprima o apreciere istorică a responsabilităților sau o constrângere a procedurii. Cele două explicații se disting prin tratamentul persoanelor care nu mai puteau fi judecate. Rechizitoriul din 2019 reține fapte de după 22 decembrie în sarcina a 9 decidenți, dintre care 6 erau decedați la data întocmirii lui; trimiterea în judecată a rămas posibilă numai pentru Ion Iliescu, Gelu Voican Voiculescu și generalul Iosif Rus. Pentru Tudor Postelnicu și generalul Iulian Vlad, deja judecați, a operat autoritatea de lucru judecat. Obiectul actului din 2022 se limitează astfel la faptele imputate celor trei (`OFF-2022, p. 22, 341`). Textul este compatibil cu această explicație: între 2019 și 2022, mențiunile lui Gelu Voican Voiculescu cresc de la 62 la 113, iar ale generalului Rus, de la 61 la 106, în timp ce ale generalilor Militaru și Stănculescu, decedați, scad de la 178 la 125 și de la 161 la 126. Durata anchetelor, descrisă în Anexa E.10, a restrâns cercul persoanelor care mai puteau răspunde penal.

Delimitarea temporală a acuzării acționează în același sens. Ponderea mențiunilor generalului Milea, mort la 22 decembrie, scade de la 17,5% în Raport la 4,9% în 2019 și la 3,2% în 2022, în timp ce aceea a generalului Militaru, activ după această dată, trece de la 4,7% la 12,6% și 9,9%. Generalul Gușă, șef al Marelui Stat Major și al doilea actor ca frecvență în Raportul Senatului, nu figurează nici în dispozitivul din 2019, nici printre persoanele față de care textul din 2022 menționează soluții de clasare (p. 21). Ancheta parlamentară avea ca obiect funcționarea comenzii, iar actul de acuzare privește persoanele a căror răspundere poate fi angajată.

Concentrarea reflectă, cel puțin în parte, condițiile răspunderii penale și nu poate fi interpretată ca o ierarhie istorică a responsabilităților. Raportul Tismăneanu nu permite o corecție, deoarece nu menționează 16 dintre cei 26 de actori, absență în parte previzibilă, dat fiind mandatul comisiei.

### A.6 (Ipoteza VI) Atestările termenului „terorist” și versiunile teleconferinței

| Data | Contextul | Sursa și statutul ei |
|---|---|---|
| `30 august 1989` | Plan de difuzare a informațiilor despre inamic, folosit într-o aplicație tactică: „subunităţi de cercetare-diversiune şi terorişti” | `OFF-2022, p. 258`; rezumatul procurorului |
| `5 decembrie 1989` | Radiogramă a Securității județului Tulcea, înaintea vizitei în Iran: nu au fost identificate persoane „care se pot deda la acţiuni de atentat, teroriste, protestatare sau de altă natură” | `SRI Vol. 3`, p. 385, f. 352; copie de epocă |
| `5 decembrie 1989` | Notă despre cetățenii străini aflați la studii în România: „simpatizanţi ai unor orientări extremiste sau a unor grupări terorist-diversioniste” | `SRI Vol. 9`, p. 147, f. 123; document original din dosarul Departamentului Securității Statului, ziua completată de mână, emitent neindicat pe paginile consultate |
| `16 decembrie 1989` | Raport al Securității județului Tulcea: pregătire contrainformativă „pe linia prevenirii actelor teroriste”, cu 73 de persoane, la aeroportul din Tulcea | `SRI Vol. 3`, p. 380, f. 347; document original |
| `17 decembrie, 15:15` | Marele Stat Major cere pregătirea truselor din „completele de luptă antiteroristă” | Partea III, L121; relatare |
| `17 decembrie, seara` | La Inspectoratul Județean al Ministerului de Interne (IJMI) Dâmbovița, instrucțiuni pentru cazul unui atac „diversionist-terorist” | `SRI Vol. 12`, p. 50, f. 45; notă retrospectivă, întocmită după 22 decembrie; termenul poate aparține redactării |
| `18 decembrie, 06:15` | Raportul generalului Ștefan Gușă către ministrul apărării; concluzie formulată impersonal în aceeași consemnare: „elemente străine, specializate în acțiuni de diversiune și terorism” | `Opinii separate`, L533; relatare |
| `18–19 decembrie` | Ordin atribuit generalului Mihai Chițac: „pentru a nu se permite formarea grupurilor de teroriști” | Sentința Curții Supreme de Justiție nr. 9/1999, L535–L542; citare din jurnalul Diviziei 18 Mecanizate, dată dedusă din ordinea filelor |
| `19 decembrie, 12:00–13:00` | Generalul Ilie Ceaușescu, către cadrele de la Timișoara: „elemente teroriste” | `Opinii separate`, L605; relatare |

Documentele din 5 și 16 decembrie au fost verificate pe imaginile scanate. Lista nu este exhaustivă, deoarece textul volumelor SRI provine din recunoașterea optică a caracterelor și conține erori. Nota de la Dâmbovița face parte dintr-o cronologie în care Departamentul Securității Statului este numit „fostul”, de unde rezultă că a fost redactată după 22 decembrie.

Dintre cele nouă atestări din tabel, numai cele din 18 și 19 decembrie aplică termenul evenimentelor de la Timișoara; celelalte aparțin vocabularului curent al armatei și al Securității. Trei provin din documente din 5 și 16 decembrie 1989: două ale Securității județului Tulcea și unul din dosarul Departamentului Securității Statului, fără emitent indicat pe paginile consultate; restul sunt cunoscute numai prin relatări sau note ulterioare, iar datarea lor depinde de confruntarea cu originalele.

În stenograma publicată a ședinței Comitetului Politic Executiv (CPEx) din 17 decembrie, Nicolae Ceaușescu se referă la „elemente declasate” și „huligani” (L17, L78–L79, L96), iar rădăcina „teror-” lipsește din textul disponibil, care nu este complet: Raportul Senatului citează din aceeași stenogramă un pasaj absent din acesta (Partea I, L322). Ea lipsește și din teleconferințele din 17 și 21 decembrie, a doua ținută după cuvântarea televizată din 20 decembrie (`PRM-1989-teleconferinta-17dec`; `STEN-1989`). Comparația indică prezența termenului în comunicarea internă a armatei și a Securității înaintea discursului politic, fără a dovedi că acesta din urmă l-a preluat din această sursă.

**Alte relatări despre teleconferință.** Explicația potrivit căreia dosarul cuprinde alt text nu poate fi exclusă: potrivit *Opiniilor separate*, Ceaușescu a „condamnat oraşul Timişoara la exil” (L660), iar potrivit fostului prim-secretar de la Cluj a cerut să se tragă „la picioare” (Partea V, L159), afirmații absente din textul publicat, deși a doua se regăsește în ședința din 17 decembrie (`PRM-1989-cpex-17dec, L93, L138`). Niciuna dintre relatări nu menționează însă termenul „terorist”.

**Prima folosire a termenului.** Rechizitoriul din 2019 adăuga că termenul fusese folosit pentru prima dată în seara de 20 decembrie, la televiziune (L261–263), deși același text îl atribuia și teleconferinței anterioare (L545–549). În alt loc, el se referă numai la prima folosire publică (L4462–4464), formă pe care atestările anterioare, toate interne, nu o contrazic. Afirmația nu mai apare în 2022, când acuzarea însăși citează un plan din 30 august 1989, folosit într-o aplicație tactică, potrivit căruia „subunităţi de cercetare-diversiune şi terorişti au avariat instalaţiile Combinatului Petrochimic Năvodari” (`OFF-2022, p. 258`). La 18 decembrie, ora 06:15, generalul Ștefan Gușă raporta ministrului apărării situația de la Timișoara; potrivit *Opiniilor separate*, în urma unei analize a evenimentelor se ajunsese la concluzia că în oraș ar acționa „elemente străine, specializate în acțiuni de diversiune și terorism” (`Opinii separate`, L533), iar la 19 decembrie, între 12:00 și 13:00, generalul Ilie Ceaușescu se referea, în fața cadrelor de la Timișoara, la „elemente teroriste” (`Opinii separate`, L605), cu cel puțin 30 de ore înaintea cuvântării televizate.

### A.7 (Ipoteza VII) Neconcordanțele numerice ale bilanțurilor oficiale

| Document | Cifrele declarate | Neconcordanța constatată |
|---|---|---|
| **Stenograma de la Târgoviște (`25 dec. 1989`)** | `64.000` / `>60.000` de victime | Cifre diferite în aceeași zi: în sală `64.000` (`L135`), la TVR `>60.000` (`L343`) |
| **Senat Partea IV (`1994`, `L657`)** | `107 + 997 = 1.104` morți; `312 + 3.040 = 3.352` răniți | Totalul național al întregii perioade, prezentat în capitolul despre București și introdus prin „După 22 decembrie 1989”; *Opiniile separate* (`L1565`) îl împart în `162` până la această dată și `942` după ea |
| **Senat Partea IV (`1994`, `L781`, `L860`)** | Otopeni `49` de morți; Televiziune `267` de răniți | Enumerările însumează `51`, respectiv `61 + 213 = 274` |
| **Senat Partea IV (`1994`, `L511`)** | București, noaptea de 21 spre 22 decembrie: `43` de morți | Enumerarea însumează `27 + 6 = 33`; neconcordanță identificată de program |
| **Senat Partea V (`1994`, `L396–397`)** | Cluj-Napoca: `55` de răniți | Suma pe zone este `54`; cifra de `26` de morți este corectă; neconcordanță identificată de program |
| **Senat Partea VII (`1994`, `L866`)** | Turda: `34` de victime, `13` morți și `31` de răniți | Partea V indică `21` de răniți (`L399`), valoare compatibilă cu totalul |
| **Senat Partea VIII (`1994`, `L124`)** | Benzile de altitudine raportate de CAAT | Însumează `142%` |
| **Opinii separate (`1994`, `L902, L927`)** | `1.425` de suspecți; `127` răniți în București | Repartiția teritorială însumează `1.146 + 727 = 1.873`; cea pe apartenență, `1.405`, omite cei `20` de militari MApN; răniții sunt `1.275` |
| **Opinii separate (`1994`, `L763`)** | `978` de persoane reținute în Banat | După locul reținerii, `944 + 23 + 1 = 968`; neconcordanță identificată de program |
| **Parchetul militar, scrisoare către asociația reclamantă, citată de CEDO (`5 iun. 2008`)** | `>1.200` de morți, `>5.000` de răniți | Cu circa `200` de morți și `2.000` de răniți mai mult decât rechizitoriul din `2019` (*Asociația „21 Decembrie 1989”*, `§13`) |
| **Rechizitoriu (`2019`, `L2553–3877`)** | `1.006` morți, `2.988` de răniți | `890` de răniți până la 22 decembrie, cifră care în același act (`L827–828`) și în `2022` este a reținuților, în locul celor `831` (`2.988 − 2.157`); consecințe diferite în același act, pentru perioada de după 22 decembrie: `853 / 2.157` (`L2552–2555`), `862 / 2.150` (`L4639`; `862` și la `L3267`), `853 / 2.150` (`L3606`), `814 / 2.135` (`L3877`) |
| **Rechizitoriu (`2022`, `p. 44, 123, 250, 322–323`)** | `153 + 857 = 1.010` morți; `831 + 2.382 = 3.213` răniți (sume calculate aici) | Fără erori de adunare; `890` de reținuți în toată țara (`p. 44, 250`), dar `1.245` numai la București (`p. 11, 40`); perioada `12:06–16:00` din `22 dec.` nu este acoperită de niciunul dintre cele două bilanțuri parțiale |

În cazul celor 1.425 de suspecți, repartiția completă din rechizitorii cuprinde 253 de persoane din Ministerul de Interne, 547 din Securitate, 20 din MApN și 605 civili (`OFF-2019 L4352–4357`; `OFF-2022, p. 248`). *Opiniile separate* afirmă că cei 253 „aparţineau armatei” (L902), astfel încât aceeași cifră are două atribuiri instituționale incompatibile, divergență pe care textul din 2022 nu o semnalează. Sinteza din 1992 folosește aceeași structură pentru soluțiile de neurmărire penală și începe tot cu Ministerul de Interne (174 de persoane, față de 398 din Securitate și 73 de civili, în total 645; [`SINT-1992, p. 25`](https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf#page=25)), ceea ce face mai probabilă o eroare de transcriere în *Opiniile separate*.

Repartiția teritorială de 1.146 și 727 provine dintr-o evidență anterioară a Parchetului, în care totalul era de 1.873 de suspecți, dintre care 1.024 de militari și 849 de civili ([`SINT-1992, p. 25`](https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf#page=25)). *Opiniile separate* au preluat totalul mai nou fără să actualizeze și această repartiție. Motivul reducerii de la 1.873 la 1.425 nu este precizat în textele consultate.

### A.8 (Ipoteza IX) Debutul focului terestru în 14 orașe

| Oraș | Debutul focului terestru | Distanță Buc. | După apus (`16:45`) | După TVR (`20:30`) | Contextul consemnat |
|---|---|---:|:---:|:---:|---|
| **Sibiu** | `22 dec., circa 12:00` | `215 km` | **NU** (zi) | Nu | Foc din sediul Securității și din clădiri vecine asupra mulțimii; între morți, un elev militar (Partea VI, L49, L96–97). La `12:10–12:15`, confruntarea dintre cadrele IJMI și `UM 01512` (L98–100) |
| **București** | `22 dec. 18:30` | `0 km` | **DA** | Nu | Piața Palatului (`OFF-2019 L2865`); `18:30–19:00` în `OFF-2022, p. 124`; circa `18:50` în `ORD-2010, ep. 18` |
| **Timișoara** | `22 dec., după 19:00` | `409 km` | **DA** | Nu | *„Odată cu lăsarea întunericului”* (Partea III, L351); „După orele 19,00”, în Piața Operei, potrivit ofițerului care asigura comanda diviziei (`Bălan 2011, p. 89`) |
| **Hunedoara** | `22 dec. 20:40` | `293 km` | **DA** | În același interval | Ținte aeriene și, concomitent, atacuri asupra cazărmilor „cu foc real sau simulate” (Partea VII, L771–772); ora `18:00` (L781) nu este însoțită de o dată și, după succesiunea relatării, privește ziua de `23 decembrie` |
| **Buzău** | nedatat | `98 km` | — | — | Surse divergente: „în seara” de `22 dec.` (`OFF-2019 L1408`) sau `23 dec.`, circa `12:00` (Partea VII, L205) |
| **Reșița / Arad** | `22 dec. 22:00 / 23:00` | `343 / 421 km` | **DA** | **DA** | **Reșița:** foc asupra unităților militare (Partea VII, L808); **Arad `23:00`:** primul cartuș, tras de un căpitan ca avertisment, potrivit comandantului garnizoanei, care declară că a aprobat tragerea; alți martori menționează focuri anterioare din clădiri vecine (L96) |
| **Constanța / Târgoviște** | `noaptea 22/23 / 00:15` | `203 / 75 km` | **DA** | Constanța: neconsemnat; Târgoviște: **DA** | **Constanța:** tir naval și antiaerian, foc între unități proprii la Eforie Sud, fără oră (Partea VII, L657–679); **Târgoviște:** `UM 01417` (L904), versiune contrazisă de comisia internă a unității (`OFF-2022, p. 292`); în dimineața aceleiași zile, militarii au început să tragă odată cu tunurile antiaeriene, potrivit unui comandant de batalion audiat în 2019 (`OFF-2019-I, p. 225`) |
| **Turda / Brașov** | `23 dec. 02:00 / 02:30` | `299 / 141 km` | **DA** | **DA** | **Turda:** foc asupra `UM 01291` (Partea VII, L847); *Sinteza Parchetelor Militare* atribuie decesele focului dintre militari, fără să menționeze o expertiză (`OFF-2019-I, p. 208`); **Brașov `02:30`:** foc asupra unei Dacii 1300 albe, tras de un militar de la `UM 01181` (L316) |
| **Craiova / Brăila / Caransebeș** | `23 dec., cel târziu 05:30 / 17:00 / noaptea 24/25 dec.` | `183 / 173 / 324 km` | **DA** | **DA** | **Craiova:** foc „real sau simulat” asupra unităților (Partea VII, L730); 15 dintre cei 24 de morți prin împușcare sunt înregistrați între `03:00` și `06:00`, fără dată (`OFF-2019-I, p. 203`); **Brăila:** la `22,5` ore după București și la circa o jumătate de oră după apus (L166); `OFF-2022, p. 246` indică `19:50`; **Caransebeș:** a treia noapte (L703) |

Distanțele sunt în linie dreaptă. Ora apusului, 16:45, este convențională: valoarea calculată variază între circa 16:29 la Brăila și 16:54 la Timișoara, fără ca vreo încadrare să se modifice. Mesaje alarmante fuseseră difuzate și înaintea valului de alarme TVR, precum cel de la 13:45 despre Sibiu (`OFF-2019 L3391–3395`).

Diferențele de datare dintre actele din 2010 și 2022 privesc mai ales două orașe. La Brăila, acuzarea afirmă că până la focul involuntar de la 19:50 nu se folosise armament ușor, ci numai antiaerian (`OFF-2022, p. 246`); ordonanța din 2010 plasează incidentul între 19:30 și 19:40 (`ORD-2010, ep. 102`). La Brașov, acuzarea situează începutul după miezul nopții și îl atribuie unui civil înarmat (p. 229–230), ordonanța indică ora 2:40 (ep. 67), iar comandantul garnizoanei declara că auzise primele focuri în jurul orei 24:00 (`OFF-2022, p. 232`).

**Decalajul.** Debutul de la Brăila este plasat de Raportul Senatului la ora 17:00, iar de rechizitoriul din 2022, la 19:50 (`OFF-2022, p. 246`); la Caransebeș, focul începe în a treia noapte. Focul de la Sibiu coincide aproximativ cu plecarea lui Nicolae Ceaușescu (12:06). La Sibiu, București și Timișoara, el precedă valul de alarme TVR din jurul orelor 20:30–21:00; dintre acestea, numai la Sibiu precedă și primele știri false, datate de rechizitoriul din 2022 de la ora 15:30 (`OFF-2022, p. 280`).

**Întunericul și Televiziunea.** Motivele pentru care predominanța debuturilor nocturne nu are o interpretare unică sunt expuse în capitolul 17. Față de alarmele difuzate în jurul orelor 20:30–21:00 (Partea IV, L903–918), opt dintre cele 13 debuturi sunt ulterioare, cel de la Hunedoara (20:40) se situează în același interval, iar trei sunt anterioare; la Constanța, ora nu este consemnată. Din debuturile anterioare rezultă numai că aceste alarme nu au fost o condiție necesară a declanșării; pentru București și Timișoara, rolul știrilor difuzate în cursul după-amiezii rămâne nedeterminat.

### A.9 (Ipoteza X) Termenii raportului și codificarea deceselor de la Timișoara

**Termenii raportului.** Motivele pentru care termenii raportului nu sunt pe deplin comparabili sunt expuse în capitolul 18. La acestea se adaugă o modificare a sferei de referință: în 2019, cifra de aproximativ 12,6 milioane de cartușe privea „forţele armate ale României” (`OFF-2019 L2535–2541`), iar în 2022, forțele MApN (`OFF-2022, p. 123`), fără ca schimbarea să fie explicată. O mie de cartușe trase țintit de atacatori ar reprezenta mai puțin de 0,01% din consumul național, deși ar putea fi cauza unui număr mare de decese.

**Analiza individuală a deceselor de la Timișoara.** O analiză individuală indică numărul deceselor care revin focului propriu și numărul celor rămase fără autor. Pentru Timișoara, ea a fost publicată de procurorul militar Romeo Bălan, care a instrumentat asemenea cauze, într-o lucrare de autor, nu într-un act al Parchetului ([`Bălan 2011`](https://www.editura-memorialulrevolutiei1989.ro/wp-content/uploads/2016/05/Victimele-Revolutiei.pdf)); dosarele citate nu au putut fi consultate. Codificarea celor 22 de cazuri descrise indică șapte civili uciși de focul militarilor, trei militari uciși de focul propriilor forțe și nouă decese cu autor neidentificat ([datele](https://github.com/decembrie1989open/atlas-decembrie-1989/blob/main/date/decese_timisoara_post22.csv)). Niciun caz nu documentează un atac dovedit al unor forțe organizate.

Cele 22 de cazuri includ o sinucidere, un accident și cazul unui civil înarmat care a deschis focul asupra colegilor și a militarilor și a fost împușcat, reținându-se legitima apărare (`Bălan 2011, p. 154–155`). În variantele rezonabile de încadrare, focului propriilor forțe îi revin între două și cinci decese, iar focului asupra civililor, între cinci și opt. Dintre cele nouă decese cu autor neidentificat, unul privește o santinelă de la Centrala telefonică, ucisă după ce somase și trăsese; Bălan consideră cert numai că focul a venit din imobilele din spatele clădirii (p. 156–157). Bălan consemnează 20 de morți, fără sinucidere și accident, în timp ce setul de date pe județe indică 19 pentru întregul județ Timiș; diferența nu a putut fi explicată.

---

## Anexa B — Abrevieri și notații

| Abreviere / Notație | Semnificație |
|---|---|
| **Almaz-2** | Sistem sovietic automatizat de interfață între radarele de sol, aviația de vânătoare și rachetele CAAT, invocat în ambele rechizitorii ca mijloc posibil de generare a țintelor false (Anexa E.5). |
| **AMAE** | Arhiva Ministerului Afacerilor Externe al României. |
| **ANIC** | Arhivele Naționale Istorice Centrale (București). |
| **C1–C4** | Cele patru condiții locale ale Ipotezei II: `C1` comandă militară unică; `C2` civili neînarmați; `C3` evidența și prezența cadrelor Securității; `C4` verificare reciprocă între unități, adică recunoașterea forțelor proprii și controlul alarmelor înaintea focului, comunicate întregului dispozitiv, și disciplină de foc. |
| **CAAT** | Comandamentul Apărării Antiaeriene a Teritoriului (structura MApN responsabilă de radiolocație și de rachetele antiaeriene). |
| **CC al PCR** | Comitetul Central al Partidului Comunist Român. |
| **CEDO** | Curtea Europeană a Drepturilor Omului (Strasbourg); șase hotărâri analizate, din 2009–2016. |
| **CFSN** | Consiliul Frontului Salvării Naționale, organul provizoriu al puterii constituit la 22 decembrie 1989. |
| **CPEx** | Comitetul Politic Executiv al CC al PCR. |
| **CSM / IER** | Consiliul Superior al Magistraturii și Institutul European din România, sub egida cărora au fost traduse unele hotărâri CEDO. |
| **CWIHP** | *Cold War International History Project* (Woodrow Wilson International Center for Scholars, Washington). |
| **DSS** | Departamentul Securității Statului, denumit în text Securitatea. |
| **Faza 1 / Faza 2** | Faza 1: de la 16 decembrie până la plecarea lui Nicolae Ceaușescu, la 22 decembrie 1989, ora 12:06; Faza 2: de atunci până la 27 decembrie. În tabele, `16–21` și `22–27 decembrie`. |
| **FCDO** | *Foreign, Commonwealth & Development Office*, ministerul de externe al Marii Britanii. |
| **FDR / FSN** | Frontul Democratic Român (Timișoara) și Frontul Salvării Naționale, constituite în decembrie 1989. |
| **GRU** | Direcția Principală de Informații a Statului-Major General sovietic, serviciul de informații militare. |
| **HIP-NNN** | Codul fișei de ipoteză din directorul `ipoteze/`. |
| **HUDOC** | Baza de date publică a jurisprudenței CEDO. |
| **IJMI** | Inspectoratul Județean al Ministerului de Interne (reunea Securitatea județeană și Miliția județeană). |
| **KGB** | Comitetul Securității Statului al URSS. |
| **LLM** | *Large Language Model*, model mare de limbaj, denumit în text model de limbaj. |
| **MAE / MI** | Ministerul Afacerilor Externe și Ministerul de Interne. |
| **MApN** | Ministerul Apărării Naționale. |
| **NSAEBB** | *National Security Archive Electronic Briefing Book* (Washington). |
| **OCR** | *Optical Character Recognition*, recunoașterea optică a caracterelor în documentele scanate. |
| **OFF-1994 / OFF-2019 / OFF-2022** | Raportul Comisiei Senatoriale (`1994`) și cele două rechizitorii din dosarul nr. 11/P/2014: extrasul anonimizat din aprilie `2019` și textul din `29 iulie 2022`. Părțile I–VIII, citate fără cod, sunt cele ale Raportului Senatului. |
| **OFF-2019-I** | Volumul I integral al rechizitoriului din 5 aprilie `2019` (501 p.), citat prin pagina fișierului PDF; sursă complementară, folosită mai ales pentru măsurătorile Ipotezelor IV și V. |
| **ORD-2010 / ICTM-1990 / CAAT-1991 / ÎCCJ-2024 / Dosar** | Surse complementare oficiale (Anexa C): ordonanța din `18 octombrie 2010`, citată pe episoade (`ep.`), studiul Institutului Central pentru Tehnică Militară din `2 aprilie 1990`, sinteza Marelui Stat Major și a CAAT din `3 mai 1991`, încheierea din `14 iunie 2024` și scanări din dosarul penal, citate pe volum și pagină. |
| **ORD-2015 / SINT-1992 / STEN-1989 / MI-1991 / INS-1992** | Surse complementare oficiale (Anexa C): ordonanța de clasare din 14 octombrie `2015`, sinteza Parchetelor Militare din `1992`, stenograma refăcută a teleconferinței din 20 decembrie `1989`, tabelul de frontieră al Ministerului de Interne din `1991` și recensământul din `1992`. |
| **Bălan 2011** | Sursă complementară neoficială (Anexa C): cartea lui Romeo Bălan despre victimele de la Timișoara. |
| **P.** | În erată, „Partea”, urmată de numărul părții din Raportul Senatului. |
| **`p_mean` / `p_rank`** | Valori `p` bilaterale obținute prin `20.000` de permutări, pe diferența de medii, respectiv pe diferența rangurilor medii. |
| **PÎCCJ** | Parchetul de pe lângă Înalta Curte de Casație și Justiție. |
| **PRM / ARH / DOS** | Prefixele codurilor pentru documente primare, arhive externe și hotărâri judecătorești (Anexa C). |
| **`r` / `ρ`** | Coeficientul de corelație liniară Pearson, respectiv corelația de rang Spearman. |
| ***Sinteza*** | *Sinteza Parchetelor Militare (1990–1994)*, izvor comun, dovedit pentru unele pasaje, al Raportului Senatului și al rechizitoriului din 2019; citată din fragmente publicate, cu pagina originalului, și din extrasele reproduse în `OFF-2019-I`. |
| **SRI** | Serviciul Român de Informații, care a declasificat la 22 decembrie 2022 Fondul documentar `11408` (`13` volume). |
| **T0–T3** | Straturile temporale ale corpusului: `T0` decembrie 1989, `T1` SRI (`1991–1992`), `T2` Raportul Senatului (`1994`) și o sentință a Curții Supreme de Justiție (`1999`), `T3` `2006–2022`. |
| **„T.O.”** | „Telefon operativ”, rețea telefonică guvernamentală specială. |
| **TVR** | Televiziunea Română. |
| **UM** | Unitate militară, urmată de codul numeric oficial. |
| **UM 0110 / UM 0544 / UM 0617** | Unități centrale ale Securității: `UM 0110` (contraspionaj pentru țările socialiste), `UM 0544` (Centrul de Informații Externe) și `UM 0617` (Direcția a II-a, economică, autoarea notelor energetice). |
| **Unitatea „R”** | Unitatea Specială „R”, unitate de transmisiuni a Securității. |
| **USLA** | Unitatea Specială de Luptă Antiteroristă, din cadrul Securității. |

---

## Anexa C — Lista celor 43 de surse (`1.400.902` cuvinte)

Mărturia publicată de FCDO este grupată în T3 după data redactării, 2014; codul ei, `ARH-1989-uk-fcdo-british-eyes`, care poartă anul evenimentelor, nu pe cel al redactării, a fost păstrat pentru stabilitatea trimiterilor. Sursele marcate „extern” nu sunt redistribuite în repository; `date/ATRIBUIRE_SI_SURSE.md` indică adresele lor. Adresele electronice din această anexă au fost accesate la 26 decembrie 2026. Numărul cuvintelor este cel de după eliminarea elementelor de pagină web.

| Strat / ID sursă | Titlu sau descriere a sursei | Datare | Limbă | Cuvinte |
|---|---|---|---:|---:|
| *Strat `T0` — Surse primare contemporane (`10` surse, `47.710` cuvinte)* | | | | |
| `ARH-1989-cwihp-edossier5-romania` | CWIHP e-Dossier No. 5: *New Evidence on the 1989 Crisis in Romania* (Telegrame AMAE `18–22 dec. 1989`) · *extern* | `1989-12` | EN | `5.174` |
| `ARH-1989-nsarchive-malta-summit` | National Security Archive (`NSAEBB298`): *Bush and Gorbachev at Malta* (`2–3 dec. 1989`) și Jurnalul Cerniaev (`2 ian. 1990`) · *extern* | `1989-12` | EN | `15.229` |
| `ARH-1998-cwihp-bulletin10-end-cold-war` | CWIHP Bulletin No. 10: studiul lui Thomas Blanton (1998) și documente MAE URSS (Șevardnadze, Aboimov; convorbiri cu ambasadorii Veres și Matlock, `20–24 dec. 1989`) · *extern* | `1989-12` | EN | `7.125` |
| `PRM-1989-cc-cfsn-22dec` | Stenograma convorbirilor avute în sediul CC al PCR, `22 decembrie 1989`, înainte de constituirea CFSN | `1989-12-22` | RO | `940` |
| `PRM-1989-cpex-17dec` | Stenograma ședinței Comitetului Politic Executiv (CPEx) al CC al PCR din `17 decembrie 1989` | `1989-12-17` | RO | `4.118` |
| `PRM-1989-monitorul-oficial-nr1-22dec` | *Monitorul Oficial al României* nr. 1 din `22 decembrie 1989` — Comunicatul către țară al CFSN | `1989-12-22` | RO | `1.072` |
| `PRM-1989-monitorul-oficial-nr2-25dec` | *Monitorul Oficial al României* nr. 2 din `25 decembrie 1989` (încetarea focului, predarea armelor, comanda unică MApN) | `1989-12-25` | RO | `690` |
| `PRM-1989-proces-targoviste-25dec` | Stenograma procesului Tribunalului Militar Excepțional de la Târgoviște (`25 decembrie 1989`) | `1989-12-25` | RO | `7.407` |
| `PRM-1989-teleconferinta-17dec` | Teleconferința lui Nicolae Ceaușescu din `17 decembrie 1989` (transcriere corectată după banda audio) · *extern* | `1989-12-17` | RO | `2.290` |
| `PRM-1989-wikisource-10-20dec` | Documente primare `10–20 dec. 1989` (Ordin MApN `17 dec.`, Proclamația FDR, Teleconferința și Cuvântarea `20 dec.`) | `1989-12` | RO | `3.665` |
| *Strat `T1` — Fondul Documentar SRI 11408, declasificat `22.12.2022` (toate cele `13` volume, `310.090` de cuvinte)* | | | | |
| `PRM-1989-sri-fond-11408-vol1` | Fond Documentar SRI — Dosar `11408`, **Vol. 1** (note generale și mențiunea absenței arhivei `UM 0544`) | `1989/1991` | RO | `7.979` |
| `PRM-1989-sri-fond-11408-vol2` | Fond Documentar SRI — Dosar `11408`, **Vol. 2** (rapoarte județene Alba–Gorj, incl. Galați și Dolj, `485` pag. OCR) | `1989/1991` | RO | `102.313` |
| `PRM-1989-sri-fond-11408-vol3` | Fond Documentar SRI — Dosar `11408`, **Vol. 3** (rapoarte județene Harghita–Vrancea, `424` pag. OCR) | `1989/1991` | RO | `86.797` |
| `PRM-1989-sri-fond-11408-vol4` | Fond Documentar SRI — Dosar `11408`, **Vol. 4** (note Caraș-Severin/Reșița, Dispecerat MI și tranzit frontalier) | `1989/1992` | RO | `4.070` |
| `PRM-1989-sri-fond-11408-vol5-tvr` | Fond Documentar SRI — Dosar `11408`, **Vol. 5** (comunicări USLA/DSS către TVR și presa locală, `22–27 dec.`) | `1989/1991` | RO | `8.981` |
| `PRM-1989-sri-fond-11408-vol6` | Fond Documentar SRI — Dosar `11408`, **Vol. 6** (note informative și situații operative `dec. 1989`) | `1989/1991` | RO | `6.497` |
| `PRM-1989-sri-fond-11408-vol7-unitatea-R` | Fond Documentar SRI — Dosar `11408`, **Vol. 7** (Unitatea Specială „R”, interceptări radio și note Prahova/Gorj/Tulcea/Brăila/Timiș) | `1989/1991` | RO | `11.284` |
| `PRM-1989-sri-fond-11408-vol8` | Fond Documentar SRI — Dosar `11408`, **Vol. 8** (rapoarte și sinteze informative județene) | `1989/1991` | RO | `7.090` |
| `PRM-1989-sri-fond-11408-vol9-efective-dss` | Fond Documentar SRI — Dosar `11408`, **Vol. 9** (tabele: efective și victime DSS, `22.12.1989`; sinteze economice și energetice redactate în decembrie 1989) | `1989/1991` | RO | `26.955` |
| `PRM-1989-sri-fond-11408-vol10` | Fond Documentar SRI — Dosar `11408`, **Vol. 10** (note de contraspionaj, `1–17 dec. 1989`) | `1989/1991` | RO | `11.448` |
| `PRM-1989-sri-fond-11408-vol11` | Fond Documentar SRI — Dosar `11408`, **Vol. 11** (rapoarte operative centrale și județene) | `1989/1991` | RO | `13.155` |
| `PRM-1989-sri-fond-11408-vol12-dss-1-21dec` | Fond Documentar SRI — Dosar `11408`, **Vol. 12** (activitatea unităților DSS în `1–21 dec. 1989`, incl. Dâmbovița) | `1989/1991` | RO | `14.044` |
| `PRM-1989-sri-fond-11408-vol13` | Fond Documentar SRI — Dosar `11408`, **Vol. 13** (rapoarte județene, incl. Harghita/Covasna și distrugeri de arhive) | `1989/1991` | RO | `9.477` |
| *Strat `T2` — Anchete parlamentare și judiciare (`10` surse, `313.585` de cuvinte)* | | | | |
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
| *Strat `T3` — Raportul Comisiei Prezidențiale, hotărâri CEDO, rechizitorii și o mărturie (`10` surse, `729.517` cuvinte)* | | | | |
| `OFF-2006-comisia-tismaneanu-raport` | Comisia Prezidențială pentru Analiza Dictaturii Comuniste din România (Raport final, text integral) · *extern* | `2006-12` | RO | `418.830` |
| `DOS-2009-cedo-agache-tg-secuiesc` | Hotărârea CEDO — *Agache și alții c. României* (Târgu Secuiesc, trad. CSM/IER) · *extern* | `2009-10` | RO | `6.802` |
| `DOS-2009-cedo-sandru-timisoara` | Hotărârea CEDO — *Șandru și alții c. României* (Timișoara, trad. CSM/IER) · *extern* | `2009-12` | RO | `6.563` |
| `DOS-2011-cedo-lapusan-cluj` | Arrêt CEDH — *Affaire Lăpușan et autres c. Roumanie* (Cluj-Napoca, original oficial HUDOC) | `2011-03` | FR | `6.965` |
| `DOS-2011-cedo-asociatia-21-decembrie` | Hotărârea CEDO — *Asociația „21 Decembrie 1989” și alții c. României* (incl. muniția consumată la Brașov, trad. CSM/IER) · *extern* | `2011-05` | RO | `19.309` |
| `ARH-1989-uk-fcdo-british-eyes` | Bernard Marshall, *Two Days of the Romanian Christmas Revolution in December 1989*, cap. I (mărturie a unui fost angajat al ambasadei britanice, seria *Romanian Revolution through British Eyes*, blogurile FCDO) · *extern* | `2014-12` | EN | `4.440` |
| `DOS-2016-cedo-elena-apostol` | ECtHR Judgment — *Elena Apostol and Others v. Romania* (HUDOC) | `2016-02` | EN | `4.459` |
| `DOS-2016-cedo-ecaterina-mirea` | ECtHR Judgment — *Ecaterina Mirea and Others v. Romania* (HUDOC) | `2016-04` | EN | `5.626` |
| `OFF-2019-parchet-militar-rechizitoriu` | Secția Parchetelor Militare (PÎCCJ), *Rechizitoriul din Dosarul Revoluției nr. 11/P/2014* (`42` de unități teritoriale, perioada de după 22 decembrie); extras anonimizat | `2019-04` | RO | `55.759` |
| `OFF-2022-parchet-militar-rechizitoriu` | Secția Parchetelor Militare (PÎCCJ), [*Rechizitoriul din 29 iulie 2022*](https://old.mpublic.ro/sites/default/files/PDF/rechizitoriu_revolutie.pdf), dosar nr. 11/P/2014, volumul public (`345` p.) · *extern* | `2022-07` | RO | `200.764` |
| **TOTAL** | `33` de texte incluse și `10` surse externe; geometrie `geoBoundaries ROU ADM1` (`CC BY 4.0`) | `1989–2022` | RO/EN/FR | **`1.400.902`** |

### Surse complementare

Sursele de mai jos nu sunt incluse nici în cele 43 de surse, nici în numărul de cuvinte (capitolul 3).

**Documente oficiale**, emise de instituții ale statului. Ultima coloană arată unde poate fi citită copia folosită: pe un blog sau în presă, cu excepția ordonanței din 2015 și a recensământului, publicate de instituțiile emitente.

| Formă de citare | Document | Acces |
|---|---|---|
| `OFF-2019-I, p. N` | Secția Parchetelor Militare, rechizitoriul din 5 aprilie 2019, dosar nr. 11/P/2014, volumul I integral, 501 p., difuzat ulterior de presă; pagina este cea a fișierului PDF; nu este redistribuit, deoarece conține date personale | [PDF, *Luju*](https://luju.ro/static/files/2021/martie/26/rechizitoriu_Revolutia_1989.pdf) |
| `ORD-2010, ep. N` | Secția Parchetelor Militare, ordonanța din `18 octombrie 2010`, dosar nr. 97/P/1990, infirmată la `15 aprilie 2011`; transcriere de Marius Mioc, 154 de episoade, 2013–2017 | [ep. 1](https://mariusmioc.wordpress.com/2013/05/23/cercetarile-parchetului-in-dosarul-revolutiei-consideratii-generale/), [ep. 3](https://mariusmioc.wordpress.com/2013/05/27/cercetarile-parchetului-in-dosarul-revolutiei-3-situatia-de-fapt-generala/), [ep. 67](https://mariusmioc.wordpress.com/2014/10/10/cercetarile-parchetului-in-dosarul-revolutiei-67-brasov-deschiderea-focului/), [ep. 102](https://mariusmioc.wordpress.com/2015/09/30/cercetarile-parchetului-in-dosarul-revolutiei-102-braila/), [ep. 103](https://mariusmioc.wordpress.com/2015/10/09/cercetarile-parchetului-in-dosarul-revolutiei-103-galati/), [ep. 109](https://mariusmioc.wordpress.com/2015/12/18/cercetarile-parchetului-despre-dosarul-revolutiei-109-cluj-si-turda/), [ep. 154](https://mariusmioc.wordpress.com/2017/05/03/cercetarile-parchetului-in-dosarul-revolutiei-154-concluzii/) |
| `ÎCCJ-2024, p. N` | Înalta Curte de Casație și Justiție, încheierea din `14 iunie 2024`, dosar nr. 1687/1/2022/a2, 145 p. | [PDF, *Luju*](https://luju.ro/static/files/2024/iulie/14/ICCJ_Revolutie.pdf) |
| `ICTM-1990, p. N` | Institutul Central pentru Tehnică Militară, „Constatări, concluzii și propuneri rezultate din acțiunile de luptă desfășurate în perioada 15–28 decembrie 1989”, `2 aprilie 1990`, cu observațiile CAAT din `9 aprilie 1990`; dosarul penal, Documente, vol. IV; pagina este cea a scanării | [scanări, blogul lui R.A. Hall](https://romanianrevolutionofdecember1989.com/2025/06/04/comandamentul-apararii-antiaeriene-a-teritoriului-c-a-a-t-9-aprilie-1990-constatari-concluzii-propunere-rezultate-din-actiunile-de-lupta-desfasurata-in-perioada-15-28-decembrie-1989/) |
| `CAAT-1991, p. N` | Marele Stat Major, cu specialiști ai CAAT, sinteza acțiunilor de luptă ale unităților subordonate CAAT, `22 decembrie 1989 – 17 ianuarie 1990`, `3 mai 1991`, fără anexe; pagina este cea a scanării | [scanări, blogul lui R.A. Hall](https://romanianrevolutionofdecember1989.com/2025/07/14/) |
| *Sinteza*, p. N | Parchetele Militare, *Sinteza aspectelor rezultate din anchetele efectuate […] în perioada 1990–1994*, fragmente publicate în presă și online, citate cu pagina originalului; extrase însumând 9.605 cuvinte sunt reproduse în `OFF-2019-I` (p. 129, 184–210, 302–303, 438–440) | [*Tinerama*, 11–17 ianuarie 1995](https://romanianrevolutionofdecember1989.com/ioan-itu-masacrul-din-decembrie-89-concluziile-procuraturii-tinerama-11-17-ianuarie-1995-despre-sinteza-aspectelor-rezultate-din-anchetele-efectuate-de-parchetul-militar-in-perioada-19/); [Marius Mioc](https://mariusmioc.wordpress.com/2010/01/28/diversiunea-radio-electronica-o-opinie-a-parchetului-militar/) (p. 304–305) |
| `Dosar, TVR, vol. 99–100` | Expertize criminalistice, zona Televiziunii, aprilie–iunie `1991` | [rezumat](https://rolandothomassonphd.blog/2021/12/11/dosarul-revolutiei-the-past-is-coming-4-documente-originale-anexa-8-rapoarte-expertiza-criminalistica-zona-tvr-si-anexa-5-teroristi-t/), [raportul 168](https://rolandothomassonphd.blog/2024/09/19/dosarul-revolutiei-the-past-is-coming-174-raport-de-expertiza-crimanlistica-18-06-1991-glont-recuperat-in-zona-televiziunii-9-mm-lung-pentru-walther-sau-parabellum/), [raportul 193](https://rolandothomassonphd.blog/2024/09/07/) |
| `Dosar, CC, vol. 105` | Raportul de expertiză nr. 98, `24 martie 1990` | [scanări](https://rolandothomassonphd.blog/2022/05/07/dosarul-revolutiei-the-past-is-coming-56-proces-verbal-01-09-1990-din-cladirea-fostului-c-c-al-p-c-r-gloante-de-tip-magnum-kynoch-calibru-9-mm-si-cartuse-soft-point-635-mm-r-w-s-raport-de/) |
| `Dosar, CC, vol. 62` | Regimentul 70 Geniu Aviație, jurnalul acțiunilor de luptă, `1991` | [scanări](https://rolandothomassonphd.blog/2021/12/18/dosarul-revolutiei-the-past-is-coming-8-m-ap-n-c-av-m-aprilie-1991-jurnalul-actiunilor-de-lupta-in-urma-acestor-acituni-victimele-gruparilor-teroriste-s-au-ridicat-la-27-morti-astfel-p/) |
| `Dosar, vol. 105, p. 97` | Școala militară din Brașov, raport nedatat | [scanări](https://rolandothomassonphd.blog/2023/02/05/dosarul-revolutiei-the-past-is-coming-116-baloane-si-diversiunea-radioelectronica-tirgoviste-braila-si-brasov/) |
| `Dosar, Documente, vol. X, p. 458` | Sinteză privind dezinformarea și bruiajul, `22 decembrie 1989 – 21 ianuarie 1990` | [extras](https://rolandothomassonphd.blog/2023/02/13/dosarul-revolutiei-the-past-is-coming-120-sinteza-privind-actiunile-de-dezinformare-si-bruiaj-radioelectronic-executate-in-perioada-22-12-1989-21-01-1990-asupra-unitatilor-de-aparare-antiaeriana/) |
| `ORD-2015, p. N` | Secția Parchetelor Militare, ordonanța de clasare din 14 octombrie 2015, dosar nr. 11/P/2014, infirmată la 5 aprilie 2016 | [PDF, Ministerul Public](https://mpublic.ro/old/presa/2015/ordonanta_clasare_14_10_2015.pdf) |
| `SINT-1992, p. N` | Parchetele Militare, „Sinteza principalelor constatări efectuate din analiza actelor și lucrărilor de urmărire penală, astfel cum au rezultat din dosarele Revoluției”, 51 p., dată olografă citită ca 9 decembrie 1992, anul fiind corectat pe document; exemplar fără antet și fără cotă de arhivă | [facsimil, *Luju*](https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf) |
| `MI-1991` | Ministerul de Interne, extras din situația nr. 80755 din 1 aprilie 1991, anexa nr. 4, traficul de frontieră din 22–30 decembrie 1989 | [facsimil](https://evz.ro/wp-content/uploads/2021/12/3-1-scaled.jpg), [articol, *Evenimentul zilei*](https://evz.ro/prezenta-strainilor-pe-teritoriul-romaniei-in-timpul-evenimentelor-din-decembrie-1989-documente.html) |
| `STEN-1989` | Stenograma teleconferinței din 20 decembrie 1989, refăcută la 4 ianuarie 1990; ANIC, fond CC al PCR, Secția Cancelarie, dosar 338/1989, f. 9–35 (pentru ansamblul stenogramelor publicate) | [*Revista 22*](https://revista22.ro/dosar/20-de-ani-de-la-revolu355ie-ceau351escu-decembrie-1989) |
| `Decretul CFSN nr. N/1989` | Consiliul Frontului Salvării Naționale, decretele nr. 1, 3 și 4 din `26 decembrie 1989`, nr. 20 și 22 din `28 decembrie 1989` și nr. 33 din `30 decembrie 1989`, publicate în *Monitorul Oficial* nr. 5, 6 și 8 din 1989 | Portalul legislativ al Ministerului Justiției: [nr. 1](https://legislatie.just.ro/Public/DetaliiDocument/46922), [nr. 3](https://legislatie.just.ro/Public/DetaliiDocument/19887), [nr. 4](https://legislatie.just.ro/Public/DetaliiDocument/19891), [nr. 20](https://legislatie.just.ro/Public/DetaliiDocument/46985), [nr. 22](https://legislatie.just.ro/Public/DetaliiDocument/46987), [nr. 33](https://legislatie.just.ro/Public/DetaliiDocument/46940) |
| `INS-1992` | Recensământul populației și locuințelor din 7 ianuarie 1992, vol. I, tabelul 1, populația municipiilor și orașelor pe județe | [Institutul Național de Statistică](https://www.recensamantromania.ro/wp-content/uploads/2021/11/vol1_t1.xls) |

**Surse neoficiale**: lucrări de autor și comentarii. Articolele de presă sunt enumerate în Anexa H, la punctul I.4.

| Formă de citare | Document | Acces |
|---|---|---|
| `Bălan 2011, p. N` | Romeo Bălan, *Victimele Revoluției. Timișoara – 1989*, lucrare de autor; acesta a instrumentat, ca procuror militar, cauze privind evenimentele | [PDF, editura Memorialul Revoluției](https://www.editura-memorialulrevolutiei1989.ro/wp-content/uploads/2016/05/Victimele-Revolutiei.pdf) |
| Thomasson 2020 | Comentariu la rechizitoriul din 2019, despre pasajele preluate din *Sinteză* | [blog](https://rolandothomassonphd.blog/2020/10/01/how-the-securitate-won-the-war-for-the-history-of-december-1989-a-detailed-sourced-analysis-of-the-spm-rechizitoriu-in-the-dosarul-revolutiei-of-5-april-2019-i/) |

---

## Anexa D — Erată: modificări față de versiunile anterioare

### Corespondența capitolelor

În versiunea 4.0, metoda precedă aplicația, iar capitolele sunt renumerotate. Capitolele 1–13 aveau aceeași numerotare începând cu v3.3. În erata versiunilor anterioare (`erata-v3.2-v4.2.md`), numerele capitolelor sunt cele din versiunea la care se referă fiecare text; în tabelele de corecturi și de reformulări de mai jos, ele sunt cele introduse în v4.0.

| Capitolul din v3.8–v3.9.2 | Capitolul din v4.0 |
|---|---|
| 1 | 1 |
| 2 | 7 |
| 3 | 9 |
| 4 | 8 |
| 5 | 10 |
| 6 | 11 |
| 7 | 16 |
| 8 | 15 |
| 9 | 14 |
| 10 | 12 |
| 11 | 13 |
| 12 | 17 |
| 13 | 18 |
| 14 | 20 |
| 15 | 3–6 |
| – | 2 și 19 (noi) |

### Corespondența ipotezelor

În versiunea 4.0, capitolele au fost grupate după tipul probei, iar ipotezele și-au păstrat numerele. În versiunea 4.3, ipotezele sunt renumerotate în ordinea capitolelor. Codurile `HIP` ale fișelor nu se schimbă. În protocoale, în istoricul versiunilor 3.3–4.2 și în tabelele de erată, numerele ipotezelor sunt cele vechi; în tabelele privind v4.3, coloana din stânga le păstrează pe cele vechi, iar cea din dreapta le folosește pe cele noi.

| Ipoteza din v4.3 | Ipoteza din v3.3–v4.2 | Obiectul | Fișele | Capitolul |
|---|---|---|---|---|
| I | II | Decesele și garnizoanele | `HIP-018` + `HIP-016` + `HIP-024` | 8 |
| II | I | Condițiile locale din orașele vecine | `HIP-019` | 9 |
| III | III | Verificarea și deschiderea focului | `HIP-017` + `HIP-007` | 10 |
| IV | VII | Textul comun al documentelor | `HIP-027` | 12 |
| V | VIII | Mențiunile nominale din rechizitorii | `HIP-022` | 13 |
| VI | VI | Termenul „terorist” în teleconferința din 20 decembrie | `HIP-003` | 14 |
| VII | V | Bilanțurile victimelor | `HIP-011` + `HIP-013` | 15 |
| VIII | IV | Intervenția sovietică | `HIP-012` + `HIP-010` + `HIP-005` | 16 |
| IX | IX | Cronologia primelor focuri | `HIP-028` | 17 |
| X | X | Consumul de muniție | `HIP-029` | 18 |

### Corespondența figurilor

În versiunile 4.0–4.2, planșele își păstraseră numerele de dinaintea rearanjării capitolelor, iar figurile explicative, adăugate în v4.2, formau trei serii separate (M, G și C). În versiunea 4.3, toate figurile formează o singură serie, în ordinea apariției. Figurile 1, 2, 4, 5, 7–11, 16, 17, 29, 30, 34, 36 și 41 sunt noi. Figura 41 a fost adăugată în versiunea 4.8; până atunci, acest număr îl avea figura din Anexa E.8, devenită Figura 42. În versiunile 3.3–3.7, numerele 12 și 13 erau inversate. Numele fișierelor din directorul `figuri/` nu se schimbă, iar în tabelele de erată numerele figurilor sunt cele vechi.

| Figura actuală | Figura din v3.8–v4.2 | Obiectul | Capitolul |
|---|---|---|---|
| 3 | 12 | Etapele de lucru | 3 |
| 6 | M1 | Testul prin permutare | 4 |
| 12 | M2 | Compararea textelor | 4 |
| 13 | M3 | Separarea rolurilor în codificarea pe text mascat | 5 |
| 14 | M4 | Experimentul E1: recunoașterea orașelor | 5 |
| 15 | M5 | Experimentul E2: influența informației adăugate | 5 |
| 18 | 2B | Morții de după 22 decembrie pe județe și efectivele Securității | 8 |
| 19 | 1 | Trei perechi de orașe și condițiile C1–C4 | 9 |
| 20 | 3 | Modelul propus: comunicații, alarme și incidente | 10 |
| 21 | 4 | București și Ilfov | 11 |
| 22 | 8 | Textele comune ale documentelor oficiale | 12 |
| 23 | 9 | Mențiunile actorilor-cheie | 13 |
| 24 | 7 | Vocabularul teleconferinței și al cuvântării din 20 decembrie | 14 |
| 25 | 6 | Bilanțurile oficiale și anchetele examinate de CEDO | 15 |
| 26 | 5 | Pista sovietică: patru verificări | 16 |
| 27 | 10 | Ora primului foc terestru | 17 |
| 28 | 11 | Muniția raportată la numărul morților | 18 |
| 31 | G1 | Alegerea procedeului | 19 |
| 32 | G2 | Cele unsprezece etape ale cazului urmat | 19 |
| 33 | G3 | Mascarea unui text | 19 |
| 35 | G4 | Trei greșeli ale studiului | 19 |
| 37 | C1 | Ce se poate stabili prin calcul | 20 |
| 38 | C2 | Cele zece ipoteze, după probă și verdict | 20 |
| 39 | C3 | Explicațiile slăbite și cele compatibile cu datele | 20 |
| 40 | 2A | Morții din Faza 1 și din Faza 2 | Anexa A.1 |
| 42 | 13 | Producția de energie raportată și cea reală | Anexa E.8 |

### Corespondența anexelor

În versiunea 4.3, Anexa A cuprinde numai regulile, testele și tabelele, iar materialul istoric formează Anexa E. Secțiunile A.5, E.1 și E.6 sunt noi: ele preiau detalii aflate până la v4.2 în capitole. În erata versiunilor anterioare, numerele anexelor sunt cele vechi.

| Secțiunea din v4.2 | Secțiunea din v4.3 | Obiectul |
|---|---|---|
| A.1 | A.2 și E.2 | Codificarea C1–C4; perechile de orașe |
| A.2 | A.1 | Cele două faze; testele pe județe |
| A.3 | E.4 | Rețelele de comunicații |
| A.4 | E.5 | Semnalele radar |
| A.5 | A.3 și E.7 | București: codificarea deceselor; incidentele |
| A.6 | E.11 | Ajutorul militar sovietic și traficul de frontieră |
| A.7 | A.7 | Neconcordanțele bilanțurilor |
| A.8 | A.6 și E.9 | Termenul „terorist”: atestările; sensul |
| A.9 | A.4 | Relațiile textuale |
| A.10 | A.8 și E.12 | Debutul focului; contextul lui |
| A.11 | A.9 și E.13 | Decesele de la Timișoara; expertizele și simulatoarele |
| A.12 | E.8 | Producția de energie |
| A.13 | E.10 | Parcursul dosarului principal |
| A.14 | E.3 | Comanda la nivel central |

Anexa F este nouă în versiunea 4.5. Anexa G, cu persoanele care au deținut funcții de conducere, este nouă în versiunea 4.8, iar bibliografia, aflată până atunci la sfârșitul Anexei C, formează Anexa H. În versiunea 3.2, litera F desemna erata, devenită Anexa D începând cu versiunea 3.3; adresa veche de pe site, `anexe.html#anexa-f`, duce în continuare la erată.

### Modificările din versiunile 3.3–4.8

Cele 177 de corecturi introduse în versiunile 3.2–4.2 și istoricul complet al acestor versiuni se află pe [site](https://decembrie1989open.github.io/atlas-decembrie-1989/anexe.html#anexa-d) și în fișierul [`erata-v3.2-v4.2.md`](https://github.com/decembrie1989open/atlas-decembrie-1989/blob/main/working-paper/erata-v3.2-v4.2.md). Pe scurt:

- **v3.2–v3.3** corectează afirmații fără acoperire în surse; v3.3 readuce dovezi valide eliminate în v3.2 și recodifică după surse condițiile C1–C4.
- **v3.4–v3.7** nu modifică datele, testele și verdictele.
- **v3.8** adaugă documente noi, între care volumul I integral al rechizitoriului din 2019, extinde la el măsurătorile textuale și corectează numărul morților din prima fază în trei județe și testul care depinde de acest număr.
- **v3.9** explică procedeele de calcul, fără modificări ale datelor, ale testelor sau ale verdictelor.
- **v4.0** pune metoda înaintea aplicației, indică tipul probei pentru fiecare ipoteză și introduce protocolul prealabil și codificatorii separați. Încadrarea verdictelor nu se schimbă.
- **v4.1–v4.2** repetă experimentele cu un al doilea model de limbaj și adaugă figurile explicative; setul de date județean, testele principale și verdictele rămân aceleași.

Versiunea 4.3 nu modifică datele, testele și tăria verdictelor. Ea reformulează verdictele astfel încât să privească documentele și datele, nu evenimentele, rescrie capitolele 7–18, organizându-l pe fiecare după procedeul pe care îl ilustrează, separă detaliile testelor (Anexa A) de materialul istoric (Anexa E), trece fosta Ipoteză V.b printre elementele de context, deoarece este o constatare a CEDO, nu un rezultat al calculului, și publică fragmentele mascate folosite în experimentele E1–E4. Ipotezele sunt renumerotate în ordinea capitolelor, iar figurile, în ordinea apariției. Enunțurile Ipotezelor II și III, testate după un protocol scris înaintea codificării și a calculului, rămân neschimbate. Pentru capitolele 12–14, comparația textelor, numărarea mențiunilor și căutarea termenului au fost repetate cu alte praguri, alte liste și alte forme, după o regulă scrisă înaintea calculului (`date/protocol_controale_text.md`); verdictele se mențin. Pentru capitolele 9, 10, 11, 15 și 17, controalele arată la câte schimbări rezistă rezultatele (`date/protocol_controale_statistice.md`). La Ipoteza III, omiterea de către surse a 16 întâlniri fără foc în care verificarea nu era posibilă ar fi suficientă pentru ca asocierea să nu mai fie semnificativă; numărul este sub pragul de 21 de omisiuni din regula scrisă înaintea calculului, astfel încât capitolul 10 precizează că rezultatul poate fi un efect al modului de consemnare. La Ipoteza VII au fost găsite trei neconcordanțe noi (Anexa A.7). Pentru capitolele 16 și 18, controalele evaluează valoarea probatorie a unei absențe (`date/protocol_controale_documentare.md`): faptul că România este menționată o singură dată în stenograma de la Malta are o valoare redusă, deoarece celelalte cinci state ale Tratatului de la Varșovia aliate cu Uniunea Sovietică sunt menționate de cel mult două ori fiecare. Tabelul corecturilor introduse în v4.3 cuprinde două corecturi: una privește descrierea mascării în codificarea deceselor din București, iar cealaltă, caracterul public al datelor experimentelor E1–E4. Tabelul reformulărilor introduse în v4.3, aflat după tabelele corecturilor, redă formele vechi și cele noi ale unor formulări; ele nu sunt numărate printre corecturi.

Versiunea 4.4 nu modifică verdictele. Ea adaugă o versiune scurtă în engleză, repetă testul Ipotezei I pe o a doua statistică a deceselor și corectează șase afirmații, după lectura unor lucrări citate sau neconsultate până atunci. Cuprinsul primei pagini a site-ului este generat din lucrare și arată toate figurile.

Versiunea 4.5 nu modifică datele, testele și verdictele. Ea adaugă, la începutul părții I, două secțiuni: una arată cum este verificată o ipoteză, după tipul probei, iar cealaltă, cum s-a ajuns la cele zece ipoteze, pornind de la 29 de ipoteze de lucru propuse de modelul de limbaj, și ce rezultă de aici pentru valoarea testelor. Ipotezele de lucru care nu au fost reținute sunt enumerate în Anexa F, cu motivul fiecăreia. Versiunea nu conține corecturi.

Versiunea 4.6 nu modifică datele, testele și tăria verdictelor. Verdictul Ipotezei I precizează, în plus, că asocierea nu este confirmată pe date independente, iar partea I arată care teste au respectat ordinea etapelor și care este consecința abaterilor. Versiunea este rezultatul unei lecturi critice a formulărilor, în care fiecare propunere a fost verificată de un al doilea cititor (capitolul 5, *Folosirea inteligenței artificiale*). Tabelul corecturilor introduse în v4.6 cuprinde cele 31 de afirmații inexacte din lucrare. Alte corecturi, în 38 de locuri din fișele ipotezelor, din README, din documentația datelor, de pe site și din figuri și în opt locuri din versiunea engleză, nu sunt cuprinse în tabel. Ultimul tabel al secțiunii redă titlurile schimbate; titlurile și reformulările nu sunt numărate printre corecturi. Anexa F cuprinde, în plus, o ipoteză examinată după cele 29 de fișe și nereținută, despre un grup format înainte de 1989 și legăturile atribuite unor generali cu serviciile sovietice. Cele șase etape ale verificării statistice, descrise în v4.5 într-un paragraf, sunt prezentate într-un tabel, împreună cu aplicarea lor la Ipoteza III și cu exemple. Lucrarea este semnată de autor, prezentat la începutul ei.

Versiunea 4.7 nu modifică datele, testele statistice și verdictele. Termenul general *modele de limbaj* este înlocuit, în titlu, în rezumat și la prima folosire, cu termenul consacrat, *modele mari de limbaj* (*Large Language Models*, LLM); subtitlul anterior era *Statistică, analiză de text și modele de limbaj aplicate documentelor oficiale despre decembrie 1989*. Cele patru criterii după care au fost reținute ipotezele, descrise până acum într-un paragraf, sunt prezentate într-un tabel. Programele și testele de regresie au fost rescrise pentru a fi citite mai ușor; rezultatele, imaginile și paginile generate au fost comparate cu cele anterioare și au rămas identice. După această comparație au fost uniformizată notația cifrelor afișate de programe și corectat un raport afișat trunchiat, care nu apare în lucrare. Tabelul corecturilor introduse în v4.7 cuprinde neconcordanțele dintre text și programe, găsite la rescriere.

Versiunea 4.8 nu modifică testele statistice, datele lor și verdictele. Figura 41, din Anexa E.3, prezintă titularii funcțiilor de conducere la nivel central între 21 și 31 decembrie 1989 și intervalele în care sursele nu concordă; ea înlocuiește tabelul din versiunile anterioare. Datele ei formează un tabel nou, `date/comanda_centrala_1989.csv`, cu sursa și fragmentul literal al fiecărui interval, iar șase decrete ale CFSN din 26–30 decembrie 1989 sunt adăugate surselor complementare. Anexa G enumeră cele 17 persoane de pe pagina actorilor care sunt numite în lucrare, cu funcția din decembrie 1989 și cu situația judiciară. Bibliografia, mutată de la sfârșitul Anexei C, formează Anexa H; intrările ei rămân aceleași. Tabelul corecturilor introduse în v4.8 cuprinde două corecturi din Anexa E.3: una a unui interval și una a unui link.

### Corecturi introduse în v4.3

| În versiunile anterioare | În v4.3 |
|---|---|
| Capitolul 5: pentru decesele din București, codificatorilor le-ar fi fost ascunse numele (v4.0–v4.2) | Era ascuns numai numele victimei. În cel puțin 26 dintre cele 362 de texte au rămas nume întregi ale altor persoane; textele nu au fost publicate, iar codurile nu se modifică |
| Capitolul 5: datele experimentelor E1–E4 erau prezentate ca publice, fără precizare (v4.0–v4.2) | Fragmentele trimise modelelor nu fuseseră publicate; ele sunt publicate în v4.3, în `texte_mascate/` |

### Corecturi introduse în v4.4

| În versiunile anterioare | În v4.4 |
|---|---|
| Capitolul 7: Richard Andrew Hall și Roland O. Thomasson erau prezentați ca doi autori | Thomasson este pseudonimul lui Hall, potrivit propriei declarații (Thomasson 2025, p. 75, n. 1); textele semnate cu cele două nume nu sunt două surse independente |
| Capitolul 7: concentrarea deceselor în județele cu garnizoane majore și repartizarea lor pe județe erau prezentate ca rezultate ale studiului | Prima a fost observată de Siani-Davies (1995, p. 87) pentru marile centre administrative, care aveau de obicei garnizoane; a doua a fost publicată de Marin (2010, p. 12–14). Studiului îi aparține testul statistic |
| Capitolul 9 și Anexa E.2: lipsa oricărui deces în Prahova și Bacău după 22 decembrie, fără indicarea sursei | Cifra este cea din rechizitoriul din 2019; statistica publicată de Marin (2010, p. 12, 14) consemnează două decese în Prahova, la 22 și la 26 decembrie, și unul în Bacău, la 24 decembrie |
| Anexa E.1: lipsa indiciilor materiale ale unei acțiuni organizate era afirmată fără limitare | Afirmația privește corpusul; sunt indicate documentele invocate de Ursu, Hodor și Thomasson (2018), pe care studiul de față nu le-a verificat |
| Anexa E.11: despre ajutorul sovietic, textele ar fi atestat numai o întrebare exploratorie | Afirmația este valabilă pentru canalul militar. Pentru cel diplomatic, o telegramă a Ambasadei Poloniei din 23 decembrie consemnează o cerere adresată Ambasadei sovietice, iar un diplomat sovietic o relatează din amintire; ambele relatări au la origine Ambasada sovietică și nu sunt confirmări independente |
| Bibliografie: articolul despre generalul Pahonțu era atribuit numai lui Andrei Ursu | Autorii sunt Andrei Ursu și Mihai Dănilă |

### Corecturi introduse în v4.6

| În versiunile anterioare | În v4.6 |
|---|---|
| Capitolul 1: volumul de peste un milion de cuvinte era atribuit în întregime documentelor despre decembrie 1989, scrise de instituții implicate în evenimente | Totalul de 1.400.902 cuvinte este al corpusului. Dintre acestea, 418.830 aparțin raportului Comisiei Prezidențiale din 2006, care privește întreaga perioadă comunistă; unele documente provin de la instituții implicate în evenimente, altele, de la instituțiile care le-au cercetat ulterior |
| Capitolul 1: anchetele ar fi lăsat nestabiliți autorii deceselor, fără excepție | Anchetele au stabilit autorii numai pentru o parte dintre decese (capitolul 11; Anexa E.7) |
| Partea I, *Procedura de verificare a ipotezelor*: capitolele părții I ar fi corespuns celor șase etape ale verificării | Capitolele 2–6 nu corespund etapelor; textul arată numai cum sunt organizate |
| Capitolul 2: fiecare secțiune ar fi pornit de la o problemă practică | Ultima secțiune, *Elemente preluate și contribuții proprii*, face excepție |
| Capitolul 3: Sinteza militară și scanările ar fi provenit de pe blogurile a doi autori, Hall și Thomasson | Cele două bloguri au același autor: Thomasson este pseudonimul lui Hall (Thomasson 2025, p. 75, n. 1) |
| Capitolul 4: valoarea `p` = 0,0002 era prezentată ca rezultat al testului privind diferența dintre medii | Valoarea aparține corelației parțiale, recalculată la fiecare redistribuire a statutului de garnizoană în interiorul grupurilor |
| Capitolul 4: distrugerea documentelor Securității era prezentată ca raportată de cele opt județe | Variabila arată ce consemnează sursele despre cele opt județe; valoarea 0 înseamnă că sursele nu consemnează faptul, nu că el nu s-a produs |
| Capitolul 4: biblioteca Pillow ar fi fost necesară numai pentru planșe | Este necesară și pentru figurile explicative și pentru pagina actorilor; figurile explicative și PDF-ul versiunii engleze cer, în plus, un program Chromium, iar extragerea textului din fișiere PDF, programul `pdftotext` |
| Capitolul 5: nivelul de efort al modelelor de limbaj era numit *extra* | Nivelul se numește *xhigh* |
| Capitolul 8: toate cifrele testului ar fi provenit din tabelul deceselor din rechizitoriul din 2019 | Numai numărul deceselor provine din acest tabel; efectivele Securității provin din dosarul SRI, iar populația urbană, din recensământul din 1992 |
| Capitolul 15: trei dintre cele cinci neconcordanțe ar fi rezultat din compararea documentelor | Cele trei nu pot fi găsite de program deoarece privesc o cifră atribuită altei categorii, un tabel și două totaluri diferite ale aceluiași act |
| Capitolul 16: numărul mai mare al ieșirilor decât al intrărilor era prezentat fără sursă, alături de o trimitere la Raportul Senatului, care consemnează numai intrările | Afirmația este atribuită surselor complementare (Anexa E.11) |
| Capitolul 16: condiția în care absența României din stenograma de la Malta ar fi constituit un indiciu era formulată astfel încât părea îndeplinită | Condiția scrisă în protocol privește mediana mențiunilor celorlalte cinci state, care este 1; ea nu este îndeplinită |
| Capitolul 16 și Anexa E.11: editorul american al documentelor sovietice ar fi afirmat că ele îi confereau Ministerului de Externe al Federației Ruse o imagine pozitivă | Potrivit lui Thomas Blanton, autorul studiului care însoțește documentele, ministerul le-a declasificat și le-a publicat selectiv deoarece partea sovietică apare în ele în mod favorabil în dialogul cu americanii |
| Capitolul 19: al treilea cod ar fi fost adăugat în protocol înaintea codificării | Codul lipsea din protocol; a fost introdus în program și în instrucțiune înaintea codificării |
| Capitolul 19: corelația pe care s-a întemeiat concluzia retrasă era indicată cu valoarea 0,089 | Valoarea publicată în versiunea 3.1 era 0,040; 0,089 este valoarea obținută prin numărătoarea actuală |
| Capitolul 19: corpusul era prezentat ca fiind în întregime în limba română | Dintre cele 43 de surse, 36 sunt în limba română |
| Capitolul 20: pentru primele rafale din Piața Palatului, trimiterea era la Anexa A.3 | Trimiterea corectă este la Anexele E.7 și E.12 |
| Anexa B: pentru sistemul de generare a țintelor false, trimiterea era la Anexa A.4 | Trimiterea corectă este la Anexa E.5 |
| Anexa C: antetul tabelului anunța titlul complet și proveniența arhivistică a fiecărei surse | Coloana cuprinde titlul sau o descriere a sursei |
| Anexa C: codurile din bibliografie erau prezentate ca forme folosite în text | Codurile sunt formele prescurtate ale identificatorilor sau ale formelor de citare din tabelele anexei; unele nu apar în text |
| Anexa D: despre toate tabelele de erată se afirma că folosesc numerele vechi ale capitolelor | Numerele vechi se află numai în erata versiunilor 3.2–4.2; tabelele din această anexă folosesc numerele introduse în v4.0 |
| Anexa D: tabelul reformulărilor din v4.3 era indicat drept al doilea, deși între timp fusese adăugat tabelul corecturilor din v4.4 | Tabelele sunt indicate prin titlu, nu prin poziție |
| Anexa E.2: rechizitoriul din 2022 ar fi constatat că la Cluj-Napoca nu au existat victime | Rechizitoriul explică numărul redus al victimelor, două persoane rănite |
| Anexa E.2: pentru versiunea contrară, trimiterea era la un tabel de la începutul anexei | Trimiterea corectă este la tabelul din Anexa A.2 |
| Anexa E.5: ambii martori ar fi dedus o acțiune din interior | Primul o deduce din coincidența descrisă; al doilea deduce din limba apelurilor existența unui plan stabilit din timp și apreciază, separat, că diversiunea a fost executată de elemente ale armatei |
| Anexa E.10: actul din 7 decembrie 2004 era numit redeschidere și plasat cu două săptămâni înaintea împlinirii termenului de 15 ani | Actul este începerea urmăririi penale, dispusă odată cu redeschiderea dosarului și în luna în care se împlinea termenul |
| Anexa E.12: Raportul Senatului ar fi atribuit unor persoane neidentificate focul asupra unităților din toate orașele citate | Raportul îl atribuie unor persoane sau elemente neidentificate la Târgoviște și la Craiova și unor elemente numite teroriste la Turda; la Reșița nu indică autorii |
| Anexa E.13: cifra de 478.141 de cartușe era prezentată ca total consemnat de registru | Registrul consemnează consumul pe categorii; cifra este suma, calculată în studiu, a celor nouă categorii de cartușe de 7,62 mm și de 14,5 mm |
| Anexa E.13: rechizitoriile s-ar fi referit la toate instituțiile | Rechizitoriile numesc MApN, serviciile de informații, justiția și mass-media |
| Anexa E.13: întrebarea adresată fostului șef al instituției ar fi privit deținătorul simulatoarelor | Întrebarea privea existența simulatoarelor |

### Corecturi introduse în v4.7

| În versiunile anterioare | În v4.7 |
|---|---|
| Capitolul 3: toate cele 194 de ancore din fișele ipotezelor erau prezentate ca verificate automat | Numai 193 însoțesc un citat, căutat automat; una, din fișa `HIP-003`, indică o numărătoare de cuvinte, refăcută de un alt script. O ancoră fără citat care nu este declarată devine eroare |
| Capitolul 3: toleranța de cinci linii era indicată pentru toate citatele | La extrasele din `extractii/`, programul folosea patru linii. El folosește acum cinci peste tot; rezultatul este același |
| Capitolul 4: scriptul testelor pe județe era descris ca citind setul de date județean | Cifrele județelor erau scrise în program, ca și în cel al planșelor. Ambele programe citesc acum tabelul publicat; valorile erau identice |
| Capitolele 4 și 12: două secvențe comune ar fi fost unite într-un pasaj numai după numărul cuvintelor dintre ele | Programul cere, în plus, ca distanța dintre secvențe să difere de la un text la altul cu cel mult trei cuvinte. Fără această condiție, textul comun al Raportului Senatului și al rechizitoriului din 2019 ar avea 5.851 de cuvinte în loc de 5.836 (`date/protocol_controale_text.md`) |

### Corecturi introduse în v4.8

| În versiunile anterioare | În v4.8 |
|---|---|
| Anexa E.3: între prima dată indicată pentru preluarea funcției de ministru al apărării și decretul de numire ar fi trecut peste patru zile (v4.0–v4.7) | Intervalul este de trei zile: prima dată este dimineața zilei de 23 decembrie, iar decretul este datat 26 decembrie (Decretul CFSN nr. 3/1989). La 27 decembrie, data emiterii potrivit rechizitoriului din 2022 (`OFF-2022, p. 271`), decretul a fost publicat |
| Anexa E.3, în PDF și pe site: linkul trimiterii la Monitorul Oficial nr. 1/1989, L95, ducea la textul Opiniilor separate din 1994 (v4.0–v4.7) | Linkul duce la textul Monitorului Oficial. Trimiterea scrisă era corectă și nu se modifică |

### Reformulări introduse în v4.3

| Formularea anterioară | Formularea din v4.3 |
|---|---|
| Ipoteza I, verdictul: Exploratorie; cazul Turda rămâne parțial neexplicat | Exploratorie. Potrivit documentelor, orașele în care trei dintre cele patru condiții (C1–C3) erau mai bine îndeplinite au avut mai puțini morți; codificatorii au recunoscut însă o parte dintre orașe, iar fără codurile lor relația nu se mai observă. Cazul Turda rămâne parțial neexplicat |
| Ipoteza II, enunțul: Violența de după 22 decembrie s-a concentrat în județele cu garnizoane majore; în interiorul acestui grup nu s-a constatat o corelație cu efectivele Securității județene | În datele pe județe, decesele de după 22 decembrie sunt asociate cu prezența garnizoanelor majore; între județele cu garnizoane nu apare o corelație cu efectivele Securității județene |
| Ipoteza II, verdictul: Asociere robustă în variantele de codificare testate, pe baza unei liste de garnizoane stabilite de autor; relația cauzală nu este demonstrată | Asociere robustă în date, pe baza unei liste de garnizoane stabilite de autor; nu arată cauza |
| Ipoteza III, verdictul: Mecanism plauzibil; originea semnalelor radar nestabilită | Mecanism plauzibil, descris de documente. În cele 42 de întâlniri dintre forțe proprii pentru care textul permite o concluzie, focul este consemnat în 17 din 21 de cazuri când verificarea nu era posibilă și în 4 din 21 când era. Frecvența reală nu este cunoscută, iar originea semnalelor radar rămâne nestabilită |
| Ipoteza IV, enunțul: Sursele nu susțin o intervenție sovietică decisă în prealabil | Documentele din corpus nu conțin o decizie prealabilă de intervenție sovietică; verdictul precizează că privește ce s-a găsit în documente |
| Ipoteza V.a, enunțul: Bilanțurile oficiale conțin erori; verdictul: Susținută; verificabilă prin recalcularea totalurilor și prin compararea documentelor | Bilanțurile oficiale conțin neconcordanțe care pot fi găsite prin recalculare și prin compararea documentelor; Susținută; cel puțin cinci neconcordanțe, pe care oricine le poate verifica |
| Ipoteza V.b: anchetele au fost conduse, cel puțin până în 2004, de procurori militari fără independență ierarhică față de instituția cercetată | Nu mai este ipoteză: constatarea aparține CEDO și este prezentată drept context în capitolul 15 și în Anexa E.10, împreună cu motivul pentru care efectul ei nu poate fi testat. Ipoteza V.a devine Ipoteza VII |
| Ipoteza VI, enunțul: Termenul *terorist* este atribuit teleconferinței din 20 decembrie fără temei în textul disponibil | Termenul *terorist*, atribuit de rechizitorii teleconferinței din 20 decembrie, nu apare în stenograma publicată |
| Ipoteza IX, enunțul: În orașele pentru care debutul tirurilor este datat, acesta s-a produs la ore diferite și, cu o singură excepție, după apusul soarelui | Documentele datează primele focuri din 13 orașe la ore diferite și, cu o singură excepție, după apusul soarelui |
| Ipoteza X, verdictul: Susținută; nu dovedește absența atacatorilor | Susținută ca descriere a documentelor; nu dovedește absența atacatorilor |
| Capitolul 9: Ipoteza I. Condițiile locale și bilanțurile orașelor vecine | Ipoteza II. Codificarea pe text mascat și controalele ei: condițiile locale din orașele vecine; perechile de orașe și explicațiile concurente sunt prezentate în Anexele A.2 și E.2 |
| Capitolul 10: Ipoteza III. Comunicațiile întrerupte, alarmele și amplificarea incidentelor | Ipoteza III. Toate întâlnirile, nu numai incidentele: verificarea și deschiderea focului; comunicațiile, semnalele radar și cazurile sunt prezentate în Anexele E.4, E.5 și E.6 |
| Capitolul 11: București, studiu de caz pentru Ipotezele I și III | București. Ce se poate spune când autorul nu este cunoscut: studiu de caz pentru Ipotezele II și III; incidentele sunt prezentate în Anexa E.7 |
| Capitolul 12: Ipoteza VII. Filiația textuală a documentelor oficiale | Ipoteza IV. Textul comun și mărturia unică: Raportul Senatului și rechizitoriile; direcția preluării, textul din 1992 și ordinea orașelor sunt prezentate în Anexa A.4 |
| Capitolul 13: Ipoteza VIII. Distribuția mențiunilor nominale în rechizitorii | Ipoteza V. Numărarea numelor și efectul mascării: persoanele din rechizitorii; explicația procedurală este prezentată în Anexa A.5 |
| Capitolul 14: Ipoteza VI. Termenul „terorist” și teleconferința din 20 decembrie | Ipoteza VI. Căutarea unui termen și limitele absenței: „terorist” în teleconferința din 20 decembrie; atestările anterioare și schimbarea sensului sunt prezentate în Anexele A.6 și E.9 |
| Capitolul 15: Ipoteza V. Evidența victimelor: bilanțurile oficiale și contextul anchetelor | Ipoteza VII. Recalcularea totalurilor: bilanțurile oficiale ale victimelor; constatările CEDO despre anchete sunt prezentate în Anexa E.10 |
| Capitolul 16: Ipoteza IV. Intervenția sovietică: cerințele probei și conținutul surselor | Ipoteza VIII. Proba cerută și proba găsită: intervenția sovietică; documentele și declarațiile sunt prezentate în Anexa E.11 |
| Capitolul 16: lipsa unei referiri la schimbarea puterii de la București în stenograma de la Malta, fără termen de comparație | Este comparată cu mențiunile celorlalte cinci state ale Tratatului de la Varșovia aliate cu Uniunea Sovietică, care apar de cel mult două ori fiecare; valoarea ei probatorie este redusă |
| Capitolul 18: Ipoteza X. Consumul de muniție și focul necontrolat | Ipoteza X. Un raport și limitele lui: consumul de muniție și focul necontrolat; contraprobele sunt prezentate în Anexa E.13 |
| Capitolul 7: argumentele celor patru explicații, în text | Rezumate după documentul care le-ar deosebi; prezentate integral în Anexa E.1 |
| Capitolul 17: Ipoteza IX. Cronologia primelor focuri | Ipoteza IX. Un test retras: cronologia primelor focuri; contextul debuturilor este prezentat în Anexa E.12 |
| Capitolul 3: dintre tabelele cu date este descris numai cel pe județe; celelalte apar numai în dicționar | Secțiune nouă, cu toate cele 29 de tabele, originea și folosirea lor |
| Capitolul 1: studiul urmărea o explicație a diferențelor dintre bilanțurile unor orașe comparabile | Studiul verifică dacă datele și documentele permit această comparație și ce se poate deduce din ea |
| Numerele ipotezelor nu urmau ordinea capitolelor: capitolul 8 prezenta Ipoteza II, iar capitolul 9, Ipoteza I | Ipotezele sunt numerotate în ordinea capitolelor; corespondența se află la începutul anexei |
| Numerele figurilor nu urmau ordinea apariției: Figura 12 era prima, urmată de M1–M5 și de 2B | Figurile formează o singură serie, de la 1 la 41, în ordinea apariției; corespondența se află la începutul anexei |
| Anexa A cuprindea și regulile codificării, și materialul istoric | Anexa A cuprinde numai regulile, testele și tabelele; materialul istoric formează Anexa E (Dosar documentar), iar corecturile din v3.2–v4.2 se află pe site |

### Titluri reformulate în v4.6

Titlurile secțiunilor sunt scrise cursiv. Titlurile paragrafelor au fost reformulate după aceeași regulă și nu sunt enumerate; în capitolele 7–18, *Ce demonstrează capitolul* a devenit *Obiectul capitolului*, iar în capitolele 8–18, *Cum poate fi infirmată* a devenit *Criteriul de infirmare*.

| Capitolul | Titlul anterior | Titlul din v4.6 |
|---|---|---|
| 1 | Întrebarea, sursele și cele zece ipoteze | Întrebarea de cercetare, sursele și ipotezele |
| 1 | *Întrebările metodei și răspunsurile obținute* | *Întrebări metodologice și rezultate* |
| Partea I | *Cum este verificată o ipoteză* | *Procedura de verificare a ipotezelor* |
| Partea I | *De unde provin cele zece ipoteze* | *Proveniența ipotezelor* |
| 2 | *De la coduri la concluzii statistice* | *Folosirea codurilor în inferența statistică* |
| 2 | *Influența unei informații străine de text* | *Influența informațiilor exterioare textului* |
| 2 | *Influența rezultatului așteptat asupra oamenilor* | *Influența rezultatului așteptat asupra codificatorilor umani* |
| 2 | *Ce preia și ce adaugă studiul* | *Elemente preluate și contribuții proprii* |
| 3 | *Toate seturile de date* | *Seturile de date* |
| 5 | *Măsurarea efectului pe care îl are recunoașterea orașului* | *Măsurarea efectului recunoașterii orașului* |
| 6 | *Ce este un test de regresie* | *Definiția testului de regresie* |
| 6 | *Ce se verifică* | *Obiectul verificărilor* |
| 6 | *Reproducere* | *Reproducerea rezultatelor* |
| 7 | *Ce constatare le poate deosebi* | *Constatări care diferențiază explicațiile* |
| 8 | O asociere statistică și capcanele ei: decesele și garnizoanele | Asocierea statistică dintre decese și garnizoane și sursele ei de eroare |
| 8 | *Un test care nu poate răspunde* | *Un test neconcludent: distrugerea arhivelor* |
| 8–12, 16 | *Patru feluri în care rezultatul poate înșela*; în capitolul 9, *Cinci feluri…* | *Surse posibile de eroare* |
| 8–18 | *Ce nu decide calculul* | *Aspecte care nu pot fi stabilite prin calcul* |
| 10 | Toate întâlnirile, nu numai incidentele: verificarea și deschiderea focului | Verificarea reciprocă și deschiderea focului: analiza tuturor întâlnirilor consemnate |
| 10 | *Alarmele și semnalele radar: ce nu a putut fi testat* | *Alarmele și semnalele radar: aspecte netestabile* |
| 11 | București. Ce se poate spune când autorul nu este cunoscut: studiu de caz pentru Ipotezele II și III | București. Analiza deceselor cu autor neidentificat: studiu de caz pentru Ipotezele II și III |
| 11 | *Ce adaugă cazul la Ipotezele II și III* | *Contribuția cazului la Ipotezele II și III* |
| 12 | *O verificare oferită de rechizitoriul din 2022* | *Verificarea pe baza rechizitoriului din 2022* |
| 12 | *Regula care rezultă* | *Regula metodologică rezultată* |
| 13 | *O concluzie falsă, produsă de mascare* | *Concluzie eronată produsă de mascare* |
| 13, 17 | *Alte trei feluri în care rezultatul poate înșela*; în capitolul 17, *Alte două feluri…* | *Alte surse posibile de eroare* |
| 14 | *Patru feluri în care absența poate înșela* | *Surse posibile de eroare în constatarea absenței* |
| 14 | *O afirmație verificată prin aceeași căutare* | *Verificarea unei afirmații conexe prin același procedeu* |
| 15 | *Patru feluri în care verificarea poate înșela* | *Surse posibile de eroare ale verificării* |
| 15 | *Un test care nu poate fi făcut: independența anchetelor* | *Un test imposibil de efectuat: independența anchetelor* |
| 16 | Proba cerută și proba găsită: intervenția sovietică | Proba necesară și proba identificată: intervenția sovietică |
| 17 | Un test retras: cronologia primelor focuri | Cronologia primelor focuri: un test retras |
| 17 | *De ce testul a fost retras* | *Motivele retragerii testului* |
| 18 | Un raport și limitele lui: consumul de muniție și focul necontrolat | Consumul de muniție și focul necontrolat: un raport orientativ și limitele lui |
| 18 | *Cinci feluri în care cifrele pot înșela* | *Surse posibile de eroare în interpretarea cifrelor* |
| 19 | *Ce se poate cere unui model de limbaj* | *Utilizări adecvate ale modelelor de limbaj* |
| 19 | *Ce nu se poate cere* | *Utilizări neadecvate* |
| 19 | *Un caz urmat de la întrebare la publicare* | *Studiu de caz: de la întrebarea de cercetare la publicare* |
| 19 | *Trei greșeli din care provin regulile* | *Trei erori care au fundamentat regulile* |
| 19 | *Lucrul fără cunoștințe de programare* | *Aplicarea metodei fără cunoștințe de programare* |
| 19 | *Precauții pentru fiecare profesie* | *Precauții specifice fiecărei profesii* |
| 20 | *Ce s-a putut verifica prin calcul* | *Rezultate verificate prin calcul* |
| Anexa D | Erată: ce s-a schimbat față de versiunile anterioare | Erată: modificări față de versiunile anterioare |

---

## Anexa E — Dosar documentar

Dosarul cuprinde materialul istoric reunit în timpul studiului: relatări, versiuni contradictorii și contraprobe, însoțite de trimiteri. El se adresează celor care cercetează evenimentele. Metoda și rezultatele statistice sau textuale pot fi evaluate fără el, iar contraprobele care limitează un verdict sunt rezumate în capitolul ipotezei. Dosarul nu propune o interpretare istorică nouă.

### E.1 (Capitolul 7) Argumentele celor patru explicații și folosirea anterioară a volumelor SRI

**Diversiunea noii puteri.** În formularea din 2022, acuzarea susține că o „minoritate politico-militară” a indus populația în eroare pentru a prelua și legitima puterea, iar comandanții armatei implicați în represiune au obținut impunitate (`OFF-2022, p. 80`). Argumentul central pornește însă de la efect: o „schimbare radicală și bruscă” a modului în care apar victimele „arată că o acțiune a stat la baza schimbării de paradigmă” (p. 250). Aceeași schimbare ar fi putut rezulta din lipsa de coordonare dintre unități și din înarmarea civililor. Acuzarea neagă prăbușirea comenzii: în armată, actul de comandă ar fi rămas „nealterat” (p. 78). Afirmația privește însă recunoașterea noii autorități la vârful ierarhiei, nu coordonarea unităților din teren, singura de care depinde explicația concurentă (capitolele 10 și 11). Nici cronologia nu permite departajarea celor două explicații. La București, primele focuri, între 18:30 și 19:00, precedă apariția televizată a lui Ion Iliescu, căreia acuzarea îi atribuie psihoza (p. 81, 124, 250), dar urmează primelor știri false, difuzate, potrivit aceluiași act, de la ora 15:30, sub controlul unui comandament militar (p. 279–280). Numai la Sibiu, unde rechizitoriul consemnează decese prin împușcare începând cu ora 12:00 (p. 66–67), focul este anterior tuturor alarmelor datate.

Elementul documentar cel mai important este un plan de difuzare a informațiilor despre inamic, datat 30 august 1989 și folosit într-o aplicație tactică, în care apar scafandri, desant aerian și „Subunităţi de cercetare-diversiune şi terorişti” (p. 258). Un ofițer de marină declară că a recunoscut în alarma primită la 23 decembrie, cu unele diferențe, un scenariu din acest plan (p. 245). Asemănarea poate fi explicată fie prin activarea deliberată a planului, fie prin interpretarea unor semnale nesigure potrivit unui model asimilat prin instruire; proba decisivă ar fi un ordin de difuzare, pe care rechizitoriul nu îl citează. Mărturia comandantului garnizoanei Brașov ilustrează aceeași limită: avertizat de conducerea armatei că orașul va fi atacat cu tancuri și elicoptere, el a trimis două aparate în recunoaștere și a constatat că zvonurile, „propagate pe linie militară”, nu se confirmă (p. 232). Pentru cele mai multe alarme este atestată originea militară, nu și cunoașterea falsității lor de către cei care le transmiteau.

Trei mărturii se apropie mai mult de o probă a cunoașterii falsității alarmelor, fiecare la alt nivel. La Târgoviște, un ofițer relata un ordin de a simula un atac asupra propriei unități (p. 292), iar locțiitorul comandantului, o alarmă a cărei falsitate o dedusese singur, transmisă de generalul Nicolae Militaru, ministrul apărării, și repetată la cererea martorului (p. 293). La sediul MApN, un reprezentant al CFSN la minister susținea că generalul Victor Stănculescu știa că zvonurile de la Televiziune fuseseră infirmate și refuzase să informeze redacția (p. 282). Ele ar dovedi, în ordine, o simulare locală, transmiterea unei informații false și tolerarea unor știri false; niciuna nu dovedește că alarmele au fost lansate la nivel național de persoane care le știau neadevărate. Declarațiile datează din 2006–2018, iar pentru fiecare fapt există un singur martor. Aceste mărturii sporesc plauzibilitatea explicației prin diversiune, fără să o demonstreze. Indiciile privind cele trei coloane chemate la sediul MApN sunt discutate în Anexa E.7.

**Contrarevoluția Securității.** Dintre probele aflate în corpus, cea mai puternică este cazul Turda, unde Raportul Senatului descrie, în condiții de ceață intensă, focuri „foarte precise, vizând în special, capul şi gâtul victimelor”, trase din exteriorul unității (Partea VII, L848), descriere al cărei izvor militar este indicat în concluziile secțiunii (L865). Parchetele militare au atribuit însă aceleași victime focului dintre militarii aflați în incinta unităților (`OFF-2019-I, p. 208`; Anexa E.2). La sediul MApN, patru dintre cei cinci studenți militari uciși au fost loviți în cap, iar într-unul dintre cadavre s-a găsit, potrivit Raportului, un glonț atipic pentru dotarea armatei (Partea IV, L593). În corpus nu au fost identificate însă probe materiale ale unei acțiuni organizate: potrivit acuzării, niciunuia dintre cei 1.425 de suspecți, între care 547 din Securitate și 253 din Ministerul de Interne, nu i s-a dovedit calitatea de terorist (`OFF-2022, p. 248, 301`). Valoarea probatorie a acestei absențe depinde de calitatea anchetelor (Anexa E.10) și este discutată în capitolul 18. Ursu, Hodor și Thomasson invocă și alte documente: planul „luptei de rezistență”, declarația din ianuarie 1990 a generalului Iulian Vlad, inventarele armamentului predat și rapoarte militare din 1990 și 1991 (Ursu, Hodor și Thomasson 2018, p. 33–34, 59, 76–78; Thomasson 2025, p. 78–83). Aceste documente nu au fost verificate în studiul de față. Potrivit pasajelor citate, ele atestă suspiciuni, existența unor arme și o convingere instituțională, dar nu stabilesc legătura dintre o armă, un trăgător și o victimă. Chestiunea ar putea fi decisă printr-un tabel care să indice, pentru fiecare victimă, calibrul stabilit prin expertiză.

**Intervenția străină.** Creșterea intrărilor de cetățeni sovietici în decembrie 1989 (Partea I, L288) atestă o prezență, nu o acțiune armată. Rechizitoriul din 2022 afirmă că „Nu există nicio probă juridică” a unei participări armate străine la inducerea în eroare (p. 304). Ipoteza este tratată în capitolul 16.

**Panica și focul între unități proprii.** Explicația este susținută de incidente în care ambele părți sunt identificate; limita ei este prezentată în capitolul 7.

**Folosirea anterioară a volumelor SRI.** O parte dintre date provin din volumele SRI, accesibile publicului din decembrie 2022, după al doilea rechizitoriu și după cele mai multe dintre lucrările citate în capitolul 7. Studiul folosește aceste volume mai ales pentru efectivele Securității pe județe (Ipoteza I) și pentru Galați și Prahova (Ipoteza II). După declasificare, volumele au fost folosite pentru cifre și documente izolate. Marius Mioc (2022) a publicat totalurile efectivelor din volumul 9, iar Mădălin Hodor (2023) le-a comentat; Dan Vătăman (2023) și Andrei Ursu, împreună cu Mihai Dănilă (2026), citează documente izolate. Căutarea efectuată până la 27 decembrie 2026 nu a identificat o analiză sistematică a celor 13 volume și nici un test statistic al distribuției cadrelor pe județe. Ea nu a putut cuprinde cărțile apărute după 2022 fără text public, tezele de doctorat și o parte dintre reviste.

### E.2 (Ipoteza II) Cele trei perechi de orașe

**Perechea A: Brăila și Galați.** Comparația urmează logica cazurilor cât mai asemănătoare: două orașe aflate la 20 km distanță, expuse acelorași emisiuni ale Televiziunii, dar cu bilanțuri net diferite după 22 decembrie (35 de morți în județul Brăila, 2 în județul Galați; Anexa A.1). Efectivele teritoriale ale Securității nu explică diferența, întrucât raportul este invers celui așteptat: Galațiul avea 147 de cadre, cu 55% mai multe decât Brăila (95). Explicația variației trebuie căutată în modul în care a fost gestionat transferul de autoritate din 22 decembrie.

La Galați, preluarea Securității de către armată a avut un caracter instituțional. Armamentul a fost inventariat și, în după-amiaza de 22 decembrie, predat UM 01247, pe bază de proces-verbal. Un comandament militar s-a instalat în sediul Securității, ale cărei cadre au rămas la dispoziția armatei până la 30 decembrie, prezente între orele 8:00 și 16:00 și consemnate la domiciliu în restul timpului (Vol. 2, L17584–17617). Relatarea provine de la instituția vizată și nu precizează dacă civilii dețineau arme.

Autoritatea nu era însă unitară nici la Galați: noul comandant al garnizoanei i-a reținut, între 24 și 29 decembrie, pe președintele consiliului local și pe alți membri ai acestuia. Cele două decese prin împușcare s-au produs în noaptea de 26 spre 27 decembrie, unul în timpul focurilor trase din două unități vecine, celălalt la un baraj unde trecerea autoturismului fusese anunțată (`ORD-2010, ep. 103`). Condițiile C1 și C4 erau îndeplinite numai parțial, dar incidentele au rămas izolate.

La Brăila, Raportul Senatului descrie o fragmentare a autorității pe trei planuri. Comandantul Securității a dispus, în jurul orei 14:00, plecarea la domiciliu a lucrătorilor operativi, măsură care a accentuat suspiciunea armatei; comanda militară s-a împărțit între comandantul garnizoanei, Centrul Militar Județean și gărzile patriotice, care deplasau efective fără informare reciprocă; iar armamentul a fost distribuit civililor pe baza buletinului de identitate, fără evidența primitorilor. Consecințele sunt ilustrate de incidentul din noaptea de 26 spre 27 decembrie, când militari ai UM 01478 au deschis focul asupra unei subunități proprii, pe care o considerau teroristă, provocând moartea a cinci militari și a doi civili. Subunitatea fusese amplasată fără anunțarea unității vecine (`ORD-2010, ep. 102`, cu altă compoziție a victimelor). Raportul califică absența conducerii unice și a legăturilor dintre unități drept „factori decisivi ai incidentelor care s-au produs” (Partea VII, L160–192), dar consemnează totodată focuri trase de persoane rămase neidentificate. Comparația susține o ipoteză privind condițiile de amplificare a violenței, nu una privind originea ei.

Două elemente reduc valoarea demonstrativă a comparației. În primul rând, Brăila este codificată drept garnizoană majoră, iar Galațiul nu, astfel încât perechea diferă și prin factorul structural examinat în capitolul 8. În al doilea rând, 25,7% sau 34,3%, după sursă, dintre cele 35 de decese înregistrate în județul Brăila după 22 decembrie s-au produs într-un singur episod, din seara de 23 decembrie: după anunțuri repetate despre un atac aerian iminent, un ofițer a tras involuntar cu muniție trasoare, iar reacția dispozitivului a fost „instantanee”; au murit 9 civili (`OFF-2022, p. 246`) sau 12 persoane (`ORD-2010, ep. 102`). Rechizitoriul nu pune episodul în legătură cu distribuirea armelor sau cu fragmentarea comenzii; Raportul precizează însă că militarii nu aveau cunoștință de unitățile aflate în clădirile alăturate (Partea VII, L183–184), ceea ce privește condiția C4.

**Perechea B: Brașov și Prahova.** Aceasta este singura pereche în care ambele județe au garnizoane majore, iar efectivele teritoriale ale Securității sunt aproape egale (194 și 190 de cadre). După 22 decembrie, rechizitoriul din 2019 înregistrează 68 de morți în județul Brașov și niciunul în Prahova; statistica Institutului Revoluției Române consemnează în Prahova un deces la 22 decembrie și unul la 26 decembrie (Marin 2010, p. 14).

În Prahova, aproape toate cadrele Securității s-au prezentat până la ora 19:00 din 22 decembrie, iar a doua zi, la 8:00, erau prezente toate; misiunile li se transmiteau printr-un singur reprezentant al armatei (Vol. 7, L1983–1996, L2140–2144). Acest canal nu echivala cu o comandă unică (C1): de mai multe ori, două formațiuni alertate separat au ajuns față în față, iar la Sinaia un echipaj a fost reținut deoarece a refuzat ordinul comandantului garnizoanei (L2115–2137). Conflictele au fost evitate, la Târgșor și Negoiești, prin contact direct, iar la Hipodromul Ploiești, unde s-a tras de două ori asupra unor blindate proprii, prin hotărârea echipajelor de a nu executa ordinul de ripostă (L2018–2095). Relatarea provine dintr-o notă a SRI, favorabilă fostei Securități, care nu consemnează distribuirea de arme către civili, dar semnalează lângă sediul Inspectoratului „un grup de tineri” cu „arme de diferite tipuri”, de proveniență neindicată (L2100–2107); condiția C2 nu poate fi considerată îndeplinită. Absența deceselor are și o explicație concurentă: în seara de 22 decembrie, regimentul mecanizat din Ploiești primise ordin să își trimită forțele la București (`OFF-2022, p. 106`); alte unități au rămas însă în județ, unde evitarea confruntărilor a continuat.

La Brașov, comandantul garnizoanei fusese ales și președinte al consiliului local; formal, comanda era deci unică (Partea VII, L299, L302; `OFF-2022, p. 229`). La preluarea sediului Securității a fost luat în evidență numai personalul prezent; șeful Securității județene a raportat că circa 40 de lucrători lipseau, fiind în misiune, iar o parte dintre ei s-au prezentat începând cu 23 decembrie (L297–298). Comisia estimează la aproximativ 1.000 numărul civililor înarmați din centrul orașului, dintre care 595 cu arme primite de la UM 01107 (L303–315). După primul foc, tras în jurul orei 2:30, a urmat „o reacție în lanț a apărătorilor”, care „au deschis foc necontrolat și neordonat”, fără „legături sigure și stabile între subunitățile aflate în dispozitiv”. Până la 6:30 au murit 39 de persoane (L316–328), adică 57,4% dintre cele 68 de decese înregistrate în județ după 22 decembrie de rechizitoriul din 2019.

Originea primului foc este disputată. Raportul reține mai multe versiuni, între care focul unui militar asupra unui autoturism și cel al unui civil dintr-o patrulă asupra unor persoane care purtau o bancă (L316–328); Parchetul o reține pe a doua (`OFF-2022, p. 229–231`). Relatarea civilului care a tras nu este însă constantă: în 1990, acesta afirma că primul foc venise dinspre Consiliul Județean (p. 234), iar în extrasul din 2006 menționează șase bărbați înarmați (p. 236). Ordonanța din 2010 plasează distribuirea celor aproape 600 de arme după deschiderea focului (`ORD-2010, ep. 67`), iar Raportul, înaintea lui (L305–310), deși un martor citat de acesta afirmă contrariul (L292). Raportul consemnează totodată, în parte după un documentar al MApN din 1992, focuri din locuri precis stabilite și răni atribuite unor trăgători profesioniști (L323–324), pe care Parchetul nu le confirmă material (p. 230–232).

La Brașov, dacă versiunea ordonanței din 2010 este exactă, distribuirea celor aproape 600 de arme este ulterioară deschiderii focului, deși unii civili luaseră arme din sediul Securității între orele 13:30 și 14:30 (Partea VII, L292–294), iar membri înarmați ai gărzilor patriotice se aflau în centru din după-amiaza de 22 decembrie (`ORD-2010, ep. 67`). Pentru condiția C2 nu poate fi exclusă inversarea relației cauzale (Anexa A.2): deschiderea focului ar fi dus la înarmarea civililor, și nu înarmarea civililor ar fi amplificat violența.

**Perechea C: Cluj-Napoca și Turda.** Cele două orașe, aflate la 30 km distanță, aparțineau aceluiași județ și zonei de responsabilitate a Armatei a 4-a. După 22 decembrie, la Cluj-Napoca nu s-a mai înregistrat niciun deces, iar la Turda s-au înregistrat 12 sau 13, în funcție de sursă. La Cluj-Napoca, în cursul zilei de 23 decembrie, comandamentul armatei a primit peste 60 de informații despre persoane suspecte, verificate în majoritate telefonic sau prin patrule (Partea V, L264–268). Focurile unor persoane neidentificate au rănit ușor un militar, fără să declanșeze o ripostă generalizată (L269, L278). Rechizitoriul din 2022 explică numărul redus al victimelor, două persoane rănite, prin faptul că „civilii înarmați” au lipsit (`OFF-2022, p. 246`), pe când parchetele militare considerau neînarmarea populației numai „una din explicaţiile posibile” (`OFF-2019-I, p. 208`). Raportul Senatului consemnează, dimpotrivă, că civilii dețineau arme, a căror strângere a fost ordonată la 24 decembrie, și că cinci întreprinderi primiseră muniție de război în seara precedentă (L279, L288). Potrivit SRI, cadrele Securității plecaseră la domiciliu la 22 decembrie, ora 15:00, ca la Brăila, și au revenit a doua zi dimineață, când au fost integrate forțelor armatei și consemnate în sediu (L348; pentru o versiune contrară, tabelul din Anexa A.2). La Turda, din dispoziția președintelui comitetului local al FSN, civilii au rupt sigiliile sălilor de armament ale Securității și au distribuit armele pe bază de buletin (Partea VII, L844).

Cronologia și identitatea victimelor nu confirmă însă că înarmarea civililor a fost cauza principală. Potrivit Raportului, primii doi militari au fost uciși la UM 01291 în noaptea de 22 spre 23 decembrie, în jurul orei 2:00, înaintea tirurilor generalizate din oraș, loviți în cap, în condiții de ceață densă, de focuri trase din afara unității; cazuri asemănătoare s-au repetat până la 24 decembrie (L846–853). Dintre cei 13 morți, 7 erau militari (L865–866), iar Raportul, care trimite aici la un documentar militar din 1994 (L864–865), apreciază că acțiunile s-au concentrat exclusiv asupra unităților militare și a împrejurimilor lor. Aprecierea provine, cel puțin parțial, de la armată, a cărei versiune este una dintre cele două confruntate aici.

*Sinteza Parchetelor Militare* (1990–1994) formulează explicația opusă: cele 13 decese și 21 de răniri „au survenit ca urmare a schimburilor de focuri dintre militarii aflaţi în incinta unităţilor, pe fondul lipsei de cooperare şi a stresului” (`OFF-2019-I, p. 208`). Potrivit rechizitoriului din 2019, comisia senatorială a folosit acest document (`OFF-2019-I, p. 184`), iar Raportul preia de la procuratură aceleași cifre (Partea V, L399), dar nu și explicația. Rechizitoriul din 2022 nu mai menționează aceste decese (`OFF-2022, p. 68`). Niciuna dintre versiuni nu citează o expertiză, iar ordonanța din 2010 nu stabilește autorul celor două decese pe care le examinează (`ORD-2010, ep. 109`). În versiunea armatei, condițiile C1–C4 pot explica extinderea tirurilor, nu și aceste decese; în versiunea parchetelor, lipsa verificării reciproce (C4) ar fi una dintre cauzele lor.

**Verificarea alarmelor în Prahova.** În noaptea de 22 spre 23 decembrie, trei autoblindate trimise în nordul Ploieștiului împotriva unor parașutiști au întâlnit o subunitate a armatei aflată în marș spre București. A doua zi, un echipaj trimis să apere penitenciarul Târgșor, a cărui conducere fusese avertizată că va fi atacată, a luat legătura cu aceasta înainte de a intra în dispozitiv și a fost reținut două ore pentru verificări. În noaptea următoare, între Negoiești și Strejnic, luptători ai Batalionului de securitate și ai USLA s-au aflat față în față cu un tanc și un camion ale Regimentului motorizat Negoiești, până când comandanții au stabilit, discutând direct, că niciunul nu fusese informat despre prezența celuilalt. La Combinatul Petrochimic Teleajen, confruntarea cu gărzile patriotice a fost evitată, de asemenea, prin dialog (Vol. 7, L2018–2095).

La Hipodromul Ploiești s-a tras de două ori asupra a două autoblindate, iar dispeceratul Inspectoratului a ordonat riposta; echipajele, apreciind că focul provine de la un baraj al studenților, nu au executat ordinul (L2068–2085).

Comportamentul la București al unui regiment din aceeași garnizoană arată că rezultatul nu depinde de o trăsătură permanentă a unităților. În noaptea de 22 spre 23 decembrie, efective ale unei unități din Ploiești au deschis focul asupra militarilor din Televiziune, pe care îi considerau teroriști (`OFF-2022, p. 207`). Un militar al `UM 01065` Ploiești declară că subunitatea sa înaintase trăgând spre Parcul Herăstrău fără o țintă precisă și fără să fi fost atacată, iar apoi a fost ea însăși ținta unor focuri venite dinspre Consulatul sovietic, care au ucis un militar (p. 210).

### E.3 (Ipoteza II) Comanda la nivel central: titularii și divergențele surselor

Condiția C1 constă în existența unei comenzi unice și efective. La nivel central, ea poate fi verificată indirect: dacă o asemenea comandă a existat, documentele ar trebui să indice, pentru fiecare funcție, aceeași persoană și același moment al schimbării. Figura 41 prezintă titularii pe zile, de la 21 la 31 decembrie. Intervalele și fragmentele din surse pe care se sprijină se află în `date/comanda_centrala_1989.csv`; lățimea zilelor în figură nu este proporțională cu durata lor.

![Figura 41 — Titularii funcțiilor de conducere la nivel central, 21–31 decembrie 1989, și intervalele în care sursele nu concordă](../figuri/scheme/e3.png)

**Succesiunea la conducere.** Potrivit rechizitoriului din 2022, Nicolae Ceaușescu a pierdut puterea la 22 decembrie, la ora 12:06, iar Ion Iliescu a devenit conducător politico-militar la ora 16:00 (`OFF-2022, p. 46, 76`); între timp, prerogativele comandantului suprem ar fi fost preluate de conducerea Ministerului Apărării Naționale (p. 51). Guvernul a fost demis prin comunicatul CFSN, citit în jurul orei 22:30 (`OFF-2022, p. 71`; Monitorul Oficial nr. 1/1989, L95). Numirile prin decret încep la 26 decembrie, cu prim-ministrul Petre Roman și cu ministrul apărării (Decretele CFSN nr. 1 și 3/1989), și continuă la 28 decembrie, cu șeful Marelui Stat Major, Vasile Ionel, și cu ministrul de interne, Mihai Chițac (Decretele CFSN nr. 20 și 22/1989). Pentru intervalul dintre demiterea guvernului și această ultimă numire, sursele folosite nu indică un ministru de interne.

**Data numirii ministrului apărării.** Raportul Senatului o plasează în dimineața zilei de 23 decembrie și, în alt pasaj, la prânz, cu îndeplinirea formelor legale a doua zi (Partea IV, L605, L899). Virgil Măgureanu indică seara de 23 decembrie (`OFF-2019-I, p. 240`), iar Ion Iliescu, seara de 24 (`ORD-2015, p. 382`). Rechizitoriul din 2022 îl consideră pe Nicolae Militaru ministru de fapt din 23 decembrie, dar precizează că decretul de numire a fost emis la 27 decembrie (p. 271). Decretul este însă datat 26 decembrie; la 27 decembrie a fost publicat (Decretul CFSN nr. 3/1989). Intervalul dintre prima și ultima dată indicată pentru preluarea funcției este de circa o zi și jumătate, iar cel dintre prima dată și decret, de trei zile. Nici identitatea titularului anterior nu este stabilită cu certitudine. Potrivit aceluiași act, Victor Atanasie Stănculescu fusese numit de Nicolae Ceaușescu la 22 decembrie, în jurul orei 10, „fără emiterea unui decret” (`OFF-2022, p. 69`), iar Ion Iliescu a declarat că în aceeași zi armata era „fără ministru” (`ORD-2015, p. 381`).

**Conducerea operațiilor și Marele Stat Major.** În noaptea de 22 spre 23 decembrie, generalii Ștefan Gușă și Iulian Vlad au condus acțiunile militare din sediul Comitetului Central (Partea IV, L557), pe care primul l-a părăsit în după-amiaza zilei de 23 (L582). Un martor din fosta Securitate afirmă că aflase de la generalul Vlad că ordinele transmise atunci din sediul Ministerului Apărării Naționale, prin generalul Nicolae Eftimescu, contraveneau celor date de generalul Gușă (`OFF-2022, p. 98`); declarația este deci indirectă și nu indică ore. Raportul Senatului arată că Ștefan Gușă a rămas șef al Marelui Stat Major până la 28 decembrie, dar că nu și-a mai exercitat funcția din 24 (Partea IV, L605), în timp ce o opinie separată plasează înlocuirea lui chiar la 24 decembrie (Opinii separate, L1411).

**Conducerea și subordonarea Securității.** Până la desființarea Departamentului Securității Statului, prin decretul din 30 decembrie (Decretul CFSN nr. 33/1989), sursele consultate nu indică un act prin care Iulian Vlad să fi fost înlocuit; menținerea lui ca titular în figură este o deducție, nu o constatare a surselor. Un martor din fosta Securitate a declarat că primul care a preluat conducerea unităților după 22 decembrie a fost generalul Gheorghe Logofătu, fără să indice ziua (`OFF-2022, p. 23`). La 31 decembrie, Gelu Voican Voiculescu a fost numit comandant al fostelor structuri (p. 103). Trecerea Securității în subordinea Ministerului Apărării Naționale a fost decretată la 26 decembrie (Decretul CFSN nr. 4/1989), dar fusese anunțată mai devreme: o comunicare telefonică în acest sens este consemnată la Brașov la 22 decembrie, ora 17:00 (Partea VII, L381), iar un comunicat publicat la 25 decembrie prevedea integrarea unităților Ministerului de Interne (Monitorul Oficial nr. 2/1989, L99).

**Aprecierile Parchetului.** Două acte ale aceleiași instituții descriu diferit comanda. Ordonanța din 2015 afirmă că ea nu era „concentrată în mâinile unei singure persoane, ci disipată între generalii Guşă Ştefan, Atanasie Victor Stănculescu şi Nicolae Militaru” (`ORD-2015, p. 381`). Rechizitoriul din 2022 numește ministerul „unica instituţie neafectată de vidul de putere” (`OFF-2022, p. 76`). În același sens, Virgil Măgureanu a susținut că „la armată nu a existat un gol de putere”, deoarece generalul Stănculescu a condus-o până la numirea lui Nicolae Militaru (`OFF-2019-I, p. 240`).

**Consecințe pentru ipoteză.** Sursele nu atestă o comandă unică la nivel central între 22 și 24 decembrie. Constatarea este compatibilă cu Ipoteza II, dar nu o probează: ea nu stabilește ordinele ajunse în fiecare oraș și nici dacă divergența lor a produs victime. Ordonanța din 2015 a fost infirmată, iar declarațiile au fost date la mulți ani după evenimente. Relațiile dintre persoane și instituții, inclusiv afilierile atribuite de martori, sunt prezentate pe pagina actorilor de pe site, cu sursa fiecăreia și, unde a fost identificată, cu contraproba; ele nu sunt folosite ca probe în lucrare.

### E.4 (Ipoteza III) Controlul rețelelor de comunicații după 22 decembrie

**Legăturile: neorganizate și întrerupte.** Potrivit ipotezei, legătura trebuie să lipsească în momentul contactului, iar un ordin de intervenție trebuie să rămână fără urmări acolo unde verificarea era posibilă. Cazul Arad permite compararea celor două situații în interiorul aceluiași județ. Toate legăturile telefonice fuseseră întrerupte din ordinul comandantului diviziei (Partea VII, L134). Dintre unitățile chemate să îl elibereze pe comandantul garnizoanei, cea din Gai a reușit să ia legătura cu el și nu s-a mai deplasat; cea din Ineu a pornit spre oraș, și-a schimbat traseul auzind că se trage și a fost ținta unor focuri trase de la etajele superioare ale unor blocuri; în schimbul de focuri care a urmat, un militar a fost ucis de autori neidentificați (L133, L139). Comparația nu constituie însă un test propriu-zis: Raportul nu precizează dacă și această unitate încercase să îl contacteze, iar focul nu a provenit, potrivit informațiilor disponibile, de la forțe proprii. Cele trei întâlniri din județul Arad, prezentate în capitolul 10, au același sens. Focul dintre tancuri, dintre care unele fuseseră trimise de la Lipova fără anunțarea unităților din oraș, a fost evitat, după aprecierea Raportului, probabil numai pentru că cei doi comandanți se cunoșteau (L138), iar cel de la Moneasa, pentru că ordinul a fost contramandat în ultimul moment (L132). Recunoașterea reciprocă putea deci opri un incident. Cazurile provin însă dintr-o singură sursă, dintre cele trei întâlniri numai cea a tancurilor este plasată în timpul întreruperii, iar frecvența mecanismului nu poate fi estimată pe baza lor.

Întreruperea legăturilor telefonice nu este suficientă pentru a explica luptele din prima noapte, ceea ce impune o precizare a ipotezei. Raportul o plasează, pentru legăturile guvernamentale cu județele, la 23 decembrie; numai rețelele Securității și ale Ministerului de Interne au fost vizate încă din după-amiaza de 22 decembrie, potrivit unor surse care nu concordă între ele. Măsura putea fi, așadar, contemporană cu luptele din noaptea de 22 spre 23 decembrie de la București și Brașov, dar niciuna dintre sursele consultate nu o pune în legătură cu un incident din acel moment. Confruntarea de la Sibiu precedă atât întreruperea, cât și alarmele televizate; dintre elementele mecanismului, acolo este atestată numai lipsa coordonării dintre unități (Partea VI, L132). Pentru București și Brașov, sursele descriu altă deficiență: legături care nu fuseseră organizate. La Brașov, stațiile radio aduse de unități rămăseseră în vehicule, deoarece nu se stabiliseră frecvența și parolele (`ORD-2010, ep. 67`); la sediul MApN, forțele aduse în sprijin „nu au avut asigurate comunicațiile militare” (`OFF-2022, p. 152`), iar potrivit stenogramei din 6 ianuarie 1990, ofițeri ai ministerului denunțau „un dispozitiv fără legături de transmisiuni” și morți căzuți „din gloanţele propriilor lor camarazi” (p. 94). Factorul comun este imposibilitatea verificării între unități, la care întreruperea legăturilor telefonice a putut contribui cel mai devreme din după-amiaza de 22 decembrie.

Din 23 decembrie, întreruperea a putut agrava această deficiență în județele în care se produceau incidente. Potrivit Raportului Senatului, ea a fost aprobată de generalul Ștefan Gușă, șeful Marelui Stat Major, la propunerea generalului de securitate Stelian Pintilie, pentru izolarea echipamentelor de ascultare ale Securității și „evitarea acţiunilor de diversiune”, iar conducerea Ministerului Transporturilor și Telecomunicațiilor a întrerupt, pentru mai multe zile, legăturile guvernamentale și ale Ministerului de Interne dintre București și județele „unde existau evenimente” (Partea VII, L134). O măsură pe care Raportul o prezintă drept una de protecție și al cărei autor este disputat a afectat astfel canalele prin care centrul putea confirma sau dezminți o alarmă.

Afirmația rechizitoriilor că toate comunicațiile „au aparținut exclusiv MApN” începând cu 22 decembrie (`OFF-2019 L3123–3138`; `OFF-2022, p. 302–304`) este confirmată numai în parte de probele citate. Declarația că legăturile armatei „au rămas integre” (p. 302) este compatibilă cu lipsa legăturilor din teren dacă privește comandamentele: acestea puteau transmite alarme, dar unitățile nu puteau verifica reciproc identitatea forțelor care se apropiau. Angajați ai centralei din Drumul Taberei declară că au întrerupt circuite ale Securității și au instalat linii directe între unitățile armatei din noaptea de 22 decembrie, dar mărturiile diferă în privința legăturilor „T.O.”: o centralistă declară că le-a repus în funcțiune, un electromecanic, că nu le-a mai refăcut (`OFF-2022, p. 303`). La Mangalia, rețelele miliției, Securității și contrainformațiilor au fost neutralizate la 22 decembrie, ora 18:00 (p. 304); în după-amiaza aceleiași zile, comandamentul aviației militare hotărâse și întreruperea legăturilor telefonice ale USLA (p. 114).

Autorul deciziei este disputat. Raportul Senatului o atribuie generalilor Stelian Pintilie, adjunct al ministrului telecomunicațiilor, și Ștefan Gușă și consemnează pentru generalul Victor Stănculescu, prim-adjunct al ministrului apărării, numai desființarea unor telefoane speciale (Partea VII, L134). Două declarații date în fața comisiei senatoriale indică însă decizia acestuia din urmă, divergență pe care Raportul nu o semnalează: generalul Iulian Vlad, șeful Departamentului Securității Statului, afirma în 1993 că legăturile Securității cu teritoriul fuseseră întrerupte „din 22 decembrie, după-amiaza, până în 25 decembrie”, iar comandantul trupelor de transmisiuni ale MApN, în 1994, că planul de întrerupere, stabilit la 22 decembrie cu generalul Stănculescu, menținea în funcțiune numai legăturile armatei (`OFF-2019-I, p. 281–282`). Ambele provin de la părți interesate, la patru, respectiv cinci ani după fapte. Notele SRI atestă întreruperea legăturilor telefonice ale Securității la Brăila, între 23 și 28 decembrie, și în Gorj, din dimineața zilei de 23 decembrie (Vol. 7, L1352–1354, L1562–1565).

Alte date indică o preluare treptată a controlului asupra rețelelor. În seara de 22 decembrie, în jurul orei 23:30, potrivit unei note a șefului de stat major al aviației militare, transcrise în Raport, generalul Iulian Vlad folosea încă telefonul guvernamental (Partea VIII, L131), deși, potrivit propriei declarații, legăturile Securității cu teritoriul fuseseră întrerupte din după-amiaza acelei zile, iar în noaptea de 23 spre 24 decembrie echipajele USLA transmiteau prin radio către propria bază (`OFF-2022, p. 157–159`). Documentarul MApN din 1994, reprodus de Raportul Senatului, plasează întreruperea rețelei guvernamentale la 25 decembrie, ora 11:00, și scoaterea din funcțiune a punctelor de interceptare ale Ministerului de Interne în aceeași zi, la ora 22:00 (Partea IV, L632–635); un angajat al telecomunicațiilor situează însă întreruperea rețelei guvernamentale printre „primele măsuri luate” (`OFF-2022, p. 303`). Originea exclusivă a dezinformării ar trebui, de aceea, demonstrată separat pentru fiecare rețea și interval.

### E.5 (Ipoteza III) Semnalele radar și limitele explicației prin sistemul `Almaz-2`

**Semnalele: în majoritate false, origine nestabilită.** Semnalele radar susțin ipoteza numai dacă au fost false și au provocat o reacție înaintea verificării; originea lor privește explicația concurentă, a unei diversiuni coordonate. În privința primului aspect, rechizitoriile și Raportul Senatului concordă: cele mai multe ținte aeriene erau simulate. Raportul menționează peste 1.900 de semnale între 22 și 25 decembrie și consemnează că specialiștii și-au întărit, începând din 23 decembrie, convingerea privind caracterul lor artificial (Partea VIII, L120, L128); două documente militare, din 1990 și 1991, indică totalul de 1.336 (paragraful *Numărul țintelor*). Acordul nu constituie o confirmare multiplă, deoarece Partea VIII a Raportului reia, în 16 pasaje, o sinteză militară din 1991 (capitolul 12).

În privința reacției, proba cea mai apropiată de un test este comparația dintre două regimente de rachete. Potrivit unui ofițer de rachete, regimentul din București, trecut pe frecvența de război, a constatat absența țintelor de pe ecrane și nu a lansat nicio rachetă, pe când cel din Craiova, care nu a efectuat verificarea, a lansat 27 (`OFF-2022, p. 265`). Pentru Craiova, Raportul consemnează un număr apropiat, dar de ținte, nu de rachete: 28 de ținte combătute cu rachete la 23 și 24 decembrie (17 și, respectiv, 11; Partea VII, L744–746), deși după noaptea de 22 spre 23 decembrie se ordonase încetarea tragerilor cu rachete (Partea VIII, L130). Martorul, care cunoaște ordinul numai indirect, adaugă că trecerea pe această frecvență fusese interzisă de conducerea Comandamentului Apărării Antiaeriene a Teritoriului (CAAT) și că asupra comandantului din București s-au exercitat presiuni pentru lansare; un alt martor declară numai că trecerea nu a fost ordonată (`OFF-2022, p. 263–265`). Diferența nu se reduce, așadar, la opoziția dintre o alarmă verificată și una acceptată fără verificare. Dacă interdicția se confirmă, verificarea a fost împiedicată de comandamentul central, fapt care ar putea fi stabilit pe baza ordinelor de zi ale regimentelor (p. 266).

Originea semnalelor rămâne disputată. Ambele rechizitorii atribuie diversiunea unor forțe interne, iar cel din 2022 precizează că acestea aparțineau MApN (`OFF-2019 L3699–3718`; `OFF-2022, p. 267`); Raportul favorizează explicația printr-o acțiune externă coordonată cu una internă, dar admite că acțiunile aeriene au fost declanșate, „real sau imitat”, din interiorul țării (Partea VIII, L117–118, L142). Atribuirea din 2022 se întemeiază pe dotarea armatei cu sisteme `Almaz`, pe exercițiile cu ținte false din 1989 și pe declarații (`OFF-2022, p. 262–266`), nu pe o expertiză tehnică. Probele stabilesc că simularea din interior era posibilă, nu și autorul acesteia. În volumul integral din 2019 se admite că nu s-au obținut „probe certe din care să rezulte cine anume a dispus declanşarea diversiunii radio-electronice” (`OFF-2019-I, p. 352`), rezervă pe care volumul public din 2022 nu o reia.

Declarațiile pe care Parchetul le consideră „în deplină concordanță” (`OFF-2022, p. 266`) diferă între ele: un general de aviație afirmă numai că „este posibil” ca sistemul `Almaz` să fi generat ținte (p. 263), deși interpretează coincidența apelurilor cu țintele drept o regizare din interior (p. 262); alți doi martori indică imitatoarele din dotarea stațiilor, dintre care unul admite și participarea „unor specialişti sovietici veniţi în ţară ca turişti” (p. 266), iar o sinteză a Comandamentului Apărării Antiaeriene reține forțe interne „şi, probabil, forţe externe” (p. 269). Sinteza din 1991 menționează „forţele ostile Revoluţiei” și „elementele teroriste” care ar fi acționat „după un plan detaliat”, fără să le identifice, și enumeră mijloace diferite, inclusiv elicoptere și aeronave proprii neanunțate (`CAAT-1991, p. 185–189`); documentul a fost întocmit de Marele Stat Major, împreună cu specialiști ai comandamentului ale cărui trageri erau în discuție. Un studiu militar din 1990 explică bruiajul prin elicoptere dotate cu mijloace de bruiaj, dar avertizează că asemenea concluzii „au însă la bază şi ipoteze neverificate” (`ICTM-1990, p. 84`), rezervă care nu privește constatarea bruiajului. Nici opiniile specialiștilor armatei nu concordau: la transmiterea studiului, statul-major al CAAT a cerut eliminarea ipotezei privind elicoptere venite din exterior, pe motiv că „nu corespunde cu realitatea” (`ICTM-1990, p. 81`). Rechizitoriul din 2022 nu menționează acest dezacord.

Principalul argument împotriva explicației prin sistemul `Almaz-2` este bruiajul radiolocatoarelor de la bordul avioanelor de vânătoare (Partea VIII, L129), pe care acest sistem, descris ca o interfață la sol, nu îl explică în mod evident. Rechizitoriul citează același studiu militar din 1990 pentru a susține că avioanele au descoperit ținta cu radarul propriu (`OFF-2022, p. 260–261`), dar elimină, fără a marca omisiunea, constatarea că nu s-a putut trage „deoarece radarul sărea din regimul de încadrare”, ceea ce indica existența bruiajului (`ICTM-1990, p. 83`). Ineficiența aparatului la mică înălțime constituie numai o explicație parțială, care nu clarifică semnalizarea „bruiaj activ” din cabină (Partea VIII, L129). Benzile magnetice cerute de procurori în anii 1990 fuseseră declarate distruse (*Sinteza*, p. 304–305); verificarea tehnică pe baza acestor înregistrări nu mai este, prin urmare, posibilă.

Trecerea de la semnal radar la luptă terestră este etapa cel mai puțin documentată. Legătura dintre semnalul fals și focul între forțe proprii este atestată numai în cazul unor aeronave: potrivit declarației unui pilot, la 23 decembrie, apărătorii aeroportului Kogălniceanu au deschis focul asupra a trei elicoptere de la Tuzla, trimise după ținte care nu s-au confirmat, în timpul unei aterizări aprobate, iar două au fost lovite (`OFF-2022, p. 119–120`). În alte trei cazuri (paragraful *Alarmele aeriene și focul asupra propriilor forțe*), o alarmă aeriană sau un zvon a precedat focul asupra propriilor forțe, dar legătura cu un anumit semnal nu este dovedită. Explicația concurentă, a unei diversiuni coordonate, se întemeiază pe aceeași legătură, dintre alarme și semnalele radar. Documentul din 1991 afirmă, în termeni generali, că alarmele telefonice false au apărut concomitent cu țintele de pe ecrane (`CAAT-1991, p. 186–187`), iar doi martori declară că apelurile primite la punctul de comandă coincideau cu acestea în privința locului sau a parametrilor (`OFF-2022, p. 261–262, 264`). Ambii susțin o acțiune din interior: primul o deduce din această coincidență; al doilea deduce din faptul că apelurile erau efectuate în limba română existența unui plan stabilit din timp și apreciază, separat, că diversiunea a fost executată de elemente ale armatei, fără intervenție din exterior. Coincidența, cunoscută numai din sinteza unei părți interesate și din declarații târzii, constituie cel mai consistent argument în favoarea unei diversiuni coordonate și poate fi verificată prin registrele punctelor de comandă.

Raportul Senatului consemnează cinci fenomene care nu se explică în mod evident prin sistemul descris în rechizitorii.

| Fenomen | Sursa | Explicații posibile și limita lor |
|---|---|---|
| Ținte asemănătoare în august și noiembrie 1989, considerate „probabil” o repetiție; ținte luminoase la Mangalia, între 8 și 12 decembrie | Partea VIII, L119; `Dosar, Documente, vol. X, p. 458` | Exercițiile lunare cu ținte fictive (`OFF-2022, p. 264`), nelegate însă de aceste date și locuri |
| Bruiajul radiolocatoarelor de bord; ținte descoperite la bord în 5 din cele 52 de ieșiri | Partea VIII, L129 | Cel mai greu de conciliat cu o interfață la sol; studiul din 1990 constată bruiajul (`ICTM-1990, p. 83`). Potrivit inspectorului-șef al aviației de vânătoare, la 400–600 m înălțime, noaptea, aparatul „se albea complet” (`OFF-2022, p. 261`), ceea ce explică numai o parte din pierderile de încadrare, nu și semnalul „bruiaj activ” |
| Explozia la parametrii țintei a peste 60% dintre rachete, fără epave | Partea VIII, L129–130 | Baloane cu reflectoare (`CAAT-1991, p. 185`; L147), bruiajul focoaselor, autodistrugere |
| Ținte care urmau calea ferată Medgidia–Tulcea sau șoseaua, cu viteza unui autoturism | Partea VIII, L140–141 | Emițătoare mobile; caz asemănător la Bacău (`OFF-2022, p. 266`) |
| Bruierea legăturilor radio ale unităților din Reșița, prin emisiuni în limba rusă | Partea VII, L824 | Limba emisiunilor nu stabilește locul din care se emitea |

**Numărul țintelor.** Două documente militare, din 1990 și 1991, indică cifra de 1.336 drept total (`OFF-2022, p. 260`; `CAAT-1991, p. 181`), pe când Raportul, care menționează peste 1.900 de semnale, o prezintă drept două treimi din total (Partea VIII, L120, L122).

**Alarmele aeriene și focul asupra propriilor forțe.** În trei cazuri, focul a fost precedat de o alarmă sau de un zvon privind un atac aerian, fără ca legătura cu un anumit semnal radar să fie dovedită. La Brăila, potrivit rechizitoriului din 2022, comandanții dispozitivului de apărare a Prefecturii au anunțat demonstranților, printr-o stație de amplificare, iminența unui atac aerian (`OFF-2022, p. 246`; Partea VII, L183). La Coșereni, apărătorii unui divizion de rachete, avertizați telefonic că vor fi atacați de elicoptere ale teroriștilor, au tras asupra unui elicopter militar și l-au silit să aterizeze (Partea VIII, L94, după `CAAT-1991, p. 186`). În seara de 23 decembrie a fost doborât elicopterul cu generalii Constantin Nuță și Velicu Mihalea; sursele nu concordă asupra unității care a tras (o unitate din Alba Iulia, după Raport; un depozit de muniție de la Blandiana, după `OFF-2022, p. 120`), dar Raportul consemnează zvonul unui atac cu elicoptere și neînștiințarea unităților survolate (Partea VIII, L607–609).

### E.6 (Ipoteza III) Alarme și incidente: cazuri explicate și cazuri neexplicate

**Alarmele și succesiunea prevăzută de ipoteză.** Ipoteza implică anterioritatea alarmelor față de foc și absența verificării lor. Cea mai clară succesiune apare la Brașov: un civil auzise la televizor că orașul este atacat când „nu se auzise niciun foc” (`OFF-2022, p. 237`), iar un ofițer pune în legătură cu apelurile lui Ion Iliescu la Televiziune venirea a 2.000–3.000 de oameni în zona în care aveau să moară 39 (p. 231, 233). Absența verificării este atestată și la vârful ierarhiei: două mărturii din 2017–2018 indică drept sursă a unor alarme false biroul ministrului apărării (p. 91–92, 99–100). Informația neverificată circula, așadar, și prin canalul oficial, iar existența legăturilor nu îi garanta exactitatea. Mărturiile nu indică autorul alarmelor și nici dacă acesta le cunoștea falsitatea.

**Amplificarea incidentelor.** Mecanismul este cel mai bine atestat în cazurile în care ambele părți sunt cunoscute. La Eforie Sud, Comandamentul Marinei a trimis o subunitate să apere stația de televiziune fără să știe că obiectivul era deja păzit; apărătorii au confundat-o cu un grup terorist, iar un ofițer a fost ucis (Partea VII, L678–679). La Târgoviște și la Măgurele, unități proprii considerate adversare nu s-au înfruntat, deoarece ofițerii au recunoscut la timp tancurile sau persoanele (`OFF-2022, p. 96–97, 293`). Ca la Arad (Anexa E.4), focul a fost evitat prin recunoaștere întâmplătoare, nu printr-o procedură.

Explicația concurentă, a unor atacatori reali, implică decese cu autori necunoscuți, iar cazul Reșița ilustrează atât limita ei, cât și pe cea a mecanismului. Raportul Senatului menționează 3 ofițeri și 7 militari în termen uciși „ca urmare a acţiunilor teroriste” (Partea VII, L817–825), dar doi ofițeri și un militar fuseseră uciși de oameni din propriile unități, fapte pentru care s-au pronunțat două condamnări definitive (`OFF-2022, p. 314–315`). Dacă aceste trei decese sunt incluse în bilanț, trei dintre cele zece nu pot fi atribuite unui atac. Tot la Reșița însă, dintr-un autoturism ARO aflat în fruntea unei coloane de ambulanțe s-a deschis focul asupra unui punct de control și a fost ucis un militar, iar autoturismul a dispărut; apărătorii au tras apoi asupra coloanei rămase pe loc (Partea VII, L815). Lipsa de coordonare explică riposta asupra ambulanțelor, nu și primul foc. Aceeași problemă rămâne nerezolvată la Arad, unde un subofițer de miliție a fost ucis în urma unui incident în care s-a tras dintr-un autoturism Dacia fără număr de circulație (L129), și la Turda, pentru care Raportul și parchetele militare formulează explicații opuse (Anexa E.2). Rechizitoriul din 2022 nu analizează aceste incidente, deși afirmă pentru întreaga țară că nu există probe ale unei forțe ostile (`OFF-2022, p. 247`).

Două categorii de cazuri contrazic însă forma simplă a ipotezei. În prima, contactul exista, dar nu a oprit focul: în blocul Romarta din București, două grupuri de militari și-au declarat reciproc apartenența la armată, nu și-au dat crezare și au tras până spre dimineață (`OFF-2022, p. 148–150`, declarații din 1990). În a doua, legătura exista, iar informația falsă a fost transmisă prin aceasta: la Brașov, potrivit rechizitoriului, piloții au relatat că primiseră ordin să tragă asupra acoperișului Spitalului Județean, unde se aflau gărzi patriotice (p. 231), iar la Buzău, potrivit unei condamnări în primă instanță, un colonel își convinsese subordonații că într-o autosanitară se aflau teroriști; procesul a încetat prin decesul lui (p. 8). Considerate împreună, aceste cazuri indică drept condiție decisivă posibilitatea de a verifica informația, nu existența legăturilor. Acolo unde interdicția de a trage a fost impusă prin ordin, ca în cazul trenului de la Mihai Bravu (p. 194–195), focul nu s-a produs.

În privința lipsei legăturilor și a alarmelor false, mecanismul este atestat în cazuri concrete, cele mai multe cunoscute dintr-o singură sursă. Contribuția semnalelor radar este documentată, indirect, într-un singur caz, cel al elicopterelor de la Tuzla; pentru o luptă între unități terestre, ea este afirmată de surse, dar nu dovedită. Frecvența mecanismului în ansamblul deceselor nu este cunoscută.

### E.7 (Ipotezele II și III) București și Ilfov: incidentele

**Dispozitivul.** În Capitală erau concentrați 11.032 de militari, la 30 de obiective și în alte locuri din garnizoană, o parte dintre ei fiind aduși din alte 14 garnizoane (`OFF-2019 L2766–2840`).

**Comanda formală nu este suficientă (Ipoteza II).** Notele telefonice 38 și 39, transmise la 22 decembrie, ora 14:10, dispuneau ca unitățile să execute numai ordinele MApN (`OFF-2019 L2704–2718`). Condiția comenzii unice (C1) era îndeplinită formal, dar, potrivit rechizitoriului din 2019, efectivele masate în perimetre reduse, „de cele mai multe ori, […] nu se cunoşteau între ele” (L2725–2731), iar Raportul Senatului constată lipsa cooperării între forțe cu subordonări diferite, ceea ce „a făcut posibilă amplificarea erorilor” (Partea IV, L653). Pentru ipoteză este relevantă comanda exercitată efectiv asupra tuturor forțelor din același loc, nu unicitatea ei ierarhică.

**Coloanele chemate în ajutor (Ipoteza III).** Succesiunea prevăzută de ipoteză, și anume alarmă, sosire neanunțată și foc în absența legăturii, se regăsește, în grade diferite, la trei formațiuni convocate la sediul MApN și primite cu foc de apărătorii acestuia, în aproximativ 24 de ore: parașutiștii din Buzău (4 morți), studenții Academiei Tehnice Militare (5 morți) și echipajele USLA (7 morți). Fiecare fusese convocată printr-un alt canal al aceleiași conduceri, iar informația nu a ajuns, potrivit Raportului, la forțele din dispozitiv. Lipsa legăturii este elementul cel mai bine atestat. Studenților nu li se comunicaseră semnale de recunoaștere și date de lucru pentru mijloacele de legătură (Partea IV, L676–680); cu echipajele USLA, legătura radio era imposibilă, „întrucât frecvenţele de lucru ale acestora nu erau cunoscute” (L758).

Explicația concurentă este o alarmă deliberată. Rechizitoriul din 2022 afirmă că eșaloanele de comandă anunțau forțele aduse în sprijin drept „forţe teroriste” (`OFF-2022, p. 153`), iar indicii în acest sens există în toate cele trei cazuri. Cel mai precis dintre ele privește studenții: generalul Nicolae Eftimescu, șeful Direcției Operații, din ordinul căruia fuseseră convocați (Partea IV, L676), le-a cerut parașutiștilor să blocheze bulevardul, deoarece se aștepta sosirea „unei coloane necunoscute dinspre Academia Militară” (`OFF-2022, p. 196`). Identificarea acesteia cu detașamentul de studenți, sosit înainte ca parașutiștii să ajungă în poziție, este o inferență; documentul consemnează că acea coloană „nu a venit”. Pentru parașutiști și pentru echipajele USLA, indiciul provine de la câte un martor. Cele trei indicii sunt compatibile cu o alarmă deliberată, dar și cu o conducere care nu urmărea executarea propriilor ordine.

**Otopeni și Boteni: testul comparativ.** Condiția verificării reciproce (C4) poate fi testată prin compararea a două sosiri ale trupelor de Securitate, cerute, potrivit rechizitoriului, de comandantul Aviației Militare, generalul Iosif Rus, inculpat în dosar, și privite ambele cu suspiciune. La Otopeni, la 23 decembrie, ora 6:30, subunitatea a sosit cu șapte ore întârziere și din altă direcție decât cea anunțată. A fost recunoscută la intersecția cu DN 1, iar un ofițer al armatei a urcat în primul camion pentru a o conduce în dispozitiv (Partea IV, L769–773). Coloana a părăsit însă itinerarul stabilit, iar apelurile radio ale apărătorilor, rămase fără răspuns (L775–777), arată că recunoașterea nu le fusese transmisă, deși comandantul garnizoanei aeroportului fusese anunțat din ajun și refuzase inițial ajutorul (`OFF-2022, p. 114–115`). Au murit 48 de persoane, după rechizitorii, sau 49, după Raport (`OFF-2022, p. 113`; Partea IV, L781). La Boteni, în seara aceleiași zile, comandantul bazei a întâmpinat personal trupele, oprite la aproximativ doi kilometri, pe un platou înconjurat de guri de foc; printr-un prim apel telefonic, ele au fost declarate suspecte, ceea ce a dus la dezarmarea celor trei ofițeri, iar un al doilea apel a clarificat situația, fără victime (`OFF-2022, p. 117–118`). Condiția C4 este îndeplinită, așadar, numai dacă recunoașterea este comunicată întregului dispozitiv.

La Otopeni se regăsește și succesiunea prevăzută de Ipoteza III: între orele 3:00 și 4:00, Televiziunea anunțase o coloană de camioane cu teroriști îndreptată spre aeroport (Partea IV, L784). Necunoașterea coloanei nu explică însă singură faza în care focul a fost reluat asupra unor militari care se predau (`OFF-2022, p. 199, 204`). Conduita coloanei este, de asemenea, disputată. Potrivit Raportului, după două focuri de avertisment coloana a stins farurile și a mărit viteza, iar din camioane s-a ripostat (Partea IV, L775–777). Supraviețuitori din coloană declară, dimpotrivă, că înaintaseră „cu viteză redusă” și că „Nu a ripostat nimeni cu focuri de armă” (`OFF-2022, p. 198–199`), iar un martor, că farurile de camuflaj erau aprinse (p. 204). Curtea Supremă de Justiție a condamnat definitiv, pentru ucidere din culpă, trei ofițeri: doi ai armatei și unul al trupelor de Securitate (`OFF-2022, p. 9–10, 115`).

Comparația face mai puțin plauzibilă, fără să o infirme, teza Parchetului că la Otopeni focul fratricid a fost „nu doar inevitabil dar și urmărit” (`OFF-2022, p. 114`). Cazul Boteni este însă cunoscut numai din declarația comandantului bazei, iar precauția manifestată acolo poate fi o consecință a evenimentelor de la Otopeni, dacă datarea cazului este exactă; procurorul plasează trimiterea trupelor încă din noaptea precedentă (p. 119). Un alt ordin de deschidere a focului, oprit prin verificare, este prezentat mai jos, iar registrul istoric al Regimentului 321 Mecanizat, care menționează la Otopeni „elementele teroriste” (p. 204–205), în Anexa E.13.

**Televiziunea: efectul apelurilor difuzate.** Apelurile postului au sporit numărul forțelor lipsite de o comandă comună, care nu putuse fi asigurată nici între trupele MApN și cele ale Ministerului de Interne (Partea IV, L800–802): au sosit noi unități, unele neanunțate, gărzi patriotice din 14 întreprinderi și civili înarmați (L804–807, L832–853, L855–857). Consecința prevăzută de ipoteză este atestată de cazul unei companii neanunțate, primite cu foc: 3 morți și 10 răniți (L809). Un al doilea caz rămâne ambiguu: la 23 decembrie, opt militari ai `UM 01842` au fost uciși de „o persoană îmbrăcată în uniformă specifică Gărzilor Patriotice”, a cărei identitate nu este stabilită (`ORD-2015, p. 576–578`; `ORD-2010, ep. 34`), fapt compatibil atât cu o confuzie, cât și cu un atac deliberat. Raportul situează scăderea acțiunilor diversioniste după executarea soților Ceaușescu (L627), dar numărul răniților din perimetrul Televiziunii scăzuse anterior, de la 231, înregistrați între 22 decembrie, ora 21:00, și 23 decembrie, ora 24:00, la 25, în ziua de 24 decembrie (L861).

**Alte incidente între unități proprii.** Rechizitoriul din 2022 adaugă celor trei coloane un episod anterior. În noaptea de 22 spre 23 decembrie, la ora reconstituită 23:30, militarii din Centrul de calcul au tras asupra unei subunități a Regimentului de Gardă trimise în sprijin, iar aceasta a ripostat. Au murit cinci civili și doi militari; cercetarea din 1991 nu a identificat trăgătorii, dar a stabilit că făceau parte din dispozitivul ministerului (`OFF-2022, p. 154–155`). În aceeași noapte, la Otopeni, un schimb de focuri între parașutiști și un pluton al `UM 01829`, neinclus în cele șase incidente numărate în capitolul 11, a provocat două decese (p. 203–204; `ORD-2015, p. 713`). În cele șase incidente nu sunt incluse nici patru decese provocate de foc propriu în zona ministerului și pe strada Antiaeriană: un subofițer de miliție, un căpitan și un soldat, la 23 decembrie, și un militar dintr-un transportor blindat, la 25 decembrie (`OFF-2022, p. 168, 180–181, 186`; `ORD-2015, p. 631, 637–638, 687`). Mecanicul elicopterului trimis să tragă asupra cimitirului Ghencea, considerat mort de pilot și de procuror (`OFF-2022, p. 121`), a fost, potrivit ordonanței de clasare din 2015, infirmată în anul următor, numai rănit (`ORD-2015, p. 687`).

**Echipajele USLA.** Un membru al CFSN aflat la minister declara în 1993 că un ofițer îi comunicase, cu câteva ore înaintea focului, că „vine o trupă puternică să ne atace” (`OFF-2019-I, p. 266`). Echipajele au raportat prin radio bazei că se trage asupra lor și au cerut contactarea ministerului (`OFF-2022, p. 158`); un martor aflat lângă șeful USLA declară că mesajele lor se auzeau, dar că echipajele nu recepționau răspunsurile (p. 157). Transmiterea avertismentului către grupa care coordona apărarea rămâne neclarificată. Semnalele luminoase au fost urmate de o rafală pe care tanchiștii au considerat-o trasă dinspre blindate și de ordinul de nimicire (Partea IV, L759), deși Raportul conchide că echipajele nu au deschis focul (L760); doi martori aflați de partea USLA afirmă că semnalul fusese convenit sau anunțat (`OFF-2022, p. 158–159`), aspect care nu apare în relatarea tanchiștilor. Raportul lasă deschisă și ipoteza unei capcane (Partea IV, L749–752), pe care rechizitoriul o întemeiază pe o opinie, nu pe un ordin (`OFF-2022, p. 159–160`). Pe autoblindate s-a scris ulterior cu cretă „TERORIŞTI” (`OFF-2019 L3102, L3111`), din ordinul conducerii MApN, potrivit unui martor (`OFF-2022, p. 160`). În dimineața de 24 decembrie, în prezența unui general al armatei și a unui membru al CFSN, generalul Vlad le-a declarat luptătorilor USLA că moartea colegilor lor „s-a produs într-un accident de nedorit” (`OFF-2019-I, p. 264–265`). Declarația privește menținerea versiunii unui atac terorist, necorectată public, potrivit acuzării (`OFF-2022, p. 160`), nu originea alarmei.

**Un ordin oprit prin verificare.** Potrivit declarației date în 2017 de un ofițer de tancuri, la 23 decembrie comandantul Armatei 1 i-a ordonat telefonic să deschidă focul asupra unei cazărmi din strada C. Popescu, unde s-ar fi aflat teroriști, dar comandantul diviziei i-a cerut să verifice mai întâi informația. Intrat în cazarmă împreună cu reprezentanți ai mulțimii, ofițerul a găsit militari ai Securității cu armamentul sigilat (`OFF-2019-I, p. 220–221`).

**Relatările fără altă confirmare.** Localurile ministerului fuseseră atacate, potrivit Raportului Senatului, încă de la ora 21:30, înaintea sosirii primei coloane (Partea IV, L588). O locatară a descris patru-cinci tineri înarmați care au tras asupra clădirii (L689), iar pe șoseaua de centură, din trei autoturisme cu farurile stinse s-a deschis focul asupra unei coloane (L594). *Opiniile separate* consemnează rănirea a doi militari la MApN de către un individ în combinezon negru, neidentificat (L909–910).

**Primele focuri.** În Piața Palatului, ordinul de atac poate explica cel mult amplificarea focului, nu și începutul lui. El privea „nimicirea elementelor din aceste sedii” și a fost dat în jurul orei 18:00, când „în Piaţa Palatului nu se trăgea” (`OFF-2019 L2861–2866`; `OFF-2022, p. 92–93`), dar tancurile au părăsit cazarma abia în jurul orei 18:20, iar focul a început în jurul orei 18:30. Parchetul atribuie focului fratricid toate cele 73 de decese din perimetru (p. 125), fără să indice, în volumul public, autorul tirului pentru fiecare deces. Potrivit filmării TVR, după circa 15 minute de foc generalizat, un bărbat care se prezenta drept comandantul dispozitivului a anunțat că asupra militarilor nu trăsese nimeni și că palatul nu trebuia incendiat (Anexa E.13).

**Faptele neexplicate de model.** Focul din eroare nu explică în mod evident trei fapte consemnate de Raportul Senatului, fără trimitere la o expertiză: patru dintre studenții uciși la MApN au fost loviți în cap, într-un cadavru s-a găsit un glonț atipic (Partea IV, L593), iar la Otopeni ofițerul însoțitor a fost găsit împușcat în ceafă (L781). Rechizitoriul din 2022 conchide că nu există probe pentru altă cauză decât focul fratricid (`OFF-2022, p. 197, 206, 214`), însă partea lui publică nu discută cele trei fapte și nu citează expertize balistice. El respinge ipoteza unor trăgători izolați în apropierea ministerului pe motiv că blocurile din jur puteau fi ocupate, dar nu au fost (p. 153–154), deși reproduce un referat potrivit căruia, în zona Ghencea, personal al `UM 01357` trăgea de pe blocuri asupra cimitirelor, provocând riposta militarilor (p. 165); o parte dintre trăgătorii semnalați aparținea deci forțelor proprii. Celelalte relatări despre trăgători neidentificați sunt prezentate mai sus, în paragraful *Relatările fără altă confirmare*.

**Aprecierea din *Opiniile separate*.** *Opiniile separate* nu exclud „indivizi înarmaţi” care au acționat cu intenție, dar constată că „nu există dovezi că a existat o organizaţie absolut ocultă care la comandă unică a declanşat în întreaga ţară o acţiune coerentă” (L952).

### E.8 (Ipoteza IV) Concordanța prin ajustarea evidențelor: producția de energie raportată și cea reală, 4–8 decembrie 1989 (`HIP-023`)

Cazul nu contribuie la explicația violenței de după 22 decembrie și nu face obiectul unei ipoteze. El ilustrează, printr-o situație diferită, regula formulată în capitolul 12: acolo, acordul dintre documentele oficiale provine din preluarea aceluiași text; în cazul de față, raportul scris și cifrele de pe terminalele Guvernului concordă deoarece, potrivit unei note a Securității, au fost corelate deliberat. În ambele situații, concordanța a două surse oficiale nu constituie o confirmare.

![Figura 42 — Producția raportată și cea reală de energie: 4 decembrie 1989 și diferențele din 4–8 decembrie (HIP-023)](../figuri/fig14_orbire_cibernetica_hip023.png)

Nota Securității economice (`UM 0617`) descrie modul în care valorile raportate erau aduse mai aproape de plan. Termocentralele pe cărbune produceau sub nivelul stabilit prin decret, iar conducerea ministerului a dispus, „fără nici o aprobare”, folosirea hidrocentralelor peste nivelul prevăzut. În ultima săptămână „s-a recurs chiar la modificarea artificială a cifrelor afişate continuu pe ecranele terminalelor video instalate în unele cabinete ale membrilor din conducerea Guvernului, astfel încît acestea să concorde cu cele prezentate în scris” (Vol. 9, L2735–2757). Terminalele, care puteau servi la verificarea raportului scris, îl confirmau astfel fără să mai constituie o sursă independentă.

Tabelele anexate precizează datele disimulate. La 5 decembrie, producția pe cărbune era raportată la 3.511 MW, față de 3.351 reali, iar cea a hidrocentralelor la 808 MW, față de 1.986 (`SRI Vol. 9`, p. 69–73). Totalul comunicat era, în fiecare dintre cele cinci zile, inferior celui real. Ministerul nu raporta o producție totală mai mare; potrivit notei, el ascundea mijlocul prin care se evita deficitul: consumarea unor rezerve de apă necesare în restul iernii. La 8 decembrie, diferențele se reduc la 6 MW pentru cărbune și la 86 MW pentru hidrocentrale, deși nota include și această zi printre cele cu „stări de lucruri similare” (L2773–2774); documentul nu explică schimbarea. Nota poartă, de altfel, data olografă de 6 decembrie (p. 68), deși textul și tabelele descriu și zilele de 7 și 8 decembrie; fie data este eronată, fie documentul a fost completat ulterior.

| Data (`dec. 1989`) | Cărbune, raportat / real (MW) | Hidrocentrale, raportat / real (MW) | Producție totală, raportat / real (MW) |
|---|---:|---:|---:|
| `4` | `3.659 / 3.053` | `1.132 / 1.996` | `8.489 / 8.686` |
| `5` | `3.511 / 3.351` | `808 / 1.986` | `7.962 / 9.006` |
| `6` | `3.456 / 3.194` | `1.065 / 1.740` | `8.291 / 8.736` |
| `7` | `3.794 / 3.620` | `1.154 / 1.677` | `8.695 / 9.042` |
| `8` | `3.240 / 3.234` | `1.618 / 1.704` | `8.558 / 8.609` |

*Sursa: `SRI Vol. 9`, p. 69–73, valori citite pe facsimil, deoarece textul OCR (L2781–2937) este incomplet. Programul zilnic era de 4.250 MW pe cărbune și 1.200 MW în hidrocentrale. Suma componentelor diferă de totalul din document cu cel mult 12 MW.*

Tabelul redă situația de la ora 06:30 (la 8 decembrie, de la ora 06:00). Pentru 4 decembrie, nota indică și valori medii: 2.830 MW produși pe cărbune, față de 4.250 MW programați și 3.610 MW raportați, la care se adaugă 550 MW obținuți în patru hidrocentrale și neraportați (L2761–2771). Nota aprecia că lacurile de pe râurile interioare s-ar putea epuiza în circa 70 de zile (L2776–2780); la 12–13 decembrie, estimarea coborâse la 50 de zile (L5096–5103).

Constatarea se întemeiază pe o singură notă, redactată de o instituție care controla ministerul acuzat. Tabelele îi conferă coerență internă, nu și o confirmare externă. Din volum nu rezultă dacă nota a ajuns la membrii Guvernului, iar conducerea nu era lipsită de orice informație exactă, întrucât notele `UM 0617` erau întocmite „în scopul informării factorilor guvernamentali” (L341–343). Documentul atestă falsificarea unor date tehnice comunicate unei părți a conducerii. Constatarea poate fi infirmată prin documente ale ministerului care contrazic cifrele.

### E.9 (Ipoteza VI) Sensul termenului „terorist” după 22 decembrie

**Importanța atribuirii.** Atribuirea termenului este relevantă, deoarece ambele rechizitorii acordă noțiunii un rol cauzal: „psihoza teroristă” este în 2019 cauza principală a deceselor de după 22 decembrie (`OFF-2019 L2377–L2379`), iar în 2022 cauza unică (`OFF-2022, p. 90`).

**Planul din august ca argument al intenției.** Rechizitoriul din 2022 folosește planul din august ca argument al intenției: întrucât armata uzita termenul „în cadrul aplicaţiilor tactice”, introducerea lui ar fi fost „facilă pentru autorii inducerii în eroare” (p. 258). Argumentul are aceeași limită ca folosirea planului pentru explicarea alarmelor (Anexa E.1): existența prealabilă a unui scenariu nu dovedește activarea lui, iar vocabularul comun este previzibil și în absența oricărei intenții.

**Schimbarea sensului după 22 decembrie.** După 22 decembrie, referentul cuvântului se schimbă. Aplicat la Timișoara manifestanților sau unor presupuși agenți străini (capitolul 14; Anexa A.6), el ajunge să îi desemneze pe presupușii apărători ai fostului regim, în sintagma „securiști-teroriști”, pe care *Opiniile separate* o numesc „de largă circulaţie” când relatează uciderea a două persoane fără documente de identitate în Piața Iancului, la 23 decembrie (L907–908; Anexa E.13). Noul sens apare la conducerea politică încă din 22 decembrie, în jurul orei 19:00, când Ion Iliescu atribuia la televizor focurile din Piața Palatului unei unități a Securității „special pregătită ca să-l apere pe Ceauşescu” și se referea la contralovitura „acestei unităţi de sinucigași şi de terorişti” (`OFF-2022, p. 81–82`). Declarația unui martor că termenul „a fost lansat de TVR” (p. 163, 251–252) nu poate privi apariția cuvântului, ci momentul în care publicul l-a întâlnit cu noul referent. Un ofițer de la Otopeni declara la 20 ianuarie 1990 că primise la 22 decembrie, în jurul orei 15:00, misiunea de a interveni „împotriva eventualilor terorişti” (`OFF-2019-I, p. 248`); dacă termenul figura în ordin, folosirea lui este apropiată în timp de mesajele televizate descrise de martorul citat, care urmărise programul până în jurul orei 16:00–17:00, iar ordinea lor nu poate fi stabilită. Istoria termenului dovedește vechimea cuvântului, nu și pe cea a noului sens. Ea nu permite nici confirmarea, nici infirmarea existenței presupușilor trăgători: *Opiniile separate*, care constată că niciunui suspect reținut nu i s-a dovedit această calitate, precizează, într-o formulare preluată din sinteza parchetului din 1992 (capitolul 18), că aceasta „nu înseamnă că astfel de elemente nu au putut exista” (L905).

### E.10 (Ipoteza VII) Parcursul dosarului principal și constatările CEDO despre anchete

| Data | Actul și autoritatea | Efectul |
|---|---|---|
| 24 iulie 1990 | Parchetul militar formează dosarul 97/P/1990, desprins din cel privind represiunea din București | Privește 48 de morți și 150 de răniți (`OFF-2022, p. 323–324`) |
| 20 septembrie 1995 | Parchetul militar îl închide | Persoanele vizate, deja judecate sau decedate (`OFF-2022, p. 324`) |
| 7 și 14 decembrie 2004 | Parchetul militar redeschide dosarul, începe urmărirea față de militari și de 16 civili și conexează 136 de cauze | Extindere ulterioară la faptele de după 22 decembrie și la alte localități (`OFF-2022, p. 325–326`) |
| 6 martie 2008 | Partea referitoare la civili trece la procurorii civili | Urmare a modificării Codului de procedură penală (`OFF-2022, p. 326`) |
| 9 aprilie și 5 octombrie 2009 | Procurorul general, pentru civili, și procurorul militar șef, pentru militari, infirmă începerea urmăririi din 2004 | Actul din 2004 este lovit de nulitate (`OFF-2022, p. 325–326`; `ORD-2015, p. 1032`) |
| 18 octombrie 2010 | Parchetul militar dispune neînceperea urmăririi față de militari | Soluție infirmată la 15 aprilie 2011 de procurorul militar șef (`OFF-2022, p. 327`) |
| 6 iunie 2011–11 februarie 2014 | Întregul dosar se află la procurorii civili | Este consemnată numai reunirea celor două părți (`OFF-2022, p. 327`) |
| 14 octombrie 2015 | Parchetul militar clasează cauza, inclusiv pentru infracțiuni contra umanității | Soluție infirmată la 5 aprilie 2016 de prim-adjunctul procurorului general (`OFF-2022, p. 328–330`) |
| 13 iunie 2016 | Înalta Curte confirmă redeschiderea față de trei foști demnitari comuniști | La 1 noiembrie, urmărirea se extinde la infracțiunile contra umanității (`OFF-2022, p. 331–333`) |
| 5 aprilie 2019 | Parchetul militar întocmește primul rechizitoriu | Cauză restituită la 21 mai 2021, definitiv la 10 noiembrie; al doilea rechizitoriu urmează la 29 iulie 2022 (`OFF-2022, p. 335, 339`; capitolul 1) |

**Constatările CEDO.** Constatările Curții Europene a Drepturilor Omului descriu condițiile în care a fost întocmită evidența victimelor. Ele privesc raportul ierarhic dintre anchetatori și cei anchetați și desfășurarea anchetelor, nu conținutul unei anumite soluții.

**Independența.** În *Elena Apostol* (§36), Curtea reține că, din 1990 și cel puțin până în 2004, anchetele au fost conduse de procurori militari aflați într-un raport de subordonare în cadrul ierarhiei militare. La Brașov, ei erau supuși principiului subordonării ierarhice, ca și majoritatea persoanelor cercetate, între care înalți responsabili ai armatei aflați încă în funcție (*Asociația „21 Decembrie 1989”*, §137). În cazul Timișoarei, Curtea a observat că procurorii militari erau „subordonaţi acuzaţilor care, în perioada 1990-1991, au fost miniştri ai apărării şi internelor” (*Șandru*, §74). Constatarea nu dovedește că o anumită soluție a fost dictată și nu stabilește autorii faptelor. O intervenție directă și individualizată este afirmată numai de rechizitoriul din 2019, după declarația din 1994 a procurorului militar șef din Cluj-Napoca: ministrul apărării, generalul Victor Stănculescu, ar fi cerut și obținut trecerea lui în rezervă (`OFF-2019-I, p. 285–286`).

**Numărul dosarelor închise.** Rechizitoriul din 2022 consemnează 4.544 de dosare privind evenimentele din decembrie 1989. Dintre acestea, 1.882 s-au încheiat prin soluții de netrimitere în judecată, iar 112 au dus la trimiterea în judecată a 275 de persoane (`OFF-2022, p. 2–3`). Temeiul invocat cel mai frecvent a fost eroarea de fapt, adică necunoașterea de către făptuitor a unei împrejurări de care depindea caracterul penal al faptei; sunt menționate și amnistia, prescripția și decesul făptuitorului. Cifrele privesc dosare, nu victime sau persoane. Pasajul reproduce aproape identic ordonanța de clasare din 2015 (`ORD-2015, p. 6`), astfel încât cele două acte au valoarea unei singure mărturii. Împreună cu cele 2.172 de dosare reunite cu alte cauze și cu cele 32 declinate parchetelor civile, categoriile însumează 4.198; diferența de 346 nu este explicată. Sinteza Parchetelor Militare din 1992 consemna deja 1.309 dosare închise prin netrimitere în judecată și 62 de rechizitorii, din 1.694 de dosare soluționate ([`SINT-1992, p. 15`](https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf#page=15)). Dacă evidențele sunt comparabile, circa 70% dintre cele 1.882 de soluții (1.309 din 1.882) fuseseră adoptate până în 1992, în perioada pentru care Curtea a constatat subordonarea ierarhică a procurorilor militari. Proporția este orientativă, deoarece o parte dintre soluții au fost ulterior infirmate, între care 126 în dosare conexate la cel principal (*Asociația „21 Decembrie 1989”*, §36). Cifrele indică frecvența închiderii dosarelor fără judecată, nu și faptul că soluțiile ar fi fost dictate.

Nici trimiterile în judecată nu acoperă uniform perioada: dintre cele 14 rechizitorii rezumate în 2022, listă incompletă, numai cele pentru Otopeni, Buzău și Sibiu privesc fapte de după fuga lui Nicolae Ceaușescu (`OFF-2022, p. 8–10, 16–17`), perioadă pentru care rechizitoriul din 2019 consemnează 853 de decese, de peste cinci ori mai multe decât în perioada anterioară.

**Caracterul efectiv al anchetei.** Ordonanța din 20 septembrie 1995, prin care parchetul militar a închis dosarul principal, își limita cercetarea la intervalul dintre dispersarea mitingului din 21 decembrie și fuga lui Nicolae Ceaușescu (*Asociația „21 Decembrie 1989”*, §22), deci la perioada anterioară celor mai multe decese. Ea constata că nu se efectuaseră cercetări la fața locului, expertize balistice sau autopsii și că unele instituții implicate nu cooperaseră (§27). Afirmația nu poate fi extinsă la întregul dosar, întrucât cel puțin șase rapoarte criminalistice din 1990–1991 examinează proiectile și cartușe (Anexa E.13), dar niciunul nu le leagă de o victimă; Parchetul a comunicat și efectuarea a 1.100 de expertize balistice în 2005–2007 (§38). Pentru evenimentele de după 22 decembrie, soluțiile de neurmărire se întemeiau îndeosebi pe eroarea de fapt și pe pierderea temporară a discernământului, iar actele care le-au infirmat au reținut că ele nu indicau infracțiunile, persoanele acuzate și victimele (§37). În 2016, Înalta Curte cerea încă „stabilirea identităţii persoanelor decedate, stabilirea locului şi împrejurărilor în care s-a produs moartea victimelor” (`OFF-2022, p. 332`).

Cel puțin una dintre lacune nu a fost întâmplătoare: la Reșița, trei militari uciși de camarazi fuseseră prezentați drept victime ale teroriștilor, „mistificare care în mod evident a fost cunoscută eşaloanelor superioare ale MApN”, până la denunțurile de după 1997 (`OFF-2022, p. 314–315`).

**Durata și participarea victimelor.** Potrivit Curții (*Elena Apostol*, §37), încălcarea constatată în *Asociația „21 Decembrie 1989”* s-a întemeiat pe durata procedurilor, perioadele de inactivitate, neimplicarea rudelor și lipsa informării publice, nu pe chestiunea independenței procurorilor militari; aceleași deficiențe apar și în *Elena Apostol*. Dosarul principal a fost închis sau lipsit de efect de patru ori, în 1995, 2009, 2010 și 2015, fără ca o instanță să fi examinat fondul.

Prescripția nu a rezultat numai din trecerea timpului. Începerea urmăririi penale, dispusă la 7 decembrie 2004, odată cu redeschiderea dosarului și în luna în care se împlinea termenul de 15 ani, era „singurul act care ar fi putut să întrerupă cursul prescripţiei răspunderii penale” (`ORD-2015, p. 1032`). Ea a fost însă infirmată în 2009, pentru vicii de competență și de conținut, iar parchetul a considerat omorul prescris din decembrie 2004 (`OFF-2022, p. 325–326`; `ORD-2015, p. 1032–1033`). O parte a blocajului provine, așadar, din modul în care a fost redeschis dosarul, nu din subordonarea procurorilor.

Durata a determinat și încadrarea: faptele de drept comun fiind considerate prescrise sau deja judecate, acuzarea s-a limitat la infracțiunile contra umanității, imprescriptibile (`OFF-2022, p. 18, 340`). Secția Parchetelor Militare, autoarea rechizitoriului, respinsese această încadrare în 2015, pe motiv că după 22 decembrie „nu a avut loc un atac generalizat sau sistematic” împotriva populației civile (`ORD-2015, p. 1031`).

**Legătura dintre bilanțuri și anchete.** Această legătură este ilustrată de ordonanța din 1995. Același act care descrie lipsurile cercetării menționează „o sută treizeci de morți și răniți”, iar în alt loc 49 de morți și 89 de răniți, în total 138, dintre care numai 42 erau identificați nominal (*Asociația „21 Decembrie 1989”*, §25). Evidența era lacunară inclusiv la instituția însărcinată cu întocmirea ei. Istoria anchetelor explică astfel absența unei baze nominale. Nu rezultă însă că erorile ar fi fost intenționate sau că ar avea aceeași cauză: o parte dintre ele aparțin Raportului Senatului, întocmit de o comisie parlamentară.

Explicația prin subordonarea militară este, la rândul ei, limitată de cazuri contrare. Soluțiile de la Cluj și Timișoara au fost infirmate în 1997 (*Lăpușan*, §9; *Șandru*, §13), iar cea de la Brașov în 1999, ca incompletă (*Asociația „21 Decembrie 1989”*, §52), de fiecare dată de înseși structurile superioare ale parchetului militar. La Timișoara, doi generali au fost condamnați definitiv (*Șandru*, §§23–31, §47). La Târgu Secuiesc, unde ancheta aparținea procurorilor civili, niciun document nu a fost adăugat la dosar între noiembrie 1992 și noiembrie 1997 (*Agache*, §9, §22).

Dosarul principal permite o verificare mai directă. Între 2011 și 2014, timp de doi ani și opt luni, el s-a aflat în întregime la procurori civili, iar partea referitoare la civili, încă din 2008, fără ca vreo soluție pe fond să fie consemnată (`OFF-2022, p. 326–327`). Înlăturarea legăturii ierarhice nu a fost, așadar, suficientă pentru deblocarea anchetei. Perioada nu permite însă măsurarea efectului subordonării dinainte de 2004: garanțiile legale introduse ulterior au fost considerate suficiente de Curte (*Elena Apostol*, §34), iar parchetul militar considera deja împlinit termenul de prescripție. În plus, singura relatare detaliată aparține secției militare care a preluat dosarul. Inactivitatea nu este proprie parchetelor militare, iar apartenența la ierarhie nu a exclus orice formă de control.

Acuzarea propune și o explicație politică, distinctă de subordonarea ierarhică: noua putere „a protejat factorii decizionali ai MApN” (`OFF-2022, p. 115`), care ar fi răspuns penal „doar după anul 1996 când Iliescu Ion a pierdut puterea de stat” (p. 257). Cronologia o susține în parte: infirmările din 1997 și 1999 urmează alternanței politice, deși subordonarea ierarhică nu se schimbase; valoarea lor de contraexemple este, prin urmare, limitată. Afirmația este însă prea categorică, deoarece rechizitoriile pentru Otopeni și unul dintre cele pentru Timișoara datează din 1993 și 1994 (p. 9–10), iar un act prin care puterea politică să fi cerut o soluție nu este citat.

Aceste constatări privesc direct rechizitoriul din 2022. El invocă *Sinteza Parchetelor Militare (1990–1994)*, întemeiată pe „analiza temeinică” a 2.317 cauze, pentru a afirma „fără echivoc” că nu au existat teroriști (`OFF-2022, p. 248`). Fragmentul publicat este mai rezervat: cercetările „nu au furnizat indicii temeinice care să ducă la convingerea” existenței lor (*Sinteza*, p. 142–143). Concluzia acuzării se întemeiază astfel, în parte, pe anchete dintre care unele, precum cea de la Brașov, fuseseră infirmate ca incomplete. Absența probelor din aceste anchete nu poate fi considerată o dovadă a inexistenței teroriștilor.

### E.11 (Ipoteza VIII) Documentele despre o intervenție, ajutorul militar sovietic și traficul de frontieră

Secțiunea prezintă documentele și declarațiile rezumate în capitolul 16. Dacă intervenția ar fi fost decisă în prealabil, ar trebui să poată fi identificate o referire la România în convorbirile de la Malta, o conducere sovietică informată înaintea prăbușirii regimului, o inițiativă militară venită de la Moscova și grupuri rămase în țară, asociate locurilor violenței.

**Indiciile unei decizii anterioare.** Supoziția unei înțelegeri la Malta este anterioară întâlnirii: o notă a Securității din 1 decembrie 1989 anticipa discutarea unor „noi presiuni coordonate” asupra unor țări socialiste, „îndeosebi R.P. Chineza, Cuba şi România” (Partea I, L252). În teleconferința din 20 decembrie, Nicolae Ceaușescu o prezenta ca fapt: susținea că președintele american declarase că discutase cu Gorbaciov, la Malta, problemele României și interpreta tăcerea liderului sovietic ca aprobare (`PRM-1989-wikisource, L96–97`). Fostul șef al Securității a făcut ulterior o afirmație similară (Partea VIII, L291). În stenograma sovietică a întâlnirii de la Malta, publicată de National Security Archive, numele lui Ceaușescu și Bucureștiul nu apar, iar România este menționată o singură dată, într-o enumerare prin care George Bush asigura că valorile occidentale nu înseamnă extinderea sistemului american (`ARH-1989-nsarchive, L1589–1592`). Problema intervenției la cerere fusese totuși formulată în termeni generali: Gorbaciov întreba ce ar trebui să facă Uniunea Sovietică dacă, într-o luptă pentru putere din Europa, i s-ar cere să intervină (L802–817), dar încheia afirmând principiul neamestecului (L832–836). Concluzia rămâne condiționată de caracterul complet al stenogramei.

Pentru zilele premergătoare căderii regimului, documentele diplomatice indică o neîncredere reciprocă (acuzațiile românești și respingerea lor în răspunsul sovietic: `ARH-1989-cwihp, L501–520`), greu de conciliat cu ideea unei informări privilegiate a Moscovei. La 20 decembrie, ministrul de externe Eduard Șevardnadze îi scria lui Gorbaciov că evenimentele din România puteau fi judecate numai după știrile agențiilor de presă, „primarily Western ones”, încercările de a obține o versiune oficială de la București rămânând fără rezultat (`ARH-1998, L532–541`).

Valoarea acestor texte este limitată de proveniența lor. Documentele sovietice au fost declasificate și publicate selectiv în 1994 de Ministerul de Externe al Federației Ruse, deoarece, potrivit lui Thomas Blanton, autorul studiului care le însoțește, partea sovietică apare în ele în mod favorabil în dialogul cu americanii; același autor precizează că scrisoarea lui Șevardnadze nu exclude ca eșaloane inferioare ale aparatului sovietic, de exemplu rezidentul KGB din București, să fi complotat (`ARH-1998, L218–223, L343–357`). El citează opinia istoricului R. Craig Nation că implicarea serviciilor de securitate sovietice în complot este „a distinct possibility” (L346–350); documentul îi sugerează, în schimb, că KGB nu furniza conducerii informații de calitate. O mărturie românească privește direct nivelul politic: Silviu Brucan declara în 1994 că Gorbaciov îi spusese „Sunt de acord să-l trântiţi pe Ceauşescu cu condiţia ca PCR să rămână forţa conducătoare” (`OFF-2019-I, p. 28`). Declarația, a unui participant interesat, privește acceptarea unei schimbări interne, nu decizia unei intervenții.

**Cererea sau oferta de ajutor.** Contraproba principală privește zilele de 22–24 decembrie. Ambele rechizitorii susțin că Ion Iliescu și generalul Nicolae Militaru au solicitat la 23 decembrie intervenția sovietică, împiedicată de refuzul generalului Ștefan Gușă, șeful Marelui Stat Major (`OFF-2019 L4245–4263`; `OFF-2022, p. 270–271`). Persoanele vizate au negat solicitarea (`OFF-2022, p. 275`). În Raportul Senatului, Gușă declara că „s-a cerut clar măcar o brigadă de desant” și că Militaru cunoștea acest fapt (Partea IV, L581), în timp ce Partea a III-a menționează „ofertele ruşilor” (L35).

Textul cel mai apropiat de evenimente este o cronologie atribuită fondului MApN din decembrie 1989, reprodusă în *Opiniile separate* după o carte indicată acolo cu titlul *Armata în Revoluția din decembrie 1989* (p. 260). La 22 decembrie, ora 18:40, la întrebarea părții române privind eventuale concentrări de trupe, șeful Marelui Stat Major sovietic și prim-locțiitorul șefului Statului Major al Forțelor Armate Unite ale Tratatului de la Varșovia transmiteau, prin reprezentantul comandantului-șef al acestor forțe, că la frontieră „nu se concentrează nici un fel de trupe” și ofereau „sprijin în orice domeniu” (L1043–1047). La 23 decembrie, în jurul prânzului, „în prezenţa unor reprezentanţi ai conducerii F.S.N.”, generalul Nicolae Eftimescu l-a întrebat pe generalul Moiseev, șeful Marelui Stat Major sovietic, „dacă s-ar putea conta pe un ajutor militar sovietic împotriva teroriştilor”; răspunsul a fost că problema poate fi discutată numai între guverne (L1048–1049). Ofițerul care a făcut legătura reproduce formula aproape literal, în 2017 (`OFF-2022, p. 270`). Eftimescu, în fața comisiei senatoriale, o redă cu restrângeri: întrebarea ar fi fost dacă s-ar putea conta, la nevoie și în urma unei solicitări, pe o eventuală participare cu forțe specializate (*Opinii separate*, L1094–1096). Amândoi îi menționează printre cei prezenți pe Ion Iliescu și pe generalul Militaru, Eftimescu cu rezerve; după criteriul Ipotezei IV, repetarea nu constituie o confirmare independentă. Pentru acest canal, militar, textele atestă o întrebare exploratorie, nu o cerere formală. Aceeași cronologie și ofițerul care a făcut legătura consemnează și comunicarea generalului Gușă către Moiseev, după revenirea la minister, la 23 decembrie: el nu a cerut și nu va cere ajutor (*Opinii separate*, L1050; `OFF-2022, p. 270`).

**Canalul diplomatic.** O telegramă a Ambasadei Poloniei, trimisă la 23 decembrie după o sursă sovietică, consemnează o cerere: Ion Iliescu și Silviu Brucan ar fi solicitat Ambasadei sovietice ajutor militar, iar răspunsul ar fi fost că Uniunea Sovietică acordă orice fel de ajutor, cu excepția trupelor (Burakowski 2010). Vladimir Lapșin, diplomat în Ministerul de Externe sovietic, își amintește că însărcinatul cu afaceri la București a transmis cererea lui Iliescu în ziua atacului asupra Televiziunii, iar ministrul Șevardnadze a cerut ambasadei întâi să nege disponibilitatea Moscovei, apoi să evite subiectul (Lapșin 2019). Ziarul *Los Angeles Times* relata, la 24 decembrie 1989, că Gorbaciov anunțase în Congresul Deputaților Poporului respingerea unei cereri de ajutor militar venite de la conducerea Frontului (Parks 1989). Biroul Politic hotărâse, la 23 decembrie, contacte directe cu Frontul și ajutor umanitar și de alt fel, fără să menționeze trupe (Novopașin 2013, p. 548–549). Primele două relatări au la origine aceeași ambasadă și nu sunt confirmări independente; ele diferă în privința datei și a persoanelor. Ion Iliescu a negat cererea. Sursele citate reduc credibilitatea acestei negări și indică un refuz, nu o decizie prealabilă de intervenție.

**Generalul Gușă.** Generalul atribuia inițiativa conducerii țării, „în frunte cu Ion Iliescu”, care, în opinia lui, ar fi intenționat să transmită cererea prin el (*Opinii separate*, L1060–1064). Afirma că se ceruse „cel puţin o brigadă aeropurtată” și că el însuși îi telefonase lui Moiseev, pentru a preveni trimiterea trupelor (L1064–1067). Raportul Senatului relatează și un refuz anterior, la sediul CC, în noaptea de 22 spre 23 decembrie (Partea IV, L580–581), dar Gușă însuși preciza: „Asta s-a întâmplat în 23 decembrie” (*Opinii separate*, L1056). Convorbirea lui Gușă cu Moiseev, pe care ofițerul care a făcut legătura o plasează la două-trei ore după cea din jurul prânzului (`OFF-2022, p. 270`), este ulterioară anunțului televizat de la 10:30 și nu poate fi originea acestuia.

**Ion Iliescu.** El a calificat acuzația drept „o minciună sfruntată” și a susținut că numai Marele Stat Major discutase cu Moscova (*Opinii separate*, L1098–1102). În fața comisiei senatoriale recunoștea o singură discuție cu Ambasada sovietică, în după-amiaza zilei de 22 decembrie, purtată pentru a informa Moscova și a preveni un „sprijin frăţesc” (L1099), relata varianta potrivit căreia Moiseev îl întrebase pe Gușă dacă este nevoie de ajutor (L1100) și invoca declarația ulterioară a lui Gorbaciov că nu primise o asemenea cerere (L1103). Un alt general, care declara că nu cunoaște limba rusă, afirma însă că asistase la o convorbire telefonică a lui Ion Iliescu cu Moscova, în seara de 22 spre 23 decembrie (L1072–1090). Mărturiile sunt ulterioare, provin de la persoane implicate și nu concordă în privința datei și a participanților.

**Moscova.** Răspunsul oficial la acuzațiile lui Ceaușescu, transmis la 22 decembrie, ora 14:00, când regimul căzuse deja, califica drept absurdă ideea pregătirii unei intervenții (`ARH-1989-cwihp, L501–520`). Declarațiile din 24 decembrie nu concordă. Întrebat de ambasadorul american Jack Matlock despre un eventual apel al Frontului Salvării Naționale, I.P. Aboimov, adjunct al ministrului de externe, a răspuns că un asemenea scenariu nu era avut în vedere nici măcar teoretic și că „doctrina Brejnev” le aparține acum americanilor (`ARH-1998, L948–968`). În aceeași zi, Gorbaciov afirma în fața Congresului Deputaților Poporului că Frontul considera necesar „un ajutor din afara ţării” pentru completarea stocului de muniții, deși Gușă declarase că armata controlează situația (*Opinii separate*, L1107–1108). Refuzul diplomatic nu infirmă contactele din ziua precedentă.

**Mărturiile americane.** Potrivit notei sovietice a convorbirii, întrebarea lui Matlock era formulată la condițional, ceea ce, în interpretarea lui Thomas Blanton, autorul studiului citat, sugerează că apelul la care se referea nu fusese încă făcut. În memoriile lui Matlock, solicitarea este prezentată însă ca un fapt, iar Robert Hutchings, pe atunci în Consiliul Național de Securitate al Statelor Unite, plasează în ziua de 23 decembrie un apel al noii conduceri către Moscova și către Occident, motivat, ca în declarația lui Gorbaciov, prin lipsa muniției; *The Washington Post* din 25 decembrie cita, dimpotrivă, oficiali de la Washington potrivit cărora se ceruseră numai medicamente și ajutoare de urgență (`ARH-1998, L186–191, L302–312`). Aboimov nu menționează nicio cerere militară (L902–907).

**Frontiera de est.** Acuzarea deduce cererea și din prezența unor trupe sovietice la frontiera de est, considerând „mai presus de orice dubiu” că aceasta presupunea o solicitare prealabilă (`OFF-2019 L4271–4275`; `OFF-2022, p. 275`). Declarațiile din 2017–2018 pe care se întemeiază nu descriu însă același fapt (p. 271–275); unele relatează numai informații primite despre elicoptere sau coloane. Fostul șef de stat-major al Brigăzii de Grăniceri Iași relatează că, în după-amiaza zilei de 23 decembrie, omologii sovietici au cerut în cinci sectoare permisiunea de a acorda ajutor militar, fără să fi fost observate efective sau tehnică de luptă (`OFF-2022, p. 273`). Un comandant de la Iași fusese informat despre coloane de tancuri și transportoare, retrase până a doua zi, iar un alt martor menționează două rețele radio ale unor regimente de tancuri, dincolo de Prut (p. 274). Potrivit fostului șef de stat-major al Brigăzii de Grăniceri Iași, zgomotele de șenile auzite la frontieră nu au fost confirmate de alte surse, s-au intensificat după 22 decembrie și au încetat la scurt timp după întrevederi (p. 273). În Maramureș, potrivit fostului șef al Securității județene, un membru al comandamentului militar județean i-a cerut comandantului unității de grăniceri din Sighet, la 22 sau 23 decembrie, să permită intrarea unităților militare sovietice atunci când acestea se vor prezenta la frontieră (p. 271).

Un martor de la Botoșani leagă întrevederea solicitată de partea sovietică de anunțul Televiziunii (p. 271), care afirmase în jurul orei 10:30 că „s-a luat legătura cu Ambasada Sovietică, care ne-a promis ajutor militar imediat” (`OFF-2019 L4230–4234`). Explicația nu presupune nici o solicitare oficială, nici o decizie anterioară, dar nu se aplică relatărilor care plasează oferta, refuzul sau anunțul desantului încă din noaptea de 22 spre 23 decembrie (p. 275; Partea III, L35; Partea IV, L580–581). Potrivit rechizitoriului din 2022, disputa nu a fost însă cercetată de anchetele anterioare, care „nu au avut niciodată ca obiectiv edificarea cu privire la această conduită”, iar răspunderea penală pentru o eventuală infracțiune de trădare s-a prescris (`OFF-2022, p. 275`). Lipsa unei confirmări nu are deci valoare de contraprobă.

**Intrările de cetățeni sovietici.** Raportul Senatului consemnează o creștere a intrărilor de cetățeni sovietici de la 30.879 în decembrie 1988 la 67.530 în decembrie 1989, în timp ce totalul intrărilor de străini scade de la 300.879 la 231.967 (Partea I, L288). Fluxul este neobișnuit și poate fi explicat printr-o operațiune sub acoperire, dar și prin călătorii de tranzit, care reprezentau 69,7% dintre intrările din 22–30 decembrie (8.769 din 12.589; `MI-1991`). Demonstrarea unei operațiuni ar necesita dovada că o parte dintre călători a rămas în țară și a luptat, or rechizitoriul din 2022 semnalează existența la dosar a tabelelor de frontieră, dar nu le reproduce cifrele (`OFF-2022, p. 305`).

Cifre parțiale au fost publicate separat. Un tabel al Ministerului de Interne din 1991, publicat în facsimil de *Evenimentul zilei*, consemnează pentru intervalul 22–30 decembrie 1989 12.589 de intrări ale cetățenilor sovietici, dintre care 8.769 în tranzit, și 14.081 de ieșiri ([`MI-1991`](https://evz.ro/wp-content/uploads/2021/12/3-1-scaled.jpg)). Pentru întreaga lună, Peter Siani-Davies indică, după Sergiu Nicolaescu, 69.022 de intrări și 72.875 de ieșiri (n. 176, consultată într-o reproducere a ediției românești). Ieșirile depășesc intrările cu 1.492 și, respectiv, cu 3.853; un sold negativ, de 1.793, apare însă și în decembrie 1988. Totalul lunar al intrărilor indicat de Siani-Davies depășește totalul din Raportul Senatului, probabil printr-o eroare de adunare, explicată mai jos.

Datele nu susțin ideea unui surplus important de cetățeni sovietici rămași în țară din traficul lunii decembrie. Ele nu confirmă nici teza Laviniei Betea și a lui Larry Watts, citați în [*Adevărul*](https://adevarul.ro/stiri-interne/societate/ce-cautau-peste-25000-de-rusi-in-decembrie-1989-2410460.html), că circa 25.000 de persoane ar fi rămas, multe până în toamna anului 1990, dar nici nu o exclud: nu indică numărul călătorilor aflați deja în România la 1 decembrie și pot fi incomplete, întrucât, potrivit comandantului trupelor de grăniceri, după 22 decembrie punctele de trecere au funcționat „cu un minim de control” (`OFF-2019-I, p. 428`).

Estimările privind numărul combatanților nu suplinesc absența seriei complete. Partea a III-a menționează 10.000–20.000 de „posibili combatanţi” (L37), iar *Opiniile separate* indică circa 40.000 de „agenţi”, despre care afirmă, cu un singur exemplu, că „au participat la lupte” (L1391), fără o sursă primară. Surplusul față de decembrie 1988 este de 36.651 de intrări pentru întreaga lună: estimarea mai mare îl depășește, iar cea mai mică ar presupune ca între 27% și 55% din acest surplus să fi fost format din combatanți.

Un fost adjunct al `UM 0110`, unitatea de contraspionaj pentru țările socialiste, descrie automobile Lada îndreptate spre Iugoslavia, ocupate în majoritate de bărbați sub 50 de ani, cu „ţinută atletică” și vorbitori, în general, de limba română, care evitau cazarea publică. Supravegherea lor nu a relevat „nimic compromiţător” și nicio activitate ostilă; plecarea celor mai mulți i-a apărut totuși drept „finalul unei misiuni îndeplinite”, iar serviciul i-a considerat atunci o posibilă avangardă a altor forțe, neidentificate ulterior (`OFF-2022, p. 305`). În aceeași declarație, el afirma și că exista „o preocupare din partea sovieticilor pentru înlăturarea acestuia, fără o schimbare de regim”, cu referire la Nicolae Ceaușescu, și că serviciul sovietic cel mai activ în România era GRU, serviciul de informații al armatei (p. 276). Staționarea în afara hotelurilor este semnalată și în Timiș, Caraș-Severin, Brăila și Brașov (Partea I, L287, L289, L292; Partea VII, L504).

**Legăturile atribuite noii conduceri.** Rechizitoriul din 2022 susține o teză distinctă de cea a intervenției: o grupare civilă și militară, condusă politic de Ion Iliescu și formată înainte de 1989, ar fi urmărit înlăturarea lui Nicolae Ceaușescu, „dar menţinerea României în sfera de influenţă a URSS” (`OFF-2022, p. 22–23, 26`). Pentru Ipoteza VIII, probele invocate trebuie separate în funcție de ceea ce pot dovedi.

Prima categorie privește legăturile personale. Proba cea mai puternică este declarația din 2018 a unui fost ministru al apărării, potrivit căruia generalul Nicolae Militaru „s-a autodenunţat şi a relatat, în scris, legătura lui reală cu GRU”; documentul i-ar fi fost predat în 1980 (`OFF-2022, p. 95`). *Opiniile separate* menționau autodenunțul fără să indice sursa (L1597). Rechizitoriul nu reproduce nici înscrisul, nici documentarul „Corbii”, în care contraspionajul reunise datele despre grup (`OFF-2022, p. 23, 25`). Dacă legătura este reală, ea face plauzibile informarea Moscovei și preferința ei pentru noua conducere, dar nu dovedește o decizie de intervenție.

A doua categorie privește coordonarea evenimentelor și contrazice direct ipoteza. Fostul șef al Direcției I a Securității afirma în 2017 că revoluției i s-ar fi suprapus o lovitură militară „coordonată de agenţii KGB, pe baza indicaţiilor date de la Moscova” (`OFF-2022, p. 97`). Un fost șef al Marelui Stat Major atribuia în 2018 diversiunea unor generali aflați în legătură cu GRU și KGB (p. 95), iar șeful de cabinet al generalului Iulian Vlad, șeful Departamentului Securității Statului, se referea la acțiunea coordonată a unor militari cu studii în URSS (p. 98). În extrasele reproduse, niciunul nu indică sursa informației, iar doi dintre ei provin din instituția acuzată atunci de terorism. Alți doi martori îi contrazic în parte: unul consideră că numirea generalului Militaru nu a exprimat voința Moscovei (p. 98), iar celălalt exclude amestecul militar extern și atribuie planul unor autori interni, fără să înlăture un sprijin extern logistic, informativ și politic (p. 258, 304). Procurorul confirmă „temeinicia celor afirmate” de trei martori, între care fostul șef al Direcției I, în legătură cu motivația diversiunii (p. 255), dar nu reține nicio probă a participării unor forțe armate străine (p. 304). Există deci o contraprobă, dar aceasta este testimonială și tardivă: ea reduce certitudinea ipotezei, fără să o infirme.

**Bilanțul indiciilor.** Dintre indiciile așteptate ale unei intervenții decise în prealabil, corpusul consemnează, pentru zilele anterioare prăbușirii regimului, creșterea intrărilor, grupuri rămase în unele județe (Partea I, L287, L289–292), o coloană de peste 70 de camioane militare semnalată din 18 decembrie dincolo de frontieră, pe șoseaua Reni–Giurgiulești (L296), și zgomote neconfirmate la frontiera de est, care, potrivit martorului care le relatează, s-au intensificat după 22 decembrie (`OFF-2022, p. 273`). Partea a VIII-a a Raportului adaugă evacuarea, între 17 și 20 decembrie, a blocului în care locuiau diplomați sovietici și arderea unor documente la consulatul din Constanța, la 21 decembrie (L267), și consideră „posibilă” implicarea KGB și a GRU (L270), fără să citeze un document sovietic. Aceste elemente sunt compatibile cu o activitate informativă sau cu măsuri de precauție; niciunul nu atestă o decizie de intervenție, iar rechizitoriul din 2022 nu reține nicio probă juridică a participării unor forțe armate străine (p. 304). Nici documentele militare timpurii nu concordă: Comandamentul Aviației Militare, condus de generalul Rus, inculpat, nega orice „intervenţie străină” la 4 ianuarie 1990, iar sinteza apărării antiaeriene admitea „probabil, forţe externe”, neidentificate (p. 269).

Ofertele semnalate la frontieră sunt ulterioare prăbușirii regimului și nu atestă o decizie prealabilă. Sursele documentează, în schimb, contactele noii conduceri cu Ambasada sovietică, informată de Ion Iliescu încă din 22 decembrie (`PRM-1989-cc-cfsn-22dec, L131`), și un demers exploratoriu pe linie militară, a cărui inițiativă politică este contestată. Corpusul nu poate exclude o activitate informativă sovietică, o decizie luată la un nivel absent din documentele publicate sau contacte militare neconsemnate. Absența documentelor are și o explicație materială: potrivit fostului ei adjunct, `UM 0110`, care supraveghea serviciile sovietice, și-a distrus arhiva la 22 decembrie (`OFF-2022, p. 277`). Verdictul privește starea probelor, nu inexistența oricărei implicări.

**Semnalările anterioare datei de 22 decembrie.** Documente ale Direcției Informații a MApN consemnează aplicații sovietice în zona Cernăuți, la 14–17 octombrie, și lansări navale de rachete la vest de Crimeea, la 18–22 decembrie (Partea I, L295). Coloana de pe șoseaua Reni–Giurgiulești este cunoscută numai dintr-o informare a MApN din 10 februarie 1992, întocmită după o documentare de presă la Brăila (L296). Începând cu 9 decembrie, media autovehiculelor sovietice intrate zilnic ar fi crescut de la 80 la 1.000, cele mai multe „în „tranzit” spre Iugoslavia” (*Opinii separate*, L381). Partea a VIII-a afirmă că dispozitivul informativ și de diversiune sovietic „a fost conectat la toate fazele evenimentelor” (L254) și menționează controale rutiere care ar fi constatat „calitatea de militari a unor ocupanţi” (L262), dar apreciază că numărul persoanelor posibil implicate în acțiuni teroriste a fost „relativ mic” (L271).

**Traficul de frontieră.** Tabelul publicat în facsimil este un extras din situația Ministerului de Interne nr. 80755 din 1 aprilie 1991. În totalul lunar, dintre cele 69.022 de intrări din decembrie 1989, 43.201 aveau viză de tranzit; pentru decembrie 1988, nota 176 din Siani-Davies indică 30.879 de intrări și 32.672 de ieșiri. Cifrele nu au fost confruntate cu ediția tipărită. Totalul din 1989 depășește cifra din Raportul Senatului (67.530) cu 1.492, exact diferența dintre ieșirile și intrările din 22–30 decembrie (14.081 și 12.589). Explicația cea mai simplă este că, la întocmirea totalului mai mare, ieșirile acestui interval au fost adunate în locul intrărilor. Aceasta este o deducție a studiului de față, neverificată în tabelele originale. Față de totalul Senatului, soldul lunii ar fi de −5.345. Intervalul 22–30 decembrie face parte din totalul lunii, deci cele două solduri nu se confirmă reciproc. Pentru staționarea în afara hotelurilor există, pentru zilele de după 17 decembrie, și o explicație administrativă: la acea dată, Ceaușescu anunțase suspendarea primirii turiștilor străini (`PRM-1989-teleconferinta-17dec, L75`), iar editorul telegramelor diplomatice românești, Mircea Munteanu, consideră probabil ca închiderea granițelor să fi blocat în România numeroși călători (`ARH-1989-cwihp, L141–148`).

**Notele de contraspionaj (`HIP-024`).** `SRI Vol. 10` cuprinde note ale Direcției a III-a pentru 1–17 decembrie 1989. Dintre cei 455 de cetățeni străini aflați în obiectivele economice supravegheate, 124 erau din URSS, cel mai numeros grup (L505–510). Termenul „sovietic” apare totuși numai de trei ori, iar contextele nu indică o activitate ostilă (L539–544, L554–558, L560–563). Absența are o valoare limitată: volumul se oprește la 17 decembrie, iar activitatea unităților specializate, precum `UM 0110`, nu este reflectată în el.

### E.12 (Ipoteza IX) Contextul primului foc

**Contextul primului foc.** Pentru unele orașe, sursele leagă începutul sau intensificarea focului de acțiuni ale unor forțe aflate de aceeași parte, precum primul cartuș de la Arad, tras ca avertisment, potrivit comandantului garnizoanei, deși alți martori menționează focuri anterioare din clădirile vecine (Partea VII, L96), sau, după rechizitoriul din 2022, focul involuntar de la Brăila (`OFF-2022, p. 246`; Anexa E.2). La București, explicația prezentată imediat după deschiderea focului, din balconul sediului CC, atribuia primele rafale unor militari trimiși să verifice Palatul (`OFF-2022, p. 82, 126`); același act invocă în alt loc focuri accidentale sau de bucurie (p. 125). Pentru alte orașe, precum Reșița, Târgoviște, Craiova sau Turda, Raportul Senatului consemnează foc asupra unităților militare, pe care îl atribuie unor persoane sau elemente neidentificate la Târgoviște și la Craiova și unor elemente numite teroriste la Turda, fără să indice autorii la Reșița (Partea VII, L730, L808, L846–847, L904). Actele parchetelor contrazic această versiune, în grade diferite: la Reșița și Craiova indică și foc al militarilor asupra propriilor forțe (`OFF-2022, p. 242`, p. 314), iar cele 13 decese de la Turda le atribuie „schimburilor de focuri dintre militarii aflaţi în incinta unităţilor” (`OFF-2019-I, p. 208`; Anexa E.2). Pentru Târgoviște, rechizitoriul din 2022 neagă existența atacului. Un membru al comisiei interne de anchetă declara că `UM 01417` nu fusese atacată, „nici pe calea aerului, nici terestru”, și că militarii ei muriseră „ca urmare a focului fratricid” (`OFF-2022, p. 292–293`). Potrivit aceluiași martor, materialul comisiei a dispărut; concluzia ei este cunoscută numai din această declarație, din 2018. Pentru niciunul dintre cele patru orașe, versiunea Raportului nu poate constitui deci, singură, proba unui atac.

Cronologia este compatibilă cu declanșări locale într-un climat comun de alarmă. Întreruperea legăturilor telefonice (Anexa E.4) începuse, pentru rețelele Securității și ale Ministerului de Interne, la 22 decembrie: la Mangalia, la ora 18:00 (`OFF-2022, p. 304`), iar în teritoriu, potrivit generalului Iulian Vlad, din după-amiaza aceleiași zile (`OFF-2019-I, p. 281–282`). Ea putea fi deci contemporană cu primele focuri din acea seară, dar nicio sursă nu o pune în legătură cu vreunul dintre ele.

### E.13 (Ipoteza X) Conducerea focului, contraprobele și expertizele criminalistice

**Conducerea focului.** Cifra națională a consumului de muniție (capitolul 18) atestă un volum de foc foarte mare din partea armatei, nu și lipsa de control. Aceasta din urmă rezultă din documentele care descriu modul de conducere a focului. Potrivit Raportului Senatului, la 23 decembrie, ora 9:00, Marele Stat Major a ordonat „limitarea consumului exagerat de muniţie” (Partea IV, L611). Textul ordinului nu este cunoscut; dacă formularea îi aparține, disproporția era percepută de comandament în timpul evenimentelor. Raportul explică consumul prin lipsa conducerii unitare a focului, slaba instrucție, absența aparaturii de ochire pe timp de noapte și necunoașterea adversarului; muniția s-a consumat astfel „pentru lovirea unor obiective izolate” (L655). La Brașov, unde consumul este defalcat pe categorii de trăgători, militarii MApN au folosit 86,9% din cartușe, iar decizia parchetului militar, infirmată în 1999 ca incompletă, consemnează că nu fuseseră stabilite mijloace de comunicare între unități, fără a angaja răspunderea penală a comandanților (*Asociația „21 Decembrie 1989”*, §48, §52).

Cea mai directă mărturie militară este contrară interesului unității care a produs-o. Registrul istoric al Regimentului 321 Mecanizat, cunoscut prin rechizitoriul din 2022, consemnează consumul de muniție de la Otopeni pe categorii, dintre care cele nouă categorii de cartușe de 7,62 mm și de 14,5 mm însumează 478.141, și precizează: „Nu s-a respectat regimul de foc ordonat, consumându-se foarte multă muniţie, fără un minim efect”, niciun terorist nefiind ucis sau capturat (`OFF-2022, p. 204–205`). Valoarea probatorie a constatării este ridicată, chiar dacă, potrivit a doi martori citați de rechizitoriu și, în parte, potrivit examinării jurnalelor de către acuzare, unele jurnale de luptă au fost refăcute ulterior (p. 312–313). Același registru afirmă însă că teroriștii au atacat dispozitivul și că două transportoare blindate au fost lovite (p. 205), iar sinteza din 1992 consideră „în afară de orice îndoială” prezența unor trăgători izolați în zona aeroportului ([`SINT-1992, p. 36–37`](https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf#page=36)), deși atribuie incidentul din dimineața de 23 decembrie (capitolul 11) lipsei de cooperare ([p. 40](https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf#page=40)). Registrul atestă deci consumul, nerespectarea regimului de foc și absența rezultatului, nu și absența unui adversar.

O probă contemporană, valabilă numai pentru momentul înregistrat, este filmarea TVR din Piața Palatului, cunoscută aici prin descrierea și transcrierea din rechizitoriu: după circa 15 minute de foc generalizat, un bărbat care se prezenta drept comandantul dispozitivului a anunțat „Am dat foc palatului şi nu trebuia! Nimeni nu a tras în noi!” (`OFF-2022, p. 83`). Focul necontrolat nu este însă întotdeauna un foc deschis fără ordin: un tanchist relata că primise ordin „să tragem în toate mașinile care circulă cu farurile aprinse” (p. 193–194). În asemenea cazuri a lipsit verificarea țintei, nu comanda.

**Suspecții.** Ambele rechizitorii afirmă că MApN, serviciile de informații, justiția și mass-media nu au putut produce „proba indubitabilă a existenţei măcar a unui singur terorist” (`OFF-2019 L4516–4519`; `OFF-2022, p. 301`), formulare care nu exclude existența unor indicii. Lipsa oricărui caz probat între cele 1.425 de persoane reținute ca suspecte, potrivit rechizitoriului din 2022 (`OFF-2022, p. 248`), constituie un argument relevant împotriva existenței unei forțe numeroase, pentru care ar fi fost de așteptat cel puțin câteva cazuri probate. Ea nu clarifică situația unor autori izolați, a căror identificare ar fi depins de cercetări pe care anchetele le-au efectuat incomplet (Anexa E.10). Trecerea de la „nu există probe” (p. 247) la „nu au acționat” (p. 90, 301) depășește concluziile pe care le poate susține o asemenea anchetă. Pentru cinci orașe, acuzarea însăși afirmă numai că nu există probe contrare „mai presus de orice dubiu” sau „îndoială” (`OFF-2022, p. 243–247`), aplicând ipotezei opuse pragul condamnării.

Cazul local cel mai amplu, cel de la Sibiu, are o limită asemănătoare. Începând cu 22 decembrie, 409 angajați ai Ministerului de Interne și ai Securității au fost reținuți, fără să fie identificată vreo probă a unor acte ostile (`OFF-2022, p. 217, 249–250`), iar focul a continuat în oraș. Dacă toate aceste persoane erau deja reținute în timp ce focul continua, ceea ce actul nu precizează, cazul slăbește teza unei acțiuni a cadrelor locale; el nu privește trăgători din afara acestor cadre.

**Evaluarea din 1992.** Certitudinea exprimată în 2019 și în 2022 privind inexistența teroriștilor nu se regăsea în evaluarea parchetelor din 1992. Potrivit sintezei, între persoanele cercetate „nu au fost identificate elemente” reținute în circumstanțe care să demonstreze activități „de tip terorist” ([`SINT-1992, p. 25`](https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf#page=25)), ceea ce „nu înseamnă că astfel de elemente nu au putut exista” ([p. 31](https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf#page=31)). Aceeași sinteză consideră „în afara oricărei îndoieli” unele trageri ale unor elemente izolate ([`SINT-1992, p. 36`](https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf#page=36)); pentru cele din zona aeroportului Otopeni, invocă martori oculari și doi militari ai Regimentului 321 Mecanizat, unul ucis și unul rănit ([p. 36–37](https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf#page=36)). Ea deduce și un „plan prestabilit” din rachetele luminoase care precedau uneori focul ([p. 37](https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf#page=37)); autorii nu au fost stabiliți. Activitățile diversioniste sunt prezentate drept „un fapt cert”, ai cărui autori nu au putut fi stabiliți ([p. 45](https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf#page=45)), limită pe care rechizitoriul din 2019 o recunoaște pentru diversiunea radioelectronică (`OFF-2019-I, p. 352`; Anexa E.5). Dintre cele 1.800 de lucrări clasificate atunci, 48 privesc morți și răniți în urma unor trageri ale unor elemente „care pot fi considerate ca diversioniste”; 100, între care cele privind incidentul de la Otopeni, „par a se datora lipsei de cooperare”, reținută separat în cel puțin alte 102 cauze; 486 au rămas neclarificate ([`SINT-1992, p. 42–47`](https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf#page=42)). Clasificarea nu indică volumele din dosar.

**Contraproba: trăgătorii neidentificați.** Ipoteza ar fi slăbită dacă o parte însemnată a focului ar fi venit de la atacatori reali, iar rechizitoriul reproduce, de regulă fără comentarii, declarații în acest sens. Cele mai puternice descriu un bărbat fără acte, cu uniformă sub combinezon, care a tras asupra apărătorilor sediului CC și a fost împușcat (`OFF-2022, p. 127–128`), cinci sau șase trăgători lângă Palat, unde au murit doi militari (p. 135), și persoane în combinezoane negre pe terase, la Sibiu (p. 67). Explicațiile concurente se sprijină pe același act: clădirile erau ocupate de militari și de civili înarmați (p. 124–125), combinezoane negre purtau și tanchiștii (p. 301), iar verificările nu au dus la descoperirea unor arme sau a unor trăgători (p. 125, 160, 165, 191, 243). Niciunul dintre cazuri nu a fost însă elucidat prin identificarea autorului tirului. Relatările nu dovedesc existența unor atacatori organizați, dar arată că atribuirea tuturor deceselor din Piața Palatului focului fratricid (p. 125) nu este demonstrată. Verdictul rămâne, de aceea, limitat la lipsa de control.

**Decesele revendicate de unități militare.** Contraproba cea mai importantă provine de la unități care au raportat uciderea unor teroriști. Ea ar fi decisivă dacă documentele ar indica identități, arme sau acte de predare; asemenea date lipsesc însă. Jurnalul Regimentului 70 Geniu Aviație, întocmit în 1991, consemnează 27 de morți la 23 decembrie și încă 9 la 24 decembrie, în centrul Capitalei (`Dosar, CC, vol. 62, p. 207–214`; pentru Brașov, mai jos); ordonanța din 2010, infirmată ulterior, menționează însă la București numai patru decedați neidentificați (`ORD-2010, ep. 3`). Cazul cel mai precis este cel din Piața Iancului: la 23 decembrie, un echipaj USLA a ucis, într-un apartament identificat ca loc din care se trăgea, două persoane îmbrăcate în civil și fără documente. Cadavrele au fost preluate de gărzile patriotice, iar destinația lor ulterioară nu este cunoscută; *Opiniile separate*, care relatează cazul, ridică problema locului în care se află armamentul (L907–908). Până la confruntarea cu registrele medico-legale, aceste relatări nu pot fi folosite ca probă a existenței atacatorilor, dar nici ignorate. Urmele unui atac au putut fi și fabricate: la Târgoviște, comandantul `UM 01417` i-ar fi cerut zugravului unității „să fac să pară că s-a tras în noi” (`OFF-2022, p. 294`).

Rezultatul analizei individuale a deceselor de la Timișoara (Anexa A.9) contrazice jurnalele de luptă, fără să elimine posibilitatea unor atacatori izolați. Potrivit jurnalului UM 01068, de la ora 1:15 cazarma din strada Oituz „a fost puternic atacată de terorişti” (`Bălan 2011, p. 110`), în timp ce Bălan constată că „nu s-a probat acest lucru şi nicio persoană nu a încercat să pătrundă în cazarmă” (p. 115). Proiectilele identificate, provenite de la doi morți și doi răniți, aveau calibrul de 7,62 mm, din dotarea curentă a armatei, ceea ce nu permite nici determinarea unității, nici excluderea unui trăgător din afara armatei. Afirmația lui Bălan că toți autorii au fost militari sau civili înarmați de aceștia (p. 163) depășește probele individuale în cele nouă cazuri neelucidate.

**Consecințe.** Împreună cu ordinele și registrele care îl descriu, consumul de muniție susține ipoteza amplificării violenței prin foc necontrolat; absența, din documente independente, a unor adversari uciși, capturați sau dezarmați în proporții corespunzătoare constituie un argument împotriva existenței unei forțe adverse numeroase.

**Expertizele criminalistice și muniția atipică.** Dintre cele șase expertize cunoscute din 1990–1991, prezentate în tabel, trei explică diametrul neobișnuit al obiectului examinat prin dimensiunea reală a unui glonț sau a unui miez din dotarea armatei, iar două privesc muniție netrasă; numai un glonț de 9 mm rămâne neatribuit. Rezultatul reduce valoarea de indiciu a calibrelor „atipice”, dar nu se extinde la toate proiectilele semnalate, între care glonțul găsit, potrivit Raportului Senatului, în cadavrul unuia dintre studenții militari uciși la sediul MApN (Partea IV, L593). Niciunul dintre obiectele examinate nu este legat de o victimă.

| Raport | Obiect examinat | Constatare |
|---|---|---|
| `98 / 24 martie 1990` | cinci cartușe din fostul Comitet Central | muniție de vânătoare Kynoch `.375` și RWS `6,5 × 68`, netrasă |
| `86 / 19 aprilie 1991` | două fragmente din zona Televiziunii | miezuri de gloanțe de `7,62 mm`, scurt și lung |
| `146 / 23 mai 1991` | glonț cu diametrul de `5,6 mm` | calibrul `5,45 mm`, pentru armament model `86` |
| `168 / 18 iunie 1991` | glonț de `9 mm` lung | tras; armă neidentificată, între variante și un pistol-mitralieră „Orița” `1941` |
| `182 / 26 iunie 1991` | corp cu diametrul de `5,9 mm` | miezul de oțel al unui glonț de `7,62 mm` scurt, perforant-incendiar |
| `193 / 28 iunie 1991` | glonț de `6,5 mm` | muniție de vânătoare, netrasă |

*Surse: `Dosar, TVR, vol. 99, p. 79 și urm.`, și `vol. 100, p. 28–30, 44–46`; `Dosar, CC, vol. 105, p. 594–600`. Rapoartele 86, 146 și 182 sunt cunoscute numai din rezumatul aflat în vol. 99.*

Obiectele examinate în 1991 au fost predate la peste un an după fapte. O confuzie similară între miez și proiectil apare la Brașov, unde, potrivit unui martor, un civil prezentase un miez de cartuș de 7,62 mm drept provenit de la o armă „UZI” (`OFF-2022, p. 240`).

**Cazul civilului reținut la Brașov.** În dimineața de 23 decembrie, a fost reținut un civil care avea asupra sa o armă cu lunetă. El a declarat inițial că o primise de la un ofițer de securitate pentru a trage în manifestanți, apoi și-a retras afirmația și a murit în arest în ianuarie 1990. Imediat după reținere suferise violențe grave, care, potrivit rechizitoriului, i-au afectat întreaga conduită ulterioară și care reduc valoarea declarațiilor lui. Potrivit unei note a procurorului militar din 27 decembrie, comandantul unei unități MApN confirmase telefonic că arma aparținea unității sale și că fusese în dotarea unui soldat ucis în noaptea de 22 spre 23 decembrie, motiv pentru care rechizitoriul din 2022 respinge calificarea de terorist, recunoscând totuși „o stare de fapt confuză” și lipsa de interes a autorităților, până la 27 decembrie, pentru armă și muniție (p. 311–312). Cazul nu dovedește existența unei rețele, dar arată că nu a fost efectuată o verificare materială imediată. Un civil audiat ca martor declară că a primit o armă cu lunetă la 24 decembrie, la ordinul unui general, și că un alt civil din aceeași clădire avea și el una, fără să spună de când (`OFF-2022, p. 235–236`); prima a fost deci primită după noaptea de 22 spre 23 decembrie, în care, potrivit rechizitoriului, au fost ucise în zona centrală 39 de persoane (p. 231). Școala militară din oraș a consemnat, în schimb, trei „nimiciți” și doi capturați (`Dosar, vol. 105, p. 97`), fără să indice identități, arme sau acte de predare.

**Simulatoarele de foc.** Folosirea lor ar explica o parte din consum prin provocare, dar niciunul dintre documentele consultate nu descrie un exemplar examinat. Ambele rechizitorii susțin că ancheta nu a identificat nicio probă (`OFF-2019 L4481–4485`; `OFF-2022, p. 299`), în timp ce Raportul Senatului afirmă că unele au fost capturate; potrivit militarilor, ar fi fost predate Procuraturii, unde evidența lor nu mai poate fi urmărită (Partea IV, L999). Același raport reproduce declarațiile a doi locuitori din zona Televiziunii care descriu asemenea dispozitive (Partea IV, L997–998).

Rechizitoriul din 2022 reproduce, la rândul lui, declarațiile a doi foști miniștri ai apărării: potrivit primului, asemenea dispozitive se fabricau în România din anii 1970; potrivit celui de-al doilea, care nu le-a văzut, le deținea numai Batalionul 404 Buzău. O notă nesemnată și nedatată relatează că militari ai acestui batalion au instalat simulatoare în jurul Comitetului Județean din Timișoara (p. 300–301), deci înainte de 22 decembrie și de către armată. Începând cu 22 decembrie, batalionul a acționat la București; acuzarea precizează că deținerea dispozitivelor nu dovedește folosirea lor (p. 300). Întrebat despre existența simulatoarelor, fostul șef al Departamentului Securității Statului răspunsese că „tot Securitatea le avea” (Partea IV, L995). Bălan arată că armata nu a prezentat anchetei asemenea aparate, dar, pe baza martorilor oculari, consideră că ele au fost folosite (`Bălan 2011, p. 170`). Sinteza militară din 1991 susține că dispozitivele au fost folosite „pe scară largă” (`CAAT-1991, p. 189`), iar *Sinteza Parchetelor*, că acestea nu au fost găsite (p. 132), afirmație care, potrivit contextului, privește numai o zonă a Capitalei. Lipsa lor din dosar nu permite deci concluzia că ele nu au fost folosite.

## Anexa F — Ipotezele de lucru care nu au fost reținute

Anexa enumeră cele 11 ipoteze de lucru care nu au fost reținute în lucrare, dintre cele 29 descrise în secțiunea *Proveniența ipotezelor*, de la începutul părții I, și o ipoteză examinată ulterior, înscrisă pe ultimul rând. Motivele au fost stabilite retrospectiv, din conținutul fișelor și din textul lucrării, și au fost confirmate de autor; numai pentru `HIP-021` există o consemnare anterioară. Fișele nu sunt publicate.

| Fișa | Conținutul | Elementele păstrate în lucrare | Motivul abandonării |
|---|---|---|---|
| `HIP-001` | Detașarea armatei în economie ar fi lăsat garnizoana Timișoara fără efective la 17 decembrie | Nimic | Privește represiunea de până la 22 decembrie; un singur caz, fără test |
| `HIP-002` | O eroare de datare într-o ediție americană a documentelor diplomatice (19 în loc de 20 decembrie) | Convorbirea din 20 decembrie, în Anexa E.11 | Constatare punctuală |
| `HIP-004` | Trei constatări despre frontiere, un zvon și exagerarea cifrelor victimelor | Traficul de frontieră, în Anexa E.11 | Reunea teme fără legătură între ele |
| `HIP-006` | Ordine contradictorii ale Ministerului Apărării Naționale la 17 decembrie, la Timișoara | Nimic | Privește 17 decembrie; reconstituire, fără test |
| `HIP-008` | Sibiu față de Cluj: trei versiuni oficiale ale unui zbor și cauzele bilanțului de la Sibiu | Perechea Turda–Cluj (Ipoteza II) | Înlocuită de comparația pe perechi (`HIP-019`) |
| `HIP-009` | Otopeni și USLA: foc între unități proprii, alături de cazuri neexplicate | Anexa E.7 și capitolul 11 | Integrată în cazul București (`HIP-020`) și în Ipoteza III |
| `HIP-014` | *Misiuni-capcană* ca tipar național; mesaje ale USLA nedifuzate de televiziune | Nimic, ca tipar | Presupune o intenție pe care documentele nu o dovedesc |
| `HIP-015` | Trei constatări din volumele SRI: comunicațiile radio, efectivele Securității, energia | Efectivele (Ipoteza I), energia (Anexa E.8), comunicațiile radio (Ipoteza III) | Împărțită între alte fișe |
| `HIP-021` | Comanda armatei, împărțită între sediul Comitetului Central și Ministerul Apărării Naționale; rolul Direcției Operații | Anexa E.3 | Reexaminată ulterior: două dintre cele trei consecințe ale ei nu s-au verificat |
| `HIP-025` | Analiza detaliată a cazului Sibiu: 86 de morți și patru anomalii | Calculul fără Sibiu și Brașov (Ipoteza I) | Studiu al unui singur oraș |
| `HIP-026` | Creșterea cifrelor victimelor în presa internațională, de la 73 la 100.000 | Cifrele din stenograma de la Târgoviște, în Anexa A.7 | Privește presa, nu documentele oficiale |
| — | Un grup civil și militar format înainte de 1989, din care ar fi făcut parte generali agenți ai serviciilor sovietice GRU sau KGB, ar fi preluat puterea după 22 decembrie | Declarațiile despre legăturile atribuite noii conduceri, în capitolul 16 (Ipoteza VIII) | Nu poate fi verificată: apartenența la GRU sau la KGB este afirmată numai după 1989, fără ca vreun înscris să fie reprodus |

Ultima ipoteză din tabel nu face parte dintre cele 29 de fișe; ea a fost examinată ulterior. Existența unui grup de opoziție anterior anului 1989 este susținută de declarațiile din 1993–1995 ale unor participanți (`OFF-2019-I, p. 19–27`) și de declarații din 2017–2018 (`OFF-2022, p. 23–26`); potrivit rechizitoriului din 2022, Ion Iliescu „a negat în public sau a bagatelizat existenţa acestui grup” (p. 27). Legătura unor generali cu GRU sau cu KGB este o afirmație distinctă. Ea apare într-o declarație din 1993 (`OFF-2019-I, p. 394`), în *Opiniile separate* (L1192, L1237–1239, L1316, L1597, L1600), în declarații din 2017–2018 (`OFF-2022, p. 23, 25, 95`) și în concluziile procurorului (p. 102, 315). Sursele nu concordă nici asupra serviciului: generalul Nicolae Militaru este legat de KGB în declarația din 1993 și de GRU în cea din 2018 (`OFF-2022, p. 95`). Autodenunțul atribuit lui (p. 95) și documentarul „Corbii” (`OFF-2022, p. 23, 25`), invocate ca probe, sunt cunoscute numai din declarații. Publicarea lor ar permite reexaminarea ipotezei.

---

## Anexa G — Persoanele cu funcții de conducere numite în lucrare

Tabelul cuprinde cele 17 persoane de pe pagina actorilor de pe site care sunt numite în lucrare, cu funcția deținută în decembrie 1989. Situația judiciară privește numai faptele din decembrie 1989 și urmează istoricul cauzelor din rechizitoriul din 2022 (`OFF-2022, p. 9–22`). *Clasare* desemnează soluțiile dispuse prin rechizitoriul din 5 aprilie 2019 și menținute de Înalta Curte de Casație și Justiție (p. 22), iar *fără mențiune*, absența persoanei din acest istoric. Față de cei trei inculpați nu există o hotărâre pe fond; restituirea cauzei și prezumția de nevinovăție sunt prezentate în capitolul 1. Ultima coloană indică locurile în care persoana este numită, cu excepția Anexelor C, D și H.

| Persoana | Funcția în decembrie 1989 | Situația judiciară | Locul în lucrare |
|---|---|---|---|
| Silviu Brucan | membru al CFSN (Monitorul Oficial nr. 1/1989, L116) | clasare, ca urmare a decesului (`OFF-2022, p. 21`) | Anexa E.11 |
| Nicolae Ceaușescu | șef al statului, până la 22 decembrie (`OFF-2022, p. 46`) | condamnat la moarte și executat, fără posibilitatea unei căi de atac (`OFF-2022, p. 298`); clasare, pentru autoritate de lucru judecat (p. 21) | capitolele 3, 7, 8, 12 și 14; Anexele A.1, A.6, A.8, B, E.3, E.10 și E.11 |
| Mihai Chițac | comandant al Garnizoanei București (`OFF-2022, p. 29`); ministru de interne, din 28 decembrie (Decretul CFSN nr. 22/1989) | condamnat în 2007 la 15 ani de închisoare pentru omor deosebit de grav, la Timișoara; recurs respins în 2008 (`OFF-2022, p. 13–14`) | Anexele A.6 și E.3 |
| Nicolae Eftimescu | prim-locțiitor al șefului Marelui Stat Major și șef al Direcției Operații (`OFF-2022, p. 51`) | clasare, ca urmare a decesului (`OFF-2022, p. 21`) | Anexele E.3, E.7 și E.11 |
| Ștefan Gușă | prim-adjunct al ministrului apărării și șef al Marelui Stat Major (`OFF-2022, p. 29`) | fără mențiune | capitolul 13; Anexele A.5, A.6, E.3, E.4 și E.11 |
| Ion Iliescu | conducător al CFSN; președinte al CFSN, din 26 decembrie (`OFF-2019-I, p. 392`) | inculpat pentru infracțiuni contra umanității (`OFF-2022, p. 1`); cauza este restituită la parchet | capitolele 1, 7, 13 și 20; Anexele A.4, A.5, E.1, E.3, E.6, E.9, E.10, E.11 și F |
| Vasile Ionel | șef al Marelui Stat Major, din 28 decembrie (Decretul CFSN nr. 20/1989) | fără mențiune | Anexa E.3 |
| Gheorghe Logofătu | șef al Academiei Militare (`OFF-2019-I, p. 242`) | fără mențiune | Anexa E.3 |
| Virgil Măgureanu | reprezentant al CFSN, ca observator, la procesul de la Târgoviște, după rechizitoriu (`OFF-2022, p. 291`) | fără mențiune | Anexa E.3 |
| Vasile Milea | ministru al apărării, decedat la 22 decembrie (`OFF-2022, p. 78`) | clasare, ca urmare a decesului (`OFF-2022, p. 21`) | capitolul 13; Anexele A.5 și E.3 |
| Nicolae Militaru | general în rezervă; ministru al apărării, prin decret din 26 decembrie (Decretul CFSN nr. 3/1989) | clasare, ca urmare a decesului (`OFF-2022, p. 21`) | capitolul 16; Anexele A.5, E.1, E.3, E.11 și F |
| Tudor Postelnicu | ministru de interne (`OFF-2022, p. 11`) | condamnat la 17 ani de închisoare pentru complicitate la omor deosebit de grav (`OFF-2022, p. 9`) și la 6 ani pentru lipsire de libertate (p. 11); clasare, pentru autoritate de lucru judecat (p. 21) | Anexele A.5 și E.3 |
| Petre Roman | prim-ministru, din 26 decembrie (Decretul CFSN nr. 1/1989) | clasare, deoarece nu există probe concludente (`OFF-2022, p. 21`) | Anexa E.3 |
| Iosif Rus | comandant al Aviației Militare (`OFF-2022, p. 1`) | inculpat pentru infracțiuni contra umanității (`OFF-2022, p. 1`); cauza este restituită la parchet | capitolele 1, 13 și 20; Anexele A.5, E.7 și E.11 |
| Victor Atanasie Stănculescu | prim-adjunct al ministrului apărării (`OFF-2022, p. 29`); ministru numit verbal la 22 decembrie (p. 69) | condamnat în 2007 la 15 ani de închisoare pentru omor deosebit de grav, la Timișoara; recurs respins în 2008 (`OFF-2022, p. 13–14`); clasare, ca urmare a decesului, pentru faptele din 22–31 decembrie (p. 21) | capitolul 13; Anexele A.5, E.1, E.3, E.4 și E.10 |
| Iulian Vlad | ministru secretar de stat și șef al Departamentului Securității Statului (`OFF-2022, p. 11`) | condamnat la 12 ani de închisoare pentru complicitate la omor deosebit de grav (`OFF-2022, p. 12`) și la 4 ani pentru lipsire de libertate (p. 11); clasare, pentru autoritate de lucru judecat (p. 21) | Anexele A.5, E.1, E.3, E.4, E.7, E.11 și E.12 |
| Gelu Voican Voiculescu | membru al CFSN (Monitorul Oficial nr. 1/1989, L116); viceprim-ministru, din 28 decembrie (`OFF-2022, p. 103`) | inculpat pentru infracțiuni contra umanității (`OFF-2022, p. 1`); cauza este restituită la parchet | capitolele 1, 13 și 20; Anexele A.4, A.5 și E.3 |

Tabelul nu cuprinde afilierile atribuite de martori și nici relațiile dintre persoane. Acestea se află pe pagina actorilor de pe site, cu sursa fiecăreia și, unde a fost identificată, cu contraproba.

---

## Anexa H — Bibliografie

Lista cuprinde izvoarele și lucrările citate sau incluse în corpus. Codul dintre paranteze drepte este forma prescurtată a identificatorului sau a formei de citare din tabelele Anexei C, unde se află și lista completă a fișierelor. Sursele complementare de la punctul I și lucrările de la punctul II nu fac parte din corpus.

**I. Izvoare**

*I.1. Documente de arhivă și piese de dosar, consultate în copii publicate online*

- Serviciul Român de Informații, Fondul Documentar 11408, vol. 1–13, desecretizat la 22 decembrie 2022, [sri.ro](https://www.sri.ro/assets/files/dosare-desecretizate/22.12.2022/Vol1.pdf) (vol. 1), accesat la 26 decembrie 2026. [`PRM-1989-sri-fond-11408`]
- Institutul Central pentru Tehnică Militară, *Constatări, concluzii și propuneri rezultate din acțiunile de luptă desfășurate în perioada 15–28 decembrie 1989*, 2 aprilie 1990, dosarul penal, Documente, vol. IV, scanări, [blogul lui Richard Andrew Hall](https://romanianrevolutionofdecember1989.com/2025/06/04/comandamentul-apararii-antiaeriene-a-teritoriului-c-a-a-t-9-aprilie-1990-constatari-concluzii-propunere-rezultate-din-actiunile-de-lupta-desfasurata-in-perioada-15-28-decembrie-1989/), accesat la 26 decembrie 2026. [`ICTM-1990`]
- Marele Stat Major, sinteza acțiunilor de luptă ale unităților subordonate CAAT, 22 decembrie 1989 – 17 ianuarie 1990, 3 mai 1991, scanări, [blogul lui Richard Andrew Hall](https://romanianrevolutionofdecember1989.com/2025/07/14/), accesat la 26 decembrie 2026. [`CAAT-1991`]
- Dosarul penal, piese din volumele 62, 99, 100 și 105 și din Documente, vol. X, scanări, blogul lui Roland O. Thomasson, accesat la 26 decembrie 2026; adresa fiecărei piese se află în tabelul surselor complementare din Anexa C. [`Dosar`]
- Ministerul de Interne, extras din situația nr. 80755 din 1 aprilie 1991, anexa nr. 4, facsimil publicat de [*Evenimentul zilei*](https://evz.ro/prezenta-strainilor-pe-teritoriul-romaniei-in-timpul-evenimentelor-din-decembrie-1989-documente.html), accesat la 26 decembrie 2026. [`MI-1991`]

*I.2. Documente parlamentare și judiciare*

- Senatul României, Comisia Senatorială „Decembrie 1989”, *Raport privind acțiunile desfășurate în Revoluția din decembrie 1989*, 1994, părțile I–VIII și *Opinii separate*, după republicarea neoficială în serial de pe situl [Ziariști Online](https://www.ziaristionline.ro/2013/01/29/ce-ascundea-sergiu-nicolaescu-sub-presul-revolutiei-un-ofiter-de-informatii-rupe-tacerea-raport-privind-actiunile-desfasurate-in-revolutia-din-decembrie-1989-i/) (partea I, 29 ianuarie 2013), accesat la 27 decembrie 2026; text necolaționat cu originalul. [`OFF-1994`]
- Parchetele Militare, *Sinteza principalelor constatări efectuate din analiza actelor și lucrărilor de urmărire penală, astfel cum au rezultat din dosarele Revoluției*, [1992], 51 p., facsimil, [*Luju*](https://www.luju.ro/static/files/2019/decembrie/22/Raport_Parchet_Militar_-_crime_Revolutie_-_1992_Luju.pdf), accesat la 26 decembrie 2026. [`SINT-1992`]
- Curtea Supremă de Justiție, Secția penală, sentința nr. 9/1999, dosar nr. 2955/1998, [procesulcomunismului.com](https://www.procesulcomunismului.com/marturii/fonduri/mmioc/curteasup/docs/0300cupr.htm), accesat la 26 decembrie 2026. [`DOS-1999`]
- Comisia Prezidențială pentru Analiza Dictaturii Comuniste din România, *Raport final*, coord. Vladimir Tismăneanu, București, 2006, [Internet Archive](https://archive.org/details/ComisiaPrezidentialaPentruAnalizaDictaturiiComunisteDinRomania-Raport), accesat la 26 decembrie 2026. [`OFF-2006`]
- Curtea Europeană a Drepturilor Omului, *Agache și alții c. României*, nr. 2712/02, 20 octombrie 2009, [HUDOC](https://hudoc.echr.coe.int/eng?i=001-123265), accesat la 26 decembrie 2026. [`DOS-2009-cedo-agache`]
- Curtea Europeană a Drepturilor Omului, *Șandru și alții c. României*, nr. 22465/03, 8 decembrie 2009, [HUDOC](https://hudoc.echr.coe.int/eng?i=001-123654), accesat la 26 decembrie 2026. [`DOS-2009-cedo-sandru`]
- Curtea Europeană a Drepturilor Omului, *Lăpușan și alții c. României*, nr. 29007/06 ș.a., 8 martie 2011, [HUDOC](https://hudoc.echr.coe.int/eng?i=001-103780), accesat la 26 decembrie 2026. [`DOS-2011-cedo-lapusan`]
- Curtea Europeană a Drepturilor Omului, *Asociația „21 Decembrie 1989” și alții c. României*, nr. 33810/07 și 18817/08, 24 mai 2011, [HUDOC](https://hudoc.echr.coe.int/eng?i=001-123039), accesat la 26 decembrie 2026. [`DOS-2011-cedo-asociatia-21-decembrie`]
- Curtea Europeană a Drepturilor Omului, *Elena Apostol și alții c. României*, nr. 24093/14 ș.a., 23 februarie 2016, [HUDOC](https://hudoc.echr.coe.int/eng?i=001-160863), accesat la 26 decembrie 2026. [`DOS-2016-cedo-elena-apostol`]
- Curtea Europeană a Drepturilor Omului, *Ecaterina Mirea și alții c. României*, nr. 43626/13 ș.a., 12 aprilie 2016, [HUDOC](https://hudoc.echr.coe.int/eng?i=001-161984), accesat la 26 decembrie 2026. [`DOS-2016-cedo-ecaterina-mirea`]
- Parchetul de pe lângă Înalta Curte de Casație și Justiție, Secția Parchetelor Militare, ordonanța din 18 octombrie 2010, dosar nr. 97/P/1990, transcriere de Marius Mioc, [*Cercetările Parchetului în dosarul revoluției*](https://mariusmioc.wordpress.com/2013/05/23/cercetarile-parchetului-in-dosarul-revolutiei-consideratii-generale/), 2013–2017, accesat la 26 decembrie 2026. [`ORD-2010`]
- Parchetul de pe lângă Înalta Curte de Casație și Justiție, Secția Parchetelor Militare, ordonanța de clasare din 14 octombrie 2015, dosar nr. 11/P/2014, [mpublic.ro](https://mpublic.ro/old/presa/2015/ordonanta_clasare_14_10_2015.pdf), accesat la 26 decembrie 2026. [`ORD-2015`]
- Parchetul de pe lângă Înalta Curte de Casație și Justiție, Secția Parchetelor Militare, rechizitoriul din 5 aprilie 2019, dosar nr. 11/P/2014, extras public anonimizat, 198 p., [G4Media](https://www.g4media.ro/wp-content/uploads/2019/04/Extras-rechizitoriu-Dosarul-Revolu%C8%9Biei.pdf), accesat la 26 decembrie 2026. [`OFF-2019`]
- Parchetul de pe lângă Înalta Curte de Casație și Justiție, Secția Parchetelor Militare, rechizitoriul din 5 aprilie 2019, dosar nr. 11/P/2014, vol. I, 501 p., [*Luju*](https://luju.ro/static/files/2021/martie/26/rechizitoriu_Revolutia_1989.pdf), accesat la 26 decembrie 2026. [`OFF-2019-I`]
- Parchetul de pe lângă Înalta Curte de Casație și Justiție, Secția Parchetelor Militare, rechizitoriul din 29 iulie 2022, dosar nr. 11/P/2014, volumul public, 345 p., [mpublic.ro](https://old.mpublic.ro/sites/default/files/PDF/rechizitoriu_revolutie.pdf), accesat la 26 decembrie 2026. [`OFF-2022`]
- Înalta Curte de Casație și Justiție, încheierea din 14 iunie 2024, dosar nr. 1687/1/2022/a2, 145 p., [*Luju*](https://luju.ro/static/files/2024/iulie/14/ICCJ_Revolutie.pdf), accesat la 26 decembrie 2026. [`ÎCCJ-2024`]

*I.3. Stenograme, ediții de documente și date statistice*

- Stenograma ședinței Comitetului Politic Executiv al CC al PCR din 17 decembrie 1989, republicare online a cărei adresă nu a fost consemnată la preluare; text necolaționat cu originalul. [`PRM-1989-cpex-17dec`]
- Teleconferința lui Nicolae Ceaușescu din 17 decembrie 1989, transcriere de Marius Mioc, [blogul lui Marius Mioc](https://mariusmioc.wordpress.com/2010/01/26/ceausescu-17-decembrie-1989-intr-o-ora-trebuie-restabilita-complet-ordinea-la-timisoara-audio/), 26 ianuarie 2010, accesat la 26 decembrie 2026. [`PRM-1989-teleconferinta-17dec`]
- Stenograma teleconferinței din 20 decembrie 1989, refăcută la 4 ianuarie 1990, ANIC, fond CC al PCR, Secția Cancelarie, dosar 338/1989, f. 9–35 (pentru ansamblul stenogramelor publicate), [*Revista 22*](https://revista22.ro/dosar/20-de-ani-de-la-revolu355ie-ceau351escu-decembrie-1989), accesat la 26 decembrie 2026. [`STEN-1989`]
- „Monitorul Oficial al României”, nr. 1, 22 decembrie 1989, și nr. 2, 25 decembrie 1989, Wikisource ([nr. 1](https://ro.wikisource.org/wiki/Monitorul_Oficial_al_Rom%C3%A2niei_nr._1/1989), [nr. 2](https://ro.wikisource.org/wiki/Monitorul_Oficial_al_Rom%C3%A2niei_nr._2/1989)), accesat la 26 decembrie 2026. [`PRM-1989-monitorul-oficial`]
- Consiliul Frontului Salvării Naționale, decretele nr. 1, 3, 4, 20, 22 și 33, 26–30 decembrie 1989, „Monitorul Oficial al României”, nr. 5, 27 decembrie 1989, nr. 6, 29 decembrie 1989, și nr. 8, 31 decembrie 1989, Portalul legislativ ([nr. 1](https://legislatie.just.ro/Public/DetaliiDocument/46922), [nr. 3](https://legislatie.just.ro/Public/DetaliiDocument/19887), [nr. 4](https://legislatie.just.ro/Public/DetaliiDocument/19891), [nr. 20](https://legislatie.just.ro/Public/DetaliiDocument/46985), [nr. 22](https://legislatie.just.ro/Public/DetaliiDocument/46987), [nr. 33](https://legislatie.just.ro/Public/DetaliiDocument/46940)), accesat la 27 decembrie 2026. [`Decretul CFSN`]
- Stenograma convorbirilor avute în sediul CC al PCR la 22 decembrie 1989, [Wikisource](https://ro.wikisource.org/wiki/Stenograma_convorbirilor_avute_%C3%AEn_sediul_CC_al_PCR,_%C3%AEnainte_de_constituirea_CFSN), accesat la 26 decembrie 2026. [`PRM-1989-cc-cfsn-22dec`]
- Stenograma procesului de la Târgoviște, 25 decembrie 1989, [Wikisource](https://ro.wikisource.org/wiki/Stenograma_procesului_Ceau%C8%99escu), accesat la 26 decembrie 2026. [`PRM-1989-proces-targoviste-25dec`]
- Documente din 10–20 decembrie 1989, [Wikisource](https://ro.wikisource.org/wiki/Revolu%C8%9Bia_rom%C3%A2n%C4%83_din_1989), accesat la 26 decembrie 2026. [`PRM-1989-wikisource-10-20dec`]
- Blanton, Thomas, *When Did the Cold War End?*, în „Cold War International History Project Bulletin”, nr. 10, martie 1998, p. 184–191, cu documente sovietice traduse de Vladislav Zubok, [National Security Archive](https://nsarchive.gwu.edu/sites/default/files/2026-08/when_did_the_cold_war_end-_cwihp_bulletin_10.pdf), accesat la 26 decembrie 2026. [`ARH-1998`]
- Munteanu, Mircea (ed.), *New Evidence on the 1989 Crisis in Romania*, CWIHP e-Dossier nr. 5, Washington, Woodrow Wilson International Center for Scholars, 2001, [Wilson Center](https://www.wilsoncenter.org/sites/default/files/media/documents/publication/e-dossier5.pdf), accesat la 26 decembrie 2026. [`ARH-1989-cwihp`]
- Savranskaya, Svetlana, Thomas Blanton (ed.), *Bush and Gorbachev at Malta*, National Security Archive Electronic Briefing Book nr. 298, 3 decembrie 2009, [National Security Archive](https://nsarchive2.gwu.edu/NSAEBB/NSAEBB298/index.htm), accesat la 26 decembrie 2026. [`ARH-1989-nsarchive`]
- Institutul Național de Statistică, *Recensământul populației și locuințelor din 7 ianuarie 1992*, vol. I, tabelul 1, [recensamantromania.ro](https://www.recensamantromania.ro/wp-content/uploads/2021/11/vol1_t1.xls), accesat la 26 decembrie 2026. [`INS-1992`]

*I.4. Presă, mărturii și texte online*

- Ardelean, Adrian, *Dosarul Revoluției, cu Ion Iliescu și Gelu Voican Voiculescu inculpați, retrimis la Parchetul Militar. Decizie definitivă*, [Europa Liberă România](https://romania.europalibera.org/a/dosarul-revolutiei-retrimis-la-parchet/33127740.html), 20 septembrie 2024, accesat la 26 decembrie 2026.
- Hodor, Mădălin, *Câți securiști erau în 1989?*, [Opinia Buzău](https://opiniabuzau.ro/cati-securisti-erau-1989/), 16 februarie 2023, accesat la 27 decembrie 2026.
- Itu, Ioan, *Masacrul din decembrie ’89: Concluziile Procuraturii*, în „Tinerama”, 11–17 ianuarie 1995, reprodus pe [blogul lui Richard Andrew Hall](https://romanianrevolutionofdecember1989.com/ioan-itu-masacrul-din-decembrie-89-concluziile-procuraturii-tinerama-11-17-ianuarie-1995-despre-sinteza-aspectelor-rezultate-din-anchetele-efectuate-de-parchetul-militar-in-perioada-19/), accesat la 26 decembrie 2026. [*Sinteza*]
- Lupășteanu, Cătălin, *Dosarul Revoluției, la 37 de ani de la izbucnirea revoltei în București. Două trimiteri în judecată refuzate de ICCJ. Dosarul, la a treia refacere, la Parchetul Militar*, [*Gândul*](https://www.gandul.ro/justitie/dosarul-revolutiei-la-37-de-ani-de-la-izbucnirea-revoltei-in-bucuresti-doua-trimiteri-in-judecata-refuzate-de-iccj-dosarul-la-a-treia-refacere-la-parchetul-militar-21096260), 21 decembrie 2026, accesat la 26 decembrie 2026.
- Marshall, Bernard, *Two Days of the Romanian Christmas Revolution in December 1989 (Chapter I)*, în seria „Romanian Revolution through British Eyes”, [blogurile FCDO](https://blogs.fcdo.gov.uk/paulbrummell/2014/12/12/romanian-revolution-through-british-eyes-bernard-marshall-two-days-of-the-romanian-christmas-revolution-in-december-1989-chapter-i/), 12 decembrie 2014, accesat la 26 decembrie 2026. [`ARH-1989-uk-fcdo`]
- Mioc, Marius, *Diversiunea radio-electronică – o opinie a Parchetului Militar*, [blogul lui Marius Mioc](https://mariusmioc.wordpress.com/2010/01/28/diversiunea-radio-electronica-o-opinie-a-parchetului-militar/), 28 ianuarie 2010, accesat la 26 decembrie 2026. [*Sinteza*]
- Mioc, Marius, *Efectivul total al Securității în decembrie 1989. Numărul securiștilor omorîți sau răniți în revoluție*, [blogul lui Marius Mioc](https://mariusmioc.wordpress.com/2022/12/31/efectivul-total-al-securitatii-in-decembrie-1989-numarul-securistilor-omoriti-sau-raniti-in-revolutie/), 31 decembrie 2022, accesat la 27 decembrie 2026.
- Pătrașcu Zamfirache, Cosmin, *Ce căutau peste 25.000 de ruși în decembrie 1989, în România. Întrebările fără răspuns ale Revoluției*, [*Adevărul*](https://adevarul.ro/stiri-interne/societate/ce-cautau-peste-25000-de-rusi-in-decembrie-1989-2410460.html), 23 decembrie 2024, accesat la 26 decembrie 2026.
- Stancu, Cristina, *Prezența agenților străinilor [sic] pe teritoriul României în Decembrie 1989. Documente SRI*, [*Evenimentul zilei*](https://evz.ro/prezenta-strainilor-pe-teritoriul-romaniei-in-timpul-evenimentelor-din-decembrie-1989-documente.html), 24 decembrie 2021, accesat la 26 decembrie 2026.
- Thomasson, Roland O., *How the Securitate Won the War for the History of December 1989: A Detailed, Sourced Analysis of the SPM Rechizitoriu in the Dosarul Revolutiei of 5 April 2019 (I)*, [blogul lui Roland O. Thomasson](https://rolandothomassonphd.blog/2020/10/01/how-the-securitate-won-the-war-for-the-history-of-december-1989-a-detailed-sourced-analysis-of-the-spm-rechizitoriu-in-the-dosarul-revolutiei-of-5-april-2019-i/), 1 octombrie 2020, accesat la 26 decembrie 2026.
- Ursu, Andrei, Mihai Dănilă, *Generalul Lucian Pahonțu, Trupele de Securitate și crimele de la Revoluție (II)*, [Comunitatea Liberală](https://comunitatealiberala.ro/generalul-lucian-pahontu-trupele-de-securitate-si-crimele-de-la-revolutie-ii/), 22 decembrie 2026, accesat la 27 decembrie 2026.

**II. Lucrări**

- Abboud, Massi-Nissa, Aladin Djuhera, Elena Cabrio, Holger Boche, *Poli-Bias: Understanding and Measuring Large Language Model Biases in International Political Conflicts*, preprint, [arXiv:2608.06123](https://arxiv.org/abs/2608.06123), 2026, accesat la 27 decembrie 2026.
- Bălan, Romeo, *Victimele Revoluției. Timișoara – 1989*, Timișoara, Editura Memorialul Revoluției 1989, 2011, [PDF](https://www.editura-memorialulrevolutiei1989.ro/wp-content/uploads/2016/05/Victimele-Revolutiei.pdf), accesat la 26 decembrie 2026. [`Bălan 2011`]
- Baumann, Joachim et al., *Large Language Model Hacking: Quantifying the Hidden Risks of Using LLMs for Text Annotation*, preprint, [arXiv:2509.08825](https://arxiv.org/abs/2509.08825), 2025, accesat la 27 decembrie 2026.
- Burakowski, Adam, *În decembrie 1989, Iliescu și Brucan au cerut ajutor militar de la sovietici*, în „Revista 22”, 2 februarie 2010, [text](https://revista22.ro/dosar/in-decembrie-1989-iliescu-351i-brucan-au-cerut-ajutor-militar-de-la-sovietici), accesat la 28 decembrie 2026.
- Cesereanu, Ruxandra, *Decembrie ’89. Deconstrucția unei revoluții*, Iași, Polirom, 2004.
- Cocu, Matei-Iulian, Răzvan-Cosmin Cristia, Adrian Marius Dumitran, *A Cross-Lingual Analysis of Bias in Large Language Models Using Romanian History*, preprint, [arXiv:2510.02362](https://arxiv.org/abs/2510.02362), 2025, accesat la 28 decembrie 2026.
- Creanga, Claudiu, Liviu P. Dinu, *Who Warmed the Archives? LLMs Overestimate Historical Warmth*, comunicare la ClimateNLP 2026, p. 41–50, [ACL Anthology](https://aclanthology.org/2026.climatenlp-1.4/), accesat la 28 decembrie 2026.
- Deletant, Dennis, *Ceaușescu and the Securitate: Coercion and Dissent in Romania, 1965–1989*, Armonk, M.E. Sharpe, 1995.
- Egami, Naoki, Musashi Hinck, Brandon M. Stewart, Hanying Wei, *Using Imperfect Surrogates for Downstream Inference: Design-based Supervised Learning for Social Science Applications of Large Language Models*, comunicare la NeurIPS 2023, [arXiv:2306.04746](https://arxiv.org/abs/2306.04746), accesat la 27 decembrie 2026.
- Engelberg, Joseph et al., *Lookahead Bias in Large Language Models: Measurement and Mitigation*, preprint, [arXiv:2612.05165](https://arxiv.org/abs/2612.05165), 2026, accesat la 27 decembrie 2026.
- Gao, Zhenyu, Wenxi Jiang, Yutong Yan, *Detecting Lookahead Bias in LLM Forecasts*, preprint, [arXiv:2512.23847](https://arxiv.org/abs/2512.23847), versiunea a doua, 2026, accesat la 27 decembrie 2026.
- Hall, Richard Andrew, *Rewriting the Revolution: Authoritarian Regime-State Relations and the Triumph of Securitate Revisionism in Post-Ceaușescu Romania*, teză de doctorat, Indiana University, 1997.
- Holm, Sture, *A Simple Sequentially Rejective Multiple Test Procedure*, în „Scandinavian Journal of Statistics”, vol. 6, nr. 2, 1979, p. 65–70.
- Holman, Luke, Megan L. Head, Robert Lanfear, Michael D. Jennions, *Evidence of Experimental Bias in the Life Sciences: Why We Need Blind Data Recording*, în „PLOS Biology”, vol. 13, nr. 7, 2015, e1002190, [DOI](https://doi.org/10.1371/journal.pbio.1002190), accesat la 27 decembrie 2026.
- Jia, Haozhe, *HindsightBench: A Black-Box Behavioral Audit Protocol for Parametric Hindsight in Time-Indexed LLM Decision Tasks*, preprint, [arXiv:2607.18867](https://arxiv.org/abs/2607.18867), 2026, accesat la 27 decembrie 2026.
- Kapetanovic, Ante et al., *Anchoring Bias in LLM-as-a-Judge Systems: Prior Scores Compromise Evaluation Independence*, comunicare la CIKM 2026, [arXiv:2608.25869](https://arxiv.org/abs/2608.25869), accesat la 27 decembrie 2026.
- Lapșin, V.A., *K 30-letiiu dekabrskih sobîtii v Rumînii* [La 30 de ani de la evenimentele din decembrie din România], în „Mejdunarodnaia jizn”, nr. 12, 2019, [text](https://interaffairs.ru/jauthor/material/2284), accesat la 28 decembrie 2026.
- Lin, Hao, Yongjun Zhang, *Navigating the Risks of Using Large Language Models for Text Annotation in Social Science Research*, preprint, [arXiv:2503.22040](https://arxiv.org/abs/2503.22040), 2025, accesat la 27 decembrie 2026.
- Liu, Alex et al., *Agreement Is Not Quality: Blind Expert Verification of Human and LLM Qualitative Coding When Human Consensus Is Not Ground Truth*, preprint, [arXiv:2607.28890](https://arxiv.org/abs/2607.28890), 2026, accesat la 27 decembrie 2026.
- Marin, Valentin, *Martirii Revoluției în date statistice*, București, Editura Institutului Revoluției Române din Decembrie 1989, 2010, [extras](https://institutulrevolutiei.ro/wp-content/uploads/2024/07/Valentin-Marin-MArtirii-in-date-statistice-pt-site-1.pdf), accesat la 28 decembrie 2026.
- Matsuura, Misaki, Sayantan Kumar, Ojas Kadam, Jeremy C. Weiss, *Hindsight Bias in Clinical Temporal Reasoning: How Future Data Exposure Affects Large Language Model Judgment*, preprint, [arXiv:2609.13454](https://arxiv.org/abs/2609.13454), 2026, accesat la 28 decembrie 2026.
- Novopașin, Iu.S. (ed.), *Anatomiia konfliktov. Țentralnaia i Iugo-Vostocinaia Evropa* [Anatomia conflictelor. Europa Centrală și de Sud-Est], vol. II, Sankt Petersburg, Aleteia, 2013, [PDF](https://inslav.ru/sites/default/files/editions/2013_anatomiya_konfliktov.pdf), accesat la 28 decembrie 2026.
- Pangakis, Nicholas, Samuel Wolken, Neil Fasching, *Automated Annotation with Generative AI Requires Validation*, preprint, [arXiv:2306.00176](https://arxiv.org/abs/2306.00176), 2023, accesat la 27 decembrie 2026.
- Parks, Michael, *Upheaval in Romania: Moscow Pledges Aid but Rejects Troop Request*, în „Los Angeles Times”, 24 decembrie 1989, [text](https://www.latimes.com/archives/la-xpm-1989-12-24-mn-2156-story.html), accesat la 28 decembrie 2026.
- Petrescu, Dragoș, interviu în *Myths of the Romanian Anti-Communist Revolution*, Radio România Internațional, 23 decembrie 2019, [text](https://www.rri.ro/en/features-and-reports/the-history-show/myths-of-the-romanian-anti-communist-revolution-id130761.html), accesat la 28 decembrie 2026.
- Petrescu, Dragoș, *Explaining the Romanian Revolution of 1989: Culture, Structure, and Contingency*, București, Editura Enciclopedică, 2010.
- Popper, Karl R., *The Logic of Scientific Discovery*, London, Hutchinson, 1959.
- Ratesh, Nestor, *Romania: The Entangled Revolution*, The Washington Papers, 152, New York, Praeger, 1991.
- Reiter, Thomas et al., *Reliable but Design-Sensitive: Instrument Uncertainty in LLM Annotation*, preprint, [arXiv:2609.35824](https://arxiv.org/abs/2609.35824), 2026, accesat la 28 decembrie 2026.
- Ren, Yi, *Double Triangle Annotation: A Scalable Human-in-the-Loop Framework for High-Precision Historical Document Annotation*, preprint, [arXiv:2605.25781](https://arxiv.org/abs/2605.25781), 2026, accesat la 28 decembrie 2026.
- Runfola, Daniel et al., *geoBoundaries: A global database of political administrative boundaries*, în „PLoS ONE”, vol. 15, nr. 4, 2020, e0231866, [DOI](https://doi.org/10.1371/journal.pone.0231866), accesat la 26 decembrie 2026.
- Siani-Davies, Peter, *The Romanian Revolution of 1989: Myth and Reality – Myth or Reality?*, teză de doctorat, University of London, School of Slavonic and East European Studies, 1995, [PDF](https://discovery.ucl.ac.uk/10099991/1/U086741.pdf), accesat la 28 decembrie 2026.
- Siani-Davies, Peter, *The Romanian Revolution of December 1989*, Ithaca, Cornell University Press, 2005.
- Smith, David A., Ryan Cordell, Elizabeth Maddock Dillon, Nick Stramp, John Wilkerson, *Detecting and Modeling Local Text Reuse*, comunicare la IEEE/ACM Joint Conference on Digital Libraries, 2014, p. 183–192, [PDF](https://ccs.neu.edu/home/dasmith/infect-dl-2014.pdf), accesat la 27 decembrie 2026.
- Stoenescu, Alex Mihai, *Istoria loviturilor de stat în România*, vol. 4, *Revoluția din decembrie 1989 – o tragedie românească*, 2 părți, București, RAO, 2004–2005.
- Thomasson, Roland O. [Richard Andrew Hall], *The Revolution File vs. Military Prosecutor Cătălin Ranco Pițu*, în „Noua Revistă de Drepturile Omului”, nr. 4, 2025, p. 75–84, [PDF](https://www.revistadrepturileomului.ro/assets/docs/2025_4/NRDO%202025_4_thomasson.pdf), accesat la 28 decembrie 2026.
- Surdea-Hernea, Vlad, Aurelian-Petruș Plopeanu, *The Repression-Dissent Nexus in High-Threat Environments: Evidence from the Romanian Gulag*, preprint APSA, 2024, [DOI 10.33774/apsa-2024-9t7c5-v3](https://doi.org/10.33774/apsa-2024-9t7c5-v3), accesat la 28 decembrie 2026.
- Ursu, Andrei, Mădălin Hodor, Roland O. Thomasson, *„Cine a tras în noi după 22”. Studiu asupra vinovățiilor pentru victimele Revoluției Române din decembrie 1989*, în „Noua Revistă de Drepturile Omului”, nr. 4, 2018, p. 5–128, [PDF](https://www.revistadrepturileomului.ro/assets/docs/2018_4/NRDO-4-2018-studiu.pdf), accesat la 28 decembrie 2026.
- Ursu, Andrei, Roland O. Thomasson, în colaborare cu Mădălin Hodor, *Trăgători și mistificatori. Contrarevoluția Securității în decembrie 1989*, Iași, Polirom, 2019.
- Ursu, Andrei, Roland O. Thomasson (coord.), *Căderea unui dictator. Război hibrid și dezinformare în Dosarul Revoluției din 1989*, Iași, Polirom, 2022.
- Vallejo Vera, Sebastian, Hunter Driggers, *LLMs as annotators: the effect of party cues on labelling decisions by large language models*, în „Humanities and Social Sciences Communications”, vol. 12, 2025, [DOI](https://doi.org/10.1057/s41599-025-05834-4); consultat în [preprint](https://arxiv.org/abs/2408.15895), accesat la 27 decembrie 2026.
- Vătăman, Dan, *Izbucnirea și desfășurarea Revoluției Române din Decembrie 1989 la Constanța*, în „Anuarul Institutului Revoluției Române din Decembrie 1989”, vol. 1, 2023, p. 175–208, [Zenodo](https://zenodo.org/records/11381866), accesat la 27 decembrie 2026.
- Wang, Wenchang, Yue Song, *When the Text Is Silent: Memory Shortcuts and the Validity of LLM Annotation under Evidence Insufficiency*, preprint, [arXiv:2611.02273](https://arxiv.org/abs/2611.02273), 2026, accesat la 27 decembrie 2026.
- Wu, Ke, Baozhong Yang, Zhenkun Ying, Dexin Zhou, *Anonymization and Information Loss*, preprint, [arXiv:2511.15364](https://arxiv.org/abs/2511.15364), versiunea a doua, 2026, accesat la 27 decembrie 2026.
