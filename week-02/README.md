# Nädal 2: SQL andmete puhastamine -- UrbanStyle'i kliendiandmed

## Minu roll
Grupitöös oli minu roll **B: Kliendiandmed** -- uurisin ja puhastasin `customers` tabelit.

## Mida ma tegin
- Tegin `customers` tabelist testkoopia, et algandmed jääksid puutumata
- Kontrollisin duplikaatseid e-maile, puuduvaid nimesid, linnanimede kirjapilti ja puuduvaid kontaktandmeid
- Boonusena ühtlustasin linnanimed ja e-mailid
- Kirjutasin kliendiandmete kohta lühikese raporti meeskonna koondraporti jaoks

## Peamised leiud
Tabelis oli 3150 rida.

| Kategooria                 | Leitud probleeme | Kirjeldus                                            |
| -------------------------- | ---------------- | ---------------------------------------------------- |
| Duplikaatsed e-mailid      | 128              | Sama e-mail mitmel kliendil                          |
| Puuduv eesnimi / perenimi  | 0 / 0            | Puuduv kliendi nimi                                  |
| Ebajärjekindlad linnanimed | 54               | 12 linna kohta 54 kirjapilti (nt tallinn vs Tallinn) |
| Puuduv telefon / e-mail    | 0 / 380          | Puuduvad kontaktandmed                               |
| **Kokku**                  | **562**          |                                                      |

## Peamised õppetunnid
- Enne `UPDATE` või `DELETE` käske tasub alati teha tabeli testkoopia
- `GROUP BY` koos `HAVING COUNT(*) > 1` leiab duplikaadid
- `COUNT(*) FILTER (WHERE ...)` abil saab ühe päringuga kokku lugeda mitut sorti puuduvaid andmeid
- Kui linnanimed pole ühtlustatud, loetakse sama linn mitmeks erinevaks

## Failid
- `individual/week2_customer_cleaning.sql` -- minu SQL päringud
- `individual/week2_customer_report.md` -- kliendiandmete raport

## Meeskonna töö
- [Meeskonna koondraport (PDF)](https://github.com/kristinapiltjai/urbanstyle-Sales-Analytics/blob/main/week%202/Week%202%20grupit%C3%B6%C3%B6.pdf)