---
name: novy-zakon
description: Zpracuje další zákon do tohoto repozitáře nebo prověří nové znění zákona, který tu už je. Stáhne úřední text z e-Sbírky, ověří stavbu textu a odkazy, promítnutí novely do úplného znění, sepíše nálezy s ověřenými citáty a složí zprávu. Použij pro zadání typu „přidej zákon č. 283/2021“, „zvaliduj nový stavební zákon“, „vyšla novela, prověř ji“, „zkontroluj odkazy v zákoně“, „od ledna platí nové znění, co se rozbilo“. Nepoužívej pro otázky na znění zákona a výpočty, na to je skill dotazy-na-zakon.
---

# Nový zákon

> **Kostra.** Kroky 1, 2 a 4 až 7 jsou vyzkoušené na patnácti zákonech a mají společné skripty. Promítnutí novely (krok 3) má skript jen pro jednu novelu, dopady (P6) zatím odkazují na vzorový zákon. Co chybí, je v oddíle [Co v kostře chybí](#co-v-kostře-chybí).

Pravidla repozitáře, uspořádání složek a tabulka úrovní P0 až P6 jsou v `AGENTS.md`. Tento návod říká, v jakém pořadí postupovat, čím to spustit a na čem se dá spálit. Kde se liší, platí `AGENTS.md`.

Příkazy spouštěj z kořene repozitáře. Stačí Python 3.12, kontrola citátů potřebuje `pymupdf`, model v Leanu potřebuje `elan`.

## 0. Vymezení

Než cokoli stáhneš, napiš si do README zákona tři věty:

1. **Který předpis a která znění.** Vždy to, které platí dnes, a všechna budoucí. Starší jen tehdy, když o ně opřeš nález.
2. **Jak hluboko.** Stavba a odkazy (P0, P1) jdou udělat pro celý zákon. Model (P2 až P4) jen pro část, která se dá počítat.
3. **Co znamená hotovo.** Například „každý odkaz má cíl nebo posouzení, zpráva je složená, kontroly procházejí“.

Práci dělej ve vlastní větvi a pracovní kopii (`git worktree`), v hlavní kopii může pracovat někdo jiný.

## 1. P0: archiv

```bash
python -X utf8 nastroje/stahni.py <číslo>/<rok> <datum znění> zakony/<složka>/P0/zdroje
python -X utf8 nastroje/stahni.py <číslo>/<rok> vyhlasene zakony/<složka>/P0/zdroje
python -X utf8 nastroje/stahni.py <číslo>/<rok> <datum znění> zakony/<složka>/P0/zdroje --porovnej
```

Skript vypíše řádky pro `P0/manifest.csv`, zkopíruj je tam. Složka se jmenuje `<číslo>-<rok>-<krátký-název>`.

- **Datum je první den znění.** Když ho neznáš, zeptej se e-Sbírky na libovolný den: údaje o znění vrátí `datumUcinnostiZneniOd`.
- **Když skript napíše, že znění končí, stáhni i další.** Budoucí znění se snadno přehlédne.
- **Stáhni i novelu**, která znění vytvořila, a znění těsně před ní. Bez nich neověříš, co novela změnila a co bylo špatně už dřív.
- Prováděcí předpisy najdi podle zmocnění v textu zákona, ne z paměti.

**Hotovo, když:** `python -X utf8 zakony/citaty.py` projde a `python -X utf8 nastroje/zakon.py seznam` zákon vypíše.

## 2. P1: stavba textu a odkazy

Zkopíruj `P1/odkazy.py` a `P2/pokryti.py` z kteréhokoli zpracovaného zákona. Jsou to krátká volání společných skriptů `nastroje/odkazy_zakona.py` a `nastroje/pokryti_zakona.py`, číslo předpisu si vezmou z názvu složky. Která znění se mají projít, napiš do `P1/zneni.txt`, jinak se projdou všechna stažená. Počítej s desítkami označených řádků k posouzení. Opakované falešné poplachy řeš úpravou společného skriptu a pak pusť kontroly všech zákonů.

```bash
python -X utf8 zakony/<složka>/P1/odkazy.py
```

Skript čte odkazy dvakrát: podle údajů e-Sbírky o cíli odkazu a vlastním čtením prostého textu. e-Sbírka cíl neuvádí u každé značky. Značky bez údaje vypíše do `znacky_bez_udaje_o_cili.csv`; projdi je, bývají mezi nimi právě odkazy se sporným cílem. Kontroluje také dvojí označení, souvislé řady odstavců, písmen a bodů, poznámky pod čarou oběma směry a přílohy. Skončí chybou, dokud každý označený řádek nemá závěr v `P1/posouzeni.csv`:

```text
zneni;misto;odkaz;zaver;nalez;poznamka
2027-01-01;§ 193 odst. 2;§ 91 odst. 1;nález;N5;§ 91 zrušen stejnou novelou
```

Závěr je `nález`, `pozorování`, nebo `v pořádku`. **Každý řádek přečti v textu zákona, než ho posoudíš.** Použij `nastroje/zakon.py text "<ustanovení>" --zakon <číslo> --zneni <rok>`.

Jak rozlišit:

- **Falešný poplach** (skript odkaz špatně přečetl): oprav skript, neposuzuj ho jako „v pořádku“.
- **Pozorování:** přechodné ustanovení mířící na minulý stav, odkaz výslovně na starší znění, poznámka pod čarou bez značky.
- **Nález:** odkaz v živém ustanovení na něco, co ve stejném znění není.

**Hotovo, když:** skript skončí bez chyby a žádný řádek není posouzený jen proto, aby prošel.

## 3. P1: promítnutí novely

Úplné znění e-Sbírky je informativní, závazná je novela. Zkopíruj `P1/novela.py` ze stavebního zákona a uprav cestu k novele, článek s body a čtení článku o účinnosti.

```bash
python -X utf8 zakony/<složka>/P1/novela.py
```

U každého bodu ověří, že vkládaný text je ve znění, od kterého bod platí, že zrušený paragraf v něm není a že text s pozdější účinností není ve znění dřív. Neshody posuď v `P1/novela_posouzeni.csv`.

„Ověřeno“ tu znamená jen to, že slova z bodu jsou někde v cílovém ustanovení. Přesné místo ani odstranění nahrazených slov skript nehlídá, napiš to do mezí.

Potom pusť `P1/precislovani.py` (také ze stavebního zákona):

```bash
python -X utf8 zakony/<složka>/P1/precislovani.py
```

Ke každému pokynu „dosavadní … se označují jako …“ hledá odkazy na dotčená místa v ustanoveních, jejichž text se ve stejném znění nezměnil. Takový odkaz má cíl, jen jiný než dřív, a kontrola existence ho nevidí. Potřebuje i znění před novelou. Závěry patří do `P1/precislovani_posouzeni.csv`.

Projdi ručně také článek o účinnosti. **Dělená účinnost je nejčastější zdroj chyb:** bod, který platí dřív, odkazuje na ustanovení z bodu, který platí později.

## 4. Nálezy a citáty

Každý nález a pozorování má řádky v `P1/nalezy.csv`:

```text
nalez;soubor;zpusob;fragment;text
N5;283_2021_zneni_2027-01-01.fragmenty.json;obsahuje;1254564819;uhradit náklady uvedené v § 91 odst. 1
N5;283_2021_zneni_2027-01-01.fragmenty.json;paragraf_chybi;;§ 91
```

Způsoby jsou `obsahuje`, `neobsahuje`, `xhtml`, `paragraf_je` a `paragraf_chybi`. Ověřuje je `python -X utf8 zakony/citaty.py`. Citát opiš ze souboru, ne z paměti.

Nález zapiš do README zákona jako oddíl `### N<číslo>: <co je špatně>`: nahoře popis s citátem, pod ním karta se sedmi poli v pevném pořadí. Závazný popis polí je v `AGENTS.md`, oddíl Karta nálezu.

```markdown
- **Úroveň:** P1
- **Ustanovení a znění:** § 193 odst. 2 a zrušený § 91, znění od 1. 1. 2027
- **Trvání:** od 1. 1. 2027, trvá
- **Dopad:** Není určeno, které náklady má stavebník převzít.
- **Co s tím:** Nahradit odkaz výčtem nákladů.
- **Co mluví proti:** Odkaz může být míněn na § 91 v dřívějším znění. Text to neříká.
- **Jak se našel:** Vlastní čtení textu v `P1/odkazy.py`, citáty v `P1/nalezy.csv`.
```

- **Trvání:** dohledej, jestli vada byla už ve znění před novelou. Když trvá, napiš slovo „trvá“.
- **Co s tím:** změna textu, bez adresáta.
- **Co mluví proti:** nejsilnější námitka a co jsi neověřil. U trvajícího nálezu je povinná. Když námitka obstojí, je to pozorování, ne nález.

Kartu ověří `python -X utf8 zakony/karty.py`.

Vadu způsobenou novelou zapiš u zákona i u novely a propoj je odkazem. Čísla nálezů neměň, vedou na ně odkazy z jiných zpráv.

## 5. P2 a P3: soupis

Dřív než začneš modelovat, zjisti, co se v zákoně dá počítat. `P2/pokryti.py` projde každé ustanovení a spočítá lhůty, číselné meze, zmocnění a přestupky. Zapíše `P2/pokryti.csv` a `P3/lhuty.csv`. První čtyři sloupce `pokryti.csv` čte `nastroje/zakon.py souvislosti`, nech je.

Soupis není kontrola. Ve zprávě napiš, kolik ustanovení je porovnaných a kolik jen sepsaných.

## 6. Model, proces, důkazy (P2 až P4)

Vzorem je zákon o rozpočtových pravidlech územních rozpočtů (`zakony/250-2000-uzemni-rozpocty`), pro postup přes víc zákonů `situace/vystavba-vhcn`. Závazné podmínky jsou v `AGENTS.md`.

1. **Vyber část s jasným vstupem a výstupem**: částka, lhůta, většina, zařazení podle mezí. Co posuzuje člověk, je vstup. Když už ji počítá situace, model neopakuj a v přehledu na ni odkaž.
2. **Model** `jadro/Zakon<číslo>.lean`, u každé funkce ustanovení v komentáři. Zlomky zapisuj celými čísly (haléře, promile), ať se nic nezaokrouhlí potají.
3. **Kontrolní výpočet** `P2/kontrola.py` napiš z textu zákona, ne z modelu. Částky a lhůty čti z archivu přes `nastroje/text_zakona.py`, ať je opis zákona hlídaný. Zvol jiný postup výpočtu než v modelu. `radky()` vrací řádky „druh;vstupy;výsledek“, `VSTUPU` říká, kolik polí je vstup, `POPIS` jaké ustanovení a co se počítá.
4. **Přehrání** `P4/Prehrani<číslo>.lean` přečte vstupy ze souboru a vypíše stejné řádky z modelu.
5. **Věty** `P4/Vety<číslo>.lean`, před každou komentář `/-- … -/` běžnou češtinou, protože se z něj skládá přehled. Dokazuj, co má dopad: meze, skoky, komu pravidlo nic neurčí. Věta, která jen opakuje definici, za to nestojí.
6. **Řízení** `P3/prechody.csv` se sloupci `proces;z;do;podmínka;lhůta;ustanovení;citát`. Program ověří, že citát v ustanovení je a že z každého stavu vede cesta ke konci.

```bash
python -X utf8 nastroje/proces.py zakony/<složka>
python -X utf8 zakony/<složka>/overit.py lean <prázdná složka> --otisk --ulozit
```

Rozdíl mezi modelem a kontrolním výpočtem nejdřív dohledej v textu zákona. Když se mýlil kontrolní výpočet a opravíš ho podle modelu, napiš to do mezí.

## 7. Zpráva a zapojení

1. `P5/prehledy.py` (krátké volání `nastroje/prehledy_zakona.py`) složí přehledy úrovní a v README oddíl „Výsledky podle úrovní“. Úvod, nálezy a meze piš ručně. Čísla do nich neopisuj, a když jsou potřeba, hlídej je funkcí `v_readme` v `overit.py`.
2. `overit.py <lean> <prázdná složka>` pustí všechny kontroly a porovná je s uloženými výsledky, `--ulozit` je přepíše.
3. Doplň řádek do tabulky v hlavním `README.md`.
4. Doplň zákon do popisu skillu `dotazy-na-zakon` v `.agents/skills/` i `.claude/skills/`.
5. Zkontroluj odkazy z jiných zpráv na nadpisy, které jsi změnil.

```bash
python -X utf8 zakony/citaty.py
python -X utf8 zakony/karty.py
python -X utf8 nastroje/zkouska.py
python -X utf8 zakony/<složka>/overit.py lean <prázdná složka>
python -X utf8 zakony/<složka>/P5/prehledy.py
git diff --stat
```

**Hotovo, když:** všech pět projde a po `prehledy.py` se README nezmění.

## 8. Odevzdání

Změny ulož do větve. **Nahrání na GitHub, zveřejnění a jakékoli podání schvaluje člověk.** V popiscích commitů a ve společných souborech neuváděj číslo zákona ani jména klientů a úřadů.

## Na čem se dá spálit

- **Existující cíl není správný cíl.** Po vložení písmene se následující přečíslují a odkaz, který novela zapomněla opravit, míří o jedno vedle. Oba nejzávažnější posuny ve stavebním zákoně našla až kontrola přečíslování.
- **Značky e-Sbírky nejsou úplné.** Odkaz, který e-Sbírka nevyznačila, kontrola značek nevidí. Proto druhé čtení z textu.
- **Cíl odkazu může mířit do jiného znění.** e-Sbírka u odkazu uvádí znění cíle. Když je jiné než znění zdroje a ve zdrojovém znění cíl není, je to nález.
- **e-Sbírka nehlásí vlastní chyby skládání.** Údaj `maKonsolidacniKonflikty` byl nepravdivý i tam, kde v úplném znění chyběla slova z novely.
- **Dvojí označení** značí e-Sbírka příponou `:2` v úředním označení místa.
- **„m2)“ není poznámka pod čarou.** Horní index za jednotkou vynech.
- **„odstavci 1 písm. b) přílohy č. 2“** je odkaz do přílohy, ne do paragrafu, ve kterém stojí.
- **Soubory `.csv` z dřívějška mají konce řádků CRLF.** Při dopisování je zachovej, jinak se v rozdílu změní celý soubor.
- **Stahuj šetrně:** jedno znění jsou čtyři až pět dotazů, mezi stránkami vteřina.

## Co v kostře chybí

- [ ] Ověření odkazů na jiné předpisy (zatím se jen počítají).
- [ ] Stažení a kontrola prováděcích předpisů podle zmocnění.
- [ ] Čtení odkazů na části, hlavy a díly.
- [ ] Obecná verze `novela.py` a `precislovani.py`: článek s body, článek o účinnosti a seznam znění jsou teď zapsané pro jednu novelu.
- [ ] Kontrola přesného místa vložených slov a odstranění nahrazených slov.
- [ ] Posun odkazů po přečíslování staršími novelami (teď jen poslední novela).
- [ ] Postup pro dopady (P6) a pro porovnání s úředním formulářem.
