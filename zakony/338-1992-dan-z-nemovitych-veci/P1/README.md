<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P1 Odkazy: vede každý odkaz na existující ustanovení?

**Rozbitý odkaz se nenašel žádný. Při porovnání zdrojů ale vyšlo 5 rozporů**, tedy míst, kde dva zdroje říkají něco jiného.

## Nalezené rozpory

|  | Rozpor | Zdroj A | Zdroj B | Nález |
| --- | --- | --- | --- | --- |
| R1 | Vzor přiznání pro rok 2027 používá starou definici zastavěné plochy. | Vzor: „Plochy lodžií a arkýřů se započítávají“, § 19c vůbec nezmiňuje. | Stavební zákon od 1. 1. 2027: „plochy balkonů a arkýřů se nezapočítávají“. Stejně metodický pokyn GFŘ 91154/26. | [N1](../README.md#n1-arkýře-ve-vzoru-přiznání) |
| R2 | Plocha se má zaokrouhlit na koruny. | § 11d odst. 1 písm. a): „na celé koruny nahoru“ | § 11c: „na celé koruny nebo m²“ | [N2](../README.md#n2-metry-čtvereční-zaokrouhlené-na-celé-koruny) |
| R3 | Zvýšení daně za podnikání se zaokrouhluje jinak. | Vzor: zvýšení „zaokrouhlete na celé Kč nahoru“ zvlášť | § 11d odst. 3 písm. a): zaokrouhluje se až součet | [N3](../README.md#n3-zaokrouhlení-zvýšení-daně-za-podnikání) |
| R4 | README modelu odkazuje na jinou pražskou vyhlášku, než uvádí. | Popisek: vyhláška 12/2025 | Odkaz vede na vyhlášku 11/2024 | [N11](../README.md#co-upravit-v-modelu) |
| R5 | Starou definici má i popis elektronického přiznání (EPO). | EPO: „arkýřů se započítávají“, popis z listopadu 2024 | Stavební zákon od 1. 1. 2027 | [N1](../README.md#n1-arkýře-ve-vzoru-přiznání) |

Přesné citáty jsou v [`rozpory.csv`](rozpory.csv).

## Kontrola odkazů

Odkaz je jeden zápis v textu. Cíl je jedno ustanovení, na které míří: „písm. d) až f)“ je jeden odkaz a tři cíle.

| Kde | Odkazů | Cílů | Nenalezeno | Výpis |
| --- | --- | --- | --- | --- |
| Uvnitř zákona | 108 | 196 | 0 | [`odkazy_zakona.csv`](odkazy_zakona.csv) |
| Z modelu na zákon | 24 | 24 | 0 | [`odkazy_modelu.csv`](odkazy_modelu.csv) |
| Ze vzoru přiznání na zákon | 84 | 189 | 0 | [`odkazy_vzoru.csv`](odkazy_vzoru.csv) |

5 odkazů vede do jiných předpisů, ten v § 15 odst. 6 je tam dvakrát. Archiv tyto předpisy neobsahuje, cíl proto ověřený není:

| V ustanovení | Odkaz | Předpis |
| --- | --- | --- |
| § 15 odst. 6 | § 71 odst. 3 | daňový řád |
| § 18 odst. 1 | § 4 | zákon č. 172/1988 Sb., o zemědělské dani |
| § 21 | § 1 písm. g) | zákon ČNR č. 565/1990 Sb., o místních poplatcích |
| § 21 | § 8 | zákon ČNR č. 565/1990 Sb., o místních poplatcích |

Písmeno q) v § 9 odst. 1 neexistuje, přestože leží uvnitř rozsahu „m) až r)“ v § 9 odst. 5. Chybí ve všech archivovaných zněních od roku 2021 a stejně tak v § 4, kontrola ho proto za rozbitý odkaz nepovažuje.

## Co se v zákoně mění od 1. 1. 2027

Změnilo se 6 částí textu:

- **§ 4 odst. 1 písm. v):** místo „v zastavěném území“ a „v zastavitelné ploše“ se nově píše „v zastavitelném území“.
- **§ 19c (nový, čtyři odstavce):** určuje, kdy se u starších staveb použije stará definice zastavěné plochy.

Obě znění vedle sebe jsou v [`zmeny_2026_2027.csv`](zmeny_2026_2027.csv).

## Shoda úředního textu s veřejnou kopií

Úřední text z e-Sbírky se s kopií na zakonyprolidi.cz shoduje ve všech 477 porovnaných částech. Soubor [`neshoda_uredni_vs_sekundarni.csv`](neshoda_uredni_vs_sekundarni.csv) má proto jen hlavičku.

## Meze

- Kontrola ověřuje, že cíl existuje. Neposuzuje, jestli odkaz míří na věcně správné místo.
- U odkazů na konkrétní bod se ověřuje jen písmeno, ve kterém bod je.
- Rozpory nejsou úplný seznam. Hledaly se na místech, o která se výpočet opírá.

## Skripty

| Soubor | Co dělá | Běží z repozitáře |
|---|---|---|
| [`odkazy.py`](odkazy.py) | odkazy uvnitř zákona a z modelu | ano |
| [`nalezy.py`](nalezy.py) | citáty k N1 až N3 a odkazy vzoru přiznání, potřebuje PyMuPDF | ano |
| [`reference.py`](reference.py) | porovnání zdrojů, změny znění a rozpory | ne, potřebuje i zdroje mimo repozitář |

---

[Zpět na závěrečnou zprávu](../README.md)
