# Corpusul textelor-sursă (v3.2)

Corpusul analizat are **42 de surse (1.200.138 de cuvinte)**. În acest director sunt incluse **33 de fișiere `.txt` (714.376 de cuvinte)**; celelalte **9 surse (485.762 de cuvinte)** nu sunt redistribuite și se accesează prin linkul oficial.

Fișierele sunt text UTF-8 cu numerotare de linie stabilă: toate ancorele de tip `L123–L130` din `ipoteze/`, din working paper și de pe site se referă la aceste fișiere. Elementele de interfață ale paginilor web de origine (meniuri Wikisource, reclame și etichete Ziaristi Online) au fost înlocuite cu linii goale, astfel încât numerotarea să rămână neschimbată.

## Cele 33 de fișiere incluse, după regim juridic și proveniență

| Grup | Fișiere | Proveniență | Regim |
|---|---|---|---|
| Fondul SRI 11408 (13 volume) | `PRM-1989-sri-fond-11408-vol1` … `vol13` | PDF-uri scanate publicate pe `sri.ro` (22.12.2022); transcriere OCR proprie (`tesseract`, limba română, 150 DPI) | documente oficiale declasificate (Legea 8/1996, art. 9 lit. b). OCR-ul conține erori; tabelele și cifrele trebuie verificate în PDF. |
| Rechizitoriul Parchetului Militar | `OFF-2019-parchet-militar-rechizitoriu` | text public al rechizitoriului din aprilie 2019, dosar nr. 11/P/2014 | act oficial. Atenție: studiul folosește versiunea din aprilie 2019, nu reemiterea din 29.07.2022. |
| Sentința CSJ nr. 9/1999 | `DOS-1999-csj-sentinta9-timisoara` | arhiva digitală Marius Mioc, procesulcomunismului.com (URL în antet) | act judiciar oficial |
| Hotărâri CEDO (originale) | `DOS-2011-cedo-lapusan-cluj` (FR), `DOS-2016-cedo-ecaterina-mirea` (EN), `DOS-2016-cedo-elena-apostol` (EN) | HUDOC (ID și URL în antet) | texte oficiale ale Curții, reproduse cu indicarea sursei |
| Raportul Comisiei Senatoriale (1994), Părțile I–VIII și Opiniile separate | `OFF-1994-comisia-senatoriala-*` (9 fișiere) | **nu** o ediție oficială: republicare pe portalul Ziaristi Online a unei compilații intitulate „Schimbarea”, oferite de un ofițer de informații în rezervă (declarația de proveniență e păstrată în antetul fiecărui fișier). Partea a VIII-a se declară „preluată, în parte, … din raportul personal” al unui senator. | raport parlamentar; textul de lucru poate diferi de documentul oficial al Senatului. Citatele trebuie colaționate cu originalul înainte de orice utilizare. |
| Wikisource | `PRM-1989-cc-cfsn-22dec`, `PRM-1989-monitorul-oficial-nr1-22dec`, `PRM-1989-monitorul-oficial-nr2-25dec`, `PRM-1989-proces-targoviste-25dec`, `PRM-1989-wikisource-10-20dec` | ro.wikisource.org (URL în antet acolo unde există) | CC BY-SA 4.0, contribuitorii Wikisource. Transcrierea documentului de 20 dec. nu a fost încă colaționată cu o transcriere de arhivă. |
| Stenograma CPEx din 17 dec. 1989 | `PRM-1989-cpex-17dec` | republicare online a stenogramei (publicată în 1990) | document de partid/stat; tratat ca text de lucru |

## Cele 9 surse folosite în analiză, dar neincluse aici

| ID | Sursă | Motiv | Link |
|---|---|---|---|
| `OFF-2006-comisia-tismaneanu-raport` | Raportul final al Comisiei Prezidențiale pentru Analiza Dictaturii Comuniste din România (2006) | lucrare cu autori; drepturi neclarificate | [Internet Archive](https://archive.org/details/ComisiaPrezidentialaPentruAnalizaDictaturiiComunisteDinRomania-Raport) |
| `DOS-2011-cedo-asociatia-21-decembrie` | CEDO, *Asociația „21 Decembrie 1989” și alții c. României* (2011), traducere CSM/IER | traducerea poate fi republicată exclusiv prin HUDOC | [HUDOC 001-123039](https://hudoc.echr.coe.int/eng?i=001-123039) |
| `DOS-2009-cedo-agache-tg-secuiesc` | CEDO, *Agache și alții c. României* (2009), traducere CSM/IER | idem | [HUDOC 001-123265](https://hudoc.echr.coe.int/eng?i=001-123265) |
| `DOS-2009-cedo-sandru-timisoara` | CEDO, *Șandru și alții c. României* (2009), traducere CSM/IER | idem | [HUDOC 001-123654](https://hudoc.echr.coe.int/eng?i=001-123654) |
| `PRM-1989-teleconferinta-17dec` | Teleconferința din 17 dec. 1989, transcriere corectată după înregistrarea audio (M. Mioc) | transcriere cu autor | [blogul Marius Mioc](https://mariusmioc.wordpress.com/2010/01/26/ceausescu-17-decembrie-1989-intr-o-ora-trebuie-restabilita-complet-ordinea-la-timisoara-audio/) |
| `ARH-1989-cwihp-edossier5-romania` | CWIHP e-Dossier No. 5 | drepturi editoriale | [Wilson Center](https://www.wilsoncenter.org/sites/default/files/media/documents/publication/e-dossier5.pdf) |
| `ARH-1998-cwihp-bulletin10-end-cold-war` | CWIHP Bulletin No. 10 | drepturi editoriale | [NSA / GWU](https://nsarchive.gwu.edu/sites/default/files/2026-08/when_did_the_cold_war_end-_cwihp_bulletin_10.pdf) |
| `ARH-1989-nsarchive-malta-summit` | National Security Archive, Malta Summit (NSAEBB298) | drepturi editoriale | [NSA / GWU](https://nsarchive2.gwu.edu/NSAEBB/NSAEBB298/index.htm) |
| `ARH-1989-uk-fcdo-british-eyes` | FCDO Historians, documente britanice | drepturi Crown | [gov.uk](https://www.gov.uk/government/organisations/foreign-commonwealth-development-office) |

### Reproducerea completă cu surse externe

1. Creați directorul `texte_externe/` în rădăcina depozitului (este exclus din git).
2. Salvați fiecare sursă de mai sus ca text UTF-8 cu numele `ID.txt` (de exemplu `texte_externe/DOS-2009-cedo-agache-tg-secuiesc.txt`). Pentru CEDO, copiați textul hotărârii din HUDOC; pentru Raportul Tismăneanu, extrageți textul din PDF (`pdftotext -layout`).
3. Rulați scripturile; ele citesc automat `texte_externe/` dacă există.

Fără `texte_externe/`, auditul verifică ancorele din cele 33 de fișiere incluse și listează separat ancorele din sursele externe (verificabile manual prin link). Rezultatele numerice din Partea I care depind de surse externe (de exemplu comparațiile cu Raportul Tismăneanu) se reproduc integral doar cu copiile locale. Numerotarea liniilor dintr-o copie proprie poate diferi de cea folosită în studiu; ancorele pentru CEDO indică de aceea și paragraful (§).

## Verificare

```bash
python3 scripturi/audit_corpus.py
```

Scriptul confirmă că fiecare segment citat (cel puțin 12 caractere, după normalizare) se găsește în fereastra de linii indicată (±5 linii). Nu verifică interpretarea citatului, contextul omis sau erorile de OCR ale textului-sursă; aceste verificări rămân în sarcina cititorului.
