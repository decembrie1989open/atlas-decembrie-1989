# HIP-029: Muniția consumată în decembrie 1989 raportată la numărul morților

- **Versiune:** v3.2
- **Statut:** exploratoriu; indicator descriptiv, fără etalon de comparație
- **Statut față de literatură:** raport calculat aici; noutatea nu a fost verificată
- **Locul în lucrare:** Partea a II-a, capitolul 11; Figura 9
- **Surse principale:** `OFF-2019` (`T3`), `OFF-1994` Părțile IV, V, VI, VII și *Opinii separate* (`T2`), `DOS-2011-cedo-asociatia-21-decembrie` (`T3`)

Rechizitoriul este un act de acuzare, nu o hotărâre judecătorească.

---

## 1. Enunțul ipotezei

Consumul de muniție, lipsa condamnărilor și lipsa simulatoarelor de foc găsite fizic sunt mai ușor de împăcat cu un foc dezorganizat decât cu un război urban împotriva unei forțe numeroase. Raportul cartușe pe mort este orientativ.

1. **La nivel național.** Rechizitoriul estimează circa `12.600.000` de cartușe trase. Raportate la cei `853` de morți ai Fazei 2, ele dau **`14.771`** de cartușe pe mort. Rechizitoriul folosește în alte locuri și cifra de `862` de decese (`L3267`, `L4639`), cu care raportul ar fi `14.617`.
2. **La Otopeni.** Rechizitoriul reține că un singur regiment a tras aproape o jumătate de milion de cartușe într-o noapte. Raportul este de circa `10.417` la cei `48` de morți.
3. **La Brașov.** Decizia parchetului militar citată de CEDO (`§48`) privește centrul orașului, în noaptea de `22/23 decembrie`: `270.000` de cartușe trase de militarii MApN, `39.480` de gărzile patriotice și civili și `1.079` de „trupele de miliţie din Securitate”. Totalul este de **`310.559`**, pentru **`39`** de morți, adică `7.963` pe mort.
4. **Suspecții.** *Opiniile separate* vorbesc despre peste `1.000` de suspecți cercetați în stare de arest și scoși de sub urmărire penală din lipsă de dovezi. Rechizitoriul afirmă că nu a fost dovedit niciun terorist.

**Ce nu arată indicatorul.** Volumul de foc nu măsoară letalitatea: câteva focuri țintite pot ucide mai mult decât mii de focuri trase în aer. Cifrele nu pot demonstra singure că nu au existat atacatori.

**Cum poate fi infirmată:** prin expertize balistice care arată o pondere semnificativă a unor calibre străine de dotarea unităților aflate în zonă.

---

## 2. Tabelul indicatorului

![Figura 9 — Muniția raportată la numărul morților, pe locuri documentate (HIP-029)](../figuri/fig13_semnatura_balistica_hip029.png)

| Loc | Muniție trasă | Morți | Cartușe pe mort | Sursă |
|:---|:---:|:---:|:---:|:---|
| **România** | circa `12.600.000` | `853` | `14.771` (cu `862`: `14.617`) | `OFF-2019 L2535–2552, L3267, L4639` |
| **Otopeni** | circa `500.000` | `48` | `10.417` | `OFF-2019 L4528–4538, L3867–3873` |
| **Brașov, centru, noaptea `22/23 decembrie`** | `310.559` | `39` | `7.963` | `DOS-2011`, `§48` |
| **Cluj-Napoca, gărzile patriotice** | `6` din `40.940` | `0` | — | `OFF-1994` Partea V, `L291–295` |

Rapoartele se refac cu [analyze_pillar2_pillar3.py](../scripturi/analyze_pillar2_pillar3.py).

---

## 3. Citate din surse

- **Consumul național:** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L2535-L2540]`
  > *"în perioada Revoluţiei din decembrie 1989, forţele armate ale României au tras aproximativ 12.600.000 de cartuşe! Totodată, în intervalul de timp 22-25 decembrie 1989 s-au executat 52 de ieşiri cu avioanele de vânătoare, 26 de ieşiri cu elicopterele militare [...] De la sol au fost lansate 53 de rachete antiaeriene"*
  Raportul CAAT menționat de Senat dă `58` de rachete, nu `53` (`Partea VIII, L129`).
- **Otopeni:** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L4530-L4538]`
  > *"toate operaţiunile militare din jurul Aeroportului Internaţional Otopeni au reprezentat o tragică situaţie de foc fratricid. Iese în evidenţă că într-o singură noapte, un singur regiment, a executat aproape o jumătate de milion de trageri. [...] nu a fost nimicit sau capturat niciun terorist"*
- **Suspecții cercetați în arest:** `[OFF-1994-comisia-senatoriala-opinii-separate | T2 | L953-L953]`
  > *"Procuratura a cercetat sub stare de arest peste 1000 de suspecţi de terorism care au fost scoşi de sub urmărire penală din lipsă de dovezi."*
- **Afirmația rechizitoriului despre lipsa dovezilor:** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L4517-L4522]`
  > *"MApN, serviciile de informaţii ale României, justiţia sau mass-media nu au putut produce proba indubitabilă a existenţei măcar a unui singur terorist care să fi acţionat în timpul Revoluţiei."*
- **Simulatoarele de foc:** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L4481-L4495]`
  > *"pe parcursul prezentei anchete, nu a fost identificată nicio persoană care să fi văzut în realitate un astfel de simulator al armamentului de infanterie. Nu există nicio probă juridică doveditoare a existenţei fizice privind simulatoarele armelor de infanterie. [...] Fiecare dintre aceste corpuri de armată avea un Batalion de cercetare. Nu exista la vremea respectivă o altă forţă internă care să aibă structuri cu această destinaţie"*
  Rechizitoriul consideră firesc ca batalioanele de cercetare ale armatei să fi avut asemenea simulatoare, dar nu afirmă că le-au folosit. În Raportul Senatului există însă declarații ale unor locuitori care descriu aparate ce produceau zgomot de armă, precum și afirmația că unele ar fi fost capturate (`Partea IV, L995–999`). Contradicția nu este rezolvată.
- **Brașov, consumul consemnat de Raportul Senatului:** `[OFF-1994-comisia-senatoriala-part7-national | T2 | L461-L514]`
  > *"s-au consumat, numai în municipiul Braşov, unde au avut loc schimburi de focuri, 37.273 cartuşe [...] au fost consumate 197 cartuşe cal. 7,62, de un număr de 10 lucrători"*
  Cifra de `37.273` se referă la gărzile patriotice, inclusiv muniția sustrasă, iar perioada indicată în raport este `27 decembrie 1989 – 10 ianuarie 1990`. Ea nu poate fi adunată cu cifrele din documentul CEDO.
- **Cluj-Napoca:** `[OFF-1994-comisia-senatoriala-part5-cluj | T2 | L291-L292]`
  > *"În municipiul Cluj-Napoca, s-au distribuit celor 16 întreprinderi 40.940 cartuşe [...] Din cantitatea de muniţie distribuită, au fost consumate 6 cartuşe"*
- **Turda, un total greșit:** `[OFF-1994-comisia-senatoriala-part7-national | T2 | L866-L866]`
  > *"în municipiul Turda ca urmare a acţiunilor de foc s-au produs 34 de victime, din care 13 morţi şi 31 de răniţi."*
  `13 + 31 = 44`, nu `34`. În Partea V (`L399`) apar `13` morți și `21` de răniți, ceea ce sugerează o greșeală de transcriere.

---

## 4. Verificări și limite

- **Perioade diferite.** Muniția națională acoperă zilele `16–27 decembrie`, iar numărul morților numai Faza 2.
- **Lipsa unui etalon.** Nu avem date comparabile din alte lupte urbane.
- **Starea anchetelor.** Anchetele au fost ele însele deficitare (vezi [HIP-013](HIP-013-audit-cedo-blocaj-judiciar-si-brasov.md)). Lipsa dovezilor judiciare este un indiciu, nu o infirmare.
- **Explicație concurentă.** Un număr mic de trăgători organizați ar putea provoca un consum mare de muniție din partea militarilor. Indicatorul nu poate exclude această situație.
- **Compararea orașelor.** La Cluj-Napoca cifra privește numai gărzile patriotice, nu și armata. Comparația cu Brașovul este orientativă.

---

## 5. Verificări viitoare
1. Situația centralizată a muniției consumate, pe garnizoane.
2. Expertizele balistice, cu calibrul proiectilelor pentru fiecare deces.

---

## 6. Corecții față de v3.1

- România: `14.771` de cartușe pe mort pentru `853` de decese, în loc de `14.617`. Totalul de `1.166` de decese nu avea sursă și a fost eliminat.
- Brașov: `310.559` de cartușe și `39` de morți, în loc de `308.352` și `68`.
- A fost eliminată „rata de conversie” a suspecților. Lipsa condamnărilor nu dovedește lipsa atacatorilor.
- A fost retrasă afirmația că numai batalioanele armatei aveau legal simulatoare; rechizitoriul formulează doar o presupunere.
