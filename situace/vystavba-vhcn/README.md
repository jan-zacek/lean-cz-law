# Životní situace: výstavba sítě s velmi vysokou kapacitou (VHCN)

Právní stav od 3. 12. 2026 a od 1. 1. 2027, zpracováno k 29. 12. 2026.

> Pracovní materiál. Neprošel právní kontrolou, není to úřední výklad.

Kdo chce postavit rychlou, typicky optickou síť, pracuje najednou s několika zákony a s nařízením EU. Tato složka je spojuje do jednoho postupu a hledá místa, kde na sebe nenavazují. Hodnocení jednotlivých předpisů je u nich ve složce [`zakony/`](../../zakony/).

**Hlavní nález: u povolení, které vzniklo uplynutím lhůty, může lhůta pro přezkum skončit dřív než lhůta pro podnět k němu.** Platí to pro zákon č. 218/2026 Sb. Stavební zákon má stejný institut upravený tak, že k tomu nedojde.

## Předpisy v této situaci

| Předpis | Role | Hodnocení |
| --- | --- | --- |
| [Zákon č. 218/2026 Sb.](../../zakony/218-2026-site-s-velmi-vysokou-kapacitou/), sítě s velmi vysokou kapacitou | evidence prací, vady žádosti, lhůty, povolení uplynutím lhůty | 5 nálezů, z toho 1 zásadní |
| [Nařízení (EU) 2024/1309](../../zakony/eu-2024-1309-gigabitova-infrastruktura/), gigabitová infrastruktura | přímo použitelný rámec | 1 pozorování |
| [Zákon č. 283/2021 Sb.](../../zakony/283-2021-stavebni-zakon/), stavební zákon | drobné stavby, zrychlené řízení | 4 nálezy, jen do konce roku 2026 |
| [Zákon č. 215/2026 Sb.](../../zakony/215-2026-novela-stavebniho-zakona/), novela stavebního zákona | příčina prosincových chyb | 1 nález |
| [Zákon č. 416/2009 Sb.](../../zakony/416-2009-strategicky-vyznamna-infrastruktura/), strategicky významná infrastruktura | přípolož, výjimky z povolení | 1 nález, jen prosinec 2026 |
| [Zákon č. 127/2005 Sb.](../../zakony/127-2005-elektronicke-komunikace/), elektronické komunikace | navazující povinnosti | 4 nálezy v odkazech |
| [Zákon č. 500/2004 Sb.](../../zakony/500-2004-spravni-rad/), správní řád | obecná pravidla řízení | 1 drobný nález |
| [Zákon č. 200/1994 Sb.](../../zakony/200-1994-zememerictvi/), [č. 219/2026 Sb.](../../zakony/219-2026-doprovodny-zakon-k-218-2026/) | digitální technická mapa, doprovodné změny | po 1 pozorování |
| [Zákon č. 194/2017 Sb.](../../zakony/194-2017-koordinace-staveb-infrastruktury/), [č. 245/2000 Sb.](../../zakony/245-2000-statni-svatky/), [nařízení č. 1182/71](../../zakony/eu-1182-1971-lhuty-a-terminy/) | dřívější úprava, svátky, počítání lhůt | podklad |

## Tři cesty ke stavbě

| | Zvláštní postup | Zrychlené řízení | Drobná stavba |
| --- | --- | --- | --- |
| Předpis | zákon č. 218/2026 Sb., § 9 až 11 | stavební zákon, § 196, 212 a 212a | stavební zákon, příloha č. 1 |
| Od kdy | 3. 12. 2026 | povolení uplynutím lhůty od 1. 1. 2027 | průběžně |
| Lhůta pro úřad | 60 dnů od bezvadné žádosti, prodloužení až o 60 | 30 dnů od zahájení řízení, prodloužení až o 30, případně 60 | povolení není potřeba |
| Když úřad nerozhodne | záměr se považuje za povolený | záměr se považuje za povolený | |
| Osvědčení | do 5 pracovních dnů | do 15 dnů | |
| Podnět k přezkumu | 15 dnů od zveřejnění | 15 dnů od zveřejnění | |
| Přezkum nejpozději | 2 měsíce od **uplynutí lhůty** | 3 měsíce od **zveřejnění osvědčení** | |
| Přezkum z moci úřední | ne | ano | |

Jaký je vztah prvních dvou cest, když záměr splní podmínky obou, zákon neříká ([nález N2](../../zakony/218-2026-site-s-velmi-vysokou-kapacitou/#n2-dvě-povolení-uplynutím-lhůty-vedle-sebe)).

## Výsledky podle úrovní

| Úroveň | Co se kontrolovalo | Výsledek |
| --- | --- | --- |
| P0 Archiv | texty dvanácti předpisů | uložené u jednotlivých zákonů, otisky hlídá `zakony/citaty.py` |
| [P1 Odkazy](P1/) | 5 016 odkazů devíti českých předpisů v prosincovém znění | 290 odkazů program neurčil, 1 049 vede mimo archiv; chyby jsou popsané u zákonů |
| [P2 Význam](P2/) | 19 pravidel, 87 scénářů s očekávaným výsledkem, 4 374 kombinací vstupů | vše podle očekávání |
| [P3 Proces](P3/) | 94 stavů, 172 přechodů, 175 průchodů; s různými lhůtami 46 807 průchodů | žádná slepá ulička; ve 4 384 průchodech přišel včasný podnět až po konečné lhůtě |
| [P4 Důkazy](P4/) | 46 vět, 59 207 výsledků porovnaných s Pythonem | vše prošlo, jen standardní axiomy, bez `sorry` a `native_decide` |

Počty průchodů popisují testovací mřížku. Neříkají, jak často situace nastane.

## Co přesně dokazuje Lean

- **Podmínka mezery platí obecně.** Včasný podnět může přijít po konečné lhůtě právě tehdy, když je prodleva zveřejnění větší než rozdíl mezi konečnou lhůtou a dnem osvědčení zmenšený o 15 dnů. Platí to i s posunem konce lhůty na pracovní den.
- **V příkladu z ledna 2027 začíná mezera přesně na 40 dnech.** Při prodlevě do 39 dnů nevzniká.
- **Lhůta počítaná od zveřejnění mezeru mít nemůže**, pokud trvá aspoň 15 dnů. To je způsob, který používá stavební zákon.
- **Graf řízení nemá smyčku** a nejkratší cesta k mezeře má devět kroků.
- **Chybějící údaj sám nespustí následek.** Dokázáno pro uplynutí lhůty a pro posouzení zveřejněných informací. U ostatních pravidel to ověřují scénáře v P2.

## Meze

- Lean a Python počítají stejný výklad zákona. Shoda vylučuje chybu ve výpočtu, ne ve výkladu.
- Model neposuzuje konkrétní stavbu. Kvalifikaci záměru, vady žádosti i souhlasy zadává člověk.
- Svátky jsou zadané pro roky 2026 až 2029, citlivost je počítaná pro žádosti podané v roce 2027.
- Neprověřovala se judikatura, důvodové zprávy ani praxe úřadů.
- Mimo model je nařízení vlády, vyhlášky a pravidla jednotlivých krajů pro digitální technickou mapu.

## Složky

| Složka | Obsah |
| --- | --- |
| `P1/` | `graf.py` sestaví graf odkazů, `vazby.py` dohledá výčty a rozsahy; vstupy vyjmenovává `korpus.txt` |
| `P2/` | `model.py` s pravidly, `scenare.json`, `prameny.csv` s ustanoveními, o která se pravidla opírají |
| `P3/` | `proces.py` se stavovým grafem, `pruchody.py` s citlivostí na lhůty |
| `P4/` | věty v `VystavbaVhcn/`, `Prehrani.lean` přepočítá výsledky z P3 |
| `P5/` | `prehledy.py` složí README ve složkách P1 až P4 a hlídá čísla v hodnoceních |

## Spuštění

Z kořene repozitáře, pracovní složka musí být prázdná:

```bash
python -X utf8 zakony/citaty.py
python -X utf8 situace/vystavba-vhcn/overit.py "$(elan which lean)" /tmp/vhcn
```

Kontrola znovu spočítá P1 až P4 a výsledek porovná s uloženými soubory. Velké tabulky, například všechny odkazy a všechny průchody, vzniknou jen v pracovní složce.
