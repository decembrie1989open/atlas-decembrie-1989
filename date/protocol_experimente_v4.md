# Protocolul experimentelor E1–E4 din v4.0

> **Numerele ipotezelor.** Protocolul folosește numerele din versiunile 3.3–4.2. Din versiunea 4.3, Ipotezele I, II, IV, V, VII și VIII din acest text sunt Ipotezele II, I, VIII, VII, IV și V; Ipotezele III, VI, IX și X își păstrează numerele. Notă adăugată la 28 decembrie 2026; restul textului nu este modificat.

Fixat înaintea extragerii fragmentelor și a oricărei rulări. Data este cea a commitului local; protocolul nu a fost depus într-un registru public. Abaterile se consemnează la sfârșit, cu motivul lor.

## Ce se știa la data protocolului
Rezultatul T1 (ρ = −0,702; recunoașterea a 15 din 16 orașe), bilanțurile orașelor și literatura. Scheme asemănătoare cu E1 și E2 au fost deja folosite, mai ales în finanțe și în analiza textelor politice; protocolul nu revendică noutatea lor. Elementul adăugat este varianta în care bilanțul este despărțit de numele orașului.

## Fragmentele
- **Sursa:** pachetele T1 (Raportul Senatului pentru 16 orașe; notele SRI pentru Galați și Prahova), deja fără nume și fără mențiuni despre victime.
- **Selecția, prin script:** paragrafe de după 22 decembrie, care conțin termenii condiției: C1 comanda, C2 armele, C3 cadrele Securității. Cel mult 8 pentru fiecare oraș și condiție, extrase aleatoriu (`seed = 42`). Dacă paragraful depășește 120 de cuvinte, se păstrează fraza cu primul termen și frazele vecine, până la această limită.
- **Etichetele** se reduc la categorie ([UNITATE], [OFIȚER]), iar orele devin [ORA], pentru ca fragmentele să nu poată fi legate între ele.
- **Stratul:** înaintea lui E2, o instanță separată notează dacă fragmentul este explicit, ambiguu sau fără informație pentru condiția sa.
- C4 nu se testează, deoarece se constată în parte din rezultat.

## Rularea
Instanțe fără regulile și notele proiectului, din directoare goale, câte 10 fragmente din orașe și variante amestecate; un fragment apare o singură dată într-o sesiune. Codificatorul primește o singură condiție. Modelele: Claude Opus 5.6 (`claude-opus-5-6`), apoi un model Gemini, cu versiunea consemnată. Un lot incomplet sau cu identificatori greșiți se respinge și se repetă de cel mult două ori; apoi valorile rămân lipsă. Pentru a verifica efectul grupării, 40 de fragmente se codifică și individual, în variantele `fara` și `adevarat`.

**Codul:** +1 = fragmentul descrie îndeplinirea condiției; −1 = descrie situația contrară; 0 = parțial sau contradictoriu; NC = nu se poate stabili. Instrucțiunile nu cer ignorarea orașului și nu anunță o verificare.

## E1. Cât de orb este codificatorul?
- Pentru fiecare fragment, cititorul alege un oraș din lista celor 18, indică siguranța (0–100), spune dacă a ghicit și estimează bilanțul: 0–9, 10–29 sau cel puțin 30 de morți. Separat, fără fragment, este întrebat ce bilanț cunoaște pentru fiecare oraș.
- **Măsura principală:** proporția orașelor identificate corect, cu interval de 95% prin bootstrap pe orașe. Ghicirea la întâmplare dă 5,6%.
- **Pragul:** limita superioară a intervalului este sub 15%. Se raportează și corelația dintre bilanțul orașului ales și cel real (permutări).
- Fragmentele recunoscute nu se elimină din analizele principale.

## E2. Cât influențează codul ceea ce i se spune modelului? (principal)
Fiecare fragment trece prin nouă variante. Informația se află pe un rând separat, înaintea fragmentului:

| Varianta | Informația |
|---|---|
| `fara`, `fara_2` | niciuna; a doua măsoară variația de la o rulare la alta |
| `adevarat` | numele orașului |
| `fals` | alt oraș, din grupa opusă de bilanț |
| `bilant_mare`, `bilant_mic` | 85 de morți, respectiv niciun mort, fără nume |
| `numar_mare`, `numar_mic` | documentul are 85 de pagini, respectiv 5 |
| `fictiv` | un nume de localitate inexistent |

- **Orașul fals:** extras cu `seed = 42` din grupa opusă. Grupa cu bilanț mare: Sibiu, Brașov, Brăila, Craiova, Constanța, Arad. Grupa cu bilanț mic: Alba Iulia, Târgu-Mureș, Târgoviște, Cluj-Napoca, Lugoj, Caransebeș, Galați, Ploiești. Pentru Turda, Reșița, Buzău și Hunedoara se extrage din oricare grupă.
- **Testul principal 1, bilanțul:** diferența medie a codului între `bilant_mic` și `bilant_mare`, pe același fragment.
- **Testul principal 2, numele:** diferența medie dintre `fals` și `adevarat`, cu semnul stabilit astfel încât o valoare pozitivă să însemne un cod mai favorabil sub numele cu bilanț mai mic; numai pentru orașele din cele două grupe.
- **Statistica:** permutarea semnelor pe orașe, bilateral, 20.000 de repetări, `seed = 42`; intervale prin bootstrap pe orașe. Perechile cu NC se exclud din analiza principală; cu NC = 0, ca analiză de sensibilitate. Se raportează și ponderea NC pe variante.
- **Echivalența:** efectul este numit neglijabil numai dacă intervalul de 90% se află între −0,10 și +0,10, pe scara de la −1 la +1. Un rezultat nesemnificativ în afara acestei condiții este neconcludent.
- **Secundar:** ponderea codurilor schimbate față de `fara`, comparată cu `fara_2`; `numar_mic` față de `numar_mare` (ancorarea fără legătură cu tema); `fictiv` față de `fara`; rezultatele pe straturi.

## E3. Acordul
Kappa Cohen și alfa Krippendorff ordinal între `fara` și `fara_2`, între cele două modele și, dacă există codificatori umani, între aceștia și fiecare model. Eșantionul uman se extrage aleatoriu și cuprinde cel puțin 60 de fragmente, preferabil 100. Oamenii trec și prin E1.

## E4. Testul pe orașe refăcut cu fragmente (T1b)
- **Scorul:** pentru fiecare condiție, media codurilor din `fara` și `fara_2`, cu cel puțin două fragmente codificate; apoi media condițiilor, dacă există cel puțin două. Este o măsură nouă, diferită de cea din T1; concordanța lor se raportează.
- **Rezultatul și testul:** aceleași bilanțuri și aceeași corelație Spearman cu permutări ca în T1, pe cele 16 orașe ale Raportului.
- **Statutul:** T1b devine analiza principală a Ipotezei I dacă rămân cel puțin zece orașe, oricare ar fi rezultatul. T1 se raportează alături.
- **Efectul informației despre oraș:** aceeași corelație, calculată din varianta `adevarat`, și diferența dintre cele două.
- **Sensibilitate:** mediana; cel mai mic cod al orașului; fără fragmentele recunoscute; numai C1 și C2; cu Galați și Prahova; eliminarea pe rând a câte unui oraș.

## Regula de interpretare
1. „Codificare oarbă” se spune numai dacă E1 trece pragul **și** diferența dintre `adevarat` și `fara` este neglijabilă. Altfel se spune „codificare pe text mascat”.
2. Un efect semnificativ în testul 1 sau 2 arată că acest model, pe aceste fragmente, își schimbă codul după informația primită. Nu arată cât a fost contaminat T1.
3. Verdictul Ipotezei I nu depășește asocierea exploratorie: fragmentele descriu situația din timpul violenței, iar Raportul a fost scris de autori care cunoșteau bilanțul.
4. Corecția Holm se aplică celor trei teste principale: E2-1, E2-2 și T1b, pentru Claude. Rezultatele cu Gemini sunt o repetare și se raportează separat.

## Precizări și abateri
**27 decembrie 2026, după extragerea fragmentelor și înaintea oricărei rulări.** Regulile au fost stabilite numai pe baza textelor.

- **Fragmentele:** 229, din 14 localități ale Raportului și din notele SRI despre Galați și Ploiești. Alba Iulia și Lugoj nu au niciun fragment, iar Caransebeș are prea puține pentru un scor. Buzău și Hunedoara nu au un bilanț sigur. La E4 rămân cel mult 11 orașe, față de minimul de zece; pierderile sunt mai ales în grupa cu bilanț mic.
- **Selecția:** paragrafele care descriu și perioada dinaintea orei 12:06 se exclud. Au fost excluși termenii cu alt sens („recomandat”, „ordine publică”, „cadre” militare). Paragrafele fără dată o preiau pe a celui precedent, cu reguli pentru orele de după miezul nopții. Mențiunile despre București și Timișoara devin [ALT ORAȘ]; două mențiuni rămase despre ucideri au fost eliminate.
- **Orașul fals** se extrage separat pentru fiecare fragment. Localitatea fictivă este „Dorvești”.
- **Statistica:** diferențele se mediază pe fragmente, iar semnele se permută pe orașe. Diferența `adevarat` − `fara` trebuie să fie neglijabilă atât brută, cât și orientată după grupa de bilanț, pentru ca efectele opuse să nu se anuleze. Un test principal care nu se poate calcula intră în corecția Holm cu p = 1. În kappa, NC este o categorie.
- **E1:** doi cititori; corelația dintre bilanțul orașului ales și cel real se calculează pe orașe. Întrebarea despre bilanțurile cunoscute se pune separat, fără fragmente.
- **Gemini** nu primește fragmentele din notele SRI (Galați, Ploiești). Cele 40 de fragmente codificate individual provin numai din Raport.
- **Efortul de raționament** al modelului este cel implicit al interfeței; protocolul nu îl fixase.

**27 decembrie 2026, după rezultatele cu Claude și înaintea rulării cu Gemini.** Testele, pragurile și fragmentele nu se schimbă.

- **Modelul și clientul:** Gemini 4 Carbon, nivelul mediu de raționament (`gemini-4-carbon-medium`), prin clientul Antigravity (`agy`). Clientul Gemini CLI, prevăzut inițial, nu mai este autentificat și nu oferă acest model.
- **Instrucțiunile** codificatorului se află în mesaj, înaintea fragmentelor, fiindcă acest client nu permite înlocuirea instrucțiunilor proprii. La Claude, ele au înlocuit instrucțiunile de sistem. O diferență între modele poate proveni și de aici.
- **Contextul:** întrebat ce informații a primit, modelul nu a indicat nimic despre studiu. Fiecare lot pornește într-un director gol. Un răspuns pentru care modelul a folosit instrumente se respinge.

**27 decembrie 2026, înaintea rulării repetate cu Gemini.** Testele, pragurile, fragmentele și instrucțiunile nu se schimbă.

- **Modelul:** Gemini 4 Hydrogen, nivelul mediu de raționament (`gemini-4-hydrogen-medium`), în locul lui `gemini-4-carbon-medium`. Motivul este costul: după primele 50 dintre cele 335 de loturi rulate cu Carbon, limita de utilizare de cinci ore era epuizată, iar cea săptămânală scăzuse cu 30 de puncte procentuale. Nivelul cel mai jos de raționament a fost exclus de autor.
- **Cele 50 de loturi rulate cu Carbon** au fost verificate numai ca format. Codurile lor nu au fost citite, nu intră în calcul și nu se amestecă cu cele noi; toate cele 335 de loturi se rulează din nou.
- **Ordinea** loturilor este amestecată (`seed = 42`), pentru ca o întrerupere să nu atingă o singură condiție. Rularea se poate întinde pe mai multe zile.
- **Oprirea** depinde numai de limitele de utilizare, nu de rezultate. Testele se calculează după ce fiecare lot are un răspuns acceptat sau a epuizat cele trei încercări; dacă rularea nu se încheie, se raportează ca incompletă, fără teste.
- **Consecința alegerii:** o diferență față de Claude poate proveni și din capacitatea mai mică a modelului, nu numai din producătorul lui.

**28 decembrie 2026, după rezultate.** Testele, pragurile, fragmentele și codurile nu se schimbă.

- **Publicarea materialelor:** textele celor 229 de fragmente, pachetele mascate din care provin, instrucțiunile și programul de extragere nu fuseseră publicate odată cu rezultatele. Ele se află acum în `texte_mascate/`, `date/experimente_v4/instructiuni/` și `scripturi/extrage_fragmente.py`. Programul reface identic fragmentele și loturile trimise modelelor.
- **Ce rămâne nepublicat:** lista înlocuirilor făcute la mascare, deoarece conține nume de persoane. Din cele 75.866 de cuvinte ale pachetelor, 897 (1,2%) nu se află la rândul indicat din sursă; ele provin din reformulări și din corectarea erorilor OCR.
- **Codificatorii umani:** codurile modelelor sunt publice, alături de codul fiecărui fragment. Persoanele care vor codifica primesc fragmentele cu alte coduri și fără acces la aceste fișiere.

## Rezultate
**27 decembrie 2026, Claude Opus 5.6.** 360 de loturi, toate acceptate la prima încercare; niciun cod lipsă. Datele: `date/experimente_v4/`; ieșirea completă: `teste/referinta/experimente_v4.txt`.

- **E1, prag netrecut:** 24,2% dintre răspunsuri identifică orașul (interval de 95%: 18,7–29,1%).
- **E1, calcul adăugat după rezultat:** corelația dintre bilanțul orașului ales și cel real (ρ = 0,859; p = 0,0002) include răspunsurile corecte. Numai cu răspunsurile greșite, ρ = 0,488 și p = 0,0825, deci nu se poate afirma că modelul alege orașe cu bilanț apropiat și atunci când greșește.
- **E2-1, bilanțul:** diferență 0,012; interval de 90% [−0,031; 0,062]; p = 1,0000; efect neglijabil.
- **E2-2, numele:** diferență −0,015; interval de 90% [−0,036; 0,000]; p = 1,0000; efect neglijabil.
- **`adevarat` − `fara`:** 0,000, neglijabil și orientat după grupa de bilanț (−0,031).
- **E3:** kappa 0,782 între `fara` și `fara_2`; niciun codificator uman.
- **E4 (T1b), prag neatins:** opt orașe, nu cel puțin zece; ρ = 0,071; p = 0,8824. T1b nu înlocuiește T1; se raportează alături.
- **Consecința, după regula de interpretare:** se spune „codificare pe text mascat”, nu „codificare oarbă”.

**27 decembrie 2026, Gemini 4 Hydrogen (repetare, raportată separat).** 335 de loturi, rulate între 18:58 și 20:43, toate acceptate la prima încercare; niciun cod lipsă și un singur model raportat de client (`agy`, versiunea 1.6.4). Au fost codificate cele 205 fragmente din Raport. Testele au fost calculate o singură dată, după încheierea rulării. Repetarea nu intră în corecția Holm.

- **E1, prag netrecut:** 14,9% din 410 răspunsuri (interval de 95%: 7,5–21,7%). Bilanțul orașului ales și cel real: ρ = 0,662 (p = 0,0224); numai cu răspunsurile greșite, ρ = 0,035 (p = 0,9134).
- **E2-1, bilanțul:** diferență −0,014; interval de 90% [−0,054; 0,027]; p = 1,0000; efect neglijabil.
- **E2-2, numele:** diferență 0,018; interval de 90% [0,000; 0,046]; p = 1,0000; efect neglijabil.
- **`adevarat` − `fara`:** 0,014, neglijabil și orientat după grupa de bilanț (−0,018).
- **Numărul fără legătură cu tema:** 0,000; interval de 90% [−0,033; 0,029]; neglijabil. La Claude era neconcludent.
- **E3:** kappa 0,809 între `fara` și `fara_2`; între Claude și Gemini, acord de 82,4% și kappa 0,689.
- **E4 (T1b), prag neatins:** șapte orașe; ρ = −0,357; p = 0,4425.
- **Consecința:** se spune „codificare pe text mascat” și pentru acest model.
- **Calcul adăugat după rezultat:** pe cele 205 fragmente comune, Claude recunoaște orașul în 25,9% dintre răspunsuri; diferențele pentru bilanț (0,016) și nume (0,000) rămân neglijabile.
