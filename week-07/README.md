# Nädal 7: Python ja pandas -- UrbanStyle'i klientide RFM-analüüs

## Minu roll
Grupitöös oli minu roll **D: Visualization** -- tegin RFM-analüüsi tulemustest Plotly graafikud.

## Mida ma tegin
Individuaalses töös harjutasin näidisandmetel:
- pandas'i põhitõdesid ja seda, kuidas SQL-i päringud pandas'is välja näevad
- Plotly graafikuid (tulp-, joon-, hajuvus- ja sektordiagramm) ning nende salvestamist HTML- ja PNG-failina
- lihtsustatud RFM-analüüsi, kus arvutasin igale kliendile skoori ja segmendi

Grupitöös tegin päris andmetel kolm graafikut: kliendid segmentide kaupa, viimane ost vs kogukulutus ja top 10 VIP klienti. Kirjutasin ka lühikese kokkuvõtte ja soovitused.

## Peamised leiud
- 455 VIP klienti ehk alla viiendiku klientidest toovad 42,8% kogu käibest
- 529 klienti on „At Risk” ehk nad pole ostnud keskmiselt juba 310 päeva
- Kõige suurem segment on „Potential” (759 klienti), kellest võiks saada püsikliendid

Soovitasime VIP-klientidele eraldi hoidmisprogrammi, At Risk klientidele tagasivõitmise kampaaniat ja Potential klientidele pakkumisi, et nad ostaksid uuesti.

## Peamised õppetunnid
- Paljudel SQL-i käskudel on pandas'is oma vaste: `groupby()` on nagu GROUP BY, `merge()` nagu JOIN, `apply()` nagu CASE WHEN
- `pd.qcut` jagab kliendid võrdseteks gruppideks ja sobib hästi RFM-skoori jaoks
- Kui kõigil graafikutel on samad värvid ja segmendid samas järjekorras, on neid palju lihtsam koos lugeda

## AI kasutamine
Individuaalses töös kasutasin Claude'i pandas'i käskude selgitamiseks, vigade parandamiseks (nt `NameError` pärast kerneli taaskäivitust) ja Plotly graafikute koostamiseks. Grupitöös genereeris Claude minu visualiseerimise osa koodi (3 Plotly diagrammi ühtse värviskeemiga) ja aitas leida, miks Supabase'ist andmeid ei tulnud (RLS poliitika ja puuduv `.env` fail).

## Failid
- `individual/week7_rfm_IT.ipynb` -- minu individuaalne töö

## Meeskonna töö
- [Meeskonna RFM-analüüsi notebook](https://github.com/kristinapiltjai/urbanstyle-Sales-Analytics/blob/main/week%207/week7_rfm_sales.ipynb)