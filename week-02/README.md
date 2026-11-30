# Nädal 2: SQL andmete puhastamine -- UrbanStyle'i kliendiandmed

## Minu roll
Meeskonnatöös vastutasin **rolli B: Kliendiandmed** eest -- uurisin ja puhastasin `customers` tabelit.

## Mida ma tegin
- Lõin `customers` tabelist testkoopia (`customers_test`), et muudatused ei mõjutaks algandmeid
- Kontrollisin andmekvaliteeti: duplikaadid, puuduvad nimed, linnanimede kujud ja puuduvad kontaktandmed
- Ühtlustasin linnanimed (`INITCAP` + `TRIM`) ja e-mailid väiketähtedeks (`LOWER` + `TRIM`)
- Asendasin puuduvad eesnimed väärtusega "Tundmatu" ja proovisin telefoninumbrite standardiseerimist (`CASE WHEN`)
- Koostasin kliendiandmete puhastamisraporti meeskonna koondraporti jaoks

## Tulemused
Tabelis oli 3150 rida.

| Kategooria                 | Leitud probleeme | Kirjeldus                                          |
| -------------------------- | ---------------- | -------------------------------------------------- |
| Duplikaatsed e-mailid      | 128              | Sama e-mail mitmel kliendil                        |
| NULL eesnimi / perenimi    | 0 / 0            | Puuduv kliendi nimi                                |
| Ebajärjekindlad linnanimed | 54               | 12 linna kohta 54 nimekuju (nt tallinn vs Tallinn) |
| NULL telefon / e-mail      | 0 / 380          | Puuduvad kontaktandmed                             |
| **KOKKU probleeme**        | **562**          |                                                    |

## Peamised õppetunnid
- Enne `UPDATE` või `DELETE` käske tasub alati teha testkoopia (`CREATE TABLE ... AS SELECT`)
- `GROUP BY` + `HAVING COUNT(*) > 1` aitab leida duplikaate
- `COUNT(*) FILTER (WHERE ...)` võimaldab ühe päringuga lugeda mitut puuduvate andmete tüüpi
- Tekstiväärtused (linnad, e-mailid) vajavad ühtlustamist, muidu sama linn loetakse mitmeks erinevaks

## Failid
- `individual/week2_customer_cleaning.sql` -- minu SQL päringud (analüüs + puhastus)
- `individual/week2_customer_report.md` -- kliendiandmete puhastamisraport

## Meeskonna töö
- [Vaata meeskonna koondraportit (PDF)](https://github.com/kristinapiltjai/urbanstyle-Sales-Analytics/blob/main/week%202/Week%202%20grupit%C3%B6%C3%B6.pdf)