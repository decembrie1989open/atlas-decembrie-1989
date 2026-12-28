# Protocolul controalelor pentru capitolele 16 și 18

> **Numerele ipotezelor.** Protocolul folosește numerele din versiunile 3.3–4.2. Din versiunea 4.3, Ipotezele I, II, IV, V, VII și VIII din acest text sunt Ipotezele II, I, VIII, VII, IV și V; Ipotezele III, VI, IX și X își păstrează numerele. Notă adăugată la 28 decembrie 2026; restul textului nu este modificat.

Scris la 28 decembrie 2026, înaintea oricărui calcul de mai jos.

## Statutul
Ipotezele IV și X sunt documentare: verdictele lor privesc ce spun textele. Controalele de mai jos nu sunt teste ale ipotezelor, nu primesc verdicte, nu intră în corecția pentru teste multiple și nu pot ridica un verdict. Ele arată cât valorează o absență și ce poate arăta un raport între două cifre. Toate valorile se publică, inclusiv cele nefavorabile.

Erau cunoscute: singura mențiune a României în stenograma de la Malta; intrările și ieșirile cetățenilor sovietici; cei 1.425 de suspecți dintre care niciunuia nu i s-a dovedit calitatea de terorist; încadrarea celor 22 de decese de la Timișoara; consumul de circa 12,6 milioane de cartușe și numărul morților. Nu erau cunoscute: mențiunile celorlalte state în stenogramă, formele apropiate și valorile de la D2 (în afara soldurilor), D3 și D4.

Capitolul 7 nu primește un calcul: el compară explicații, iar comparația este o judecată a autorului.

## D1. Căutarea României în stenograma de la Malta (Ipoteza IV)
O căutare fără rezultat valorează numai cât poate găsi.
- **Textul:** documentul 10 din `ARH-1989-nsarchive-malta-summit`, fără jurnalul lui Cerniaev și fără celelalte documente din fișier.
- **Căutarea:** cuvintele care încep cu `romania`, `rumania`, `roumania`, `bucharest`, `ceausescu` și `ceaucescu`; aceleași șiruri în textul fără spații, pentru cuvintele despărțite greșit; cuvintele de cel puțin șase litere care diferă prin cel mult două litere de una dintre aceste forme.
- **Controlul pozitiv:** aceeași regulă, pentru celelalte cinci state ale Tratatului de la Varșovia aliate cu Uniunea Sovietică (Polonia, Ungaria, Republica Democrată Germană, Cehoslovacia, Bulgaria) și pentru cinci subiecte de politică externă (Nicaragua, Cuba, Panama, Filipine, Afganistan). Germania se caută prin `gdr`, `east german` și `german democratic`.
- **Regula:** căutarea este valabilă dacă găsește cel puțin unul dintre cele cinci state aliate. Absența României este un indiciu numai dacă mediana mențiunilor celorlalte cinci state este mai mare decât cea a României. Altfel, capitolul spune că stenograma vorbește puțin despre fiecare stat aliat, deci tăcerea despre România arată puțin.
- **Rezultatul nefavorabil ipotezei:** orice formă nouă a numelui României, găsită de căutarea extinsă. Contextul ei se citește și se redă.

## D2. Câte treceri ar trebui să lipsească (Ipoteza IV)
- **Datele:** intrările și ieșirile din 22–30 decembrie 1989 (12.589 și 14.081) și din întreaga lună (69.022 și 72.875).
- **Calculul:** dacă X dintre cei intrați în interval au rămas în țară, atunci cel puțin ieșiri − intrări + X dintre ieșiri aparțin unor persoane intrate mai devreme sau neînregistrate la intrare. Se calculează pentru X = 10.000, 20.000, 25.000 și 40.000, cifrele vehiculate în surse, pe întreaga lună, și se raportează la intrările înregistrate. Pentru 22–30 decembrie se calculează numai soldul, deoarece X nu poate depăși intrările.
- **Regula:** calculul nu infirmă o estimare. Capitolul spune ce alte persoane ar trebui să existe în evidențe pentru ca ea să fie adevărată.

## D3. Ce dovedește lipsa oricărui caz probat (Ipoteza X)
- **Întrebarea:** câți atacatori puteau exista printre suspecți fără ca vreunul să fie dovedit?
- **Calculul:** dacă fiecare atacator aflat printre suspecți avea șansa d de a fi dovedit, independent de ceilalți, probabilitatea ca niciunul să nu fie dovedit este (1 − d)^n. Se calculează cel mai mare n pentru care ea rămâne de cel puțin 5%, la d = 50%, 20%, 10%, 5% și 1%. Invers, se calculează cea mai mică valoare d de la care n = 10, 50 și 100 de atacatori ar fi lăsat, cu probabilitatea de 95%, cel puțin un caz dovedit.
- **Limite:** d nu este cunoscut, iar șansele nu erau, probabil, independente. Calculul nu privește persoanele care nu au ajuns printre suspecți.
- **Regula:** o afirmație despre inexistența atacatorilor este permisă numai dacă n este 0 la toate valorile d. Altfel, capitolul spune că absența limitează numărul lor și de ce anume depinde limita.

## D4. Ce poate arăta raportul dintre cartușe și morți (Ipoteza X)
- **(a) Termenii raportului:** cartușe la un deces cu 853, 857 și 862 de morți; cartușe pe zi, la 6 și la 9 zile, cele două intervale pentru care aceeași cifră este folosită în 2019 și în 2022.
- **(b) Ce nu se vede în raport:** câte cartușe ar fi putut trage niște atacatori fără să modifice consumul național cu mai mult de 1%.
- **(c) Decesele de la Timișoara:** minimul și maximul pentru focul armatei (asupra civililor și asupra propriilor forțe) și maximul pentru atacatori, dacă toate decesele cu autor neidentificat le-ar aparține. Se calculează pentru toate cele 22 de cazuri și fără cele trei în care moartea are altă explicație.
- **Regula:** la fel ca la cazul București: „cele mai multe decese” se poate scrie numai dacă minimul depășește 50% în ambele variante.

## Verificarea programului
`python3 scripturi/controale_documentare.py --proba` verifică funcțiile pe texte și cifre inventate, înaintea rulării pe datele reale.

## Abateri
Niciuna.

## Rezultatul
- **D1.** Căutarea este valabilă: găsește trei dintre cele cinci state aliate. România apare o dată, iar mediana celorlalte cinci este 1, deci condiția nu este îndeplinită și absența arată puțin. Căutarea extinsă nu a găsit nicio altă formă a numelui.
- **D2.** Pentru 25.000 de persoane rămase, cel puțin 28.853 dintre ieșiri ar trebui să aparțină altor persoane; pentru 40.000, 43.853.
- **D3.** Numărul maxim de atacatori nedovediți printre suspecți este 4, 13, 28, 58 și 298, la șanse de 50%, 20%, 10%, 5% și 1%. O afirmație despre inexistența lor nu este permisă.
- **D4.** La Timișoara, minimul pentru focul armatei este 45,5% din cele 22 de cazuri și 52,6% fără cele trei cu altă explicație; formularea „cele mai multe decese” nu este permisă.
