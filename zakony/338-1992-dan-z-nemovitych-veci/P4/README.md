<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co platí pro všechny vstupy?

**Všech 29 nových vět prošlo.** 16 platí obecně, 13 jsou protipříklady na konkrétních číslech. K tomu patří 76 původních vět v [jádře](../jadro/).

## Protipříklady, které ukazují problém modelu

| Věta | Co ukazuje | Nález |
| --- | --- | --- |
| `zakon_vs_vzor` | Zvýšení daně spolu s osvobozením: zákon 357 Kč, model a vzor 358 Kč. | [N3](../README.md#n3-zaokrouhlení-zvýšení-daně-za-podnikání) |
| `garaz_L_a_V_projde` | Garáž-budova (L) a garáž-jednotka (V) na jednom listu projdou, vzor vyžaduje stejný předmět daně. | [N6](../README.md#co-upravit-v-modelu) |
| `dum_a_prislusenstvi_projde` | Dům (H) a příslušenství (I) na jednom listu také projdou. | [N6](../README.md#co-upravit-v-modelu) |
| `zemedelska_jednotka_odmitnuta` | Zemědělská jednotka s prostorem pro jiné podnikání: § 11a odst. 2 dává rozdíl 14,50 Kč/m², jádro vstup odmítne. | [N7](../README.md#co-upravit-v-modelu) |
| `osvobozeny_podil_90` | Plně osvobozený podíl s volbou .separate: jádro vyměří 90 Kč, § 15 odst. 4 osvobozené podíly vyjímá. | [N5](../README.md#co-upravit-v-modelu) |
| `prazdna_historie` | Prázdná historie je dvojznačná: buď chybí údaj, nebo se stavba začala užívat až po 1. 1. 2027 a není dokončená. Pro období 2027 taková stavba předmětem daně není (§ 7 odst. 1 písm. a)), jádro přesto vrátí novou plochu. | [N8](../README.md#co-upravit-v-modelu) |

## Skoky, které plynou ze zákona

Nejde o chyby modelu. Malá změna vstupu tu mění daň nečekaně.

| Věta | Co ukazuje |
| --- | --- |
| `vetsi_dum_nizsi_dan` | Větší dům, nižší daň: 120 m² s patrem 80,10 m² platí 3 969 Kč, 121 m² se stejným patrem 2 859 Kč. |
| `tisici_prvni_obyvatel` | Tisící první obyvatel zvedne daň z bytu 70 m² o 40 %. |
| `mc_vyradi_vyssi_ku` | § 12 odst. 6: nízký koeficient městské části vyřadí vyšší koeficient katastru. |
| `skupina_proti_obci_a_ku` | § 12 odst. 5 a 7: nižší koeficient skupiny nahradí koeficient celé obce, proti koeficientu katastru ale platí ten vyšší. |
| `zemedelec_splatnost` | Zemědělec: daň 5 000 Kč je splatná 31. 5., daň 5 001 Kč až od 31. 8. |
| `ctyri_spoluvlastnici` | Čtyři spoluvlastníci pozemku (50 Kč) a domu (200 Kč): společně 250 Kč, samostatně 720 Kč. |
| `den_dokonceni` | Stavba se změnou dokončenou 1. 1. přejde na nová pravidla týž rok, dokončenou 2. 1. až další rok. |

## Obecné věty

| Věta | Co říká |
| --- | --- |
| `sazba_presna` | Tarif s koeficientem velikosti vychází vždy na celé haléře: ř. 316 nikdy nezaokrouhluje. |
| `zvyseni_rozdil` | Zaokrouhlení zvýšení zvlášť (vzor, EPO) proti zaokrouhlení součtu (§ 11d odst. 3): před inflačním koeficientem se liší nejvýš o 1 Kč, a to vždy nahoru. |
| `bez_zvyseni_shoda` | Bez zvýšení (i = 0) dávají zákon a vzor totéž. |
| `bez_osvobozeni_shoda` | Bez nároku na osvobození (e = 0) dávají zákon a vzor totéž. |
| `settle_eq` | Obecný přepis výpočtu listu se shoduje s modelem. |
| `settleG_dan` | Co přesně počítá settle, když uspěje. |
| `dan_neklesa_s_vychozi` | Vyšší výchozí daň nikdy nevede k nižší výsledné dani (stejný list, stejné koeficienty). |
| `osvobozeni_nezvysuje` | Vyšší nárok na osvobození nikdy daň nezvýší. |
| `inflace_nesnizuje` | Vyšší inflační koeficient nikdy daň nesníží. |
| `mk_v_mezich` | Použitý místní koeficient leží vždy v zákonných mezích, pokud prošla validace vstupu. |
| `mk_omezeny` | U vybrané zemědělské půdy, trvalých travních porostů a nevyužitelných ploch nejvýš 1,5 (§ 12 odst. 2). |
| `samostatne_ne_levneji` | Samostatné podání nikdy nezlevní: minimum jen přidává. |

Zbylé 4 věty jsou pomocné: `ceil_le`, `portion_mono`, `mez_max`, `mez_co`.

## Jak důkazy číst

- Obecná věta platí pro libovolné vstupy, ne jen pro testované.
- Důkaz se týká modelu. Neříká, že model správně vykládá zákon.
- Důkazy neobsahují `sorry` ani `native_decide`. 7 vět nepoužívá žádný axiom, ostatní jen standardní axiomy Leanu (`propext`, `Classical.choice`, `Quot.sound`).

## Soubory

| Soubor | Co v něm je |
|---|---|
| [`Overeni.lean`](Overeni.lean) | znění vět a důkazy |
| [`vysledek.json`](vysledek.json) | seznam vět a axiomů, které používají |
| [`over.py`](over.py) | přeloží důkazy a zkontroluje axiomy |

---

[Zpět na závěrečnou zprávu](../README.md)
