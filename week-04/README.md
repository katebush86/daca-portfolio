# Nädal 4: SQL agregeerimine -- UrbanStyle'i müügi koondandmed

## Minu roll
Grupitöös oli minu roll **A: Müügi koondandmed** -- vaatasin, kuidas müük ajas ja kategooriate kaupa muutunud on.

## Mida ma tegin
- Arvutasin müügi kuude, kvartalite ja aastate kaupa
- Võrdlesin iga kuu ja aasta müüki eelmisega ning arvutasin kasvu protsendi
- Tegin tabeli, kus on näha iga kategooria müük aastate lõikes
- Leidsin parima ja halvima müügiga kuu

## Peamised leiud
- 2024. aastal kasvas müük 19%
- 2025. aastal kukkus müük 200 000 euroni, mis on umbes 86% vähem kui aasta varem
- 2024. aastal kasvas müük kõigis kategooriates. Kõige rohkem müüdi meesteriideid (390 000 €), teisel kohal olid jalatsid (380 000 €)
- Parim kuu oli detsember 2024 (170 000 €), kehvim mai 2026 (77 €)

## Peamised õppetunnid
- `DATE_TRUNC` grupeerib kuupäevad kuu, kvartali või aasta kaupa
- `WHERE` filtreerib ridu enne grupeerimist, `HAVING` pärast seda
- `LAG()` abil saab võrrelda rida eelmisega ja arvutada kasvu
- `NULLIF` hoiab ära nulliga jagamise vea
- `SUM(...) FILTER (WHERE ...)` abil saab teha pivot-tabeli

## AI kasutamine
- AI aitas keerulisemaid päringuid kirjutada

## Failid
- `individual/week4_müügi_aggregation.sql` -- minu SQL päringud

## Meeskonna töö
- [Meeskonna koondraport (PDF)](https://github.com/kristinapiltjai/urbanstyle-Sales-Analytics/blob/main/week%204/Week%204%20grupit%C3%B6%C3%B6.pdf)