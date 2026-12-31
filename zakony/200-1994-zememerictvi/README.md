# Zákon č. 200/1994 Sb., o zeměměřictví: hodnocení P0 až P5

Znění od 3. 12. 2026 a od 1. 1. 2027, stav k 31. 12. 2026.

> Pracovní materiál. Neprošel právní kontrolou, není to úřední výklad.

**Veřejnost smí nahlížet do rejstříku autorizovaných inženýrů „v rozsahu podle odstavce 1 písm. a), b), f) a g)“, odstavec 1 ale žádná písmena nemá.**

Model přepisuje do Leanu meze pokut a promlčení (§ 17a a 17b) a doby, po kterých lze znovu žádat o autorizaci (§ 16g a 16i). Udělení, pozastavení a odejmutí autorizace je zapsané jako tabulka řízení.

## Nedostatek v předpisu

### N1: Rozsah nahlížení do rejstříku odkazuje na písmena, která nejsou

§ 16h odst. 5 dává každému právo nahlížet na údaje „v rozsahu podle odstavce 1 písm. a), b), f) a g)“. Odstavec 1 má jedinou větu: rejstřík je veřejný. Seznam údajů s písmeny je v odstavci 2.

- **Úroveň:** P1
- **Ustanovení a znění:** § 16h odst. 1, 2 a 5, znění od 3. 12. 2026 a od 1. 1. 2027
- **Trvání:** zjištěno ve znění od 3. 12. 2026, trvá
- **Dopad:** Podle doslovného textu není určeno, které údaje veřejnost uvidí. Ze seznamu v odstavci 2 by to bylo jméno, adresa, rozsah a datum autorizace a číslo položky, ne datum narození ani číslo dokladu.
- **Co s tím:** V § 16h odst. 5 nahradit slova „odstavce 1“ slovy „odstavce 2“.
- **Co mluví proti:** Cíl se dá dovodit, písmena a), b), f) a g) má v tomto paragrafu jen odstavec 2 a jejich obsah k veřejnému nahlížení sedí. Kdy odkaz vznikl, kontrola nezjišťovala.
- **Jak se našel:** Vlastní čtení textu v [`P1/odkazy.py`](P1/odkazy.py), citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

## Pozorování

**O1: Přechodné ustanovení odkazuje na zrušený § 13.** § 18 odst. 2 přiznává dřívějším držitelům oprávnění rozsah „uvedený v § 13 odst. 1“. § 13 zrušil bod 23 zákona č. 88/2023 Sb. (dohledáno 29. 12. 2026, mimo archiv). Ustanovení se týká oprávnění z minulosti a zákon č. 88/2023 Sb. má pro převod oprávnění vlastní pravidla, takže o vadu jít nemusí.

**O2: Poznámky pod čarou bez značky.** Na poznámky č. 6 a 7 už žádné ustanovení neodkazuje.

**O3: Ztráta bezúhonnosti autorizaci neukončí.** Bezúhonnost je podmínkou udělení (§ 16f odst. 3 písm. d), mezi důvody odejmutí v § 16i odst. 2 ale není. Odsouzení za trestný čin spáchaný při výkonu činnosti autorizaci jen pozastaví, a to na dobu výkonu trestu (§ 16i odst. 6 písm. a). Odejmout ji může disciplinární opatření, takže to může být záměr.

## Výsledky podle úrovní

<!-- Tabulku skládá P5/prehledy.py z výsledků kontrol. -->

| Úroveň | Co se kontrolovalo | Výsledek |
| --- | --- | --- |
| [P0 Archiv](P0/) | 6 souborů, znění: vyhlášené, 3. 12. 2026, 1. 1. 2027 | otisky v manifestu |
| [P1 Odkazy](P1/) | stavba textu a 115 vnitřních odkazů ve znění od 1. 1. 2027, čtené dvakrát | N1 |
| [P2 Význam](P2/) | 1 524 případů modelu proti výpočtu z textu, 5 z 48 ustanovení aspoň zčásti, část v situaci [výstavba sítě s velmi vysokou kapacitou](../../situace/vystavba-vhcn/) | bez nálezu |
| [P3 Proces](P3/) | 18 přechodů v 2 řízeních, soupis 34 lhůt | žádná slepá ulička |
| [P4 Důkazy](P4/) | 5 vět o modelu, další v situaci [výstavba sítě s velmi vysokou kapacitou](../../situace/vystavba-vhcn/P4/) | vše dokázáno |

## Meze

- Výši pokuty v daném případě určuje úřad, model počítá jen horní mez.
- Technické požadavky na zeměměřické činnosti, státní mapová díla a údaje podle § 4b posuzuje člověk nebo situace výstavba sítí.
