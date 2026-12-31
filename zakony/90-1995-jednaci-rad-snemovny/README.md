# Zákon č. 90/1995 Sb., o jednacím řádu Poslanecké sněmovny: hodnocení P0 až P5

Znění od 15. 9. 2026, stav k 31. 12. 2026.

> Pracovní materiál. Neprošel právní kontrolou, není to úřední výklad.

**Když při rozdělování míst ve výboru vyjde o jedno místo víc, má ho podle zákona ztratit klub s nejmenším zbytkem. Takový klub ale nikdy není: místo přebývá, jen když jsou všechny zbytky nulové.**

Model přepisuje do Leanu rozdělení míst ve výborech (příloha č. 2), většiny potřebné pro usnesení (§ 70) a zkrácení nebo prodloužení lhůty pro výbor (§ 91). Cesta návrhu zákona a obsazení výboru jsou zapsané jako tabulka řízení.

## Nedostatek v předpisu

### N1: Pravidlo pro přebývající místo ve výboru neurčí, kdo ho ztratí

Místa ve výboru se dělí volebním číslem: počet poslanců se vydělí počtem míst zvětšeným o jedno. Když se tak rozdělí o jedno místo víc, příloha č. 2 čl. 5 bod 5 písm. c) říká, že se odečte „poslaneckému klubu, který vykázal nejmenší zbytek při dělení“. Lean dokazuje, že jedno místo přebývá, jen když všem klubům vyjde dělení beze zbytku. Nejmenší zbytek proto mají všechny stejný a pravidlo nikoho neurčí. Druhá věta řeší stejné zbytky, ale jen pro přidělení místa, ne pro jeho odebrání.

Příklad: výbor má mít 19 členů, volební číslo je 200 : 20 = 10.

| Klub | Členů | Vyjde míst | Zbytek |
| --- | ---: | ---: | ---: |
| A | 100 | 10 | 0 |
| B | 60 | 6 | 0 |
| C | 40 | 4 | 0 |
| celkem | 200 | 20 | |

Zbývá písmeno d): „nelze-li takto rozhodnout a místa ve výboru (komisi) nejsou přidělena“, výbor se zvětší o jednoho člena a počítá se znovu. Výbor tak má 20 členů, i když Sněmovna určila 19. Ani tohle písmeno přitom o přebývajícím místě výslovně nemluví, jen o nepřidělených. Stejné pravidlo platí pro komise (bod 12).

- **Úroveň:** P2 a P4
- **Ustanovení a znění:** příloha č. 2 čl. 5 bod 5 písm. c) a d) a bod 12 písm. c) a d), znění od 15. 9. 2026
- **Trvání:** zjištěno ve znění od 15. 9. 2026, trvá
- **Dopad:** Pravidlo o odečtení místa se nikdy nepoužije. Výbor se místo toho zvětší, nebo se o místo musí kluby dohodnout. Nezávislý výpočet prošel 1 287 rozdělení, místo přebývalo v 65 z nich a klub neurčil ani jednou.
- **Co s tím:** Doplnit, komu se místo odečte při stejném zbytku, například klubu s menším počtem členů, nebo první větu písmene c) vypustit a nechat platit písmeno d).
- **Co mluví proti:** Písmeno d) výsledek nakonec dá, výbor se obsadí. Pravidlo o větším klubu při stejných zbytcích lze použít obdobně i na odečtení. Kdyby se volební číslo zaokrouhlovalo, případy by vyšly jinak, text ale o zaokrouhlení nemluví. Skutečná rozdělení ve Sněmovně se neporovnávala.
- **Jak se našel:** Kontrolní výpočet v [`P2/kontrola.py`](P2/kontrola.py) a věty `n1_prebyva_jen_beze_zbytku`, `n1_priklad` a `n1_vybor_se_zvetsi` v [`P4/Vety90.lean`](P4/Vety90.lean), citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

## Pozorování

**O1: Vrácený návrh rozpočtu už výdajovému rámci neunikne.** Když Sněmovna v prvním čtení doporučí vládě změnit základní údaje rozpočtu, musí být od 15. 9. 2026 doporučené změny v souladu s výdajovým rámcem (§ 102 odst. 3). Dřívější znění tuto podmínku nemělo. Rámec se přitom může navýšit stejně jako u změny rozpočtu během roku.

**O2: Zvláštnosti v číslování.** V § 50 odst. 1 následuje po písmenu v) písmeno x). Poznámky pod čarou č. 1 až 4 jsou v úplném znění dvakrát, pokaždé s jiným textem.

**O3: Nezařazení poslanci mohou výbor zablokovat.** Volební číslo se počítá ze všech zvolených poslanců, místa dostávají jen kluby. Ve Sněmovně se dvěma kluby po 50 členech a 100 nezařazenými poslanci by se výbor o 19 místech neobsadil, ani kdyby se podle písmene d) zvětšoval. Příklad je krajní a nepravděpodobný.

## Výsledky podle úrovní

<!-- Tabulku skládá P5/prehledy.py z výsledků kontrol. -->

| Úroveň | Co se kontrolovalo | Výsledek |
| --- | --- | --- |
| [P0 Archiv](P0/) | 4 soubory, znění: 15. 1. 2026, 15. 9. 2026 | otisky v manifestu |
| [P1 Odkazy](P1/) | stavba textu a 211 vnitřních odkazů ve znění od 15. 9. 2026, čtené dvakrát | bez nálezu |
| [P2 Význam](P2/) | 2 432 případů modelu proti výpočtu z textu, 3 z 157 ustanovení aspoň zčásti | N1 |
| [P3 Proces](P3/) | 29 přechodů v 2 řízeních, soupis 72 lhůt | žádná slepá ulička |
| [P4 Důkazy](P4/) | 14 vět o modelu | N1 |

## Meze

- Model přiděluje počty míst, ne konkrétní poslance. Dohodu klubů podle zákona nepočítá.
- Obsazení funkcí ve výborech, volby, interpelace, kontrola vlády a disciplinární řízení jsou mimo model.
- Zvláštní postupy (rozpočet, stav legislativní nouze, zkrácené jednání) tabulka řízení neobsahuje.
