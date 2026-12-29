# Observații, corecturi și contribuții

Lucrarea este un *working paper*, publicat înainte de evaluarea de către alți cercetători. Cele mai utile observații sunt cele care pot schimba un rezultat: o cifră greșită, un citat inexact, un document omis, o contraprobă la o ipoteză.

*English summary at the end.*

## Cum semnalați o eroare

Deschideți un [tichet pe GitHub](https://github.com/decembrie1989open/atlas-decembrie-1989/issues) sau scrieți la decembrie1989.open@gmail.com. Nu este nevoie de cunoștințe de programare. Este util să indicați:

1. **locul**: capitolul și pagina din PDF, pagina site-ului, figura sau fișierul;
2. **ce scrie acum** și **ce credeți că ar trebui să scrie**;
3. **sursa**: documentul și pagina sau linia, cu un link, dacă există.

De exemplu (caz fictiv): „Capitolul 40, p. 200: totalul dat este 120; în documentul citat, la p. 12, apare 121.”

Pentru o ipoteză, spuneți ce anume ar trebui să o slăbească: un document, un caz care nu se potrivește sau o altă explicație a acelorași date.

## Datele personale

Tichetele sunt publice. **Nu scrieți în ele numele victimelor, ale rudelor, ale martorilor sau ale militarilor fără funcție publică** și nici amănunte care permit identificarea lor. Pentru asemenea situații folosiți adresa de e-mail.

Afirmațiile despre apartenența unei persoane la un serviciu secret trebuie însoțite de sursa lor.

Tot prin e-mail pot scrie titularii drepturilor asupra unui text sau asupra unei fotografii, dacă folosirea nu este permisă ori creditul este greșit.

## Ce se întâmplă cu o observație

- Afirmația se verifică în sursă, la locul indicat.
- O corectură se aplică tuturor cazurilor de același fel, indiferent dacă întărește sau slăbește o ipoteză.
- Corecturile afirmațiilor publicate se trec în Anexa D a lucrării.
- Verdictele ipotezelor le stabilește autorul studiului, pe baza probelor.

## Modificări propuse direct (*pull request*)

Pentru modificări mari, deschideți întâi un tichet, pentru ca propunerea să poată fi discutată înainte de a fi scrisă.

- **Textul se schimbă în lucrare**, în `working-paper/atlas-decembrie-1989-working-paper-v3.md`. Pe site, pasajele aflate între `<!-- lucrare: … -->` și `<!-- /lucrare -->` sunt copiate din lucrare cu `python3 -B scripturi/genereaza_site.py` și nu se editează direct.
- **Versiunea scurtă în engleză** se schimbă în `working-paper/atlas-december-1989-short-en.md`, iar pagina și PDF-ul se generează cu `python3 -B scripturi/genereaza_engleza.py --pdf`. Lucrarea în română este textul de referință.
- **Figurile explicative** (M1–M16, G1–G8, C1–C3) se schimbă în `scripturi/genereaza_figuri.py`.
- **Testele** se rulează înainte de trimitere:

  ```
  python3 -B teste/ruleaza.py --fara-externe --fara-lista-nume
  ```

  Cele două opțiuni omit verificările care cer fișiere nepublicate. Este nevoie de cel puțin Python 3.12 și de istoricul complet al repository-ului (`git clone`, fără `--depth`). Aceleași teste rulează automat pe GitHub.
- **PDF-ul** nu se modifică: este refăcut la publicarea fiecărei versiuni.
- Regulile complete ale studiului se află în [`CLAUDE.md`](CLAUDE.md).

## Licența contribuțiilor

Contribuțiile se publică sub licențele repository-ului: CC BY 4.0 pentru text, date și figuri, MIT pentru cod (vezi [`LICENSE`](LICENSE)). Trimițând o contribuție, confirmați că aveți dreptul să o publicați sub aceste licențe. Dacă doriți să fiți menționat în lucrare, spuneți cum; fără acordul dumneavoastră, numele nu este adăugat.

## English summary

Corrections, missing sources and counter-evidence are welcome, in Romanian or English. Please open an issue or write to decembrie1989.open@gmail.com, stating the location, the current text, the proposed correction and its source. Issues are public: do not name victims, relatives, witnesses or military personnel without a public role; use e-mail instead. Contributions are published under the repository licences: CC BY 4.0 for text, data and figures, MIT for code.
