# Atlasul Decembrie 1989 — Unsprezece ipoteze structurale și computaționale (+ Modulul București, *Working Paper v3.1*)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25481446.svg)](https://doi.org/10.5281/zenodo.25481446)

> **Decembrie 1989 · Open Data** — proiect independent de analiză de text și date publice (open-data și open-code).  
> **DOI permanent (Zenodo / CERN):** [https://doi.org/10.5281/zenodo.25481446](https://doi.org/10.5281/zenodo.25481446)  
> **Site interactiv (11 ipoteze în 3 piloni, 14 planșe 300 DPI, 42 județe, diagrame corpus & metodologie):** [decembrie1989open.github.io/atlas-decembrie-1989](https://decembrie1989open.github.io/atlas-decembrie-1989/)  
> **Modul Special — Anatomia Bucureștiului (`480` morți, `31` obiective MApN, curba TVR):** [decembrie1989open.github.io/atlas-decembrie-1989/bucuresti.html](https://decembrie1989open.github.io/atlas-decembrie-1989/bucuresti.html)  
> **Working Paper v3.1 complet (PDF, 36 pagini A4 — 11 ipoteze în 3 piloni + Modulul București, casete introductive „Pe scurt”, 14 planșe, Metodologie explicită, Anexe A–B):** [working-paper/atlas-decembrie-1989-working-paper-v3.pdf](working-paper/atlas-decembrie-1989-working-paper-v3.pdf)  
> **Corpus texte oficiale (`38` documente `.txt` ~7,77 MB):** [texte/](texte/)  
> **Date cantitative (`42` județe, CSV):** [date/dataset_42_judete_1989.csv](date/dataset_42_judete_1989.csv)  
> **Contact evaluatori istorici & cercetători:** `decembrie1989.open@gmail.com`  
> **Licență:** `CC BY 4.0` (text, date, planșe) & `MIT` (cod Python) | Texte oficiale: Legea nr. 8/1996 art. 9.

---

## Arhitectura studiului (*Working Paper v3.1* — 11 ipoteze în 3 piloni + Modulul București)

Acest studiu testează **unsprezece ipoteze verificabile și infirmabile** pe un corpus public auditat de **`1.203.350` de cuvinte / `1.221.222` token-uri (`42` surse publice, `74,2%` independente de SRI)**, cu **`160` de ancore verbatim publice (`152` interne + `8` externe pe `18` fișe `HIP`, `80,6%` non-SRI, `0` erori)** verificate automat prin `scripturi/audit_corpus.py`.

### Pilonul I — Mecanica violenței și a păcii (`22–27 decembrie 1989`)

#### I. „Anatomia păcii”: Perechi-Oglindă și Legea celor 4 Comutatoare Binare ([HIP-019](ipoteze/HIP-019-anatomia-pacii-perechi-oglinda-4-comutatoare.md))
- Comparația pe perechi vecine la `20–60 km` (`Brăila 35` vs. `Galați 2`, `Brașov 68` vs. `Prahova 0`, `Turda 12–13` vs. `Cluj-Napoca 0`) izolează **4 comutatoare binare locale (`C1–C4`)**.
- Cele **`5` zone cu înarmare civilă pe buletin** (`București+Ilfov`, `Brașov`, `Brăila`, `Arad`, `Turda/Cluj`) concentrează **`72,0%` (`614/853`) din morții post-22 dec. ai României** (`p_rank = 0,0016` în provincie).

![Figura 1 — Anatomia păcii și cele 4 comutatoare binare](figuri/fig4_anatomia_pacii_perechi_oglinda_hip019.png)

#### II. „Cele două revoluții decuplate” și Legea Nodurilor Militare MApN ([HIP-018](ipoteze/HIP-018-cele-doua-revolutii-decuplate-16-21-vs-22-27dec.md) + [HIP-016](ipoteze/HIP-016-paradoxul-moldovei-frontiera-urss-si-nodurile-militare.md))
- Corelația liniară provincială între Faza 1 (`16–21 dec.`) și Faza 2 (`22–27 dec.`) este aproape nulă (`Pearson r = 0,126`, `R² = 1,6%`, `100%` surse non-SRI): **`34` de județe cu zero morți în F1 produc `58,2%` (`217/373`) din morții provinciali ai F2**.
- **Nodurile militare majore MApN (`18` județe)** concentrează **`93,0%` (`347/373`) din morții provinciei** (`p = 0,0001`; `88,1%` fără Sibiu & Brașov), în timp ce efectivele DSS județene explică sub `10%` (`R² = 9,8%`), iar arderea arhivelor pe `22 dec.` (`8` județe) nu se corelează cu luptele (`p_mean = 0,48; p_rank = 0,56`).

![Figura 2A — Cele două revoluții decuplate](figuri/fig3_doua_revolutii_decuplate_hip018.png)
![Figura 2B — Harta celor 42 de județe și Legea Nodurilor Militare](figuri/fig1_harta_romania_hip016.png)

#### III. Orbirea comunicațională (`23 dec.`), diversiunea hibridă și infirmarea monopolului `Almaz-2` ([HIP-017](ipoteze/HIP-017-orbirea-comunicationala-23dec-si-motorul-bistratificat.md) + [HIP-007](ipoteze/HIP-007-diversiunea-radioelectronica-si-comunicatiile.md))
- Tăierea pe `23 dec.` a liniilor guvernamentale `„S”`/`„T.O.”`/`MI` (Pintilie → Gușă + Stănculescu → Danci) a catalizat un motor bistratificat (amplificator TVR/radar × scântei reziduale `Turda`, `Reșița`, `Arad`).
- Datele CAAT și Documentarul MApN `S2150/R/26.01.1994` (`0%` SRI) infirmă ambele pretenții de exclusivitate din Rechizitoriul `2019`: monopolul comunicațiilor din `22 dec.` (tăiate oficial abia pe `25 dec. 11:00/22:00`) și reducerea diversiunii exclusiv la `Almaz-2` (`5` anomalii fizice omise, incl. bruiaj activ pe radarele MIG în zbor).

![Figura 3 — Orbirea comunicațională și Motorul Bistratificat](figuri/fig2_graf_motor_bistratificat_hip017.png)

---

### Pilonul II — Audit computațional al miturilor geopolitice, al Rechizitoriului `2019` și al justiției (`100%` Non-SRI)

#### IV. Auditul pe 4 niveluri al „pistei sovietice” ([HIP-012](ipoteze/HIP-012-mitul-malta-panama-doctrina-brejnev.md) + [HIP-010](ipoteze/HIP-010-interventia-sovietica-si-contradictia-t0.md) + [HIP-005](ipoteze/HIP-005-anatomia-cifrelor-turisti-sovietici.md))
- **Malta (`NSAEBB298`, `86.013` car.):** `Ceausescu = 0`, `Bucharest = 0`, `Romania = 1` (Bush asigură ne-intruziunea occidentală).
- **Asimetria `22–24 dec.`:** orientare pro-Varșovia a nucleului CFSN vs. refuzul categoric al Moscovei (`Aboimov = 0` și `Moiseev = 0` în Rechizitoriul `2019`).
- **Inflația „turiștilor” (`0 → 40.000`)** chiar în același Raport al Senatului + doar **`3` morți (`0,35%` RO)** pe toată frontiera cu URSS (`p_rank = 0,0285`).

![Figura 4 — Auditul pe 4 niveluri al pistei sovietice](figuri/fig6_audit_pista_sovietica_v2.png)

#### V. Auditul matematic al bilanțurilor oficiale (`1989–2019`) și blocajul judiciar CEDO ([HIP-011](ipoteze/HIP-011-audit-statistic-si-saltul-victimelor.md) + [HIP-013](ipoteze/HIP-013-audit-cedo-blocaj-judiciar-si-brasov.md))
- **4 erori aritmetice oficiale** (inflația intra-zi de la Târgoviște `64.000` / `1 mld. $`; totalul național `1.104` lipit ca „București” în Senat `Partea IV L657`; trunchierea `127`/`1.275` & suspecți `1.873 ≠ 1.425`; **`890 + 2.157 = 3.047 ≠ 2.988`** în Rechizitoriul `2019` vs. `>1.200 / >5.000` în adresa Parchetului din `2008`).
- **`6` hotărâri definitive CEDO (`0%` SRI):** val sincron de **`126` NUP-uri (`1992–1996`)** sub subordonarea procurorilor față de MApN (`1990–2004`), balistica Brașov (`270.000` MApN + `39.480` GP/civili vs. **`1.079` M.I. = `0,35%`**) și ordinul de interzicere a autopsiilor.

![Figura 5 — Auditul matematic al victimelor și blocajul CEDO](figuri/fig7_audit_matematic_si_cedo_v2.png)

#### VI. Audit NLP/lexical: Genetica cuvântului „terorist” și inversiunea din `20 dec.` ([HIP-003](ipoteze/HIP-003-teroristi-si-inversiunea-20dec.md))
- Infirmă direct **2 afirmații factuale ale Rechizitoriului `2019`**: `terorist` apare de **`0` ori** în teleconferința lui Ceaușescu din `20 dec.` (contrar `L547`) și era deja în uz militar din `17–19 dec.` (lanț în 5 trepte, incl. Jurnalul Diviziei 18 / gen. Chițac în Sentința CSJ `9/1999`, contrar `L261`).
- **Inversiune lexicală totală în `<2` ore (`17:30 → 19:00`):** marile puteri (`Gorbaciov/Bush/Malta/SUA/Panama`: `17 → 0`) sunt înlocuite brusc de `terorist/fascist` (`0 → 9`).

![Figura 6 — Audit NLP: genetica cuvântului terorist și inversiunea din 20 dec.](figuri/fig8_audit_nlp_terorist_20dec_v2.png)

---

### Modul Special Dedicat Capitalei — Anatomia Bucureștiului (`480` morți = `56,3%` din România) ([HIP-020](ipoteze/HIP-020-anatomia-bucurestiului-480-morti.md) · [Pagină interactivă](https://decembrie1989open.github.io/atlas-decembrie-1989/bucuresti.html))
- **Supra-concentrare ilegală (`OFF-2019 L2766–2840`):** `11.032` militari, `166` tancuri și `108` TAB-uri din `15` garnizoane exterioare împotriva `Regulamentului Tc-3/1988` (`40,9%` din blindate la MApN; `75` blindate trimise spre Piața Palatului la `18:00` înainte de primul foc la `18:30`).
- **Tripla ambuscadă fratricidă la MApN** (`Buzău 4M/7R`, `ATM 5M/8R`, `USLA Trosca 7M/2R = 43,75%` din morții DSS ai țării) + **Otopeni (`48` morți = `67,6%` din Ilfov)**.
- **Curba TVR (`OFF-1994 P. IV L861`) × `M.O. nr. 2` (`T0`):** `86,5%` dintre răniții TVR (`231/267`) cad în primele `27` ore (`22–23 dec.`), prăbușindu-se cu **`−89,2%`** deja pe **`24 dec.`** (întărit de Ion Iliescu pe `25 dec.`: *„sînt în slăbire”*), înainte de execuția de la Târgoviște (`14:50`).

![Figura 7 — Anatomia Bucureștiului (480 morți): dispozitivul MApN, curba TVR și efectul de pârghie](figuri/fig9_anatomia_bucurestiului_480_hip020.png)

---

### Pilonul III — Descoperiri computaționale transversale pe întreg corpusul (`1,22` mil. token-uri, *Working Paper v3.1*)

#### VII. „Arborele copierii ascunse” (`p_cond = 1/432 = 0,0023`) și izolarea Raportului Tismăneanu ([HIP-027](ipoteze/HIP-027-arborele-copierii-ascunse-text-reuse.md))
- *7-gram text-reuse fingerprinting* reproductibil prin `scripturi/analyze_pillar2_pillar3.py` demonstrează filiația liniară **`SRI (1991–92) → Senat (1994) → Parchet (2019)`** (`1.201` cuvinte copiate `SRI → Senat`; **`2.451` cuvinte în `104` pasaje `Senat → Parchet 2019`**, deși Rechizitoriul citează formal Senatul doar de `4` ori; `0` pasaje directe `SRI → Parchet`).
- **Amprentă filogenetică condiționată pe blocurile alfabetice:** `OFF-2019` (`L1290–1914`) clonează exact aceleași **`4` inversiuni non-alfabetice** în ordinea a `14` orașe provinciale ca `OFF-1994 Partea VII` (**`p_cond = 1 / 432 = 0,00231`**, respingând modelul nul uniform `1/14!`). În contrast, **Raportul Tismăneanu (`418.830` cuv.) are `0` cuvinte narative comune** cu restul corpusului.

![Figura 8 — Pilonul III: Arborele copierii ascunse SRI → Senat → Parchet 2019 (HIP-027)](figuri/fig10_arbore_copiere_hip027.png)

#### VIII. Selecția biologică a vinovaților (`ρ = +0,040` / fără GDPR `+0,167`) și unghiul mort militar `OFF-2006` ([HIP-022](ipoteze/HIP-022-asimetria-memoriei-judiciare-si-sri-vol8.md))
- Ponderea descriptivă a celor `3` inculpați supraviețuitori (`Iliescu, Voican, Rus`) sare de `4,24×` (`11,9% → 50,5%`) pentru că `6/9` decidenți muriseră deja; chiar excluzând complet toți cei `7` actori mascați GDPR (`N = 19`), corelația rămâne extrem de slabă (`ρ = +0,167`). Anonimizarea GDPR este aplicată asimetric (`gl. Mircea Mocanu` mascat `L3309`, dar numit în clar în dispozitiv `L5534`; `gl. Gușă` absent complet din dispozitiv). În `OFF-2006`, **`13/23` comandanți militari-cheie au `0` mențiuni**.

![Figura 9 — Pilonul III: Selecția biologică a vinovaților Senat 1994 vs. Parchet 2019 (HIP-022)](figuri/fig11_selectie_biologica_hip022.png)

#### IX. Asincronia de `29–58` ore și efectul conjugat întuneric–TVR ([HIP-028](ipoteze/HIP-028-asincronia-declansarii-focului-si-comutatorul-intunericului.md))
- Debutul focului terestru F2 în cele `14` orașe datate documentar se dispersează pe **`28,75 – 57,75` ore** (`Sibiu 22 dec. 12:15` → `Brăila 23 dec. 17:00` → `Caransebeș 24/25 dec.`), cu zero undă geografică (`ρ = −0,175` față de București), dar concentrare nocturnă suprapusă cu valul TVR: **`13/14 (92,9%)` după apus (`p_2s = 0,0237`, `p_1s = 0,0139`; sensibilitate `N=12`: `p_1s = 0,0307`)** și scântei accidentale documentate la Arad (`23:00`) și Brașov (`02:30`).

![Figura 10 — Pilonul III: Asincronia debutului focului terestru pe 14 orașe (HIP-028)](figuri/fig12_asincronie_intuneric_hip028.png)

#### X. Semnătura balistică a războiului fără adversar organizat ([HIP-029](ipoteze/HIP-029-semnatura-balistica-12-6-milioane-cartuse-si-zero-teroristi.md))
- Triadǎ diagnostică: **`~12.600.000` cartușe** + `53` rachete AA + `78` ieșiri aeriene → **`14.617` cartușe/mort F2** (`~10.417`/mort la Otopeni, `4.535` la Brașov, `6/40.940` la Cluj-Napoca GP → `0` morți), rată de conversie **`0 / >1.000` teroriști dovediți (`0,00%`)** și **`0` simulatoare de foc prezentate fizic** după `30` de ani (singurele structuri dotate în 1989 erau cele `4` batalioane MApN, nu DSS).

![Figura 11 — Pilonul III: Semnătura balistică fără adversar organizat (HIP-029)](figuri/fig13_semnatura_balistica_hip029.png)

#### XI. Orbirea cibernetică live a dictaturii (`1–19 dec.`) și dublul control negativ ([HIP-023](ipoteze/HIP-023-dubla-contabilitate-colaps-energetic-alimentar-vol9-11.md) + [HIP-024](ipoteze/HIP-024-revolta-invizibila-ardere-arhive-contraspionaj-vol10-12-13.md))
- Notele zilnice `T0` ale Direcției Economice (`UM 0617`, `SRI Vol. 9 L2750–2780`) documentează **falsificarea tehnică live a terminalelor video din cabinetele Guvernului** (`+780 MW` cărbune fictiv, `550 MW` hidro neaprobat ascuns) pentru a masca un colaps fizic sever (`70 → 50` zile rezervă hidro, `35` ore păcură la Brazi pe `12 dec.`, `651` uzine oprite; necesită control longitudinal `1987–1988`).
- **Dublu control negativ:** arderea arhivelor DSS pe `22 dec.` (`N = 8` județe) este decuplată de violența F2 (`p_mean = 0,4804`, `p_rank = 0,5616`), iar Contraspionajul `T0` (`SRI Vol. 10`, `1–17 dec.`) consemnează **`0` rețele sovietice**.

![Figura 12 — Pilonul III: Orbirea cibernetică live T0 și dublul control negativ (HIP-023 + HIP-024)](figuri/fig14_orbire_cibernetica_hip023.png)

---

## Reproducerea independentă a calculelor, auditului și planșelor

```bash
# 1. Rulează testele statistice Pilonul I (20.000 permutări exacte + 5 teste de sensibilitate):
python3 scripturi/analyze_macro_hypotheses.py

# 2. Reproduce toate auditurile Pilonului II și Pilonului III (7-gram, GDPR, binomial, balistică, T0):
python3 scripturi/analyze_pillar2_pillar3.py

# 3. Verifică automat toate cele 160 de ancore verbatim publice (152 interne + 8 externe, 0 erori):
python3 scripturi/audit_corpus.py

# 4. Regenerează toate cele 14 planșe editoriale la 300 DPI (necesită Pillow / PIL):
python3 scripturi/generate_macro_figures.py
python3 scripturi/generate_pillar3_figures.py
```

---

## Structura repository-ului

| Director / Fișier | Conținut |
|---|---|
| `index.html`, `pilon1.html`–`pilon3.html`, `bucuresti.html`, `metodologie.html`, `anexe.html`, `assets/` | Portal static multi-pagină oglindit 1-la-1 cu PDF-ul (Sinteză & Cuprins, Pilon I, Pilon II, Modulul București, Pilon III cu 5 ipoteze individuale, Metodologie & tabel 42 județe, Anexe 51 abrevieri & 42 surse) |
| `working-paper/` | *Working Paper v3.1* (PDF 36 pagini A4 + Markdown: 11 ipoteze în 3 piloni + Modulul București, casete „Pe scurt”, 14 planșe, Metodologie explicită, Anexe A–B) |
| `texte/` | Cele `38` de documente oficiale complete (`.txt`, ~7,77 MB — incl. OCR complet `13/13` vol. SRI, Senat `1994`, Parchet `2019`, `6` hotărâri CEDO, CSJ `1999`, Tismăneanu) + `README.md` cu linkurile directe ale celor `4` arhive externe |
| `figuri/` | Cele `14` planșe editoriale la 300 DPI (`PNG`, `CC BY 4.0`, 1 planșă dedicată per capitol: `Figura 1`–`Figura 13`, incl. `2A`/`2B`) |
| `ipoteze/` | Cele `18` fișe detaliate (`HIP-003`, `005`, `007`, `010`–`013`, `016`–`020`, `022`–`024`, `027`–`029`) cu protocolul celor 5 filtre și `160` ancore verbatim publice (`0` erori) |
| `date/` | `dataset_42_judete_1989.csv`, `dataset_bucuresti_dispozitiv_1989.csv` (`31` obiective MApN), geometria `rou_adm1.geojson` și `ATRIBUIRE_SI_SURSE.md` |
| `scripturi/` | `analyze_macro_hypotheses.py`, `analyze_pillar2_pillar3.py`, `audit_corpus.py`, `generate_macro_figures.py`, `generate_pillar3_figures.py` (`MIT`) |
| `extractii/` | Extracțiile atomice verbatim `EX-93`–`EX-100` (`PILOT-05`) |
