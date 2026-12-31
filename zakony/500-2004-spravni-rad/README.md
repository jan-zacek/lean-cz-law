# Zákon č. 500/2004 Sb., správní řád: hodnocení P0 až P5

Znění od 1. 7. 2025, stav k 31. 12. 2026.

> Pracovní materiál. Neprošel právní kontrolou, není to úřední výklad.

**Dva odkazy v zákoně nevedou, kam mají: jeden na odstavec, který neexistuje, druhý sám na sebe.** Cíl je v obou případech zřejmý. Ve lhůtách kontrola rozpor nenašla.

Model přepisuje do Leanu počítání lhůt (§ 40) včetně svátků a z něj konec lhůty pro rozhodnutí (§ 71), odvolání (§ 83 a 84), předání spisu (§ 88) a přezkum (§ 96). Žádost a odvolání, nečinnost a přezkum jsou zapsané jako tabulky řízení.

## Nedostatky v předpisu

### N1: Odkaz na odstavec 1 v paragrafu bez odstavců

§ 116 odst. 2 odkazuje na „§ 115 odst. 1 písm. c)“. § 115 má jen písmena, odstavce ne.

- **Úroveň:** P1
- **Ustanovení a znění:** § 116 odst. 2 a § 115, znění od 1. 7. 2025
- **Trvání:** zjištěno ve znění od 1. 7. 2025, trvá
- **Dopad:** Žádný, cíl je zřejmý.
- **Co s tím:** Vypustit „odst. 1“ při nejbližší změně.
- **Co mluví proti:** Cíl je jednoznačný, jde jen o formální nepřesnost.
- **Jak se našel:** Kontrola odkazů v situaci [výstavba sítí](../../situace/vystavba-vhcn/P1/), citát v [`P1/nalezy.csv`](P1/nalezy.csv).

### N2: Odstavec o elektronické podatelně odkazuje sám na sebe

§ 37 odst. 7 říká, co nastane, když „nedojde k uzavření veřejnoprávní smlouvy podle odstavce 7“. Smlouvu s obcí s rozšířenou působností ale upravuje odstavec 6.

- **Úroveň:** P1
- **Ustanovení a znění:** § 37 odst. 6 a 7, znění od 1. 7. 2025
- **Trvání:** zjištěno ve znění od 1. 7. 2025, trvá
- **Dopad:** Žádný věcný, jiná smlouva v paragrafu není.
- **Co s tím:** V § 37 odst. 7 nahradit „odstavce 7“ slovy „odstavce 6“.
- **Co mluví proti:** Cíl je jednoznačný, jde jen o formální nepřesnost, nejspíš po přečíslování odstavců. Starší znění kontrola nečetla.
- **Jak se našel:** Vlastní čtení textu v [`P1/odkazy.py`](P1/odkazy.py), citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

## Vlastnosti, které plynou ze zákona

- **Vadné poučení odvolací lhůtu nikdy nezkrátí.** Oprava poučení oznámená po 75. dni ji ale už neprodlouží, strop 90 dnů platí i pro ni (§ 83 odst. 2).
- **O Vánocích se lhůta může posunout až o pět dnů.** Konec připadající na 24. 12. 2025 se posouval na 29. 12. 2025.

## Pozorování

**O1: Poznámky pod čarou.** Poznámka č. 43 je v úplném znění dvakrát, na poznámky č. 30 a 42 už žádné ustanovení neodkazuje.

## Výsledky podle úrovní

<!-- Tabulku skládá P5/prehledy.py z výsledků kontrol. -->

| Úroveň | Co se kontrolovalo | Výsledek |
| --- | --- | --- |
| [P0 Archiv](P0/) | 4 soubory, znění: vyhlášené, 1. 7. 2025 | otisky v manifestu |
| [P1 Odkazy](P1/) | stavba textu a 419 vnitřních odkazů ve znění od 1. 7. 2025, čtené dvakrát | N1, N2 |
| [P2 Význam](P2/) | 10 227 případů modelu proti výpočtu z textu, 6 z 183 ustanovení aspoň zčásti | bez nálezu |
| [P3 Proces](P3/) | 23 přechodů v 3 řízeních, soupis 60 lhůt | žádná slepá ulička |
| [P4 Důkazy](P4/) | 9 vět o modelu | vše dokázáno |

## Meze

- Zda lhůta začala běžet, tedy zda bylo doručeno a řízení zahájeno, je vstup. Doručování model nepočítá.
- Zákon výslovně neříká, zda se desátý den pro doručení fikcí (§ 24) posouvá na pracovní den. Model tuto otázku neřeší.
- Přerušení a stavení lhůt, prodloužení usnesením a zvláštní lhůty v jiných zákonech jsou mimo model.
