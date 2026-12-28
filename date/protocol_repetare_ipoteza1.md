# Protocolul repetării testului Ipotezei I pe altă statistică a deceselor

> **Numerele ipotezelor.** Protocolul folosește numerele actuale ale ipotezelor (de la versiunea 4.3).

Fixat la 28 decembrie 2026, înaintea extragerii tabelului și a calculului. Data este cea a commitului local; protocolul nu a fost depus într-un registru public. Abaterile se consemnează la sfârșit, cu motivul lor.

## Întrebarea
Ipoteza I se sprijină pe un singur tabel al deceselor pe județe, cel din rechizitoriul din 2019. Asocierea dintre garnizoanele majore și decesele de după 22 decembrie se menține dacă decesele sunt numărate de altcineva?

## Sursa
Valentin Marin, *Martirii Revoluției în date statistice*, București, Editura Institutului Revoluției Române din Decembrie 1989, 2010, tabelul A, „Situație statistică privind decedații în Revoluția Română din decembrie 1989 (pe județe și pe zile)”, p. 12–14 ale extrasului public. Tabelul este întocmit după Gheorghe Sbârnă (coord.), *Revoluția Română din Decembrie 1989 – Locuri. Date. Fapte – mic dicționar*, Cluj-Napoca, 2009.

## Ce se știa la data protocolului
Protocolul **nu** este scris înaintea oricărei cunoașteri a datelor. La lectura tabelului s-a făcut o verificare orientativă, fără protocol: pentru zilele de 23–31 decembrie, circa 89% dintre decese se aflau în județele cu garnizoane majore, iar corelația de rang cu tabelul studiului era de circa 0,93. Se cunoșteau valorile din Prahova, Bacău, Bihor și Iași. Repetarea este deci un control al robusteții, nu un test pe date necunoscute. Regulile de mai jos nu au fost alese după rezultat, ci preluate din testul inițial.

## Populația și variabilele
- **Județele:** aceleași 40 din provincie; Bucureștiul, publicat împreună cu Sectorul Agricol Ilfov, este exclus, ca în testul inițial. Rândurile „Decedați fără a li se putea stabili județul” și „Cetățeni străini” nu intră în calcul.
- **Garnizoanele:** aceeași listă de 18 județe (`nod_militar_major`), nemodificată.
- **Decesele, varianta principală:** cele datate 23–31 decembrie. Ziua de 22 decembrie este exclusă, deoarece tabelul nu separă orele de dinainte și de după fuga lui Nicolae Ceaușescu.
- **Extragerea:** prin program, după poziția cifrelor în PDF. Suma fiecărui rând se compară cu totalul tipărit, iar suma fiecărei coloane, cu totalul general. Nepotrivirile se publică, nu se corectează.

## Testele
Aceleași ca în analiza inițială: diferența dintre medii și testul pe ranguri, bilaterale, prin permutare, 20.000 de repetări, `seed = 42`. Secundar: corelația de rang dintre efectivele Securității județene și decese, separat în cele 18 și în celelalte 22 de județe.

Variantele, toate raportate:
1. decesele din 23–31 decembrie (principală);
2. decesele din 22–31 decembrie;
3. decesele din 23–25 decembrie;
4. varianta principală, fără Sibiu și Brașov;
5. toate decesele care nu sunt datate 17–21 decembrie, inclusiv cele cu dată necunoscută și cele de după 1 ianuarie 1990.

## Regula de interpretare
- **Asocierea se menține** dacă, în toate cele cinci variante, media este mai mare în județele cu garnizoane majore și ambele valori p sunt sub 0,05.
- **Se menține parțial** dacă această condiție este îndeplinită în varianta principală, dar nu în toate celelalte.
- **Nu se menține** dacă, în varianta principală, una dintre valorile p este cel puțin 0,05 sau diferența are sens opus. În acest caz, verdictul Ipotezei I trebuie rediscutat.
- O corelație cu efectivele Securității cu p < 0,05 între cele 18 județe ar contrazice a doua parte a ipotezei.

Valorile p nu intră în familia celor șapte teste corectate prin procedura Holm–Bonferroni: repetarea verifică un rezultat existent și nu propune o relație nouă.

## Ce nu poate arăta repetarea
Cele două tabele numără, în mare parte, aceleași victime; acordul lor nu este o confirmare independentă a deceselor. Lista garnizoanelor rămâne cea a autorului. Tabelul lui Marin consemnează județul în care a survenit decesul, care poate fi cel al spitalului. Asocierea nu arată cauza.

## Abateri
Consemnate după extragere și înaintea calculului testelor.

1. **Rândurile județelor Cluj și Olt lipsesc din tabelul A**, deși totalul general le cuprinde. Valorile lor sunt luate din tabelele A1 (civili) și A2 (militari) ale aceleiași lucrări, p. 16, 17, 19 și 20, adunate: 45 de decese în Cluj și 3 în Olt. După completare, toate sumele pe rânduri și pe coloane sunt egale cu totalurile tipărite.
2. Coordonatele din PDF sunt rotite, iar antetul se caută ca rând care cuprinde toate zilele; programul a fost completat după commitul protocolului.
