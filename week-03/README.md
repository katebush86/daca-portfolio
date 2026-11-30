# Nädal 3: SQL JOINid -- UrbanStyle'i tooted ja inventuur

## Minu roll
Meeskonnatöös vastutasin **rolli C: Tooted + inventuur** eest -- uurisin `products`, `sales` ja `inventory` tabeleid.

## Mida ma tegin
- Leidsin `LEFT JOIN` abil tooted, mida pole kunagi müüdud
- Leidsin suurima müügikäibega tooted ja analüüsisin müüke kategooriate kaupa
- Ühendasin tooted inventuuriga ja märkisin `CASE WHEN` abil, milliseid tooteid on vaja juurde tellida (`TELLI JUURDE` / `OK`)
- Kontrollisin müümata toodete laoseisu

## Tulemused
- Kokku on 362 toodet, neist 12 on müümata -- nende laoseis on 0
- Kõikide asukohtade peale on vaja teha 1412 tootetellimust, toodete kaupa grupeerides 181 unikaalset
- 10 toote laoseis on miinuses -- nende tellimisega on kõige kiirem

## Peamised õppetunnid
- `LEFT JOIN` + `WHERE ... IS NULL` aitab leida ridu, millel teises tabelis vastet pole (nt müümata tooted)
- `INNER JOIN` näitab ainult ridu, millel on vaste mõlemas tabelis
- Mitu `JOIN`i saab ühes päringus kokku panna (tooted + müük + inventuur)
- `CASE WHEN` aitab tulemustele lisada ärilise staatuse

## Failid
- `individual/week3_roll_c_tooted-inventuur.sql` -- minu SQL päringud

![3. nädala inventuuri tulemused](individual/w3_inventuur_screenshot.png)

## Meeskonna töö
- [Vaata meeskonna koondraportit (PDF)](https://github.com/kristinapiltjai/urbanstyle-Sales-Analytics/blob/main/week%203/Week%203%20grupito%CC%88o%CC%88.pdf)