# Proč Lean 4 v legislativě

*Které vlastnosti zákona umí ověřit stroj a co zůstává na lidech*

## Testování a důkaz

Test ověří vybrané příklady. Důkaz v Leanu platí pro všechny vstupy, na které se věta vztahuje. Když vlastnost neplatí, stačí jeden protipříklad a Lean ověří, že je skutečný. Najít ho ale musí člověk nebo program, jádro ho samo nevymyslí.

Příklad z tohoto repozitáře: porovnáním 122 304 případů se našel rozdíl mezi vzorem přiznání a zákonem u zaokrouhlení podle § 11a. Věta `zvyseni_rozdil` potom dokázala, že před koeficienty nikdy nepřesáhne 1 Kč, a to pro libovolné částky.

## Tři vrstvy

1. **Struktura.** Odkazy na zrušená nebo neexistující ustanovení, chyby v číslování, sankce navázané na povinnost, která už neplatí. Dá se kontrolovat hromadně nad celou sbírkou. Důkaz se vztahuje k datům, která z textu vytáhl program. Chyba v tomto kroku vypadá jako chyba zákona.
2. **Výpočet a proces.** Sazby, zaokrouhlení, lhůty, stavy řízení, souběhy pravidel. Tady jsou vidět skoky, kdy malá změna vstupu změní výsledek nečekaně. Podle modelu platí dům v Praze 4 se 120 m² a patrem 80,1 m² na dani 3 969 Kč, stejný dům se 121 m² jen 2 859 Kč.
3. **Hranice formalizace.** Neurčité pojmy jako přiměřenost do výpočtu nepatří. Model je má výslovně označit a předat člověku. Knihovna [LegalLean](https://github.com/edu-ap/legal-lean) pro to zavádí typ `FormalisationBoundary`. Tento repozitář ho zatím nepoužívá, právní kvalifikaci bere jako vstup.

## Kde to dává smysl

Nejlépe u daní, sociálních dávek, rozpočtových pravidel a lhůt. Hůř tam, kde rozhoduje uvážení.

Hlavní riziko je **mezera mezi textem zákona a kódem**. Přepis je výklad. Důkaz o špatně přepsaném zákonu je pořád platný důkaz, jen o něčem jiném. Proto je potřeba porovnání s úředními předlohami a právní kontrola.

## Role jazykových modelů

Jazykový model navrhuje přepis a důkazy. O platnosti důkazu rozhoduje jádro Leanu (`lake build --wfail`, žádné `sorry`), ne model. O správnosti výkladu jádro nerozhoduje vůbec.
