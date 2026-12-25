# HIP-022: Asimetria memoriei instituționale (Senat 1994 vs. Tismăneanu 2006 vs. Parchet Militar 2019), „pactul avansărilor” și continuitatea cadrelor DSS din SRI Vol. 8

- **Status:** `candidat_nou` (Faza 2, Valul 1 — necesită verificarea de noutate față de monografiile sub copyright din Palierul 2)
- **Pilon / Modul:** Audit computațional comparativ al straturilor istoriografice și judiciare (`T1`, `T2`, `T2_TISM`, `T3`)
- **Surse principale (`>85%` non-SRI):** `OFF-1994` (toate cele `9` părți + *Opinii separate*, `T2`), `OFF-2006` (Raportul Comisiei Prezidențiale Tismăneanu, `T2_TISM`), `OFF-2019` (Rechizitoriul Parchetului Militar `11/P/2014`, `T3`), coroborate cu `PRM-1989-sri-fond-11408-vol8` și `vol6` (`T1`, cu avertisment de bias instituțional).

---

## 1. Enunț testabil (susceptibil de verificare și infirmare)

Compararea cantitativă a celor trei mari sinteze oficiale ale statului român — **Raportul Comisiei Senatoriale (`1994`, `T2`)**, **Raportul Comisiei Prezidențiale Tismăneanu (`2006`, `T2_TISM`)** și **Rechizitoriul Parchetului Militar (`2019`, `T3`)** — relevă nu o acumulare cumulativă despre aceiași decidenți, ci **trei hărți de responsabilitate aproape ortogonale**, produse de filtre politice, biologice (decesul inculpaților potențiali) și procedurale:

1. **Decuplare severă între ierarhia actorilor din `Senat 1994` și cea din `Parchet 2019` (`Spearman ρ = +0,040` pe `N = 26`; sensibilitate fără cei `7` actori mascați GDPR: `ρ = +0,167` pe `N = 19`):** Ponderea descriptivă a celor **`3` inculpați trimiși efectiv în judecată** (`Ion Iliescu`, `Gelu Voican Voiculescu`, `gl. (rtr.) Iosif Rus`) sare de **`4,24×`** — de la **`11,9%`** (`158 / 1.326` mențiuni nominale) în întregul Raport Senatorial `1994` la **`50,5%`** (`190 / 376` mențiuni nominale) în Rechizitoriul `2019` (raport descriptiv al șanselor `OR = 7,55`; *notă metodologică v3.1:* nu raportăm un test `χ² / p-value` pe frecvențele de token-uri deoarece mențiunile repetate ale aceluiași actor în interiorul aceluiași text nu sunt observații independente). Chiar excluzând complet toți cei `7` actori mascați cu `(...)` (`Stănculescu, Gușă, Chițac, Dragomir, Ardeleanu, Ilie Ceaușescu, Voinea`), corelația de rang rămâne extrem de slabă (`ρ = +0,167` pe `N = 19`; `ρ = +0,462` pe cei `14` actori nemascați cu apariții `> 0`), demonstrând că decuplarea nu este un simplu artefact al anonimizării GDPR.
2. **Inconsistența criminalistică a anonimizării GDPR în `OFF-2019` și harta „clasărilor prin deces”:** În varianta publică a `OFF-2019` (`170` de token-uri `(...)`), **Parchetul Militar stabilește formal săvârșirea de infracțiuni contra umanității în sarcina a `9` decidenți de vârf** (pe lângă `3` cazuri cu autoritate de lucru judecat), dar trimite în judecată doar pe cei **`3` aflați încă în viață în 2019**, clasând cauzele pentru ceilalți **`6`** (`Stănculescu`, `Militaru`, `Eftimescu`, `Hortopan`, `Cico Dumitrescu`, `Brucan`, plus `Milea` pentru Faza 1) exclusiv din cauza decesului (`art. 16(1)(f)`). Auditul textului relevă o **asimetrie neexplicată de anonimizare**: dintre cei `9` generali decedați ai Consiliului Militar Superior listați cu data exactă a morții la `L3301–L3315`, **`4` sunt numiți în clar** (`Militaru`, `Eftimescu`, `Dinu`, `Hortopan`), iar **`5` sunt mascați cu `(...)`** (`Stănculescu`, `Mocanu`, `Logofătu`, `Chițac`, `Gușă`) — deși `Mircea Mocanu` (CAAT) este apoi **numit din eroare în clar în dispozitivul final** (`L5534`), iar `Ștefan Gușă` (`160` de mențiuni în Senat, al doilea cel mai citat actor al Revoluției după `Milea`!) **dispare complet din dispozitivul penal** (nici inculpat, nici clasat!).
3. **Unghiul mort militar al Raportului Tismăneanu (`OFF-2006`):** Deși are `418.830` cuvinte și furnizează o radiografie biografică bogată a nomenclaturii civile și a conducerii Securității (`Ion Iliescu` `50×`, `Emil Bobu` `15×`, `Dăscălescu` `11×`, `Brucan` `10×`, `Tőkés` `10×`, `Postelnicu` `6×`, `Ion Coman` `5×`, `Iulian Vlad` `4×` — cu fișă biografică completă `L45315–L45320`), **`13` din cei `23` de actori militari/operaționali cheie ai lui Decembrie 1989 au exact `0` mențiuni** (`Vasile Milea = 0`, `Ștefan Gușă = 0`, `Nicolae Eftimescu = 0`, `Nicolae Militaru = 0`, `Ion Hortopan = 0`, `Mihai Chițac = 0`, `Iosif Rus = 0`, `Gelu Voican = 0`, `Cico Dumitrescu = 0`, `Trosca = 0`, `Ardeleanu = 0`, `Dragomir = 0`, `Nuță = 0`), iar `Stănculescu` apare o singură dată într-o notă despre eliberările medicale post-1990 (`L44059`).
4. **„Pactul celor trei valuri de avansări” și continuitatea instituțională documentată din `SRI Vol. 8`:** Convergența dintre `OFF-2019` (`L3250–L3256`, cele trei valuri de avansări confirmate ca pact de către `Gelu Voican`), `OFF-1994 Opinii separate` (`L1415`, soarta celor `7` generali din represiunea Timișoarei: `4` morți, `1` arestat, `2` — `Stănculescu` și `Chițac` — numiți miniștri în guvernul Roman) și tabelele neexplorate din `PRM-1989-sri-fond-11408-vol8` (`15–22 dec. 1989`) documentează simultan **recompensarea post-revoluționară a eșalonului militar** și **continuitatea activă în SRI/MAI (`1991–1992`) a ofițerilor centrali DSS trimiși în județe (`Timiș, Satu Mare, Bihor, Sălaj, Iași, Prahova, Caraș-Severin`) chiar în săptămâna revoluției**.

---

## 2. Matricea cantitativă a celor `26` de actori-cheie (`Senat 1994` vs. `Parchet 2019` vs. `Tismăneanu 2006`)

*(Numărare deterministă normalizată `ş→ș, ţ→ț`, ordine nume-prenume și prenume-nume dezambiguizată)*

| Actor | Rol în Decembrie 1989 | `Senat 1994` (`T2`) | `Parchet 2019` (`T3`, nominal) | `Tismăneanu 2006` (`T2_TISM`) | Statut în dispozitivul `OFF-2019` (`L5462–L5558`) |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Ion Iliescu** | Președinte CFSN | `107` (`8,1%`) | **`132` (`35,1%`)** | **`50`** | **Trimis în judecată** (`art. 439 C.p.`) |
| **Gelu Voican Voiculescu** | Decident CFSN, vicepremier | `38` (`2,9%`) | **`34` (`9,0%`)** | `0` | **Trimis în judecată** (`art. 439 C.p.`) |
| **gl. Iosif Rus** | Comandant Aviația Militară | `13` (`1,0%`) | **`24` (`6,4%`)** | `0` | **Trimis în judecată** (`art. 439 C.p.`) |
| **gl. Nicolae Militaru** | Ministru MApN (`23 dec.`) | `69` (`5,2%`) | `38` (`10,1%`) | `0` | Clasare prin **deces** (`27.12.1997`, fapte constatate) |
| **Emil (Cico) Dumitrescu** | Membru CFSN, TVR | `9` (`0,7%`) | `22` (`5,9%`) | `0` | Clasare prin **deces** (fapte constatate) |
| **gl. Nicolae Eftimescu** | Șef Direcția Operații MStM | `22` (`1,7%`) | `19` (`5,1%`) | `0` | Clasare prin **deces** (`06.01.2006`, fapte constatate) |
| **Silviu Brucan** | Decident CFSN | `32` (`2,4%`) | `19` (`5,1%`) | `10` | Clasare prin **deces** (fapte constatate) |
| **gl. Ion Hortopan** | Șef Comand. Infanterie-Tancuri | `29` (`2,2%`) | `10` (`2,7%`) | `0` | Clasare prin **deces** (`06.04.2000`, fapte constatate) |
| **gl. Victor Stănculescu** | Ministru MApN (`22 dec.`), Economie | **`96` (`7,2%`)** | **`0`** *(mascat `(...)`)* | `1` | Clasare prin **deces** (`19.06.2016`, mascat `(...)` la `L5506`!) |
| **gl. Vasile Milea** | Ministru MApN (`-22 dec.`) | **`232` (`17,5%`)** | `20` (`5,3%`) | `0` | Clasare prin **deces** (`22.12.1989`, Faza 1) |
| **gl. Iulian Vlad** | Șef DSS | `86` (`6,5%`) | `16` (`4,3%`) | `4` | Clasare **autoritate de lucru judecat** (Faza 1) |
| **Tudor Postelnicu** | Ministru de Interne | `41` (`3,1%`) | `15` (`4,0%`) | `6` | Clasare **autoritate de lucru judecat** (Faza 1) |
| **Petre Roman** | Prim-ministru (`26 dec.`) | `22` (`1,7%`) | `19` (`5,1%`) | `2` | Clasare **lipsă probe** (`art. 16(1)(c)`, `L5547`) |
| **gl. Ștefan Dinu** | Șef DIA | `6` (`0,5%`) | `3` (`0,8%`) | `0` | Clasare **lipsă probe** (`art. 16(1)(c)`, `L5540`) |
| **gl. Mircea Mocanu** | Comandant CAAT | `4` (`0,3%`) | `2` (`0,5%`) | `0` | Clasare **lipsă probe** (mascat `L3309`, **numit în clar `L5534`**!) |
| **gl. Ștefan Gușă** | Șef MStM | **`160` (`12,1%`)** | **`2` (`0,5%`)** *(pasiv)* | `0` | **ABSENT DIN DISPOZITIV** (decedat `28.03.1994`, mascat `L3315`) |
| **gl. Mihai Chițac** | Garnizoana Buc. / Timișoara / MI | `30` (`2,3%`) | `0` *(mascat)* | `0` | Condamnat anterior în Dosarul Timișoara (`DOS-1999`) |
| **gl. Constantin Nuță** | Șef IGM (Timișoara) | `83` (`6,3%`) | `0` | `0` | Decedat `23 dec. 1989` (elicopter Alba) |
| **Ion Coman** | Secretar CC (Timișoara) | `48` (`3,6%`) | `0` | `5` | Condamnat anterior (`Dosarul Timișoara`) |
| **lt.col. Aurel Dragomir** | Comandant garnizoană Sibiu | `37` (`2,8%`) | `0` *(mascat)* | `0` | Absență nominală în `OFF-2019` (`col. (...)` la `L1700–1763`) |
| **Emil Bobu** | Secretar CC al PCR | `36` (`2,7%`) | `0` | `15` | Condamnat anterior (`CPEx`) |
| **lt.col. Gheorghe Trosca** | Șef Stat Major USLA | `36` (`2,7%`) | `0` | `0` | Decedat `23/24 dec. 1989` (MApN) |
| **col. Gh. Ardeleanu** | Comandant USLA | `29` (`2,2%`) | `0` *(mascat)* | `0` | Mascat `col. (...)` la `L1979` |
| **gl. Ilie Ceaușescu** | Ministru adjunct MApN | `24` (`1,8%`) | `0` *(mascat)* | `2` | Mascat `gl. (...)` la `L1073, L1349, L1763` |
| **Dumitru Mazilu** | Vicepreședinte CFSN | `21` (`1,6%`) | `0` | `1` | Absent din `OFF-2019` |
| **gl. Gheorghe Voinea** | Comandant Armata I | `16` (`1,2%`) | `1` (`0,3%`) | `0` | Mascat `gl. (...)` la `L727, L1159` |
| **TOTAL (`N = 26`)** | — | **`1.326`** | **`376`** | **`106`** *(incl. `Dăscălescu 11`)* | **`Spearman ρ(Senat, Parchet) = +0,040`** |

---

## 3. Dovezi verbatim verificate programatic (`audit_corpus.py`)

### A. Inconsistența anonimizării și lista deceselor Consiliului Militar Superior (`OFF-2019`)

- **Lista celor `9` generali decedați ai Consiliului Militar Superior — `4` în clar, `5` anonimizați (`L3301–L3315`):** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L3301-L3315]`
  > "(...) , fost ministru al apărării şi colaborator al DSS, a decedat la 19 iunie 2016 [...] Militaru Nicolae, fost ministru al apărării (…), a decedat la 27 decembrie 1997. Eftimescu Nicolae, Şef al Direcţiei Operaţii, (…), a decedat la 06 ianuarie 2006. Dinu Ştefan, fost şef al Direcţiei Informaţii a Armatei (DIA), a decedat la 29 martie 2012. (…), şeful Comandamentului de Apărare Antiaeriană a Teritoriului (CAAT), a decedat la data de 29 decembrie 2016. Hortopan Ion, fost şef al Comandamentului Infanteriei şi Tancurilor (CIT), a decedat la data de 06 aprilie 2000. (…), fost şef al Academiei Militare, (…), a decedat în anul 1993. (...), fost ministru de interne, a decedat la data de 01 noiembrie 2010. (...), fost şef al MStM, a decedat la data de 28 martie 1994."
- **Eroarea de anonimizare pe `Mocanu Mircea` — mascat la `L3309`, dar numit în clar în dispozitivul final (`L5534`):** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L5534-L5536]`
  > "cu privire la conduita lui Mocanu Mircea – fost comandant al Comandamentului Apărării Antiaeriene a Teritoriului (CAAT), deoarece în urma cercetărilor efectuate s-a stabilit că nu există probe concludente"
- **Cei `3` inculpați trimiși în judecată (`L5462–L5473`) vs. `Stănculescu` mascat chiar în dispozitiv (`L5505–L5508`):** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L5462-L5473]`
  > "1. Trimiterea în judecată, în stare de libertate, a inculpaţilor [...] Iliescu Ion, fost preşedinte al României [...] Voiculescu Voican Gelu, fost viceprim-ministru al Guvernului României [...] general (Rtr) Rus Iosif, fost comandant al Aviaţiei Militare"
- **Clasarea prin deces pentru `(...)` [Stănculescu] cu reținerea infracțiunilor contra umanității:** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L5504-L5508]`
  > "constatate în sarcina lui (...), fost ministru al apărării (pentru conduitele din intervalul 22-31 decembrie 1989) întrucât a intervenit decesul acestuia"

### B. „Pactul celor trei valuri de avansări” și reactivările post-22 decembrie

- **Exonerarea prin alianță și cele trei valuri de avansări confirmate de Gelu Voican (`OFF-2019`):** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L3247-L3253]`
  > "factorii de decizie, militari cu funcţii importante care au condus efectiv represiunea în intervalul 17-22.12.1989, au dorit să-şi asigure impunitatea pentru viitor, poziţionându-se imediat alături de conducerea CFSN. Cele trei valuri succesive de avansări în grad militar ce au urmat, demonstrează existenţa unui pact (confirmat de Voiculescu Voican Gelu)"
- **Reactivarea ofițerilor superiori cu legături sovietice (`OFF-2019`):** `[OFF-2019-parchet-militar-rechizitoriu | T3 | L317-L324]`
  > "Generalul (…) şi-a reprimit gradul de general maior după ce a fost degradat în anul 1970 la gradul de soldat ca urmare a colaborării cu serviciile de spionaj sovietice. [...] La scurt timp după preluarea puterii de către CFSN, condus de Iliescu Ion, a fost reactivat un număr important de generali şi ofiţeri superiori, cu toţii filosovietici."
- **Bilanțul celor `7` generali din represiunea Timișoarei (`OFF-1994 Opinii separate`):** `[OFF-1994-comisia-senatoriala-opinii-separate | T2 | L1414-L1415]`
  > "Generalul Mihai Chiţac, după ce a participat la represiunea de la Timişoara a revenit în Bucureşti, fiind numit ministru de interne în guvernul Roman ! În rezumat, din cei 7 generali prezenţi la represiunea de la Timişoara, 4 au murit, unul a fost arestat (Ion Coman) ceilalţi doi, Victor Athanasie Stănculescu şi Mihai Chiţac au fost numiţi miniştri în guvernul Roman."

### C. Contextul biografic pre-1989 din Raportul Tismăneanu (`OFF-2006`)

- **Traiectoria pre-1989 a lui Ion Iliescu (UTC `1944`, ministru al Tineretului `1967–1971`) și regimul FSN:** `[OFF-2006-comisia-tismaneanu-raport | T2_TISM | L9347-L9463]`
  > "Fiu al ilegalistului Alexandru Iliescu, a intrat în UTC în august 1944, a activat în Tineretul Progresist [...] Ion Iliescu (1967-1971). Ceauşescu i-a promovat pe majoritatea activiştilor"
- **Fișa biografică integrală a lui Ion Iliescu din Anexa Biografică a Raportului Tismăneanu (Moscova, Timiș, Iași, Editura Tehnică → FSN):** `[OFF-2006-comisia-tismaneanu-raport | T2_TISM | L44721-L44731]`
  > "Ion Iliescu (n. 1930). Activist în cadrul tineretului comunist [...] Institutului de Energetică de la Moscova [...] poziţii pe care le pierde în 1971, când a fost trimis ca secretar cu propaganda la judeţul Timiş. La sfârşitul anilor 1970 a fost prim secretar al Comitetului judeţean de partid Iaşi. [...] intră într-o perioadă de relativă dizgraţie în 1984. Până la 22 decembrie 1989, director al Editurii Tehnice."
- **Fișa biografică a lui Tudor Postelnicu (ascensiunea via Buzău / Nicu Ceaușescu → șef DSS `1978–1987` → ministru de Interne `1987–1989`):** `[OFF-2006-comisia-tismaneanu-raport | T2_TISM | L45039-L45047]`
  > "Tudor Postelnicu (n. 1931). Strungar, membru PCR din 1953 [...] Prim secretar al Comitetului Judeţean Buzău, unde cultivă relaţii strânse cu Nicu Ceauşescu [...] şef al Departamentului Securităţii Statului din Ministerul de interne (1978-1987), ministru de Interne (1987-22 decembrie 1989)."
- **Fișa biografică a lui Constantin Dăscălescu (Școala Superioară de Partid PCUS, premier `1982–1989`) și Emil Bobu:** `[OFF-2006-comisia-tismaneanu-raport | T2_TISM | L44610-L44614]`
  > "Constantin Dăscălescu (n. 1923). Activist de partid, absolvent al Şcolii Superioare de Partid de pe lângă CC al PCUS [...] prim- ministru al guvernului (1982-1989). Judecat şi condamnat în lotul CPEx."
- **Legătura tolerată de Securitate între Virgil Măgureanu și Ion Iliescu înainte de decembrie 1989:** `[OFF-2006-comisia-tismaneanu-raport | T2_TISM | L42876-L42880]`
  > "Securitatea era pe deplin conştientă de nemulţumirea generală şi se pregătea pentru perioada post-Ceauşescu. Astfel, nu este lipsit de importanţă faptul că Virgil Măgureanu, ale cărui opinii anticeauşiste erau cunoscute de către Securitate, nu a fost arestat, ci a fost mutat pe un alt post în provincie, având posibilitatea de a călători frecvent la Bucureşti, unde a păstrat legătura cu Iliescu."
- **Profilul biografic al lui Iulian Vlad (învățător, UTC, Școala Băneasa, șef DSS `1987–1989`):** `[OFF-2006-comisia-tismaneanu-raport | T2_TISM | L45315-L45320]`
  > "Iulian Vlad (n. 1931). De profesie învăţător, activist UTC, studii de Drept şi Academia „Ştefan Gheorghiu". Carieră în cadrul Direcţiei de învăţământ şi al Direcţiei de Cadre a MAI. Comandant al Şcolii militare de ofiţeri activi ai Securităţii de la Băneasa. [...] şef al Departamentului Securităţii Statului (1987-22 decembrie 1989)."
- **Silviu Brucan și *Scrisoarea celor șase* (`martie 1989`) ca disidență intrasistemică:** `[OFF-2006-comisia-tismaneanu-raport | T2_TISM | L42954-L42962]`
  > "în martie 1989, şase veterani ai partidului, Gheorghe Apostol, Alexandru Bârlădeanu, Silviu Brucan, Corneliu Mănescu, Constantin Pîrvulescu şi Grigore Răceanu, i s-au adresat lui Ceauşescu printr-o scrisoare deschisă [...] De fapt, „scrisoarea celor şase" a fost un exemplu clasic de disidenţă intrasistemică"
- **Singura mențiune a lui Stănculescu în `OFF-2006` — eliberarea pe motive medicale:** `[OFF-2006-comisia-tismaneanu-raport | T2_TISM | L44058-L44061]`
  > "procesul lui Victor A. Stănculescu, procesul asasinilor lui Gheorghe Ursu). însă în toate aceste cazuri sistemul juridic corupt a făcut ca şi condamnaţii să fie eliberaţi la foarte scurt timp, totdeauna sub pretexte medicale."

### D. Continuitatea cadrelor centrale DSS trimise în județe (`15–22 dec. 1989`, `SRI Vol. 8`) și anomalia probelor video (`SRI Vol. 6`)

- **Avertismentul directorului SRI către Senat (`1992`) privind arhivele desființate/preluate de MApN și cadrele rămase active:** `[PRM-1989-sri-fond-11408-vol8 | T1 | L55-L61]`
  > "fost desfiintate în decembrie 1989 iar documentele acestora au fost distruse în [...] timpul revoluției sau preluate de Ministerul Apărării Naționale [...] Avind în veiere că unele cadre sînt încă în activitate, rugăm ca exploatarea acestor date să se facă în conformitate cu normele care reglementează lucrul cu docurentele secrete."
- **Misiunile Direcției I în județele vestice (`Timiș`, `Satu Mare`, `Bihor`, `12–22 dec.`) cu mențiunea „în activitate” în `1991–1992`:** `[PRM-1989-sri-fond-11408-vol8 | T1 | L88-L132]`
  > "cu ofiţerii din fosta Direcţie | care în perioada 15 - 22 decembrie 1989 au fost trimişi în misiune la compartimentele din [...] Stabilirea eventualelor per- [...] în activitate [...] care puteau fi trimise de cercuri din Ungaria cu va- [...] lul de refugiați returnaţi României în acea perioadă"
- **Inventarul probelor video `SRI Vol. 6` — semnalarea ștergerii arestării ofițerilor de securitate de pe caseta originală:** `[PRM-1989-sri-fond-11408-vol6 | T1 | L148-L152]`
  > "Locotenent colonel MI afirmă că, din caseta originală, persoane neidentificate au"

---

## 4. Ipoteză alternativă, limite și condiții de infirmare

- **Ipoteza alternativă (efectul natural al trecerii a `30` de ani, al regulilor de procedură penală și al anonimizării GDPR):** Diferența dramatică dintre `Senat 1994` și `Parchet 2019` (`ρ = +0,040` pe `N = 26`; `ρ = +0,167` fără cei `7` actori mascați GDPR; reproductibil prin `scripturi/analyze_pillar2_pillar3.py`) are o componentă legală obiectivă: un rechizitoriu penal întocmit la `30` de ani după evenimente este obligat prin Codul de procedură penală să își concentreze argumentația probatorie asupra **inculpaților aflați încă în viață** (`Iliescu`, `Voican`, `Rus`) și să excludă faptele deja judecate definitiv (`DOS-1999`, `Stănculescu`/`Chițac`/`Coman` pentru Timișoara; `Vlad`/`Postelnicu`/`Bobu` pentru Faza 1). De asemenea, întrucât mențiunile din interiorul unui document sunt autocorelate, creșterea de `4,24×` (`11,9% → 50,5%`) este interpretată riguros ca indicator descriptiv structural, nu ca test de independență `χ²`.
- **Ce rămâne inexplicat de trecerea timpului:** (a) anonimizarea selectivă a unor generali decedați (`Stănculescu`, `Chițac`, `Logofătu`, `Gușă`, parțial `Mocanu`) simultan cu numirea în clar a altor generali decedați din același paragraf (`Militaru`, `Eftimescu`, `Hortopan`, `Dinu`); (b) absența totală a eșalonului militar (`0` mențiuni pentru `13` comandanți-cheie) din raportul prezidențial de condamnare a comunismului (`OFF-2006`), care a lăsat analiza instituțională a tranziției fără componenta sa armată; și (c) supraviețuirea operațională în SRI/MAI (`1991–1992`) a ofițerilor centrali DSS detașați în teren în săptămâna `15–22 dec. 1989` (`13` mențiuni explicite *în activitate* și transferuri la *Pașapoarte/SRI* în `Vol. 8`).
- **Condiții de infirmare:** Publicarea variantei neanonimizate a Rechizitoriului `11/P/2014` (sau a motivării juridice exacte a redacțiilor GDPR din `OFF-2019`) și a listei nominale integrale a celor trei valuri de avansări în grad din `dec. 1989 – feb. 1990` ar permite testarea directă a gradului de selecție instituțională.
