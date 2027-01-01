# Zákon č. 541/2020 Sb., o odpadech: hodnocení P0 až P5

Znění od 1. 7. 2025 a od 1. 1. 2027, stav k 1. 1. 2027.

> Pracovní materiál. Neprošel právní kontrolou a není to úřední výklad.

**Kontrola našla třináct nedostatků a všechny platí i od 1. 1. 2027. Sedm jsou chybné nebo zastaralé odkazy a rozpory v textu, šest se týká výpočtu, mezí a lhůt.**

**Největší dopad má nejspíš nález N3. Zákon neříká, do které sazby skládkovacího poplatku patří odpad, který odpovídá dvěma popisům zároveň.** Vyhláška řadí deset druhů odpadu, například strusku, mezi technologické i mezi recyklovatelné. Za tunu se pak v roce 2027 platí 45 Kč, nebo 1 700 Kč.

Další nálezy s penězi: zákon neříká, které tuny technologického materiálu jsou osvobozené (N4), a neumožňuje potrestat provozovatele skládky, který neověřuje výhřevnost, na níž sazba závisí (N13). Tři skutkové podstaty přestupků míří na zrušená ustanovení (N1 a N2), jednu další její adresát nemůže naplnit (N6).

Dobrá zpráva: všech 216 skutkových podstat má právě jednu horní hranici pokuty a právě jedno pravidlo, který úřad je projedná. Rozdělení poplatku nic neztratí a sleva pro obce nemá při překročení limitu skok.

Model přepisuje do Leanu poplatek za ukládání odpadů na skládku a jeho rozdělení (§ 105 až 110, příloha č. 9), nižší sazbu pro komunální odpad obce (§ 157, příloha č. 12), rezervu na rekultivaci (§ 42), cíl třídění (§ 59), meze pro zdravotnický odpad a roční hlášení (§ 90 a 95), finanční záruku (příloha č. 8), stanovisko inspekce (§ 142) a všechny přestupky s pokutami, úřady a dělením výnosu (§ 117 až 124). Povolení zařízení, obchodování, nezákonně soustředěný odpad, poplatek a stanovisko jsou zapsané i jako tabulky řízení.

## Co se mění od 1. 1. 2027

Text mění novela č. 215/2026 Sb. (článek LXXV). V úplném znění je promítnutá, kontrola neshodu nenašla.

- **Stavební úřad** přebírá posouzení odpadů u povolovaných staveb (§ 146a). Stavebník mu po dokončení posílá doklady o naložení s materiály (§ 93a). Dosud je dostával obecní úřad obce s rozšířenou působností.
- **Závazná stanoviska** obce s rozšířenou působností k terénním úpravám a odstranění stavby končí (§ 146 odst. 3).

Čísla se mění i bez novely, podle let v přílohách č. 9 a 12:

| V roce | Využitelný odpad, Kč/t | Zbytkový odpad, Kč/t | Podíl obce z využitelného odpadu | Nižší sazba pro obec, kg na obyvatele |
| --- | ---: | ---: | ---: | ---: |
| 2026 | 1 600 | 600 | 26 % | 150 |
| 2027 | 1 700 | 600 | 24 % | 140 |

## Nálezy

### N1: Dva přestupky odkazují na zrušené ustanovení o zadrženém odpadu

Přestupku se dopustí, kdo „nakládá se zadrženým odpadem nebo dopravním prostředkem v rozporu s § 138 odst. 2“. Tak to stojí u fyzických osob (§ 117 odst. 2 písm. h)) i u firem (§ 121 odst. 4 písm. f)). § 138 ale zrušil zákon č. 218/2025 Sb.: „§ 138 a 139 se včetně nadpisů zrušují.“ Přestupky ta novela nechala beze změny.

Zrušený odstavec dovoloval celnímu úřadu nechat zadržený odpad u osoby, které ho zadržel. Ta ho nesměla zničit ani s ním jinak nakládat. Zadržení se nově řídí zákonem o Celní správě (§ 137).

- **Úroveň:** P1
- **Ustanovení a znění:** § 117 odst. 2 písm. h), § 121 odst. 4 písm. f) a zrušený § 138, znění od 1. 7. 2025 i od 1. 1. 2027
- **Trvání:** od 1. 7. 2025, trvá
- **Dopad:** Pokuta do 200 000 Kč pro fyzickou osobu a do 10 000 000 Kč pro firmu stojí na povinnosti, kterou zákon už neobsahuje. Kdo zadržený odpad odveze, toho podle těchto dvou ustanovení zřejmě nelze potrestat.
- **Co s tím:** Odkázat na ustanovení zákona o Celní správě, které zákaz nově obsahuje, nebo obě písmena zrušit.
- **Co mluví proti:** Zákon o Celní správě může mít vlastní přestupek se stejným účinkem. V archivu není a neověřoval se.
- **Jak se našel:** Kontrola odkazů v `P1/odkazy.py`, citáty v `P1/nalezy.csv`.

### N2: Přestupek u mobilního sběru odkazuje na odstavec, který se přesunul jinam

Zákaz přebírat odpad do mobilního zařízení při přeshraniční přepravě byl v § 32 odst. 5. Zákon č. 218/2025 Sb. ho odtud zrušil a zapsal do § 47 odst. 8. Přestupek provozovatele zařízení dál mluví o jednání „v rozporu s § 32 odst. 5“.

- **Úroveň:** P1
- **Ustanovení a znění:** § 119 odst. 2 písm. h), § 47 odst. 8 a zrušený § 32 odst. 5, znění od 1. 7. 2025 i od 1. 1. 2027
- **Trvání:** od 1. 7. 2025, trvá
- **Dopad:** Zákaz platí, ale pokuta do 10 000 000 Kč míří na odstavec, který neexistuje. Pokutovaný provozovatel má snadnou námitku.
- **Co s tím:** V § 119 odst. 2 písm. h) nahradit „§ 32 odst. 5“ slovy „§ 47 odst. 8“.
- **Co mluví proti:** Přestupek zakázané jednání popisuje i vlastními slovy, takže úřad může tvrdit, že chybné číslo nevadí. Judikatura se nehledala.
- **Jak se našel:** Kontrola odkazů v `P1/odkazy.py`, citáty v `P1/nalezy.csv`.

### N3: Odpad může patřit do dvou sazeb poplatku a zákon neříká, která platí

Základ poplatku tvoří pět dílčích základů (§ 106 odst. 1). Navzájem se vylučují jen částečně: nebezpečné odpady vyjímají azbest a sanační odpady, zbytkové jsou ty „neuvedené“ jinde. Odpady „vymezené v § 40 odst. 1“, tedy i ty, které je „možné účelně recyklovat“, ale výjimku nemají.

Že to není jen teorie, ukazují seznamy ve vyhlášce č. 273/2021 Sb. V příloze č. 4 bodu E je 107 recyklovatelných odpadů a v příloze č. 52 je 27 technologických. Deset druhů je v obou, například škvára a struska ze spalování (10 01 01) nebo nezpracovaná struska (10 02 02). Mezi recyklovatelnými je také 24 nebezpečných odpadů. Celý výpis je v [`P2/seznamy.csv`](P2/seznamy.csv).

| Odpad v obou popisech, rok 2027 | První sazba | Druhá sazba | Součet obou |
| --- | ---: | ---: | ---: |
| technologický a recyklovatelný | 45 Kč/t | 1 700 Kč/t | 1 745 Kč/t |
| nebezpečný a recyklovatelný | 2 000 Kč/t | 1 700 Kč/t | 3 700 Kč/t |

- **Úroveň:** P2 a P4
- **Ustanovení a znění:** § 106 odst. 1 a 2, § 40 odst. 1 a příloha č. 9, znění od 1. 7. 2025 i od 1. 1. 2027, a vyhláška č. 273/2021 Sb., § 15, § 77, příloha č. 4 bod E a příloha č. 52, znění od 1. 1. 2027
- **Trvání:** od 1. 1. 2021, trvá
- **Dopad:** U tuny strusky jde v roce 2027 o rozdíl 1 655 Kč. Týká se to provozovatelů skládek, hutí a tepláren a také obcí: z technologického odpadu dostane obec celý výnos, z využitelného 24 %.
- **Co s tím:** Určit v § 106 pořadí, například že technologický a nebezpečný odpad se do využitelných nepočítá. Stejně to už řeší § 157, který píše „s výjimkou nebezpečných odpadů“.
- **Co mluví proti:** Technologickým odpadem je podle § 106 odst. 2 jen ten, „který není možné ani po úpravě využít“. Kdo to bere doslova, recyklovatelnou strusku za technologickou neuzná, ale pak je zbytečně v příloze č. 52. Vyhláška také u recyklovatelných odpadů připouští výjimku, když zpracování neodpovídá předpisům. Součet obou sazeb nejspíš nikdo nepožaduje. Metodika fondu a praxe skládek se nečetly.
- **Jak se našel:** Model § 106 v `jadro/`, věty `dva_zaklady_technologicky`, `dva_zaklady_nebezpecny` a `sazby_prekryvu` v `P4/Vety541.lean`, seznamy porovnává `P2/seznamy.py`, citáty v `P1/nalezy.csv`.

### N4: Zákon neříká, které tuny technologického materiálu jsou bez poplatku

Materiál na technické zabezpečení skládky je osvobozený „až do 25 % celkové hmotnosti odpadů uložených na skládku v poplatkovém období“. Když ho skládka použije víc a pochází z odpadů s různými sazbami, záleží na tom, které tuny se osvobodí. Zákon to neurčuje.

Příklad: skládka za čtvrtletí roku 2027 uloží 10 000 t odpadu. Materiálu je z toho 3 000 t, a to 1 000 t nebezpečného a 2 000 t zbytkového odpadu. Osvobozeno je 2 500 t.

| Které tuny se osvobodí přednostně | Zpoplatněno | Poplatek za materiál |
| --- | --- | ---: |
| nebezpečné | 500 t po 600 Kč | 300 000 Kč |
| zbytkové | 500 t po 2 000 Kč | 1 000 000 Kč |

- **Úroveň:** P2 a P4
- **Ustanovení a znění:** § 105 odst. 2 a § 106 odst. 1, znění od 1. 7. 2025 i od 1. 1. 2027
- **Trvání:** od 1. 1. 2021, trvá
- **Dopad:** V příkladu jde o 700 000 Kč za čtvrtletí u jedné skládky. Na volbě závisí i to, kolik dostane obec a kolik fond.
- **Co s tím:** Stanovit, že se osvobození rozdělí mezi sazby v poměru hmotností, nebo že rozhoduje pořadí uložení.
- **Co mluví proti:** Skládka, která se do 25 % vejde nebo používá materiál jedné sazby, problém nemá. To druhé dokazuje věta `stejna_sazba_bez_rozdilu`. Vyúčtovací formulář ani judikatura k nejasným daňovým ustanovením se nečetly.
- **Jak se našel:** Model § 105 v `jadro/`, věty `osvobozeni_2500` a `osvobozeni_dva_vysledky` v `P4/Vety541.lean`, citáty v `P1/nalezy.csv`.

### N5: Domněnka, že zboží není odpadem, může nastat dřív, než inspekci uplyne lhůta

Celní úřad se v pochybnostech ptá inspekce, zda je zboží odpadem. Inspekce má odpovědět „ve lhůtě 3 pracovních dnů ode dne doručení žádosti“. Když celní úřad stanovisko nemá „ve lhůtě 5 dnů od odeslání žádosti“, má se za to, že zboží odpadem není. Jedna lhůta běží v pracovních dnech od doručení, druhá v kalendářních od odeslání.

| Žádost odeslaná | Doručená | Inspekce má čas do | Pět dnů uplyne |
| --- | --- | --- | --- |
| čtvrtek | čtvrtek | úterý | úterý |
| čtvrtek | pátek | středa | úterý |
| čtvrtek, v pondělí je svátek | čtvrtek | středa | úterý |

Celní úřad navíc může inspekci lhůtu prodloužit, pětidenní lhůtu to ale podle textu neposune.

- **Úroveň:** P3 a P4
- **Ustanovení a znění:** § 142 odst. 2 a 3, znění od 1. 7. 2025 i od 1. 1. 2027
- **Trvání:** od 1. 1. 2021, trvá
- **Dopad:** Inspekce odpoví včas, že jde o odpad, ale domněnka už den platí a zásilka mohla být propuštěna.
- **Co s tím:** Navázat domněnku na marné uplynutí lhůty pro inspekci, včetně prodloužení.
- **Co mluví proti:** Když žádost dojde v den odeslání a není svátek, lhůty se nepřekříží. To platí pro každý den v týdnu, dokazuje to věta `stanovisko_vcas_bez_svatku`. Jak často žádost dojde až další den, se nezjišťovalo. Počítání lhůt podle správního řádu by mohlo konec pětidenní lhůty posunout z víkendu na pondělí, v tabulce ale o víkend nejde.
- **Jak se našel:** Model § 142 v `jadro/`, věty `domnenka_predbehne` a `domnenka_predbehne_svatek` v `P4/Vety541.lean`, citáty v `P1/nalezy.csv`.

### N6: Chovatel zvířat má být potrestán jako původce odpadu, kterým podle zákona není

Přestupku podle § 118 odst. 2 se dopustí firma „jako původce odpadu ze zdravotní nebo veterinární péče“. Písmeno e) sem řadí i chovatele, který „nakládá s odpadem v rozporu s poučením podle § 89 odst. 4“. Poučení dostává chovatel při ošetření v místě ustájení. Právě pro tento případ ale § 89 odst. 4 říká, že původcem „je poskytovatel veterinární péče“.

- **Úroveň:** P2
- **Ustanovení a znění:** § 118 odst. 2 písm. e) a § 89 odst. 4, znění od 1. 7. 2025 i od 1. 1. 2027
- **Trvání:** od 1. 1. 2021, trvá
- **Dopad:** Farma, která poučení poruší, není původcem tohoto odpadu. Podle doslovného textu na ni proto písmeno e) s pokutou do 10 000 000 Kč nedopadá. U chovatele, který nepodniká, problém není, § 117 odst. 2 písm. g) původce nezmiňuje.
- **Co s tím:** Přesunout písmeno e) do § 121, který platí pro každou firmu bez ohledu na to, zda je původcem.
- **Co mluví proti:** Záměr je zřejmý a úřad může slova „jako původce“ u tohoto písmene pominout. Jestli to u trestání obstojí, se nezjišťovalo.
- **Jak se našel:** Čtení skutkových podstat při sestavování modelu § 117 až 123, citáty v `P1/nalezy.csv`.

### N7: Při přesně 10 tunách zdravotnického odpadu neplatí žádné pravidlo

Kdo nakládá „s více než 10 tunami“ odpadu ze zdravotní nebo veterinární péče ročně, potřebuje odborně způsobilou osobu (§ 90 odst. 1). Kdo „s méně než 10 tunami“, musí proškolit zaměstnance (§ 90 odst. 4). Přesně 10 tun nemá ani jedno.

- **Úroveň:** P2 a P4
- **Ustanovení a znění:** § 90 odst. 1 a 4, znění od 1. 7. 2025 i od 1. 1. 2027
- **Trvání:** od 1. 1. 2021, trvá
- **Dopad:** Skoro žádný. Jde o jediné množství, které se v praxi trefí jen náhodou.
- **Co s tím:** V § 90 odst. 4 napsat „nejvýše 10 tunami“.
- **Co mluví proti:** Nikdo rozumný z toho nevyvodí, že při 10 tunách povinnosti odpadají. Záleží i na zaokrouhlení evidence.
- **Jak se našel:** Věta `mezera_10_tun` v `P4/Vety541.lean`, citáty v `P1/nalezy.csv`.

### N8: Povinnost má lhůtu 30 dnů, pokuta hrozí už za neprodlené neohlášení

Vlastník lehce kontaminovaného zařízení s polychlorovanými bifenyly ohlašuje změny ministerstvu „do 30 dnů poté, co ke změně došlo“ (§ 83 odst. 1). Přestupkem je, když je neohlásí „neprodleně poté, co ke změně došlo“.

- **Úroveň:** P1
- **Ustanovení a znění:** § 83 odst. 1 a § 121 odst. 3 písm. o), znění od 1. 7. 2025 i od 1. 1. 2027
- **Trvání:** od 1. 1. 2021, trvá
- **Dopad:** Kdo ohlásí změnu dvacátý den, povinnost splnil, ale podle slov přestupku mohl být potrestán pokutou do 10 000 000 Kč.
- **Co s tím:** V § 121 odst. 3 písm. o) nahradit slovo „neprodleně“ slovy „ve stanovené lhůtě“.
- **Co mluví proti:** Přestupek zároveň žádá jednání „v rozporu s § 83 odst. 1“, a to včasné ohlášení není. Tento výklad je pravděpodobnější.
- **Jak se našel:** Porovnání skutkových podstat s povinnostmi, na které odkazují, citáty v `P1/nalezy.csv`.

### N9: U obchodníka s odpady není jasné, kdy nejpozději požádat o prodloužení

Povolení k obchodování nezanikne, pokud obchodník „požádá o prodloužení do 6 měsíců před uplynutím doby“ (§ 26 odst. 2). Dá se to číst jako „nejpozději 6 měsíců předem“ i jako „během posledních 6 měsíců“. Na dvou jiných místech zákon píše jednoznačně „nejpozději 6 měsíců před uplynutím doby“ (§ 22 odst. 1 a § 73 odst. 3).

- **Úroveň:** P3
- **Ustanovení a znění:** § 26 odst. 2, § 22 odst. 1 a § 73 odst. 3, znění od 1. 7. 2025 i od 1. 1. 2027
- **Trvání:** od 1. 1. 2021, trvá
- **Dopad:** Obchodník, který požádá čtyři měsíce před koncem, neví, zda mu povolení během řízení platí dál. Povolení se vydává nejdéle na 6 let, první tedy mohla začít končit od ledna 2027.
- **Co s tím:** V § 26 odst. 2 doplnit slovo „nejpozději“ jako v § 22.
- **Co mluví proti:** Podle sousedních ustanovení jde nejspíš o lhůtu „nejpozději“. Kdo požádá dřív než 6 měsíců předem, nic neriskuje.
- **Jak se našel:** Tabulka řízení `P3/prechody.csv`, citáty v `P1/nalezy.csv`.

### N10: Tři ustanovení o kontrole odkazují na odstavec, který zákon nikdy neměl

Inspekce, kraj i obec s rozšířenou působností kontrolují všechno kromě oblastí, kde je „podle § 147 odst. 1 písm. a) ke kontrole příslušný obecní úřad“. § 147 ale odstavce nemá, jen písmena a) a b). Nemělo je ani vyhlášené znění.

- **Úroveň:** P1
- **Ustanovení a znění:** § 134 odst. 1 písm. a), § 145 odst. 1 písm. a), § 146 odst. 1 písm. b) a § 147, znění od 1. 7. 2025 i od 1. 1. 2027
- **Trvání:** od 1. 1. 2021, trvá
- **Dopad:** Žádný, cíl je zřejmý.
- **Co s tím:** Ve všech třech ustanoveních vypustit slova „odst. 1“.
- **Co mluví proti:** Je to jen formální chyba, písmeno a) je v § 147 jediné.
- **Jak se našel:** Kontrola odkazů v `P1/odkazy.py`, citáty v `P1/nalezy.csv`.

### N11: Zákon dál pracuje se dvěma zrušenými nařízeními EU

Pravidla přeshraniční přepravy zákon opírá o nařízení č. 1013/2006. To bylo zrušené od 20. 5. 2024 a jeho ustanovení se až na výjimky používala do 21. 5. 2026. Nové nařízení 2024/1157 zákon nezmiňuje ani ve znění od 1. 1. 2027.

Kraj má také rozhodovat podle nařízení č. 850/2004 (§ 145 odst. 1 písm. f)). To nahradilo nařízení 2019/1021 ještě před vydáním zákona a na čtyřech jiných místech zákon to nové používá.

- **Úroveň:** P1
- **Ustanovení a znění:** například § 48, § 49, § 134, § 137, § 142 a příloha č. 8 (nařízení č. 1013/2006) a § 145 odst. 1 písm. f) (nařízení č. 850/2004), znění od 1. 7. 2025 i od 1. 1. 2027
- **Trvání:** u nařízení č. 850/2004 od 1. 1. 2021, u nařízení č. 1013/2006 od 21. 5. 2026, trvá
- **Dopad:** Dovozce i úřad musí u každého článku hledat protějšek ve srovnávací tabulce nového nařízení. Nové povinnosti zákon neprovádí.
- **Co s tím:** Nahradit odkazy odkazy na nařízení 2024/1157 a 2019/1021 a přitom projít příslušnost a přestupky.
- **Co mluví proti:** Obě nová nařízení říkají, že se odkazy na zrušené předpisy považují za odkazy na ně. Zákon se tedy použít dá. Staré nařízení také dál platí pro přepravy povolené před změnou.
- **Jak se našel:** Porovnání zákona s nařízeními v `P0/zdroje`, citáty v `P1/nalezy.csv`.

### N12: Úplné znění neupozorňuje, že část přechodného ustanovení zrušil Ústavní soud

§ 155 odst. 4 zpětně zbavuje poplatku odpady využité na skládkách podle starého zákona. Ústavní soud ho nálezem č. 104/2025 Sb. zrušil, „jde-li o základní složku poplatku“, a to dnem vyhlášení. Ta složka byla příjmem obcí. Úplné znění v e-Sbírce odstavec uvádí dál beze změny a údaj o nálezu u něj v archivu chybí.

- **Úroveň:** P1
- **Ustanovení a znění:** § 155 odst. 4, znění od 1. 7. 2025 i od 1. 1. 2027
- **Trvání:** zjištěno ve znění od 1. 7. 2025, trvá
- **Dopad:** Obec se skládkou si z úplného znění odvodí, že na základní složku starého poplatku nemá nárok. Podle nálezu ji o něj zákon zpětně připravit nesměl.
- **Co s tím:** Doplnit k odstavci v e-Sbírce poznámku o nálezu. Do § 155 odst. 4 promítnout, že se netýká základní složky.
- **Co mluví proti:** Nález zrušil ustanovení jen v určitém rozsahu, ne konkrétní slova, takže v textu není co škrtnout. Kontrolovala se data, ne vzhled webové stránky. Případy se týkají jen doby před rokem 2021.
- **Jak se našel:** Čtení nálezů uvedených v úvodní větě článku LXXV zákona č. 215/2026 Sb., citáty v `P1/nalezy.csv`.

### N13: Neověřená výhřevnost není přestupek, i když na ní závisí sazba

Provozovatel skládky „je povinen ověřovat splnění podmínek výhřevnosti a biologické stability“ (§ 40 odst. 2). Podle výsledku se odpad zařadí mezi využitelné, nebo zbytkové. Přestupky provozovatele skládky v § 120 ale tuto povinnost nejmenují. Postihují porušení § 39 odst. 1 a zákaz ukládání podle § 40 odst. 1, který začne platit až v roce 2030.

- **Úroveň:** P2
- **Ustanovení a znění:** § 40 odst. 2 a § 120 odst. 1, znění od 1. 7. 2025 i od 1. 1. 2027
- **Trvání:** od 1. 1. 2021, trvá
- **Dopad:** Rozdíl sazeb je v roce 2027 1 100 Kč za tunu. Kdo výhřevnost neověří a odpad zařadí mezi zbytkové, za samotné neověření pokutu podle § 120 nedostane.
- **Co s tím:** Doplnit do § 120 odst. 1 přestupek za porušení § 40 odst. 2.
- **Co mluví proti:** Nesprávný poplatek může úřad nejspíš doměřit, daňový řád se ale nečetl. Četnost ověřování výhřevnosti upravuje vyhláška u základního popisu odpadu a její porušení může být postižitelné jinak, například jako provoz v rozporu s technickými podmínkami. To se neověřovalo.
- **Jak se našel:** Porovnání povinností provozovatele skládky s výčtem v § 120, citáty v `P1/nalezy.csv`.

## Vlastnosti, které plynou ze zákona

- **Obec se skládkou dostává z tuny využitelného odpadu čím dál méně, i když sazba roste:** 480 Kč v roce 2021, 408 Kč v roce 2027 a 370 Kč od roku 2029. Dokazuje to věta `obci_z_tuny`. Není to chyba, ale záměr přílohy č. 9.
- **Nižší sazba pro obce nemá skok.** Kdo překročí roční limit, platí plnou sazbu jen za tuny navíc. Obec s 10 000 obyvateli má v roce 2027 limit 1 400 t a ušetří nejvýš 1 680 000 Kč. Od roku 2030 nižší sazba končí.
- **Rozdělení poplatku** mezi obec a fond dává vždy přesně celek.
- **Finanční záruka** podle přílohy č. 8 vždy pokryje aspoň částku ze vzorce a nikdy není nižší než 10 000 Kč.

## Pozorování

**O1: Číslice místo písmene ve vzorci.** Vzorec pro oddělení části obce v příloze č. 12 má v e-Sbírce na začátku číslici 0, vysvětlivka pod ním mluví o písmeni O. Doslova by každé obci vyšlo nula obyvatel. Jestli je chyba i v tištěné částce Sbírky, se nepodařilo ověřit.

**O2: Pořadí paragrafů.** § 159 o účinnosti stojí v textu před § 158.

**O3: Rezerva u komunálního odpadu.** Komunální odpad, který není nebezpečný, odpovídá písmeni a) se 145 Kč i písmeni b) se 75 Kč za tunu (§ 42 odst. 6). Model bere písmeno a), protože komunální odpad výslovně jmenuje.

**O4: Zaokrouhlení poplatku** zákon neupravuje. Model počítá přesně.

**O5: Technologický materiál a technologický odpad** jsou dvě různé věci s podobným názvem. Materiál (§ 105) je do 25 % osvobozený, odpad (§ 106) má sazbu 45 Kč za tunu. Vyhláška pro ně má dva seznamy, které se částečně kryjí.

**O6: Doklady od stavebníka.** Od 1. 1. 2027 se posílají stavebnímu úřadu (§ 93a), jejich nezaslání ale dál projednává obec s rozšířenou působností, u firem i inspekce (§ 123). Přestupek tak řeší jiný úřad než ten, který doklady dostává.

## Výsledky podle úrovní

<!-- Tabulku skládá P5/prehledy.py z výsledků kontrol. -->

| Úroveň | Co se kontrolovalo | Výsledek |
| --- | --- | --- |
| [P0 Archiv](P0/) | 16 souborů, znění: vyhlášené, 1. 1. 2021, 1. 7. 2025, 1. 1. 2027, 30. 4. 2024, 25. 6. 2019 | otisky v manifestu |
| [P1 Odkazy](P1/) | stavba textu a 901 vnitřních odkazů ve znění od 1. 1. 2027, čtené dvakrát | N1, N2, N8, N10, N11, N12 |
| [P2 Význam](P2/) | 2 389 případů modelu proti výpočtu z textu, 22 z 169 ustanovení aspoň zčásti | N3, N4, N6, N7, N13 |
| [P3 Proces](P3/) | 38 přechodů v 5 řízeních, soupis 124 lhůt | N5, N9 |
| [P4 Důkazy](P4/) | 25 vět o modelu | N3, N4, N5, N7 |
| [Seznamy odpadů ve vyhlášce](P2/seznamy.csv) | 107 recyklovatelných a 27 technologických odpadů, v obou seznamech je jich 10 | N3 |

## Meze

- Zákon se nečetl celý se stejnou pozorností. Podrobně se četla ustanovení v modelu a v tabulkách řízení, přestupky a přechodná ustanovení. Ostatní prošla kontrolou odkazů a stavby textu.
- Do kterého dílčího základu odpad patří, posuzuje člověk. Model dostane hotové zařazení.
- Z vyhlášky č. 273/2021 Sb. se četla jen ustanovení o skládkách, technologických odpadech a seznamy k nálezu N3. Seznamy se porovnávaly podle katalogových čísel ve znění od 1. 1. 2027.
- U přestupků se ověřila úplnost sazeb a příslušnosti. Zda každá skutková podstata přesně odpovídá povinnosti, na kterou odkazuje, se neprocházelo soustavně. Nálezy N6, N8 a N13 proto nemusejí být jediné svého druhu.
- Zákon o Celní správě, správní řád, daňový řád, zákon o výrobcích s ukončenou životností a směrnice EU o odpadech se nečetly. Judikatura kromě nálezu č. 104/2025 Sb. také ne.
- Kódy odpadů a činností v přílohách č. 2 a 4 se s Katalogem odpadů ani s přílohami č. 5 a 6 neporovnávaly. Jazykové chyby a překlepy se soustavně nehledaly.
- Metodiky ministerstva a fondu ani formulář vyúčtování se nečetly. Jak se sporná místa řeší v praxi, se nezjišťovalo.
- Stav „od 1. 1. 2021“ vychází z toho, že text ve znění od 1. 1. 2021, 1. 7. 2025 a 1. 1. 2027 je stejný. Znění mezi nimi v archivu nejsou.
