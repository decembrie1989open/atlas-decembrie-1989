# Atlasul cantitativ al violenței și al păcii din Decembrie 1989 (*Working Paper v1.2*)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25481446.svg)](https://doi.org/10.5281/zenodo.25481446)

> **Inițiativa de Cercetare Deschisă „Decembrie 1989”** — proiect independent, non-partizan, open-data și open-code.  
> **🏛️ DOI permanent (Zenodo / CERN — ultima versiune `v1.2`):** [https://doi.org/10.5281/zenodo.25481446](https://doi.org/10.5281/zenodo.25481446)  
> **🌐 Pagina web interactivă a studiului (cu hărți zoom + tabel filtrabil pe 42 de județe):** [decembrie1989open.github.io/atlas-decembrie-1989](https://decembrie1989open.github.io/atlas-decembrie-1989/)  
> **📄 Descarcă studiul complet ilustrat (PDF, 12 pagini A4 — incl. Metodologie explicită LLM + Figura 5, Statistică, Filtrul 5, Abrevieri & Lista completă a celor 42 surse):** [working-paper/articol-4-macro-ipoteze-decembrie-1989.pdf](working-paper/articol-4-macro-ipoteze-decembrie-1989.pdf)  
> **📊 Setul complet de date (42 județe, CSV):** [date/dataset_42_judete_1989.csv](date/dataset_42_judete_1989.csv)  
> **✉️ Contact presă & cercetători:** `decembrie1989.open@gmail.com`  
> **⚖️ Licență:** `CC BY 4.0` (text, date, figuri) & `MIT` (cod Python) — liber pentru presă, cercetători și educație cu citarea sursei.

---

## Despre acest studiu (și ce NU pretinde el)

Acest *Working Paper v1.2* testează cantitativ și comparativ **patru macro-ipoteze testabile (infirmabile prin date)** privind cele **853 de decese** și **2.157 de răniri** produse *după* fuga lui Nicolae Ceaușescu (`22–27 decembrie 1989`), pe baza unui corpus public auditat de **`1.203.350` cuvinte (`42` surse oficiale, judiciare, parlamentare și externe — `74,2%` non-SRI)**, care include toate cele **`13/13` volume declasificate ale Fondului SRI 11408**, Raportul Comisiei Senatoriale (`1994`), Rechizitoriul Parchetului Militar (`2019`) și `6` hotărâri CEDO (`139` ancore verbatim verificate automat, `0` erori).

> **Notă de onestitate metodologică & transparență AI:**
> - **Asistență AI și verificare deterministă:** Analiza exploratorie pe corpusul de `1,2 milioane de cuvinte`, extragerea corelațiilor și redactarea au fost realizate cu **asistența modelelor mari de limbaj (AI/LLM)**, sub coordonarea și verificarea critică umană. Pentru a preveni halucinațiile, **nicio cifră și niciun citat nu provine din memoria modelului**: toate cele `139` de ancore verbatim sunt verificate programatic linie cu linie, calculele statistice rulează determinist în Python (`scripturi/analyze_macro_hypotheses.py`), iar tabelele scanate cheie (`SRI Vol. 9`) au fost verificate vizual direct pe imaginile de arhivă.
> - Studiul **nu absolvă fosta Securitate**: documentează arderea la ordin a arhivelor DSS în cel puțin `8` județe pe `22 dec.` (inclusiv dosarul László Tőkés de la Mineu), semnalează explicit biasul instituțional al notelor SRI din `1991–1992` și reține onest existența unor atacuri reale cu foc neidentificat (`Turda`, `Reșița`, `Arad`).
> - Studiul **nu este un verdict definitiv**, ci o invitație deschisă la verificare, dezbatere critică și testare cu contraprobe: fiecare ipoteză are criterii explicite prin care poate fi infirmată, iar toate calculele (`20.000` permutări exacte + `5` teste de sensibilitate) pot fi reproduse local în câteva secunde.

---

## Rezultatele-cheie pe scurt

### I. „Anatomia păcii”: Perechi-Oglindă și Legea celor 4 Comutatoare Binare ([HIP-019](ipoteze/HIP-019-anatomia-pacii-perechi-oglinda-4-comutatoare.md))
- Comparația pe perechi vecine la `20–60 km` (**`Brăila 35` vs. `Galați 2`**, **`Brașov 68` vs. `Prahova 0`**, **`Turda 12–13` vs. `Cluj-Napoca 0`**) izolează **4 comutatoare binare locale**: (`C1`) comandă militară unică, (`C2`) zero arme date civililor pe buletin, (`C3`) contabilitate fizică transparentă a cadrelor DSS din `22 dec.` dimineața și (`C4`) verificare orizontală și disciplină de foc.
- Cele **`5` zone cu înarmare civilă pe buletin** (`București+Ilfov`, `Brașov`, `Brăila`, `Arad`, `Turda/Cluj`) concentrează **`72,0%` (`614/853`) din toți morții post-22 dec. ai României** (`p_rank = 0,0016` în provincie).

![Figura 1 — Anatomia păcii și cele 4 comutatoare binare (HIP-019)](figuri/fig4_anatomia_pacii_perechi_oglinda_hip019.png)

---

### II. „Cele două revoluții decuplate”: `16–21 dec.` vs. `22–27 dec.` ([HIP-018](ipoteze/HIP-018-cele-doua-revolutii-decuplate-16-21-vs-22-27dec.md))
- Corelația liniară provincială între morții Fazei 1 (`16–21 dec.`) și cei ai Fazei 2 (`22–27 dec.`) este aproape zero (**`Pearson r = 0,126`, `R² = 1,6%`**), derivată **`100%` din surse non-SRI** (`Comisia Senatorială 1994` × `Parchet Militar 2019`).
- **`34` de județe cu ZERO morți până la fuga lui Ceaușescu** au produs **`58,2%` (`217/373`) din toți morții provinciali de după `22 dec.`** (`Brașov 0→68`, `Brăila 0→35`, `Buzău 0→26`, `Dolj 0→22`, `Constanța 0→18`), în timp ce marile epicentre ale revoltei s-au stins brusc (`Timiș -74,7%`, `Cluj-Napoca -100%`) printr-un efect de *„vaccinare organizațională”* (excepția: `Sibiu 4→86`).

![Figura 2 — Cele două revoluții decuplate (HIP-018)](figuri/fig3_doua_revolutii_decuplate_hip018.png)

---

### III. Orbirea comunicațională din `23 decembrie` și Motorul Bistratificat ([HIP-017](ipoteze/HIP-017-orbirea-comunicationala-23dec-si-motorul-bistratificat.md))
- Pe **`23 decembrie 1989`**, la propunerea gen. DSS Stelian Pintilie aprobată de gen. Ștefan Gușă și dublată de ordinul gen. Victor Stănculescu către col. ing. Victor Danci (Unitatea Specială „R”), au fost **tăiate pentru mai multe zile legăturile telefonice guvernamentale `„S”`, `„T.O.”` și `MI` între București și județele afectate** (`OFF-1994 Partea VII, L134`; coroborat `T1` în `SRI Vol. 4 & Vol. 7`).
- În această stare de orbire comunicațională, **Stratul 1 amplificator** (`TVR`, `34+` alarme radar false — inclusiv `28` rachete AA trase la Craiova pe ținte dovedite simulate prin `15` ieșiri/avion, `6` KUB Medgidia — și dislocări militare orbe) a fost detonat local de un **Strat 2 rezidual** de atacuri punctuale neidentificate (`Turda`, `Reșița`, `Arad`).

![Figura 3 — Graf cauzal al orbirii comunicaționale din 23 dec. (HIP-017)](figuri/fig2_graf_motor_bistratificat_hip017.png)

---

### IV. Legea Nodurilor Militare, efectivele DSS și testul frontierei URSS ([HIP-016](ipoteze/HIP-016-paradoxul-moldovei-frontiera-urss-si-nodurile-militare.md))
- **Nodurile militare majore MApN (`18` județe provinciale)** concentrează **`93,0%` (`347/373`) din morții provinciei** (`p = 0,0001`), rezultat stabil și după excluderea simultană a Sibiului și Brașovului (`88,1%`, `p < 0,0001`) sau recodificarea Galați/Alba/Tulcea/Suceava (`96,5%`, `p = 0,0001`).
- **Dimensiunea Securității județene (`Vol. 9, pag. 4`) explică sub `10%` din variație (`r = 0,313`, `R² = 9,8%`):** `6` județe cu aparate DSS masive (`976` cadre) au avut `3` morți, față de `215` morți în `4` noduri militare cu efective DSS pe jumătate (`518` cadre = `135×` mai mult!). Arderea arhivelor pe `22 dec.` (`8` județe) nu se corelează cu luptele (`p = 0,5672`).
- **Frontiera cu URSS (`7` județe, `811` cadre DSS)** are doar **`3` morți (`0,35%` din România)** — de **`30×` mai puțin** ca medie decât interiorul țării (`p_rank = 0,0285`). Întreaga **Moldovă** (`8` județe, `934` cadre DSS, `~20%` din populație) are doar **`6` morți (`0,70%`)** — de **`21,3×` mai puțin per 100 cadre DSS** decât Transilvania (`0,64` vs. `13,63`).

![Figura 4 — Harta celor 42 de județe (HIP-016)](figuri/fig1_harta_romania_hip016.png)

---

## Reproducerea independentă a tuturor calculelor și figurilor

Nu este necesară nicio dependență complexă pentru calculele statistice (doar Python 3 standard):

```bash
# 1. Rulează toate testele statistice (20.000 permutări exacte + 5 teste de sensibilitate):
python3 scripturi/analyze_macro_hypotheses.py

# 2. Verifică automat toate ancorele verbatim din PILOT-05 și HIP-016..HIP-019 pe cele 38 surse .txt:
python3 scripturi/audit_corpus.py

# 3. Regenerează setul de date CSV pe 42 de județe:
python3 scripturi/analyze_macro_hypotheses.py --export-csv date/dataset_42_judete_1989.csv

# 4. Regenerează toate cele 5 figuri la 300 DPI (necesită Pillow / PIL + fonturi DejaVu):
python3 scripturi/generate_macro_figures.py
```

---

## Structura repository-ului

| Director / Fișier | Conținut |
|---|---|
| `working-paper/` | Articolul complet *Working Paper v1.2* (PDF ilustrat 12 pagini A4 — incl. Secț. 7 Metodologie explicită + Figura 5, Anexa A Abrevieri, Anexa B cele 42 surse) |
| `texte/` | **Cele 38 de documente oficiale complete (`.txt`, ~7,77 MB — incl. OCR complet 13/13 vol. SRI, Senat 1994, Parchet 2019, 6 hotărâri CEDO, Tismăneanu)** + `README.md` cu linkurile directe ale celor 4 arhive externe |
| `figuri/` | Cele 5 figuri originale la 300 DPI (`PNG`), libere pentru preluare `CC BY 4.0` |
| `date/` | `dataset_42_judete_1989.csv`, geometria oficială `rou_adm1.geojson` și `ATRIBUIRE_SI_SURSE.md` |
| `scripturi/` | Scripturile Python 100% reproductibile (`analyze_macro_hypotheses.py`, `audit_corpus.py`, `generate_macro_figures.py`) |
| `ipoteze/` | Fișele detaliate `HIP-016`–`HIP-019` cu protocolul celor 5 filtre, ancore verbatim și criterii de infirmare |
| `extractii/` | Extracțiile atomice verbatim `EX-93`–`EX-100` (`PILOT-05`) cu referințe exacte la numere de linie |

---

## Cum poți contribui, testa sau infirma ipotezele (`v1.3`)

Acesta este un *Working Paper* viu. Deschide un **Issue** sau un **Pull Request** dacă:
- identifici o contraprobă de arhivă (de ex. jurnale MApN `T0`, dosare de la Procuraturile Militare Buzău/Dolj/Constanța/Bacău/Iași care infirmă matricea `C1–C4`);
- ai date complete de efective MApN pe garnizoane (`dec. 1989`) pentru a extinde regresia multivariată;
- semnalezi o lucrare academică ce a publicat anterior oricare dintre aceste corelații (pentru calibrarea Filtrului 5 în edițiile viitoare).
