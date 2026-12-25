# Decembrie 1989 în sursele oficiale: auditul documentelor și geografia violenței după 22 decembrie

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25481446.svg)](https://doi.org/10.5281/zenodo.25481446)

**Working Paper v3.2 (decembrie 2026) · Decembrie 1989 · Open Data**, proiect independent de analiză de text și date.

- **Lucrarea (PDF, 32 de pagini):** [working-paper/atlas-decembrie-1989-working-paper-v3.pdf](working-paper/atlas-decembrie-1989-working-paper-v3.pdf) · [versiunea Markdown](working-paper/atlas-decembrie-1989-working-paper-v3.md)
- **Site interactiv:** [decembrie1989open.github.io/atlas-decembrie-1989](https://decembrie1989open.github.io/atlas-decembrie-1989/)
- **DOI (toate versiunile):** [10.5281/zenodo.25481446](https://doi.org/10.5281/zenodo.25481446)
- **Contact:** `decembrie1989.open@gmail.com`

Lucrarea are două părți cu statut diferit. Prima verifică documentele oficiale despre Decembrie 1989. A doua explorează, pe date județene, violența de după 22 decembrie. Autorul nu este istoric, iar lucrarea nu a trecut prin evaluare colegială.

Studiul nu stabilește vinovății și nu exclude existența unor trăgători organizați. Rechizitoriul din 2019 este un act de acuzare, nu o hotărâre judecătorească. Nu există o hotărâre pe fond, iar toate persoanele acuzate beneficiază de prezumția de nevinovăție.

## Corpusul

| | Surse | Cuvinte |
|---|---:|---:|
| Texte incluse în [`texte/`](texte/) | 33 | 714.376 |
| Surse externe, indicate prin link | 9 | 485.762 |
| **Total analizat** | **42** | **1.200.138** |

`74,2%` dintre cuvinte provin din afara Fondului SRI 11408. Fișele din `ipoteze/` conțin `160` de ancore către surse: `152` sunt verificate automat, iar `8` trimit la arhive externe. Verificarea arată numai că textul citat există, nu că este interpretat corect.

## Partea I — Auditul surselor

### Rapoartele oficiale nu sunt martori independenți ([HIP-027](ipoteze/HIP-027-arborele-copierii-ascunse-text-reuse.md))

Raportul Senatului (1994) și rechizitoriul din 2019 au în comun `2.451` de cuvinte în `104` pasaje identice și aceeași ordine neobișnuită a orașelor. Acordul lor trebuie tratat ca o singură mărturie.

![Figura 1 — Textele comune dintre SRI, Senat și Parchet și poziția separată a Raportului Tismăneanu (HIP-027)](figuri/fig10_arbore_copiere_hip027.png)

### Erori de calcul și anchete blocate ([HIP-011](ipoteze/HIP-011-audit-statistic-si-saltul-victimelor.md), [HIP-013](ipoteze/HIP-013-audit-cedo-blocaj-judiciar-si-brasov.md))

Mai multe totaluri din documentele oficiale nu se potrivesc cu propriile componente; în rechizitoriu, `890 + 2.157 = 3.047`, nu `2.988` de răniți. Șase hotărâri CEDO descriu anchete închise în anii 1990 și reluate ulterior.

![Figura 2 — Bilanțurile oficiale, erorile de adunare și soluțiile de neurmărire penală (HIP-011 + HIP-013)](figuri/fig7_audit_matematic_si_cedo_v2.png)

### Cuvântul „terorist” în 20 decembrie 1989 ([HIP-003](ipoteze/HIP-003-teroristi-si-inversiunea-20dec.md))

Textul publicat al teleconferinței din 20 decembrie nu conține cuvântul „terorist”, deși rechizitoriul afirmă contrariul. Alte documente îl atestă în aparatul militar cu câteva zile mai devreme. Rezultatul rămâne sub rezerva colaționării cu stenograma sau înregistrarea originală.

![Figura 3 — Vocabularul teleconferinței și al cuvântării televizate din 20 decembrie și atestările anterioare ale termenului „terorist” (HIP-003)](figuri/fig8_audit_nlp_terorist_20dec_v2.png)

### Pe cine numesc rapoartele ([HIP-022](ipoteze/HIP-022-asimetria-memoriei-judiciare-si-sri-vol8.md))

Ponderea celor trei inculpați în mențiunile actorilor-cheie crește de la `11,9%` în Raportul Senatului la `50,7%` în rechizitoriu. Explicația cea mai simplă este procedurală: numai persoanele în viață pot fi trimise în judecată.

![Figura 4 — Mențiunile actorilor-cheie în Raportul Senatului, în rechizitoriu și în Raportul Tismăneanu (HIP-022)](figuri/fig11_selectie_biologica_hip022.png)

## Partea a II-a — Violența după 22 decembrie (analiză exploratorie)

### Orașe vecine, bilanțuri diferite ([HIP-019](ipoteze/HIP-019-anatomia-pacii-perechi-oglinda-4-comutatoare.md))

Trei perechi de orașe sugerează patru condiții locale care merită verificate. Perechile au fost alese după ce rezultatul era cunoscut, deci ilustrează o ipoteză. Distribuirea de arme către civili este asociată cu mai multe victime la nivelul provinciei (`p_rank = 0,0016`), dar nu și între județele cu garnizoane majore (`p_rank = 0,083`).

![Figura 5 — Trei perechi de orașe și cele patru condiții locale C1–C4 (HIP-019)](figuri/fig4_anatomia_pacii_perechi_oglinda_hip019.png)

### Garnizoanele și cele două faze ale violenței ([HIP-018](ipoteze/HIP-018-cele-doua-revolutii-decuplate-16-21-vs-22-27dec.md), [HIP-016](ipoteze/HIP-016-paradoxul-moldovei-frontiera-urss-si-nodurile-militare.md))

`93,0%` dintre morții din provincie de după 22 decembrie se află în cele `18` județe cu garnizoane majore. Asocierea rezistă corecției Holm–Bonferroni (`p = 0,0007`). Între cele două faze se decuplează amploarea (`r = 0,126`), în timp ce ordinea județelor rămâne moderat corelată (`ρ = 0,467`). Efectivele DSS folosite cuprind numai ofițeri teritoriali.

![Figura 6A — Morții din Faza 1 și din Faza 2 în cele 40 de județe din provincie (HIP-018)](figuri/fig3_doua_revolutii_decuplate_hip018.png)

![Figura 6B — Morții de după 22 decembrie pe județe și testul efectivelor județene ale Securității (HIP-016)](figuri/fig1_harta_romania_hip016.png)

### Comunicații tăiate și ținte false ([HIP-017](ipoteze/HIP-017-orbirea-comunicationala-23dec-si-motorul-bistratificat.md), [HIP-007](ipoteze/HIP-007-diversiunea-radioelectronica-si-comunicatiile.md))

În 23 decembrie au fost întrerupte legăturile telefonice speciale dintre București și mai multe județe. Raportul Senatului consemnează și fenomene radar pe care simulatorul indicat de rechizitoriu nu le explică evident. Dovezile sunt documentare; nu există un test statistic.

![Figura 7 — Modelul propus: comunicații întrerupte, alarme și incidente locale (HIP-017 + HIP-007)](figuri/fig2_graf_motor_bistratificat_hip017.png)

### București și Ilfov ([HIP-020](ipoteze/HIP-020-anatomia-bucurestiului-480-morti.md))

Cele `480` de decese reprezintă `56,3%` din total. O mare parte a victimelor documentate provine din incidente între unități care nu se recunoșteau, dar unele elemente nu se încadrează în această explicație.

![Figura 8 — București și Ilfov: dispunerea trupelor, incidentele majore și răniții de la Televiziune (HIP-020)](figuri/fig9_anatomia_bucurestiului_480_hip020.png)

### Muniția consumată ([HIP-029](ipoteze/HIP-029-semnatura-balistica-12-6-milioane-cartuse-si-zero-teroristi.md))

Rechizitoriul estimează circa `12.600.000` de cartușe, adică `14.771` pentru fiecare dintre cei `853` de morți. Raportul este orientativ și nu poate demonstra singur că nu au existat atacatori.

![Figura 9 — Muniția raportată la numărul morților, pe locuri documentate (HIP-029)](figuri/fig13_semnatura_balistica_hip029.png)

### Ce știa conducerea despre criza energetică ([HIP-023](ipoteze/HIP-023-dubla-contabilitate-colaps-energetic-alimentar-vol9-11.md))

O notă a Securității economice afirmă că cifrele afișate pe terminalele din cabinetele Guvernului erau modificate. Este un document unic, fără serii comparabile din anii anteriori.

![Figura 10 — Producția reală și cea raportată de energie, 4 decembrie 1989; în dreapta, controalele din Anexa A (HIP-023 + HIP-024)](figuri/fig14_orbire_cibernetica_hip023.png)

## Metodologie

Testele folosesc `20.000` de permutări (`seed = 42`) și corecția Holm–Bonferroni pentru cele șapte teste principale. Ipotezele au fost formulate după explorarea acelorași date. Lucrarea a fost realizată cu ajutorul unor modele mari de limbaj; rolul lor este descris în capitolul 14 și pe [pagina de metodologie](https://decembrie1989open.github.io/atlas-decembrie-1989/metodologie.html#ai).

![Figura 11 — Etapele de lucru: corpus, formularea ipotezelor, verificarea citatelor, statistică și evaluare](figuri/fig5_metodologie_pipeline.png)

## Anexe

- **Anexa A — Distrugerea arhivelor și notele de contraspionaj** ([HIP-024](ipoteze/HIP-024-revolta-invizibila-ardere-arhive-contraspionaj-vol10-12-13.md)): rezultat neconcludent (`p_rank = 0,5672`).
- **Anexa B — Cronologia primelor focuri** ([HIP-028](ipoteze/HIP-028-asincronia-declansarii-focului-si-comutatorul-intunericului.md)): descriptivă; `12` dintre cele `13` orașe datate au primul foc după apus.
- **Anexa C — Pista sovietică** ([HIP-012](ipoteze/HIP-012-mitul-malta-panama-doctrina-brejnev.md), [HIP-010](ipoteze/HIP-010-interventia-sovietica-si-contradictia-t0.md), [HIP-005](ipoteze/HIP-005-anatomia-cifrelor-turisti-sovietici.md)): sursele consultate nu conțin dovada unei operațiuni conduse de la Kremlin și nu exclud activități obișnuite de informații.
- **Anexele D, E și F** — abrevierile, lista celor 42 de surse și erata față de v3.1, disponibile și pe [site](https://decembrie1989open.github.io/atlas-decembrie-1989/anexe.html).

![Figura 12 — Ora primului foc terestru în orașele cu debut documentat (HIP-028)](figuri/fig12_asincronie_intuneric_hip028.png)

![Figura 13 — Pista sovietică: patru verificări în documente (HIP-012 + HIP-010 + HIP-005)](figuri/fig6_audit_pista_sovietica_v2.png)

## Reproducerea calculelor

```bash
# Testele pe județe, analiza dintre garnizoane, corecția Holm–Bonferroni și testele de sensibilitate
python3 scripturi/analyze_macro_hypotheses.py

# Textele comune, numărătorile de cuvinte, adunările, muniția și energia
python3 scripturi/analyze_pillar2_pillar3.py

# Existența fiecărui citat în fișierul-sursă
python3 scripturi/audit_corpus.py

# Planșele (necesită Pillow)
python3 scripturi/generate_macro_figures.py
python3 scripturi/generate_pillar3_figures.py
```

Rezultatele care folosesc surse externe cer descărcarea lor locală în `texte_externe/`. Fără ele, auditul verifică numai ancorele din textele incluse. Pașii sunt descriși în [`texte/README.md`](texte/README.md).

## Structura repository-ului

| Director / fișier | Conținut |
|---|---|
| `index.html` | Acasă: sinteza și cuprinsul |
| `pilon2.html` | Partea I: auditul surselor (capitolele 3–6) |
| `pilon1.html` | Partea a II-a: orașe vecine, garnizoane, comunicații (capitolele 7–9) |
| `bucuresti.html` | Partea a II-a: București și Ilfov (capitolul 10) |
| `pilon3.html` | Muniție, energie (capitolele 11–12) și Anexele A–C |
| `metodologie.html` | Metodologia și tabelul interactiv al celor 42 de unități teritoriale |
| `anexe.html` | Abrevieri, surse, bibliografie și erată (Anexele D–F) |
| `assets/` | Stilurile și scripturile comune ale site-ului |
| `working-paper/` | Lucrarea v3.2, în Markdown și PDF |
| `texte/` | Cele 33 de texte incluse și descrierea regimului lor juridic |
| `figuri/` | Cele 14 planșe (PNG, 300 DPI) |
| `ipoteze/` | Cele 18 fișe de ipoteze, cu ancorele către surse |
| `date/` | Datele pe județe și pe obiectivele din București, geometria hărții, atribuirea surselor |
| `scripturi/` | Scripturile de analiză, audit și generare a planșelor |
| `extractii/` | Extrase verbatim din surse |

Numele fișierelor `pilon1.html`–`pilon3.html` au fost păstrate din versiunile anterioare, pentru ca linkurile existente să rămână valabile.

## Licență

- **Text, date și planșe:** CC BY 4.0.
- **Cod:** MIT.
- **Textele-sursă din `texte/`** nu sunt acoperite de aceste licențe. Regimul fiecăruia este descris în [`texte/README.md`](texte/README.md) și în [`LICENSE`](LICENSE).
