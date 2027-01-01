# Vyhláška č. 8/2021 Sb., Katalog odpadů: porovnání se seznamem odpadů EU

Znění od 1. 1. 2023, stav k 1. 1. 2027. Novější znění e-Sbírka nemá.

> Pracovní materiál. Neprošel právní kontrolou a není to úřední výklad.

**Katalog od 9. 11. 2026 neodpovídá seznamu odpadů EU. Chybí v něm nové kódy pro baterie a běžné alkalické baterie vede jako ostatní odpad, i když seznam EU je řadí mezi nebezpečné.** Do 8. 11. 2026 kódy seznamu EU odpovídaly úplně.

**Připravená oprava má podle nás chybu právě u alkalických baterií.** Návrh vyhlášky z listopadu 2026 doplňuje všechny chybějící kódy, ale u čísla 16 06 04 nechává odpad bez hvězdičky, tedy jako ostatní.

## Nálezy

### N1: V Katalogu chybí nové kódy pro baterie a alkalické baterie v něm nejsou nebezpečné

Seznam odpadů EU je závazný pro to, co je nebezpečný odpad (směrnice 2008/98/ES, čl. 7 odst. 1). Rozhodnutí (EU) 2025/934 v něm přepsalo kódy pro baterie a použije se „ode dne 9. listopadu 2026“. Seznam má dnes 880 druhů odpadu, Katalog 842 druhů.

| Co se liší | Kódy |
| --- | --- |
| v Katalogu chybí 42 kódů, z toho 28 nebezpečných | například 16 06 07* lithiové baterie, 20 01 43* lithiové baterie z domácností, 19 14 01* až 19 14 07* drť z baterií |
| v Katalogu zůstaly zrušené kódy | 16 06 05, 19 02 11*, 20 01 33* a 20 01 34 |
| odpad je v seznamu EU nebezpečný, v Katalogu ne | 16 06 04 alkalické baterie |

Všechny rozdíly jsou v [`kody.csv`](../541-2020-odpady/P2/kody.csv) u zákona o odpadech.

Ministerstvo předložilo 9. 11. 2026 návrh změny Katalogu s účinností od 1. 1. 2027. V e-Sbírce k tomu dni není. Návrh u čísla 16 06 04 mění jen název: „Odpadní alkalické baterie (neuvedené pod číslem 16 06 03)“. Hvězdičku, kterou má v rozhodnutí EU, nedoplňuje. Bez ní je odpad i v úplném znění s vyznačenými změnami, které ministerstvo k návrhu přiložilo. U ostatních nových kódů hvězdičky souhlasí.

- **Úroveň:** P1 a P2
- **Ustanovení a znění:** příloha č. 1, znění od 1. 1. 2023, a rozhodnutí 2000/532/ES ve znění rozhodnutí (EU) 2025/934
- **Trvání:** od 9. 11. 2026, trvá
- **Dopad:** Sběrny, obce a zpracovatelé nemají v české evidenci kód pro lithiové baterie. Alkalické baterie se podle Katalogu smějí vést a přepravovat jako ostatní odpad. Při přeshraniční přepravě může druhá strana použít jiný kód než česká evidence.
- **Co s tím:** Vydat změnu Katalogu a v návrhu u čísla 16 06 04 doplnit hvězdičku v kódu, ne jen změnit název.
- **Co mluví proti:** Nebezpečný je podle § 7 odst. 1 písm. a) zákona o odpadech i odpad, který má nebezpečné vlastnosti, ať ho Katalog řadí kamkoli. Konečné znění návrhu po připomínkách se nečetlo, chyba v něm už může být opravená. Vyhláška také mohla vyjít a v e-Sbírce ještě nebýt.
- **Jak se našel:** Skript `zakony/541-2020-odpady/P2/kody.py`, citáty v `P1/nalezy.csv`.

## Pozorování

**O1: Nepoužitelná léčiva jsou v Katalogu přísnější.** Čísla 18 01 09, 18 02 08 a 20 01 32 označuje Katalog jako nebezpečný odpad, seznam EU ne. Směrnice to státu dovoluje, když odpad nebezpečné vlastnosti má a stát to oznámí Komisi (čl. 7 odst. 2). Zda k oznámení došlo, se nezjišťovalo.

**O2: Návrh zavádí český kód 20 01 55 Multikomodita.** Má sloužit pro společný sběr plastů, kovů a nápojových kartonů. Seznam EU ho nemá, v ročním hlášení se proto má rozepsat do jiných kódů.

**O3: Poddruhy.** Katalog má navíc 39 osmimístných poddruhů, například pro jednotlivé kovy. Druhy EU jen dělí.

## Meze

- Porovnávaly se kódy a hvězdičky všech druhů. Názvy se porovnávaly jen u kódů, které se změnily.
- Pravidla pro zařazování, vzorkování a zkoušky odpadů (§ 4 až 9 a přílohy č. 2 až 8) se s předpisy EU neporovnávala.
- Návrh vyhlášky je z připomínkového řízení, [materiál KORNDZMTY7C9](https://www.hlidacstatu.cz/data/Detail/veklep/KORNDZMTY7C9). Neplatí a v archivu je jen pro srovnání.
