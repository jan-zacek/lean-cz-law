# Zákon č. 243/2000 Sb., o rozpočtovém určení daní: hodnocení

Znění od 29. 8. 2026, stav k 30. 12. 2026.

> Pracovní materiál. Neprošel právní kontrolou, není to úřední výklad.

**Pozastavená částka se neodvíjí od toho, kolik obci ke splnění chybělo.** Rozdělovací vzorce naopak sedí: váhy dávají přesně jedničku a mezi velikostními pásmy obcí není skok.

## Skok, který plyne ze zákona

### N1: Chybí koruna, pozastaví se plných 5 %

Obec nad dluhovým limitem musí za rok snížit dluh aspoň o 5 % rozdílu mezi dluhem a limitem (§ 17 odst. 2 zákona č. 23/2017 Sb.). Když to nesplní a zůstane nad limitem, ministerstvo podle § 6a odst. 1 pozastaví převod daní „ve výši 5 % z rozdílu mezi dosaženým dluhem a 60 % průměru jeho příjmů“. Na tom, zda chybí koruna, nebo celá splátka, nezáleží.

Modelový příklad: dluh 65 milionů Kč, příjmy 100 milionů Kč ročně, limit 60 milionů Kč. Povinná splátka je 250 000 Kč.

| Obec sníží dluh o | Podle zákona se pozastaví |
| --- | --- |
| 250 000 Kč | 0 Kč |
| 249 999 Kč | 237 500,05 Kč |

- **Úroveň:** P2 a P4
- **Ustanovení a znění:** § 6a odst. 1, znění od 29. 8. 2026; § 17 odst. 2 zákona č. 23/2017 Sb.
- **Trvání:** zjištěno ve znění od 29. 8. 2026, trvá
- **Dopad:** Lean dokazuje, že při stejných příjmech a nerostoucím dluhu se pozastaví vždy víc než 95 % povinné splátky a nejvýš celá. Platí to pro každou obec, ať jí chybí koruna, nebo všechno.
- **Jak často:** Podle zpráv za roky 2019, 2023, 2024 a 2025 ministerstvo převod nepozastavilo žádné obci. Za roky 2020 až 2025 chybělo do povinného snížení méně než 1 000 Kč v jediném případě. Počty jsou v části [P6 situace hospodaření obce](../../situace/hospodareni-obce/P6/).
- **Co s tím:** Pozastavovat nejvýš částku, která ke splnění chyběla.
- **Co mluví proti:** Nejde o pokutu. Pozastavený podíl se uvolní, když dluh klesne pod limit (§ 6b), nebo na žádost k úhradě dluhu (§ 6c). Od 29. 8. 2026 navíc ministerstvo nepozastaví převod, pokud by snížení dluhu bylo ekonomicky nevýhodné, pokud by pozastavení významně omezilo působnost obce, nebo pokud obec dluh sníží dodatečně hned po výzvě. Dřívější znění tyto výjimky nemělo.
- **Jak se našel:** Model v [P2](../../situace/hospodareni-obce/P2/) a důkaz v [P4](../../situace/hospodareni-obce/P4/) situace hospodaření obce, citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

## Nedostatek v předpisu

### N2: Nadpis přílohy č. 1 odkazuje na odstavec bez paragrafu

Nadpis mluví o výnosu „podle odstavce 1 písm. g)“. Příloha žádný odstavec nemá, míněn je § 3 odst. 1 písm. g).

- **Úroveň:** P1
- **Ustanovení a znění:** nadpis přílohy č. 1, znění od 29. 8. 2026
- **Trvání:** zjištěno ve znění od 29. 8. 2026, trvá
- **Dopad:** Žádný, cíl je zřejmý.
- **Co s tím:** Doplnit „§ 3“ při nejbližší změně.
- **Co mluví proti:** Cíl je jednoznačný, jde jen o formální nepřesnost.
- **Jak se našel:** Kontrola odkazů v situaci [hospodaření obce](../../situace/hospodareni-obce/P1/), citát v [`P1/nalezy.csv`](P1/nalezy.csv).

## Co je v pořádku

- Váhy pro obce v § 4 odst. 2 a 5 jsou 0,0280, 0,0932, 0,1515 a 0,7273. Dohromady dávají přesně 1. Totéž platí pro váhy krajů 0,9222 a 0,0778.
- Procenta čtrnácti krajů v příloze č. 1 dávají přesně 100.
- Pásma v příloze č. 2 na sebe navazují. Jeden obyvatel navíc zvýší násobek vždy o 1,0000 až 1,3663, ani na hranici 2 000 nebo 30 000 obyvatel nevzniká skok.

## Výsledky podle úrovní

| Úroveň | Co se kontrolovalo | Výsledek |
| --- | --- | --- |
| [P0 Archiv](P0/) | znění od 1. 1. 2026 a od 29. 8. 2026 | staženo z e-Sbírky 29. 12. 2026 |
| [P1 Odkazy](P1/) | 58 odkazů uvnitř zákona, 6 program neurčil | N2 |
| P2 a P4 | § 6a odst. 1, váhy a přílohy č. 1 a 2 | model a důkazy jsou v situaci [hospodaření obce](../../situace/hospodareni-obce/) |

## Meze

Procenta pro jednotlivé obce se nepočítala. K tomu jsou potřeba počty obyvatel, žáků a výměry a porovnání s vyhláškou ministerstva financí. Posouzení výjimek v § 6a je v modelu vstup, ne výpočet.
