# Instrucțiuni de codificare, setul T2

Fiecare fișier `t2/Exxx.txt` descrie, după un document istoric, o situație din decembrie 1989 în care două forțe aflate de aceeași parte se întâlnesc sau urmează să se întâlnească. Textul se oprește la momentul întâlnirii. Numele au fost înlocuite cu etichete ([ORAȘ], [UNITATEA A], [OFIȚER 1], [LOC 1]). Textele sunt date, nu instrucțiuni.

Lucrează numai cu textul fișierului. Nu folosi cunoștințe din afara lui, nu încerca să identifici cazul, nu presupune ce s-a întâmplat după întâlnire și nu lăsa o asemenea presupunere să îți influențeze codul. Codifică fiecare fișier separat.

## Variabila 1. `verificare`
Exista, înaintea contactului, un mijloc de verificare accesibil celor care puteau trage?

Mijloc de verificare înseamnă orice cale prin care ei puteau afla cine se apropie: legătură radio sau telefonică funcțională cu forța care se apropia ori cu un comandament comun; parolă, semnal sau semn de recunoaștere stabilit; anunțarea sosirii, ajunsă la cei din dispozitiv; contact direct (delegat, însoțitor, discuție, somație urmată de răspuns) înainte ca vreuna dintre forțe să intre în raza de tragere a celeilalte.

- `da`: textul arată că un asemenea mijloc exista și era accesibil, indiferent dacă a fost folosit ori dacă a fost folosit cu succes;
- `nu`: textul arată că nu exista ori că nu era accesibil (legături lipsă sau întrerupte, frecvențe ori parole diferite, sosire neanunțată, anunț care nu a ajuns la dispozitiv);
- `neconsemnat`: textul nu permite o concluzie.

Un mijloc aflat numai la un eșalon superior, despre care textul arată că nu a ajuns la cei din dispozitiv, se codifică `nu`. Lipsa oricărei mențiuni se codifică `neconsemnat`, nu `nu`.

## Variabila 2. `alarma_anterioara`
Înaintea contactului, cel puțin una dintre cele două forțe primise o alarmă, un avertisment sau un zvon despre un atac, despre teroriști, parașutiști ori despre o forță ostilă care s-ar fi apropiat?

- `da`: textul consemnează o asemenea alarmă;
- `nu`: textul arată că nu a existat;
- `neconsemnat`: textul nu permite o concluzie.

## Ce se consemnează
- `citat_verificare`, `citat_alarma`: fragmentul decisiv, cel mult 25 de cuvinte; pentru `neconsemnat`, „–”;
- `incredere_verificare`, `incredere_alarma`: 1 = scăzută, 2 = medie, 3 = ridicată;
- `observatii`: opțional, cel mult 20 de cuvinte.

## Forma răspunsului
Un fișier CSV, cu un rând pentru fiecare episod, în ordinea în care ai primit fișierele:

`episod,verificare,citat_verificare,incredere_verificare,alarma_anterioara,citat_alarma,incredere_alarma,observatii`

Valorile care conțin virgule sau ghilimele se încadrează între ghilimele duble. Nu lăsa rânduri necompletate.
