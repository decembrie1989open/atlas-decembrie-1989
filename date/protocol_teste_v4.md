# Protocolul testelor din v4.0

> **Numerele ipotezelor.** Protocolul folosește numerele din versiunile 3.3–4.2. Din versiunea 4.3, Ipotezele I, II, IV, V, VII și VIII din acest text sunt Ipotezele II, I, VIII, VII, IV și V; Ipotezele III, VI, IX și X își păstrează numerele. Anexa A.1 din acest text este, din versiunea 4.3, Anexa A.2. Notă adăugată la 28 decembrie 2026; restul textului nu este modificat.

Fixat la 27 decembrie 2026, înaintea oricărei codificări și a oricărui calcul. Data este cea a commitului local; protocolul nu a fost depus într-un registru public. Orice abatere se consemnează la sfârșit, cu motivul ei.

## Ce se știa la data protocolului
Autorul și sistemul de inteligență artificială care a redactat protocolul cunosc bilanțurile orașelor și codificarea anterioară a condițiilor C1–C4 (Anexa A.1). Codificatorii nu le primesc. Teste bilaterale; 20.000 de permutări, `seed = 42`; prag 0,05 după corecția Holm pentru T1 și T2.

## T1. Ipoteza I: condițiile locale și numărul morților
- **Populația:** toate cele 16 orașe cu secțiune proprie în Părțile V, VI și VII ale Raportului Senatului: Alba Iulia, Arad, Brăila, Brașov, Buzău, Caransebeș, Cluj-Napoca, Constanța, Craiova, Hunedoara, Lugoj, Reșița, Sibiu, Târgoviște, Târgu-Mureș, Turda. Niciun oraș nu se elimină după codificare. Selecția aparține Raportului și favorizează orașele cu incidente; rezultatul nu se extinde la celelalte.
- **Sursa condițiilor:** numai secțiunea respectivă din Raport, aceeași pentru toate orașele. Galați și Prahova, cunoscute din note ale SRI, intră numai într-o analiză secundară.
- **Pachetele:** textul integral al secțiunii, fără numele orașului, ale persoanelor, unităților și locurilor. Propozițiile care indică morți, răniți sau amploarea pierderilor se elimină fără marcaj. Fiecare oraș primește un cod aleatoriu.
- **Codificarea:** trei codificatori separați, fiecare cu altă ordine a pachetelor. Pentru C1 (comandă unică), C2 (civili neînarmați), C3 (evidența cadrelor Securității) și C4 (verificare reciprocă): 2 = îndeplinită; 1 = parțial; 0 = neîndeplinită; NC = neconsemnat. Regula este cea din Anexa A.1. Fiecare cod se justifică printr-un pasaj și indică dacă starea este anterioară primului foc.
- **Scorul principal:** media C1, C2 și C3, din medianele celor trei codificatori, dacă sunt cunoscute cel puțin două. C4 nu intră în scor, deoarece se constată în parte din rezultat; se raportează separat.
- **Rezultatul:** morții prin împușcare din oraș după 22 decembrie 1989, ora 12:06, stabiliți separat, cu variantă minimă și maximă.
- **Statistica:** corelația Spearman, cu test prin permutări. Ipoteza prevede o corelație negativă. Un rezultat nesemnificativ nu o susține; o corelație pozitivă semnificativă o infirmă.
- **Fiabilitatea:** alfa Krippendorff ordinal pentru fiecare condiție. Sub 0,667, condiția nu se interpretează.
- **Sensibilitate:** fără Sibiu și Brașov; bilanț minim și maxim; eliminarea pe rând a câte unui oraș; controlul prin populație; numai codurile anterioare primului foc.
- **Controlul orbirii:** după codificare, fiecare codificator încearcă să recunoască orașul și indică dacă îi cunoaște bilanțul. Analiza se reface fără orașele recunoscute.

## T2. Ipoteza III: posibilitatea verificării și deschiderea focului
- **Populația:** toate episoadele din Părțile IV–VII ale Raportului, din secțiunile pe orașe ale rechizitoriului din 2022 și din nota SRI privind Prahova (Vol. 7) în care două forțe identificate, aflate de aceeași parte, au intrat în contact sau urmau să intre, indiferent dacă s-a tras.
- **Predictorul:** înaintea contactului exista un mijloc de verificare accesibil celor care puteau trage (legătură, parolă, anunț ajuns la dispozitiv, contact direct): da sau nu, indiferent dacă a fost folosit cu succes. Se codifică de doi codificatori, pe un text tăiat înaintea deznodământului.
- **Rezultatul:** s-a deschis focul asupra forței proprii: da sau nu. Se codifică separat.
- **Statistica:** testul exact Fisher și raportul cotelor. Nu se calculează `p` dacă sunt mai puțin de 10 episoade sau dacă un total marginal este mai mic de 3.
- **Secundar:** existența unei alarme anterioare. **Sensibilitate:** un singur episod pentru fiecare oraș.
- **Limită:** întâlnirile fără foc sunt probabil consemnate mai rar decât cele cu victime.

## T3. București (capitolele 6 și 13): fiabilitatea codificării deceselor
- **Eșantion:** 72 dintre cele 362 de decese din `ORD-2015`, extrase aleatoriu (`seed = 42`).
- **Codificator:** al doilea codificator, fără acces la prima codificare, cu aceleași categorii.
- **Statistica:** kappa Cohen, cu interval prin bootstrap, și ponderile celor două categorii principale după ambele codificări. Sub 0,60, ponderile de 6,9% și 9,9% se prezintă numai ca estimări ale unui singur codificator.

## Limita comună
Codificatorii sunt modele lingvistice, nu persoane independente: erorile lor pot fi corelate, iar textele se pot regăsi în datele lor de antrenare. Procedura controlează cunoașterea bilanțului, nu înlocuiește un evaluator uman. Testele măsoară asocieri, nu cauze și nu intenții.

## Teste neefectuate
Ipoteza IV și legăturile cu GRU nu au o măsură independentă în corpus și rămân documentare. Pentru Ipoteza V.b, compararea perioadelor de anchetă militară și civilă privește un singur dosar și nu permite un test.

## Abateri de la protocol
Niciuna la data fixării.
- **T3, 27 decembrie 2026.** (1) Textele au fost anonimizate și însoțite uniform de contextul secțiunii, folosit și la prima codificare; protocolul nu preciza acest lucru. (2) Codificatorul a citit cazurile D59–D72 înaintea cazurilor D29–D58, dar a atribuit codurile în ordine. (3) Cele trei dezacorduri nu au fost corectate după compararea rezultatelor.
- **T1, 27 decembrie 2026, înaintea codificării orașelor.** Protocolul nu preciza cum se alege bilanțul când sursele diferă. Regula adoptată: (1) valoarea principală este totalul explicit pentru municipiu, în ordinea rechizitoriul din 2022, cel din 2019, Raportul Senatului; (2) o sumă de incidente nu ține loc de total, cu excepția cazului în care totalul lipsește sau este mai mic decât decesele enumerate de aceeași sursă (Târgoviște); (3) valoarea este zero dacă nicio sursă nu consemnează un deces în perioadă (Caransebeș, Lugoj, Cluj-Napoca); (4) în lipsa oricărui total, orașul nu intră în analiza principală, ci numai în cele cu bilanț minim și maxim (Buzău, Hunedoara). Analiza principală are deci cel mult 14 orașe. Minimul este cea mai mică valoare dintr-o sursă, inclusiv suma incidentelor; maximul este cel mai mare total al orașului sau, în lipsa unuia sigur, al județului. Cel care a stabilit regula cunoștea codificarea anterioară a unora dintre orașe. Populația: recensământul din 7 ianuarie 1992, după citypopulation.de. Valorile se află în `date/teste_v4/t1_bilant.csv`.

- **T1 și T2, 27 decembrie 2026, după pregătirea textelor și înaintea codificării.** (1) *Mascarea nu ascunde orașul.* Textele nu mai conțin nume de locuri sau mențiuni despre victime, dar cititorii de control au recunoscut 15 dintre cele 16 orașe după succesiunea faptelor. Textele au fost apoi reparate, fără o nouă verificare. Codificarea este deci oarbă față de bilanțul din text, de ipoteză și de codurile anterioare, nu și față de identitatea orașului. Dacă analiza fără orașele recunoscute rămâne cu mai puțin de șase orașe, ea nu se calculează, iar rezultatul principal se prezintă cu această rezervă. (2) Unele pasaje din T1 au fost condensate, iar textele T2 sunt rezumate redactate de cel care a pregătit pachetele și care cunoștea rezultatul. (3) Lungimea textelor T1 variază între 176 și circa 24.500 de cuvinte și poate indica amploarea evenimentelor. (4) Din motive de lungime, fiecare dintre cele trei codificări T1 este împărțită între trei instanțe, cu altă grupare și altă ordine a orașelor. (5) T2 cuprinde 102 episoade: 37 cu foc asupra forței proprii și 65 fără. Pentru 32, încadrarea ca episod este discutabilă, iar 21 au un text prea scurt, dintre care 20 fără foc. Se adaugă, înaintea codificării, două analize de sensibilitate: fără episoadele discutabile și fără textele scurte. Preluările de sedii sunt incluse numai dacă exista anterior o relație de subordonare, protecție sau cerere de sprijin.
- **Asamblarea codurilor, 27 decembrie 2026, înaintea primirii lor.** Un oraș este socotit recunoscut dacă un codificator îl numește corect cu o siguranță de cel puțin 50%. Se raportează separat câți codificatori cunoșteau bilanțul. La T2, alarma anterioară se reține numai dacă ambii codificatori dau același cod.
- **T2, 27 decembrie 2026, după codificare și înaintea calculului.** Codificatorii au semnalat că unele texte par să trădeze deznodământul: 11 după primul (E010, E041, E049, E050, E058, E070, E077, E090, E094, E096, E101) și 5 după al doilea (E041, E049, E077, E090, E101, incluse în primele). Zece dintre cele 11 au la primul codificator codul „nu”, ceea ce poate mări artificial asocierea. Se adaugă o analiză fără cele 11 episoade. Ea este hotărâtă după citirea rapoartelor codificatorilor, dar înaintea oricărei comparații cu rezultatul.
- **T2, 27 decembrie 2026, consemnate la recenzia finală, după rezultat.** (1) Codul „neconsemnat” lipsește din descrierea predictorului; el a fost introdus în script și în instrucțiune înaintea codificării. (2) Protocolul nu numește expres rezultatul care ar infirma ipoteza: focul mai frecvent acolo unde verificarea era posibilă ar fi contrazis-o, iar o frecvență egală nu ar fi susținut-o. (3) La analiza cu un singur episod pentru fiecare oraș, scriptul număra de două ori Hipodromul din Ploiești („la dus” și „la întors”). După corectare rămân 15 localități, nu 16, iar p = 0,2507, nu 0,2995; concluzia nu se schimbă.
- **Instrucțiunile.** Textele primite de codificatori se află în `date/teste_v4/instructiuni/`. Modelul folosit la T1–T3 este Claude Opus 5.6 (`claude-opus-5-6`).
- **Contextul codificatorilor.** Instanțele au primit automat regulile generale de lucru ale autorului și indexul notelor de proiect, în care nu apar ipotezele testate, codurile sau bilanțurile.

## T3b. Recitirea deceselor din București
Hotărâtă la 27 decembrie 2026, după rezultatul T3 și din cauza lui: două dintre cele trei dezacorduri au arătat că prima codificare nu folosise frazele care introduc listele de victime. T3b este deci o corectură, nu un test; kappa din T3 rămâne cel raportat. Regula este fixată înaintea recitirii și se aplică tuturor celor 362 de decese, pentru ca modificările să poată merge în ambele direcții.

1. **Textul cazului** are prioritate. Dacă arată cine a tras, codul rezultă din el.
2. **Fraza introductivă** se folosește numai dacă textul cazului tace și numai dacă îndeplinește două condiții: (a) numește sau descrie forța care a deschis focul; (b) prezintă victimele enumerate drept urmare a acelui foc. Nu se folosește dacă descrie zona în general, dacă limitează afirmația („în principal”, „inclusiv”) sau dacă arată mai mulți trăgători posibili din tabere sau dispozitive diferite, fără să aleagă între ei.
3. **Categoria** depinde apoi de victimă. Militar, cadru al Ministerului de Interne, membru al gărzilor patriotice, participant la apărare sau persoană aflată în serviciul unei unități militare: foc propriu. Alt civil: foc asupra civililor.
4. **În caz de îndoială**, autorul rămâne neidentificat.

*Procedura:* hotărârea asupra fiecăreia dintre cele 24 de introduceri se publică. Textele cazurilor, fără introducere și fără primul cod, sunt recitite de codificatori noi. Fiecare diferență față de prima codificare se verifică în ordonanță și se publică împreună cu motivul, fără nume.

*Precizare, 28 decembrie 2026.* În textele date codificatorilor la T3 și T3b a fost ascuns numai numele victimei. O verificare ulterioară, cu lista persoanelor protejate a proiectului, a găsit nume întregi ale altor persoane în 26 dintre cele 362 de texte; lista poate fi incompletă. Textele nu au fost publicate. Codurile nu au fost reluate.

*Rezultatul T3b, 27 decembrie 2026.* Codificatorii au semnalat 19 diferențe; 18 au fost acceptate și una respinsă. Motivele se află în `teste_v4/t3b_diferente.csv`, fără pagina ordonanței, deoarece aceasta ar permite identificarea persoanelor. *Precizare:* temeiul juridic al soluției (eroarea de fapt, cazul fortuit) presupune un autor cunoscut parchetului, dar textul nu îl arată; după regula 1, el nu este suficient, iar varianta care îl acceptă este raportată separat. Două introduceri au fost aplicate; pentru a treia, privind două decese din dimineața de 24 decembrie, legătura dintre foc și victime nu este directă.

## Rezultatele T1 și T2, 27 decembrie 2026
Scriptul a fost rulat o singură dată pe datele complete, apoi au fost adăugate controalele marcate ca atare.
- **T1:** ρ = −0,702; p = 0,0142 (12 orașe). Acordul: C1 0,777; C2 0,801; C3 0,639, sub prag; C4 0,895. Analiza fără orașele recunoscute nu s-a putut calcula (trei orașe). Protocolul nu preciza dacă o condiție sub prag iese din scor; scorul a fost păstrat, iar varianta fără C3 este raportată separat.
- **T2:** p = 0,0001 (42 de episoade cu cod comun din 102); kappa 0,950. Alarma anterioară nu este testabilă: niciun episod nu are codul „nu”.
- **Holm:** T1 0,0142; T2 0,0003.
- **Controale adăugate după rezultat:** T1 numai cu codurile celor care nu au recunoscut orașul (ρ = −0,213; p = 0,7352; șase orașe); T1 numai cu C1 și C2; T2 cu permutare în interiorul orașului.
- **Verdictele** Ipotezelor I și III nu au fost ridicate.
