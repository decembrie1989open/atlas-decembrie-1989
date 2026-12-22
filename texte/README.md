# Corpusul textelor-sursă (38 documente oficiale `.txt` + 4 arhive externe cu link direct)

Acest director cuprinde versiunile text curat (`.txt`, UTF-8, ~7,77 MB total) ale celor **38 de documente oficiale publice și hotărâri judecătorești** utilizate în *Working Paper v1.2*, permițând verificarea automată linie cu linie a tuturor citatelor ancorate (`python3 scripturi/audit_corpus.py`) și navigarea directă prin ancore GitHub (`#Lx-Ly`).

## Regim juridic și proveniență

1. **Cele 38 de fișiere `.txt` din acest director** reprezintă **acte oficiale ale statului român, rapoarte parlamentare și prezidențiale, acte ale Parchetului Militar, hotărâri judecătorești (CSJ și CEDO), documente declasificate de SRI (Fondul 11408, 22.12.2022) și transcrieri publice din Monitorul Oficial / Wikisource**.
   - Conform **Legii nr. 8/1996 privind dreptul de autor și drepturile conexe, art. 9 lit. b) și c)**, textele oficiale de natură politică, legislativă, administrativă, judiciară și traducerile oficiale ale acestora nu beneficiază de protecția legală a dreptului de autor.
   - Aceste fișiere **NU sunt revendicate sub licența CC BY 4.0 a studiului**; ele aparțin domeniului public / regimului documentelor oficiale și sunt incluse exclusiv în scop de transparență, audit științific și verificare reproductibilă.
   - Pentru cele **13/13 volume ale Fondului SRI 11408**, fișierele `.txt` reprezintă transcrierea OCR locală (`tesseract-ron`, `1,67 MB` total) a PDF-urilor scanate oficiale (`460 MB`) publicate pe `sri.ro` la 22 decembrie 2022. Pentru orice verificare vizuală de tabel sau grafie, consultați PDF-urile originale prin linkurile oficiale de mai jos.

2. **Cele 4 surse externe excluse de la redistribuire (doar link oficial direct):**
   Din respect strict față de eventualele drepturi editoriale și de traducere ale instituțiilor academice străine, următoarele 4 surse din corpusul de 42 (`31.968` cuvinte, `2,66%` din total) **nu sunt incluse ca text integral** în acest repository, ci sunt accesibile direct pe site-urile oficiale originale:
   - `ARH-1989-cwihp-edossier5-romania` — Woodrow Wilson Center (CWIHP e-Dossier No. 5): [e-dossier5.pdf](https://www.wilsoncenter.org/sites/default/files/media/documents/publication/e-dossier5.pdf)
   - `ARH-1998-cwihp-bulletin10-end-cold-war` — Woodrow Wilson Center / NSA (CWIHP Bulletin No. 10): [CWIHP Bulletin 10 PDF](https://nsarchive.gwu.edu/sites/default/files/2026-08/when_did_the_cold_war_end-_cwihp_bulletin_10.pdf)
   - `ARH-1989-nsarchive-malta-summit` — National Security Archive, George Washington University (NSAEBB298): [Malta Summit Briefing Book](https://nsarchive2.gwu.edu/NSAEBB/NSAEBB298/index.htm)
   - `ARH-1989-uk-fcdo-british-eyes` — UK Foreign, Commonwealth & Development Office (FCDO Historians): [gov.uk / FCDO Historians](https://www.gov.uk/government/organisations/foreign-commonwealth-development-office)

## Verificare reproductibilă a ancorelor verbatim

Din rădăcina repository-ului, rulați:

```bash
python3 scripturi/audit_corpus.py
```

Scriptul verifică determinist (fără dependențe externe, Python 3 standard) prezența tuturor celor 38 de surse oficiale `.txt` și corespondența cuvânt-cu-cuvânt (normalizată NFKD) a tuturor extracțiilor atomice din `extractii/PILOT-05-macro-ipoteze-extractii.md` și a tuturor citatelor ancorate din `ipoteze/HIP-016`–`HIP-019`.
