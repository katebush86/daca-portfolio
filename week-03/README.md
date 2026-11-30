# Nädal 3: SQL JOINid -- UrbanStyle'i tooted ja inventuur

## Minu roll
Grupitöös oli minu roll **C: Tooted + inventuur** -- ühendasin `products`, `sales` ja `inventory` tabelid.

## Mida ma tegin
- Leidsin `LEFT JOIN` abil tooted, mida pole kordagi müüdud
- Vaatasin, millised tooted toovad kõige rohkem käivet ja kuidas müük jaguneb kategooriate vahel
- Ühendasin tooted laoseisuga ja märkisin, milliseid tooteid tuleb juurde tellida
- Kontrollisin müümata toodete laoseisu

## Peamised leiud
- Tooteid on kokku 362, neist 12 pole kordagi müüdud ja nende laoseis on 0
- Kõigi asukohtade peale kokku tuleb teha 1412 tellimust, toodete kaupa 181
- 10 toote laoseis on miinuses, need tuleks tellida esimesena

## Peamised õppetunnid
- `LEFT JOIN` koos `WHERE ... IS NULL` leiab read, millel teises tabelis vastet pole
- `INNER JOIN` näitab ainult neid ridu, mis on olemas mõlemas tabelis
- Ühes päringus saab ühendada mitu tabelit
- `CASE WHEN` abil saab tulemusele lisada staatuse, näiteks „TELLI JUURDE”

## Failid
- `individual/week3_roll_c_tooted-inventuur.sql` -- minu SQL päringud

![3. nädala inventuuri tulemused](individual/w3_inventuur_screenshot.png)

## Meeskonna töö
- [Meeskonna koondraport (PDF)](https://github.com/kristinapiltjai/urbanstyle-Sales-Analytics/blob/main/week%203/Week%203%20grupito%CC%88o%CC%88.pdf)