# Atribuire și surse ale datelor agregate (v3.2)

Fișierele CSV din acest director sunt date agregate construite de autorul studiului (CC BY 4.0) din sursele de mai jos. Regimul juridic al textelor-sursă este descris în `texte/README.md` și în `LICENSE`; unele surse (Raportul Comisiei Prezidențiale, trei traduceri CEDO, arhivele externe) nu sunt redistribuite, ci doar citate prin link. Corpusul analizat are `42` de surse și `1.200.138` de cuvinte în total: `33` de texte incluse (`714.376` de cuvinte) și `9` surse externe (`485.762` de cuvinte), cu adresele la sfârșitul acestui fișier. Cifrele din `dataset_42_judete_1989.csv` se pot verifica în următoarele surse:

1. **Victime post-22 decembrie 1989 pe județe (`853` morți, `2.157` răniți):**
   - Parchetul de pe lângă Înalta Curte de Casație și Justiție — Secția Parchetelor Militare, *Rechizitoriul din Dosarul nr. 11/P/2014* (aprilie 2019), pag. 91–92 (tabel nominal agregat pe județe; notă: Harghita și Covasna apar cumulat cu `2` morți / `8` răniți, alocați `1/1` în analiza de bază și testați `2/0` în testul de sensibilitate 5).
2. **Victime pre-22 decembrie 1989 pe județe (`153` agregat în Rechizitoriul 2019 vs. `162–163` în bilanțurile nominale):**
   - Senatul României, *Raportul Comisiei Senatoriale privind evenimentele din Decembrie 1989* (1994), Părțile III–VII și *Opiniile separate* (Timiș `75` [73 Timișoara + 2 Lugoj], București `48`, Cluj `26`, Mureș `6`, Sibiu `4`, Arad `3`, Caraș-Severin `1`).
3. **Efectivele teritoriale și centrale ale DSS la `22.12.1989` și pierderile cadrelor DSS:**
   - Serviciul Român de Informații, *Fondul Documentar 11408* (declasificat 22.12.2022, publicat pe site-ul oficial `sri.ro`), **Vol. 9**, pag. 3–5 (`11.404` cadre = `5.966` centrale + `5.438` teritoriale, excl. `UM 0544`; `16` decedați DSS, din care `7` USLA = `43,75%`, și `9` răniți).
4. **Harta distrugerilor de arhive DSS (`22 dec. 1989`), dezarmarea Galați, episoadele Prahova/Gorj/Tulcea/Reșița și blocajul TVR:**
   - Serviciul Român de Informații, *Fondul Documentar 11408* (`13/13` volume publice `sri.ro`), în special **Vol. 2** (Alba–Gorj, incl. Galați pag. 354–355 și Dolj ordinele `S/A/2/905`, `S/2751`, `S/184`), **Vol. 3** (Harghita–Vrancea, incl. Sălaj/Mineu), **Vol. 4** (Caraș-Severin/Reșița), **Vol. 5** (TVR/USLA/Direcția a II-a) și **Vol. 7** (Unitatea Specială „R” & notele județene Prahova, Gorj, Tulcea, Brăila, Galați, Brașov, Timiș).
5. **Decizia de tăiere a comunicațiilor guvernamentale (`23 dec.`), dislocările militare, alarmele radar/rachete și perechile-oglindă:**
   - Senatul României, *Raportul Comisiei Senatoriale* (1994), **Partea V** (Cluj), **Partea VI** (Sibiu) și **Partea VII** (Național — Arad `L118–L140`, Brăila `L155–L192`, Brașov `L300–L345`, Constanța/Medgidia/Eforie Sud `L676–L680`, Dolj/Craiova `L744–L748`, Reșița `L814–L817`, Turda `L843–L854`).
   - Curtea Europeană a Drepturilor Omului, *Asociația „21 Decembrie 1989” și alții c. României* (2011), § 48 ([HUDOC 001-123039](https://hudoc.echr.coe.int/eng?i=001-123039); traducerea CSM/IER nu este redistribuită) — muniția consumată în centrul Brașovului în noaptea de 22/23 dec. 1989: `270.000` (MApN) + `39.480` (gărzi patriotice și civili care obținuseră arme) + `1.079` („trupele de miliție din Securitate”, MI) = `310.559` cartușe; ponderea MI = `0,35%`. Decizia de neîncepere a urmăririi penale din 1994 rezumată în aceeași secțiune privește `39` de persoane ucise și `82` de răniți la Brașov în aceeași noapte.
6. **Geometria administrativă a celor 42 de județe (`date/rou_adm1.geojson`):**
   - Runfola D. et al. (2020), *geoBoundaries: A global database of political administrative boundaries* (William & Mary geoLab), Romania ADM1 simplified (`CC BY 4.0`).

## Adresele celor 9 surse externe

Motivele pentru care aceste surse nu sunt redistribuite sunt explicate în `texte/README.md`.

| ID | Adresă |
|---|---|
| `OFF-2006-comisia-tismaneanu-raport` | [Internet Archive](https://archive.org/details/ComisiaPrezidentialaPentruAnalizaDictaturiiComunisteDinRomania-Raport) |
| `DOS-2011-cedo-asociatia-21-decembrie` | [HUDOC 001-123039](https://hudoc.echr.coe.int/eng?i=001-123039) |
| `DOS-2009-cedo-agache-tg-secuiesc` | [HUDOC 001-123265](https://hudoc.echr.coe.int/eng?i=001-123265) |
| `DOS-2009-cedo-sandru-timisoara` | [HUDOC 001-123654](https://hudoc.echr.coe.int/eng?i=001-123654) |
| `PRM-1989-teleconferinta-17dec` | [blogul Marius Mioc](https://mariusmioc.wordpress.com/2010/01/26/ceausescu-17-decembrie-1989-intr-o-ora-trebuie-restabilita-complet-ordinea-la-timisoara-audio/) |
| `ARH-1989-cwihp-edossier5-romania` | [Wilson Center](https://www.wilsoncenter.org/sites/default/files/media/documents/publication/e-dossier5.pdf) |
| `ARH-1998-cwihp-bulletin10-end-cold-war` | [NSA / GWU](https://nsarchive.gwu.edu/sites/default/files/2026-08/when_did_the_cold_war_end-_cwihp_bulletin_10.pdf) |
| `ARH-1989-nsarchive-malta-summit` | [NSA / GWU](https://nsarchive2.gwu.edu/NSAEBB/NSAEBB298/index.htm) |
| `ARH-1989-uk-fcdo-british-eyes` | [gov.uk](https://www.gov.uk/government/organisations/foreign-commonwealth-development-office) |
