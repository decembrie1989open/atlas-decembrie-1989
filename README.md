# Atlasul Decembrie 1989 — Șase ipoteze structurale și de audit computațional (+ Modulul București, *Working Paper v2.1*)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25481446.svg)](https://doi.org/10.5281/zenodo.25481446)

> **Inițiativa de Cercetare Deschisă „Decembrie 1989”** — proiect independent, non-partizan, open-data și open-code.  
> **DOI permanent (Zenodo / CERN):** [https://doi.org/10.5281/zenodo.25481446](https://doi.org/10.5281/zenodo.25481446)  
> **Site interactiv (6 ipoteze, 8 planșe 300 DPI, 42 județe, diagrame corpus & metodologie):** [decembrie1989open.github.io/atlas-decembrie-1989](https://decembrie1989open.github.io/atlas-decembrie-1989/)  
> **Modul Special — Anatomia Bucureștiului (`480` morți, `31` obiective MApN, curba TVR):** [decembrie1989open.github.io/atlas-decembrie-1989/bucuresti.html](https://decembrie1989open.github.io/atlas-decembrie-1989/bucuresti.html)  
> **Working Paper v2.1 complet (PDF, 16 pagini A4 — 6 ipoteze în 2 piloni + Modulul București, 9 planșe, Metodologie explicită, Anexe A–B):** [working-paper/atlas-decembrie-1989-working-paper-v2.pdf](working-paper/atlas-decembrie-1989-working-paper-v2.pdf)  
> **Corpus texte oficiale (`38` documente `.txt` ~7,77 MB):** [texte/](texte/)  
> **Date cantitative (`42` județe, CSV):** [date/dataset_42_judete_1989.csv](date/dataset_42_judete_1989.csv)  
> **Contact presă & cercetători:** `decembrie1989.open@gmail.com`  
> **Licență:** `CC BY 4.0` (text, date, planșe) & `MIT` (cod Python) | Texte oficiale: Legea nr. 8/1996 art. 9.

---

## Arhitectura studiului (*Working Paper v2.0* — 6 ipoteze în 2 piloni)

Acest studiu testează **șase ipoteze verificabile și infirmabile** pe un corpus public auditat de **`1.203.350` de cuvinte (`42` surse publice, `74,2%` independente de SRI)**, cu **`75` de ancore verbatim publice (`92,0%` non-SRI; `139` în baza completă, `0` erori)** verificate automat prin `scripturi/audit_corpus.py`.

### Pilonul I — Mecanica violenței și a păcii (`22–27 decembrie 1989`)

#### I. „Anatomia păcii”: Perechi-Oglindă și Legea celor 4 Comutatoare Binare ([HIP-019](ipoteze/HIP-019-anatomia-pacii-perechi-oglinda-4-comutatoare.md))
- Comparația pe perechi vecine la `20–60 km` (`Brăila 35` vs. `Galați 2`, `Brașov 68` vs. `Prahova 0`, `Turda 12–13` vs. `Cluj-Napoca 0`) izolează **4 comutatoare binare locale (`C1–C4`)**.
- Cele **`5` zone cu înarmare civilă pe buletin** (`București+Ilfov`, `Brașov`, `Brăila`, `Arad`, `Turda/Cluj`) concentrează **`72,0%` (`614/853`) din morții post-22 dec. ai României** (`p_rank = 0,0016` în provincie).

![Figura 1 — Anatomia păcii și cele 4 comutatoare binare](figuri/fig4_anatomia_pacii_perechi_oglinda_hip019.png)

#### II. „Cele două revoluții decuplate” și Legea Nodurilor Militare MApN ([HIP-018](ipoteze/HIP-018-cele-doua-revolutii-decuplate-16-21-vs-22-27dec.md) + [HIP-016](ipoteze/HIP-016-paradoxul-moldovei-frontiera-urss-si-nodurile-militare.md))
- Corelația liniară provincială între Faza 1 (`16–21 dec.`) și Faza 2 (`22–27 dec.`) este aproape nulă (`Pearson r = 0,126`, `R² = 1,6%`, `100%` surse non-SRI): **`34` de județe cu zero morți în F1 produc `58,2%` (`217/373`) din morții provinciali ai F2**.
- **Nodurile militare majore MApN (`18` județe)** concentrează **`93,0%` (`347/373`) din morții provinciei** (`p = 0,0001`; `88,1%` fără Sibiu & Brașov), în timp ce efectivele DSS județene explică sub `10%` (`R² = 9,8%`), iar arderea arhivelor pe `22 dec.` (`8` județe) nu se corelează cu luptele (`p = 0,57`).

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
- **Efectul de pârghie `N=40` vs. `N=41`:** includerea Capitalei umflă artificial `Pearson r` DSS (`0,313 → 0,974`), dar întărește toate testele pe ranguri (`Noduri 97,0%`, `Buletin p = 0,0004`, `URSS p = 0,0237`).

![Figura 8 — Anatomia Bucureștiului (480 morți): dispozitivul MApN, curba TVR și efectul de pârghie](figuri/fig9_anatomia_bucurestiului_480_hip020.png)

---

## Reproducerea independentă a calculelor, auditului și planșelor

```bash
# 1. Rulează toate testele statistice (20.000 permutări exacte + 5 teste de sensibilitate):
python3 scripturi/analyze_macro_hypotheses.py

# 2. Verifică automat toate cele 94 de ancore verbatim publice (86 interne + 8 externe, 0 erori):
python3 scripturi/audit_corpus.py

# 3. Regenerează toate cele 9 planșe editoriale la 300 DPI (necesită Pillow / PIL):
python3 scripturi/generate_macro_figures.py
```

---

## Structura repository-ului

| Director / Fișier | Conținut |
|---|---|
| `bucuresti.html` | Modul separat interactiv **Anatomia Bucureștiului (`480` morți)** — tabel interactiv `31` obiective MApN, curba TVR, `4` focare, audit `N=40 vs N=41` |
| `working-paper/` | *Working Paper v2.1* (PDF 16 pagini A4 + Markdown: 6 ipoteze + Modulul București, 9 planșe, Metodologie explicită, Anexe A–B) |
| `texte/` | Cele `38` de documente oficiale complete (`.txt`, ~7,77 MB — incl. OCR complet `13/13` vol. SRI, Senat `1994`, Parchet `2019`, `6` hotărâri CEDO, CSJ `1999`, Tismăneanu) + `README.md` cu linkurile directe ale celor `4` arhive externe |
| `figuri/` | Cele `9` planșe editoriale la 300 DPI (`PNG`, `CC BY 4.0`, incl. `fig9` Modul Special București) |
| `ipoteze/` | Cele `12` fișe detaliate (`HIP-003`, `005`, `007`, `010`–`013`, `016`–`020`) cu protocolul celor 5 filtre și `94` ancore verbatim publice (`0` erori) |
| `date/` | `dataset_42_judete_1989.csv`, `dataset_bucuresti_dispozitiv_1989.csv` (`31` obiective MApN), geometria `rou_adm1.geojson` și `ATRIBUIRE_SI_SURSE.md` |
| `scripturi/` | `analyze_macro_hypotheses.py`, `audit_corpus.py`, `generate_macro_figures.py` (`MIT`) |
| `extractii/` | Extracțiile atomice verbatim `EX-93`–`EX-100` (`PILOT-05`) |
