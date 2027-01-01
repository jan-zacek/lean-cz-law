---
name: dotazy-na-zakon
description: Odpovídá na otázky ke znění předpisů uložených v tomto repozitáři (daň z nemovitých věcí, daň z přidané hodnoty, odpady, výrobky s ukončenou životností, Katalog odpadů, související předpisy EU, stavební zákon a jeho novela, správní řád, elektronické komunikace, sítě s velmi vysokou kapacitou, rozpočtová pravidla, rozpočtové určení daní, rozpočty obcí, veřejné zakázky, hlavní město Praha, jednací řád Sněmovny, zeměměřictví, státní svátky a další). Dohledá a ocituje přesné ustanovení, porovná znění, ukáže souvislosti a známé nedostatky, u daně z nemovitých věcí orientačně spočítá částku. Použij pro dotazy typu „co říká § 11a“, „kdy je daň splatná“, „co se mění od roku 2027“, „kolik zaplatím za byt 82 m² v Praze 4“, „proč mi formulář vychází jinak než zákon“, „kdy vznikne povolení uplynutím lhůty“. Nepoužívej pro přidávání zákonů a prověřování nových znění, na to je skill novy-zakon. Úpravy modelu popisuje AGENTS.md.
---

# Dotazy na zákon

Text předpisu čti vždy z archivu a částky vždy počítej skriptem. Nikdy je neuváděj z paměti: zákon se mění a zaokrouhluje se v několika krocích.

Příkazy spouštěj z kořene repozitáře. Stačí Python 3.12 bez dalších knihoven, jen hledání v PDF potřebuje `pymupdf`.

## Hledání a citace

```bash
python -X utf8 nastroje/zakon.py seznam
python -X utf8 nastroje/zakon.py hledej "spoluvlastn podíl"
python -X utf8 nastroje/zakon.py hledej "spoluvlastn podíl" --zakon 338
python -X utf8 nastroje/zakon.py text "§ 15 odst. 4" --zakon 338
python -X utf8 nastroje/zakon.py text "čl. 7 odst. 1" --zakon eu-2024
python -X utf8 nastroje/zakon.py porovnej "§ 11" --zakon 338 --zneni 2026
python -X utf8 nastroje/zakon.py souvislosti "§ 15 odst. 4" --zakon 338
```

Zákon vybírá `--zakon`, stačí začátek názvu složky z příkazu `seznam`.

- `seznam` ukáže, které předpisy a znění jsou v archivu.
- `hledej` bez `--zakon` ukáže, ve kterých zákonech se slova vyskytují. S `--zakon` vypíše ustanovení, která obsahují všechna zadaná slova. Přesné sousloví najde `--presne`, třeba kdo odkazuje na „§ 96 odst. 1“. Kvůli skloňování zadávej kmen slova. Když nic nenajde, zkus zákonný výraz: „zdanitelná stavba“ místo „barák“, „jednotka“ místo „byt“.
- `text` vypíše přesné znění i s odkazem do e-Sbírky. Bez `--zneni` vezme nejnovější znění v archivu, i když ještě neplatí. Na budoucí znění skript upozorní, dnešní pak vyber parametrem `--zneni`. Datum znění vždy porovnej s obdobím, na které se člověk ptá.
- `porovnej` ukáže rozdíly mezi zněním `--zneni` a nejnovějším, jiné zvolí `--proti`. Bez ustanovení projde celý zákon.
- `souvislosti` ukáže, na co ustanovení odkazuje, co odkazuje na něj, co z něj umí výpočet a jaké jsou k němu nálezy.
- Jiné znění: `--zneni 2026-12`, vyhlášené znění: `--zneni vyhl`. Vyhlášky k zákonu: `--predpis 298_2014`, označení je v příkazu `seznam`.
- Postupy přes víc zákonů a jejich lhůty jsou v `situace/<situace>/README.md`. Příkaz `souvislosti` na ně upozorní.

U daně z nemovitých věcí: vzor přiznání pro rok 2027 je jen v PDF, hledej v něm s `--predpis 206_2026_priloha`. Bez knihovny otevři `zakony/338-1992-dan-z-nemovitych-veci/P0/zdroje/206_2026_priloha_vzor_2027.pdf`. Text s označením `388_2025_formular` je starý vzor pro rok 2026.

## Výpočet daně z nemovitých věcí

```bash
python -X utf8 zakony/338-1992-dan-z-nemovitych-veci/P2/spocitej.py --help
python -X utf8 zakony/338-1992-dan-z-nemovitych-veci/P2/spocitej.py --praha 4 --jednotka byt:82 --jednotka garaz:18
python -X utf8 zakony/338-1992-dan-z-nemovitych-veci/P2/spocitej.py --obec "<obec>" --mk <koeficient> --stavba dum:<plocha>,podlazi=<plocha patra> --pozemek zahrada:<plocha>,cena=<cena>
```

Potřebuješ obec, místní koeficient, druh a výměru. Počet obyvatel najde skript podle názvu obce. U domu je to zastavěná plocha a plochy dalších podlaží, u bytu podlahová plocha, u zahrady, sadu, orné půdy a trvalých travních porostů také cena za m². Tu najde `hledej "<katastrální území>" --zakon 338 --predpis 298_2014`. Ceny jsou podle znění pro rok 2026, text novely č. 287/2026 Sb. s cenami od roku 2027 e-Sbírka při archivaci ještě neměla. Upozorni na to.

- **Praha:** zadej městskou část (`--praha 4`, `--praha Kunratice`). Koeficienty doplní vyhláška z archivu, liší se podle části i druhu nemovitosti. Bez městské části daň nepočítej, zeptej se na ni.
- **Jinde místní koeficient neodhaduj.** Stanoví ho obec vyhláškou a může se lišit podle katastru nebo druhu nemovitosti (u položky `mk=`). Obec také může zvýšit koeficient velikosti (`--zvyseni`). Když člověk vyhlášku nezná, spočítej variantu s koeficientem 1, napiš, že je to předpoklad, a odkaž na web Finanční správy nebo vyhlášku obce.
- **Inflační koeficient** pro rok 2027 je 1,0. Pro další roky ho neodhaduj.
- **Jiné roky než 2027 nepočítej**, ani ručně podle starých sazeb. Ukaž rozdíl v textu zákona a odkaž na platební výměr z daného roku.
- **Spoluvlastníci:** společné přiznání spočítej bez `--podil`, samostatné s `--podil 1/3 --samostatne`. Částky pak můžeš sečíst.
- **Byt:** skript předpokládá koeficient 1,22. Ten platí v bytovém domě, když k jednotce patří podíl na pozemku. Jinak zadej `koeficient=1,20` (§ 10 odst. 3) a předpoklad v odpovědi uveď.
- Skript počítá období 2027. Neumí osvobození ani pravidla pro novostavby s arkýři podle § 19c. Když na některém z nich záleží, řekni to a částku uveď jen jako výchozí.

## Jak odpovídat

1. **Nejdřív přímá odpověď** v jedné až dvou větách, běžnou češtinou.
2. **Opora:** ustanovení, krátký doslovný citát, znění (datum) a odkaz, který vypsal skript.
3. **Výpočet**, pokud byl potřeba: vstupy, předpoklady a výsledek.
4. **Upozornění**, jen když mění odpověď nebo částku: známý nález (N1, N2, …), jiné znění v jiném roce nebo údaj, který chybí.

Před odesláním ověř:

- Každý citát je doslova ve výstupu skriptu, každá částka taky. Vlastní může být jen prostý součet nebo rozdíl těchto částek.
- Je jasné, kterého období se odpověď týká. Znění účinné od 1. 1. 2027 nepoužívej na starší období bez upozornění. Lhůty porovnej s dnešním datem a s tím, odkdy zákon platí. U nového zákona najdi i přechodná ustanovení (`hledej "přechodn"`).
- K hlavnímu ustanovení odpovědi jsi spustil `souvislosti`. Nález, který se situace týká, jsi zmínil. Roky a částky v nálezu jsou obecné, přepočítej je na konkrétní případ.
- Doslovný text je oddělený od tvého výkladu. Výklad označ jako výklad.

## Kde se zastavit

- **Není to v archivu:** řekni to a odkaž na e-Sbírku. Nedoplňuj obsah z paměti. Chybí například daňový řád (odvolání, prominutí, pokuty podle něj), prováděcí vyhlášky k většině zákonů a rozhodnutí soudů.
- **Rozhoduje posouzení člověka nebo úřadu** (druh stavby, nárok na osvobození, výklad neurčitého pojmu): ukaž podmínky ze zákona a napiš, co je potřeba doložit. Nerozhoduj za úřad.
- **Konkrétní případ s následky** (doměření, spor, zmeškaná lhůta): připomeň, že nejde o právní ani daňové poradenství, a doporuč příslušný úřad, daňového poradce nebo advokáta.
- Osobní údaje, čísla listů vlastnictví ani adresy k odpovědi nepotřebuješ. Nežádej o ně a nikam je neukládej.

## Další zákon

`nastroje/zakon.py` pracuje s každým zákonem, který má `P0/manifest.csv` a texty z e-Sbírky nebo EUR-Lexu. Výpočet má každý zákon vlastní. Pokud ve složce není `P2/spocitej.py`, částky nepočítej.
