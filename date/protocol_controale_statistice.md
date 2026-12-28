# Protocolul controalelor pentru capitolele 9, 10, 11, 15 și 17

Scris la 28 decembrie 2026, înaintea oricărui calcul de mai jos.

## Statutul
Rezultatele principale ale Ipotezelor I, III, V și IX și ale cazului București erau cunoscute când a fost scris protocolul. Cele cinci controale nu sunt, de aceea, teste noi: nu primesc verdicte, nu intră în corecția pentru teste multiple și nu pot ridica un verdict. Ele arată cât de ușor s-ar schimba fiecare rezultat dacă s-ar schimba alegerile autorului sau dacă sursele ar tăcea. Toate valorile se publică, inclusiv cele nefavorabile. Seturile de date sunt cele deja publicate; nu se face nicio codificare nouă despre persoane.

Erau cunoscute: corelația T1 și variantele ei (N = 12, 10, 8 și 6), tabelul T2 și variantele lui, bilanțul celor 362 de decese din București, cele cinci neconcordanțe din capitolul 15 și valoarea retrasă p = 0,0237.

## S1. Condițiile locale (Ipoteza I, testul T1)
- **(a) Dependența de codificator.** Corelația se recalculează numai cu codurile fiecărui codificator și cu cele ale fiecărei perechi. Regula rămâne cea din T1: cel puțin două condiții cunoscute; valoarea unei condiții este mediana codurilor disponibile.
- **(b) Ce putea vedea testul.** Pentru N = 6, 8, 10 și 12 se calculează cea mai mică valoare |ρ| cu p < 0,05, prin toate permutările la N = 6 și N = 8 și prin 20.000 de permutări la N = 10 și N = 12, fără ranguri egale. Dacă la N = 6 pragul depășește valoarea obținută cu toate orașele (0,702), capitolul spune expres că analiza fără codurile celor care au recunoscut orașul nu putea confirma relația, oricare ar fi fost cauza.
- **(c) Pierderea relației: mărimea eșantionului sau recunoașterea?** Se calculează ρ, cu toate codurile, pentru fiecare dintre cele 924 de grupe de șase orașe din cele 12. *Regula:* dacă mai puțin de 5% dintre grupe au o corelație cel puțin la fel de slabă ca −0,213, pierderea nu se explică prin numărul mic de orașe; altfel, cauza ei rămâne nedeterminată. Se publică și ρ pentru aceleași șase orașe, cu toate codurile.

## S2. Verificarea și deschiderea focului (Ipoteza III, testul T2)
Sursele menționează probabil mai rar întâlnirile fără foc și, posibil, menționează lipsa verificării mai ales când s-a tras.
- **(a) Întâlniri nemenționate.** Se adaugă, una câte una, întâlniri fără foc în care verificarea nu era posibilă, până când testul Fisher dă p ≥ 0,05. *Regula:* dacă ajung mai puțin de 21, numărul episoadelor codificate pe acel rând, capitolul spune expres că rezultatul poate fi un efect al consemnării.
- **(b) Lipsa verificării, menționată numai fiindcă s-a tras.** Dintre cele 17 episoade cu foc și fără verificare se scot, unul câte unul, episoade (devin „neconsemnat”), apoi, separat, ele sunt trecute la „verificare posibilă”, până la p ≥ 0,05.
- **(c) Cele 60 de episoade fără concluzie** (16 cu foc, 44 fără). Se calculează p și sensul diferenței dacă ele se împart în mod egal între cele două stări și în cele două împărțiri extreme. Se numără în câte dintre cele 17 × 45 = 765 de împărțiri posibile diferența își păstrează sensul și are p < 0,05.

## S3. Decesele cu autor necunoscut (cazul București)
- **Calculul:** pentru București, Ilfov și provincie, ponderea focului propriu și a focului asupra civililor: (a) numai între decesele cu autor indicat; (b) minimul, dacă niciun deces fără autor nu are această cauză; (c) maximul, dacă toate o au.
- **Regula:** o afirmație despre „cele mai multe decese” este permisă numai dacă minimul depășește 50% sau maximul este sub 50%. Altfel, capitolul spune că datele nu pot decide.

## S4. Câte totaluri sunt corecte (Ipoteza V)
Capitolul enumeră cinci neconcordanțe, dar nu spune câte totaluri au fost verificate.
- **Textele:** Raportul Senatului (Părțile I–VIII), *Opiniile separate*, extrasul public al rechizitoriului din 2019 și rechizitoriul din 2022.
- **Extragerea:** un număr de persoane este un număr întreg urmat, în cel mult patru cuvinte, de un termen din lista: morți, decedați, decese, uciși, victime, răniți, reținuți, arestați, suspecți, persoane, militari, civili, cadre, ofițeri, subofițeri, maiștri, soldați, elevi, studenți, salariați. Se exclud anii, orele, datele, procentele, numerele unităților, ale paginilor, ale articolelor și ale dosarelor.
- **Totaluri exacte:** un număr T de cel puțin 20, cu termenul morți, decedați, decese, uciși, victime, răniți, reținuți, arestați sau suspecți, pentru care un șir de două până la opt numere de persoane consecutive, aflate la cel mult 80 de cuvinte înainte sau după el, are suma T.
- **Totaluri de citit:** același fel de număr T, urmat în aceeași frază de „din care”, „dintre care”, „din aceștia”, „dintre aceștia”, „respectiv” sau „astfel” și de cel puțin două numere de persoane, fără să existe o sumă exactă. Toate se citesc și se încadrează: *neconcordanță* (textul prezintă componentele drept complete, dar suma diferă), *listă parțială* (componentele nu acoperă totalul sau se suprapun) sau *citire greșită* a programului.
- **Potrivirile întâmplătoare:** aceeași căutare se repetă cu T − 2, T − 1, T + 1 și T + 2. Media lor arată câte „totaluri exacte” ar apărea din întâmplare.
- **Control pozitiv:** se arată câte dintre cele cinci neconcordanțe cunoscute sunt regăsite de program. Cele pe care forma lor le face invizibile unei adunări se numesc.
- **Limita:** programul vede numai totalurile scrise lângă componente; numărul lor nu este numărul tuturor totalurilor din documente.

## S5. Testul retras (Ipoteza IX)
Se arată cât depindea rezultatul de alegeri pe care datele nu le impun. Nu se propune un test nou.
- **(a) Alegerile.** Testul binomial bilateral se recalculează pentru toate combinațiile dintre: patru moduri de a trata orașele (14, cu Buzăul seara; 14, cu Buzăul la prânz; 13 datate; cele cu oră consemnată) și patru ponderi ale întunericului: o zi întreagă (15,08 din 24 de ore), intervalul dintre 12:08 și debutul de la Brăila, intervalul până la miezul nopții următoare, intervalul până la Caransebeș (ora convențională din program). Apusul: 16:45; răsăritul: 7:50. *Regula:* dacă valorile p se află de ambele părți ale pragului de 0,05, rezultatul publicat depindea de alegeri.
- **(b) Independența.** Cu datele și ponderea testului retras (13 din 14; 15,08 din 24), se calculează p dacă orașele sunt corelate între ele (modelul beta-binomial, cu corelația mărită din sutime în sutime), până la prima valoare la care p ≥ 0,05.

## Verificarea programului
Funcțiile se verifică pe date inventate (`--proba`) înaintea calculului pe datele studiului. Tabelul rezultatelor: `controale_statistice.csv`.

## Abateri
Niciuna la data fixării.
