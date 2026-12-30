# Protocolul controalelor pentru procedeele de text (capitolele 12–14)

> **Numerele ipotezelor.** Protocolul folosește numerele din versiunile 3.3–4.2. Din versiunea 4.3, Ipotezele I, II, IV, V, VII și VIII din acest text sunt Ipotezele II, I, VIII, VII, IV și V; Ipotezele III, VI, IX și X își păstrează numerele. Notă adăugată la 28 decembrie 2026; restul textului nu este modificat.

Scris la 28 decembrie 2026, înaintea oricărui calcul de mai jos.

## Statutul
Rezultatele principale ale Ipotezelor VI, VII și VIII erau cunoscute când a fost scris protocolul. Cele patru controale nu sunt, de aceea, teste noi și nu intră în corecția pentru teste multiple. Ele arată dacă rezultatele depind de alegerile autorului: pragul de lungime, toleranța comparației, lista de persoane, forma exactă a cuvântului căutat. Toate rezultatele se publică, inclusiv cele nefavorabile.

Erau cunoscute: valorile la pragul de 12 cuvinte, inclusiv lipsa pasajelor comune cu notele SRI și cele 19 cuvinte comune cu Raportul Tismăneanu, precum și numărul mențiunilor fiecărei persoane.

## C1. Pragul de lungime (Ipoteza VII)
- **Textele:** Raportul Senatului și volumul I integral al rechizitoriului din 2019. Ca termen de comparație: rechizitoriul și notele SRI, respectiv rechizitoriul și Raportul Tismăneanu, perechi pentru care nu se cunoaște o preluare.
- **Calculul:** algoritmul din `analyze_pillar2_pillar3.py`, cu praguri de 8, 10, 12, 15, 20 și 30 de cuvinte. Se numără cuvintele distincte din rechizitoriu aflate în pasaje comune, pe ansamblu, în capitolele I–VII și în rest.
- **Regula:** rezultatul nu depinde de prag dacă, la fiecare prag de cel puțin 12 cuvinte, (a) ponderea comună cu Raportul Senatului este de cel puțin zece ori mai mare decât cea a fiecărei perechi de comparație și (b) ponderea din capitolele I–VII este de cel puțin trei ori mai mare decât cea din rest. Altfel, pragul este declarat hotărâtor, iar verdictul se reexaminează. Valorile la 8 și 10 cuvinte arată cât text comun provine din formule curente.

## C2. Toleranța comparației (Ipoteza VII)
- **Calculul:** aceeași pereche, la 12 cuvinte, în trei variante: *strictă* (toate cuvintele pasajului sunt identice și consecutive), *folosită* (șiruri identice de șapte cuvinte, legate dacă între ele diferă cel mult patru cuvinte) și *largă* (șiruri de cinci cuvinte, legate dacă între ele diferă cel mult șase; cel puțin trei sferturi din pasaj identice).
- **Regula:** condiția (b) de la C1 trebuie îndeplinită în toate cele trei variante. Diferența dintre cantități se publică drept măsură a textului reformulat pe care varianta folosită nu îl vede.

## C3. Lista de persoane (Ipoteza VIII)
- **Calculul:** (a) eliminarea, pe rând, a fiecăreia dintre cele 23 de persoane care nu sunt inculpate; (b) 20.000 de liste formate din cei trei inculpați și 12 persoane extrase la întâmplare dintre celelalte 23 (`seed = 42`); (c) fiecare inculpat, separat.
- **Regula:** concentrarea nu depinde de listă dacă ponderea inculpaților este mai mare în ambele rechizitorii decât în Raportul Senatului în toate variantele de la (a) și în cel puțin 95% din listele de la (b). Rezultatul de la (c) arată dacă ea se datorează unei singure persoane.
- **Limita:** listele extrase provin din aceeași listă, alcătuită de autor. Controlul nu înlocuiește o listă independentă.

## C4. Căutarea termenului (Ipoteza VI)
- **Calculul:** aceeași regulă de căutare (rădăcina „teror”, fără diacritice și majuscule) este aplicată (a) teleconferinței și (b) cuvântării televizate din aceeași seară, unde termenul se știe că există: control pozitiv; (c) teleconferinței fără spații și semne de punctuație, pentru cuvinte despărțite greșit; (d) tuturor cuvintelor din teleconferință aflate la cel mult două litere distanță de „terorist”, „teroristi”, „teroriste”, „terorism” sau „teroare”.
- **Regula:** dacă o formă găsită la (c) sau (d) este, la lectură, termenul căutat scris greșit, Ipoteza VI se reexaminează. Toate formele găsite se publică.

## Abateri
- **28 decembrie 2026, C1.** La prima rulare, formulele prea frecvente erau recunoscute numai în documentul comparat, nu în întregul corpus, ca în programul principal; la 12 cuvinte rezultau 5.848 de cuvinte comune în loc de 5.836. C1 folosește acum chiar funcția programului principal, iar scriptul se oprește dacă ea și funcția proprie, folosită la C2, nu dau același rezultat. Diferențele dintre cele două rulări sunt de cel mult 0,2 puncte procentuale și nu schimbă niciun răspuns.
- **Precizare, C1.** Cele 19 cuvinte comune cu Raportul Tismăneanu, menționate mai sus, privesc extrasul din 2019. În volumul integral sunt 23.
- **Precizare, C2.** Descrierea variantei folosite omite o condiție a programului: distanța dintre două șiruri legate diferă de la un text la altul cu cel mult trei cuvinte (`DECALAJ_MAXIM`). Aceeași condiție se aplică variantei largi. Fără ea (`DECALAJ_MAXIM = 99`), varianta folosită ar da 5.851 de cuvinte comune cu Raportul Senatului în loc de 5.836, adică 3,65% din text în loc de 3,64%.

## Rezultatul
Toate condițiile sunt îndeplinite: C1 (a) și (b) la fiecare prag de cel puțin 12 cuvinte; C2 în cele trei variante; C3 în toate cele 23 de eliminări și în toate cele 20.000 de liste; la C4 nu a fost găsită nicio formă apropiată. Valorile se află în `controale_text.csv`.
