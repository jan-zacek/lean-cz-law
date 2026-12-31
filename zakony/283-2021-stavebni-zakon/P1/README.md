<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P1 Odkazy: vede každý odkaz na existující ustanovení?

**Ne. Jedenáct nálezů, čtyři z nich trvají i po 1. 1. 2027.** Dva nejzávažnější by kontrola značek e-Sbírky sama nenašla: odkaz na zrušený § 91 v § 193 odst. 2 značku nemá a odkaz v § 277 odst. 2 cíl má, jen po přečíslování jiný.

## Co se kontrolovalo

| Znění od | Částí textu | Paragrafů | Poznámek pod čarou | Údajů e-Sbírky o cíli odkazu | Cílů vnitřních odkazů přečtených z textu | Označených řádků |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. 12. 2026 | 3 424 | 340 | 62 | 1 098 | 849 | 11 |
| 1. 1. 2027 | 3 296 | 337 | 77 | 1 220 | 648 | 14 |
| 1. 1. 2028 | 3 301 | 337 | 77 | 1 222 | 650 | 13 |

Odkazy se čtou dvakrát a nezávisle. Jednou podle značek, které do textu vložila e-Sbírka, a podle cíle, který k nim sama uvádí. Podruhé vlastním čtením prostého textu, které najde i odkaz bez značky. Vedle toho se kontroluje stavba: dvojí označení, souvislé řady odstavců, písmen a bodů, poznámky pod čarou oběma směry a přílohy.

e-Sbírka neuvádí cíl u každé značky. V lednovém znění je 618 značek vnitřních odkazů a u 14 z nich údaj o cíli chybí, v prosincovém u 16 z 694. První čtení je nevidí, vypisuje je [`znacky_bez_udaje_o_cili.csv`](znacky_bez_udaje_o_cili.csv). Patří mezi ně odkazy z nálezů N1, N2, N4 a N10 i z pozorování O1, O3 a O4. U ostatních cíl existuje a při ručním čtení na něm nebylo nic nápadného.

Každý řádek, který kontrola označí, musí mít závěr v [`posouzeni.csv`](posouzeni.csv), jinak [`odkazy.py`](odkazy.py) skončí chybou. Po sloučení stejných řádků jich je 32: 13 patří k nálezům, 17 k pozorováním a 2 jsou v pořádku. Stejný nedostatek má řádek v každém znění, ve kterém trvá, proto je řádků víc než nálezů. Rozsah „§ 172 až 181“ se počítá jako deset cílů.

## Odkazy na přečíslovaná místa

Novela č. 215/2026 Sb. obsahuje 63 pokynů typu „dosavadní písmena e) a f) se označují jako písmena f) a g)“. [`precislovani.py`](precislovani.py) ke každému hledá odkazy na dotčená místa v ustanoveních, jejichž text se ve stejném znění nezměnil. Čte údaje e-Sbírky o cílech i prostý text. Označil 21 řádků, z toho 19 v prosincovém a 2 v lednovém znění. Jsou to nálezy [N10](../README.md#n10-výjimky-ze-svépomoci-míří-v-prosinci-na-jiné-stavby) a [N9](../README.md#n9-odkaz-v--277-odst-2-míří-po-přečíslování-na-jiné-podmínky), závěry jsou v [`precislovani_posouzeni.csv`](precislovani_posouzeni.csv).

## Promítnutí novely do úplného znění

[`novela.py`](novela.py) prošel 742 bodů čl. I novely č. 215/2026 Sb. Z nich 135 platí už od 1. 12. 2026 a 3 až od 1. 1. 2028.

| Výsledek | Bodů |
| --- | ---: |
| slova z bodu jsou v cílovém ustanovení ve znění, od kterého bod platí | 561 |
| nový text ve znění chybí | 1 |
| nedá se ověřit strojově | 180 |

Chybějící text je nález [N8](../README.md#n8-v-úplném-znění--230-odst-2-chybějí-slova-z-novely). Dva nové odstavce, které byly v prosincovém znění dřív, než jejich bod platí, se ukázaly jako přesun stejného textu z jiného paragrafu ([`novela_posouzeni.csv`](novela_posouzeni.csv)).

## Meze

- Kontrola pozná odkaz bez cíle a odkaz na místo přečíslované novelou č. 215/2026 Sb. Jiný věcně špatný cíl nepozná.
- Kontrola přečíslování nečte pokyny k částem, hlavám, dílům a oddílům (5 z 68 pokynů) a čtení prostého textu v ní rozumí jen obvyklým tvarům odkazu.
- U promítnutí novely se neověřuje přesné místo vložených slov ani odstranění nahrazených slov.
- Vlastní čtení rozumí paragrafům, odstavcům, písmenům, bodům, výčtům a rozsahům. Odkazy na části, hlavy a díly a slovní odkazy („předchozí věta“) nečte.
- Odkaz bez značky e-Sbírky se pokládá za odkaz na jiný předpis, když za ním následuje jeho název. Méně obvyklý název může takový odkaz zařadit špatně.
- 472 odkazů na jiné předpisy se neověřovalo.


---

[Zpět na hodnocení zákona](../README.md)
