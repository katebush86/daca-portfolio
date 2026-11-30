# Nädal 8: Python ETL pipeline -- UrbanStyle'i nädalaraport

## Minu roll
Grupitöös oli minu roll **B: Data Processing** -- kirjutasin pipeline'i `transform.py` faili. Lisaks tegin rolli D `pipeline.py` esimese versiooni.

## Mida ma tegin
Grupitöös kirjutasin funktsioonid, mis:
- puhastavad andmed: eemaldavad duplikaadid ja kliendita read, parandavad kuupäevad ja täidavad puuduvad väärtused
- arvutavad iga nädala käibe, tellimuste arvu ja keskmise tellimuse
- arvutavad perioodi põhinäitajad
- ühendavad müügi- ja kliendiandmed

Lisaks tegin rolli D `pipeline.py` esimese versiooni, mis käivitab kõik moodulid järjest ning logib iga etapi ja vead. Selle ülesehitus, logimine ja veakäsitlus on tiimi lõplikus versioonis alles.

Funktsioonid testisin Supabase'i päris andmetega.

Individuaalses töös panin kokku lihtsa ETL pipeline'i põhja: andmete lugemine Supabase'ist, salvestamine CSV-faili ja logimine. Transform-osa jäi siin tühjaks, sest selle tegin grupitöös.

## Peamised leiud
- Meeskonna pipeline töötab algusest lõpuni: loeb andmed Supabase'ist, puhastab need, arvutab nädala näitajad ja teeb nädalaraporti HTML-failina
- Iga liige tegi ühe mooduli ja need said kokku panna üheks töötavaks tervikuks

## Peamised õppetunnid
- ETL on lihtsam, kui iga samm on eraldi failis
- Supabase annab korraga ainult 1000 rida, seega kõigi andmete saamiseks tuleb neid lugeda osade kaupa
- Logimine ja veakäsitlus aitavad kiiresti leida, kus midagi katki läks
- Lihtsad `assert` testid annavad kindluse, et funktsioon teeb seda, mida peab

## AI kasutamine
Individuaalses töös aitas Claude leida, miks Supabase'ist tuli tühi tulemus (puudus RLS lugemisõigus), ning selgitas ja aitas kirjutada filtreerimise, RFM-i ja pipeline'i etappe. Grupitöös kirjutas Claude minu `transform.py` funktsioonid ja `pipeline.py` esimese versiooni; mina kontrollisin neid meie päris veergude ja kursuse töövihiku reeglite järgi ning lasin koodi mitu korda lihtsamaks teha.

## Failid
- `individual/extract.py`, `transform.py`, `load.py`, `pipeline.py` -- minu ETL pipeline'i põhi

## Meeskonna töö
- [Meeskonna pipeline ja nädalaraport](https://github.com/kristinapiltjai/urbanstyle-Sales-Analytics/tree/main/week-8)