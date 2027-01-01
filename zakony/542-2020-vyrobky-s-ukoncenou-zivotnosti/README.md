# Zákon č. 542/2020 Sb., o výrobcích s ukončenou životností: hodnocení P0 až P5

Znění od 1. 7. 2025, stav k 1. 1. 2027. Novější znění e-Sbírka nemá.

> Pracovní materiál. Neprošel právní kontrolou a není to úřední výklad.

**Kontrola našla jedenáct nedostatků. Šest z nich má jednu příčinu: pravidla pro baterie stojí na směrnici, kterou 18. 8. 2025 zrušilo přímo použitelné nařízení (EU) 2023/1542.** Výrobce i obchodník se tak řídí zákonem, který na několika místech říká něco jiného než nařízení, a to má přednost (N2 až N6 a N11).

**Oprava části o bateriích se projednává, ale neplatí.** Sněmovna novelu schválila 14. 10. 2026 (sněmovní tisk 58), Senát ji 26. 11. 2026 vrátil a Sněmovna o ní má znovu jednat od 12. 1. 2027. Co by opravila, říká oddíl Chystaná novela.

Novela neřeší tři nálezy vůbec. Za solární panely prodané mezi 13. 8. 2012 a 1. 1. 2013 zákon účtuje provozovateli elektrárny, i když směrnice ukládá platbu výrobci (N1). Seznam prodejen používá kódy činností, které od roku 2025 neplatí nebo znamenají něco jiného (N8). Zákaz vybírat peníze za potvrzení o převzetí vraku nemá pokutu (N10).

Dobrá zpráva: všech 73 skutkových podstat má právě jednu horní hranici pokuty a právě jedno pravidlo, který úřad je projedná. Cíle pro elektroodpad a vozidla odpovídají směrnicím.

Model přepisuje do Leanu úroveň zpětného odběru (§ 60, 74, 92 a příloha č. 2), recyklační účinnost baterií (příloha č. 5), financování solárních panelů (§ 72), kauci (§ 31 a 32), podíly a rezervu kolektivního systému (§ 41 a 48), emisní poplatek (příloha č. 7) a všechny přestupky s pokutami a úřady (§ 121 až 126). Zápis výrobce, kauce, oprávnění kolektivního systému, odstavené vozidlo a emisní poplatek jsou zapsané i jako tabulky řízení. Srovnání s předpisy EU je v [`P2/predpisy_eu.csv`](P2/predpisy_eu.csv).

## Chystaná novela

Posuzoval se text, který Sněmovna postoupila Senátu (sněmovní tisk 58/4). Změny navržené Senátem (58/5) se porovnaly bod po bodu a nálezů se netýkají. Vypouštějí pravidla o nezávislosti kolektivních systémů na odpadových firmách a mění investování jejich rezervy, sazby pokut v § 122 a přechodné lhůty. Novela má platit od prvního dne měsíce po vyhlášení.

| Nález | Co s ním novela udělá |
| --- | --- |
| N2 až N6, N11 | odstraní je: celá hlava o bateriích je nová a odkazuje na nařízení, příloha č. 5 a řádek o bateriích v příloze č. 2 se ruší |
| N7 | zvyšuje kauci z 20 na 25 % ročních nákladů, pravidlo o čerpání a o převodu Státnímu fondu nemění |
| N9 | odstraní dva ze tří případů, zůstane pověřený zástupce u elektrozařízení |
| N1, N8, N10 | nic, na seznam prodejen s neplatnými kódy naopak znovu odkazuje |

## Nálezy

### N1: Za solární panely prodané mezi 13. 8. 2012 a 1. 1. 2013 platí provozovatel elektrárny, podle směrnice má platit výrobce

Likvidaci panelů „uvedených na trh do dne 1. ledna 2013“ zajišťuje a příspěvky platí provozovatel solární elektrárny (§ 72 odst. 1). Směrnice 2012/19/EU ale ukládá náklady výrobci, „pokud tyto fotovoltaické panely byly uvedeny na trh od 13. srpna 2012“. Mezi oběma daty je 142 dnů.

O stejném pravidlu ve starším zákoně rozhodl 25. 1. 2022 Soudní dvůr EU (věc C-181/20): směrnice mu v tomto období „brání“. Zákon č. 542/2020 Sb. pravidlo převzal a po rozsudku ho nikdo nezměnil. Změna směrnice z roku 2024 přitom datum 13. 8. 2012 zapsala přímo do jejího textu a státy ji měly převzít do 9. 10. 2025.

- **Úroveň:** P1 a P4
- **Ustanovení a znění:** § 72 odst. 1, § 125 odst. 2 písm. o) a § 140 odst. 6, znění od 1. 7. 2025, a směrnice 2012/19/EU, čl. 12 odst. 1 písm. b) a čl. 13 odst. 1 písm. b)
- **Trvání:** od 1. 1. 2021, trvá
- **Dopad:** Provozovatel elektrárny s panely z těchto měsíců hradí náklady, které má nést výrobce. Když předání panelů nezajistí, hrozí mu pokuta do 5 000 000 Kč.
- **Co s tím:** V § 72 odst. 1 nahradit datum 1. ledna 2013 datem 13. srpna 2012 a upravit na ně navazující ustanovení o výrobcích.
- **Co mluví proti:** Směrnice zavazuje stát. Jestli se jí provozovatel může dovolat proti kolektivnímu systému, se nezjišťovalo. Soud také řekl, že samotné přijetí staršího pravidla „nemůže jako takové představovat dostatečně závažné porušení unijního práva“, takže náhrada škody od státu jistá není.
- **Jak se našel:** Porovnání zákona se směrnicí a rozsudkem, věta `panely_mezera` v `P4/Vety542.lean`, citáty v `P1/nalezy.csv`.

### N2: Část o bateriích stojí na zrušené směrnici a dělí baterie jinak než platné nařízení

Zákon provádí směrnici 2006/66/ES. Tu nařízení (EU) 2023/1542 zrušilo „s účinkem od 18. srpna 2025“ a od téhož dne platí i jeho kapitola o odpadních bateriích. Zákon nařízení nezmiňuje.

Zákon zná tři skupiny baterií: přenosné, automobilové a průmyslové (§ 76). Nařízení jich má pět, zvlášť má baterie lehkých dopravních prostředků, tedy elektrokol a koloběžek, a baterie elektrických vozidel. Zákon obě řadí mezi průmyslové, protože tam patří baterie „používané v jakémkoliv druhu elektrických vozidel“.

- **Úroveň:** P1
- **Ustanovení a znění:** § 75 až 90 a poznámky pod čarou k nim, znění od 1. 7. 2025, a nařízení (EU) 2023/1542, čl. 1, 3, 93, 95 a 96
- **Trvání:** od 18. 8. 2025, trvá
- **Dopad:** Výrobce baterií do elektrokol má podle nařízení vlastní cíl sběru a povinnosti, které v zákoně nenajde. Za porušení povinností, které jsou jen v nařízení, zákon nemá pokutu, i když ji stát měl stanovit do 18. 8. 2025.
- **Co s tím:** Hlavu o bateriích nahradit ustanoveními, která nařízení jen doplňují, tedy určí úřady, pokuty a hustotu sběrných míst.
- **Co mluví proti:** Nařízení platí přímo a má před zákonem přednost, takže povinnosti výrobců existují i bez novely. Chybějící pokuty to ale nenahradí. Zda část nařízení postihuje jiný zákon, například o dozoru nad trhem, se neověřovalo.
- **Jak se našel:** Porovnání zákona s nařízením, citáty v `P1/nalezy.csv`.

### N3: U tří ze čtyř druhů baterií zákon žádá nižší recyklační účinnost než nařízení

Příloha č. 5 určuje, kolik hmotnosti baterií se musí při recyklaci skutečně získat. Zpracovatel se jí musí řídit a její splnění má být i podmínkou povolení zařízení.

| Baterie | Zákon, příloha č. 5 | Nařízení od konce roku 2025 | Nařízení od konce roku 2030 |
| --- | ---: | ---: | ---: |
| olověné | 65 % | 75 % | 80 % |
| niklkadmiové | 75 % | 80 % | 80 % |
| lithiové | 50 % | 65 % | 70 % |
| ostatní | 50 % | 50 % | 50 % |

- **Úroveň:** P2 a P4
- **Ustanovení a znění:** § 90 a příloha č. 5, znění od 1. 7. 2025, a nařízení (EU) 2023/1542, čl. 71 a příloha XII část B
- **Trvání:** od 31. 12. 2025, trvá
- **Dopad:** Zpracovatel, který splní zákon i povolení, může porušovat nařízení. Zákon lithium samostatně nemá, spadá mezi ostatní baterie.
- **Co s tím:** Přílohu č. 5 zrušit a podmínky v povoleních navázat na nařízení.
- **Co mluví proti:** Obě čísla jsou minima, kdo splní přísnější, splní i zákon. Obsah vydaných povolení se nezjišťoval.
- **Jak se našel:** Model přílohy č. 5 v `jadro/`, věta `ucinnost_nizsi` v `P4/Vety542.lean`, citáty v `P1/nalezy.csv`.

### N4: Úroveň sběru baterií počítá zákon z jiných let než nařízení

Zákon dělí sebrané baterie prodejem „v daném kalendářním roce a v předchozích dvou kalendářních letech“. Nařízení bere průměr „v předchozích třech kalendářních letech“, letošní prodej tedy nepočítá. Při stejném cíli 45 % proto vychází jiná povinnost.

| Prodej výrobce | Stačí odebrat podle zákona | Stačí odebrat podle nařízení |
| --- | ---: | ---: |
| klesá: 120, 100 a 100 t, letos 40 t | 36 t | 48 t |
| roste: 40, 100 a 100 t, letos 120 t | 48 t | 36 t |

Cíl v řádku o bateriích přílohy č. 2 je 45 %. Nařízení ho zvyšuje na „63 % do 31. prosince 2027“ a na 73 % do konce roku 2030.

- **Úroveň:** P2 a P4
- **Ustanovení a znění:** § 74, § 84 a příloha č. 2, znění od 1. 7. 2025, a nařízení (EU) 2023/1542, čl. 59 odst. 3 a příloha XI
- **Trvání:** od 18. 8. 2025, trvá
- **Dopad:** Výrobce s klesajícím prodejem může splnit zákon a nesplnit nařízení. V příkladu mu chybí 12 tun. U rostoucího prodeje chce zákon víc než nařízení.
- **Co s tím:** Řádek o bateriích v příloze č. 2 i vlastní výpočet zrušit a odkázat na nařízení.
- **Co mluví proti:** Při ustáleném prodeji vychází oba výpočty stejně, dokazuje to věta `sber_stejne`. Samotná výše cíle bude v rozporu až od konce roku 2027. Skutečné prodeje výrobců se nezjišťovaly.
- **Jak se našel:** Model § 74 v `jadro/`, věty `sber_klesajici`, `sber_rostouci` a `cil_sberu` v `P4/Vety542.lean`, citáty v `P1/nalezy.csv`.

### N5: Zákon dovoluje baterie s kadmiem a odstranění baterií, které nařízení zakazuje

Zákaz kadmia nad 0,002 % se podle § 78 odst. 2 „nevztahuje na přenosné baterie nebo akumulátory“ v nouzových a poplašných systémech a ve zdravotnických přístrojích. Nařízení stejnou mez stanoví bez této výjimky.

Podle § 89 může ministerstvo na přechodnou dobu povolit odstranění odpadních přenosných baterií a připouští se i spalování baterií s kovovým lithiem. Nařízení říká: „Sebrané odpadní baterie nelze odstraňovat ani použít v procesech energetického využití.“

- **Úroveň:** P1
- **Ustanovení a znění:** § 78 odst. 2 a § 89 odst. 2, 4 a 6, znění od 1. 7. 2025, a nařízení (EU) 2023/1542, čl. 6, čl. 70 odst. 1 a příloha I
- **Trvání:** u kadmia od 18. 2. 2024, u odstranění od 18. 8. 2025, trvá
- **Dopad:** Dovozce nouzových svítidel s niklkadmiovou baterií může podle zákona prodávat výrobek, který nařízení nepřipouští.
- **Co s tím:** Obě výjimky vypustit.
- **Co mluví proti:** Nařízení má přednost, výjimky se tedy použít nemají. Baterie uvedené na trh dřív se mohou posuzovat jinak. Zda ministerstvo nějaké povolení vydalo, se nezjišťovalo.
- **Jak se našel:** Porovnání zákona s nařízením, citáty v `P1/nalezy.csv`.

### N6: Zákon pod pokutou zakazuje uvádět náklady na odběr baterií, nařízení to přikazuje

Náklady na zpětný odběr přenosných baterií podle § 85 odst. 3 „nesmějí být při prodeji nových přenosných baterií nebo akumulátorů uváděny odděleně“. Nařízení chce, aby tyto náklady byly „konečnému uživateli poskytnuty k nahlédnutí samostatně v místě prodeje nové baterie“.

- **Úroveň:** P1
- **Ustanovení a znění:** § 85 odst. 3 a § 125 odst. 2 písm. l), znění od 1. 7. 2025, a nařízení (EU) 2023/1542, čl. 74 odst. 5
- **Trvání:** od 18. 8. 2025, trvá
- **Dopad:** Kdo splní nařízení, toho zákon ohrožuje pokutou do 500 000 Kč. Obě pravidla najednou u přenosných baterií splnit nejde.
- **Co s tím:** Zákaz i přestupek zrušit.
- **Co mluví proti:** Kvůli přednosti nařízení by pokuta nejspíš neobstála. Zákaz se také dá číst úzce, jen jako zákaz rozepsat cenu na dokladu.
- **Jak se našel:** Porovnání zákona s nařízením, citáty v `P1/nalezy.csv`.

### N7: Kauce výrobce nezaručuje likvidaci výrobků, kvůli kterým ji složil

Výrobce, který povinnosti plní sám, skládá kauci „zajišťující nakládání s výrobky s ukončenou životností“. Stačí mu nejméně 20 % ročních nákladů. Čerpat ji smí, jen když zbytek stačí na „všech výrobků“, které uvedl na trh a ještě neodebral.

Dokud zbývají výrobky za víc než pětinu ročních nákladů, nemůže tedy z minimální kauce použít nic. Když výrobce zanikne bez nástupce, peníze připadnou Státnímu fondu životního prostředí a smějí jít „pouze za účelem zlepšení systémů zpětného odběru“ daného druhu. Směrnice přitom u elektrozařízení chce záruku, která zajistí „financování postupů uvedených v odstavci 1 týkajících se tohoto výrobku“.

- **Úroveň:** P2 a P4
- **Ustanovení a znění:** § 31 odst. 1, § 32 odst. 1 a 2 a § 33 odst. 4 a 6, znění od 1. 7. 2025, a směrnice 2012/19/EU, čl. 12 odst. 3
- **Trvání:** od 1. 1. 2021, trvá
- **Dopad:** Po krachu takového výrobce kauce pokryje jen zlomek nákladů a zákon nezaručuje, že půjde na jeho výrobky. Zbytek zaplatí ostatní výrobci nebo obce.
- **Co s tím:** Odvodit výši kauce od výrobků, které na trhu opravdu zůstávají, a v § 33 určit, že fond z ní nejdřív zaplatí likvidaci výrobků zaniklého výrobce.
- **Co mluví proti:** Peníze na „zlepšení systémů“ stejného druhu mohou výrobkům zaniklého výrobce nepřímo pomoci. Výrobce, který vstoupí do kolektivního systému, převede zůstatek tam. U solárních panelů od roku 2013 počítá kauci vyhláška z hmotnosti a výrobci automobilových baterií ji většinou neskládají. Kolik výrobců kauci má, se nezjišťovalo.
- **Jak se našel:** Model § 31 a 32 v `jadro/`, věty `kauce_zamcena` a `kauce_minimum` v `P4/Vety542.lean`, citáty v `P1/nalezy.csv`.

### N8: Seznam prodejen používá kódy činností, které od roku 2025 neplatí nebo znamenají něco jiného

Povinnost brát zpět baterie má podle § 88 prodejce, „jehož ekonomická činnost je uvedena v příloze č. 4“. Příloha vypisuje kódy podle nařízení (ES) č. 1893/2006 „ve znění pozdějších předpisů“. To se od 1. 1. 2025 změnilo.

| Kód | Příloha č. 4 | Nařízení dnes |
| --- | --- | --- |
| 47.64 | sportovní vybavení | hry a hračky |
| 47.65 | hry a hračky | kód není |
| 47.19 | ostatní nespecializované prodejny | kód není, nově 47.12 |
| 47.41 až 47.43 | počítače, telefony, audio a video | kódy nejsou, nově 47.40 |
| 47.29 a 47.59 | ostatní potraviny, nábytek a domácnost | kódy nejsou |

- **Úroveň:** P1
- **Ustanovení a znění:** § 88 odst. 1 písm. a), § 84 a příloha č. 4, znění od 1. 7. 2025, a nařízení (ES) č. 1893/2006, příloha I ve znění od 1. 1. 2025
- **Trvání:** od 1. 1. 2025, trvá
- **Dopad:** Prodejce zapsaný s novým kódem se v příloze nenajde, prodejce hraček najde pod svým kódem sport. Povinnost se musí odvozovat ze slovního popisu.
- **Co s tím:** V příloze nechat slovní popis prodejen a kódy vypustit, nebo je převést na dnešní klasifikaci.
- **Co mluví proti:** Příloha zároveň jmenuje „NACE Revize 2“ a sdělení Českého statistického úřadu z roku 2007, takže se dá číst jako pevný odkaz na starou klasifikaci. Popisy činností jsou v ní vypsané slovy.
- **Jak se našel:** Porovnání přílohy č. 4 s klasifikací v nařízení, citáty v `P1/nalezy.csv`.

### N9: Ve třech případech kontroluje jeden úřad a pokutu dává druhý

Inspekce kontroluje všechno kromě oblastí, které § 131 odst. 1 písm. a) až d) svěřuje České obchodní inspekci. Přestupky ale § 126 dělí jinak.

| Povinnost | Kontroluje | Trestá |
| --- | --- | --- |
| neuvádět náklady na baterie odděleně (§ 125 odst. 2 písm. l)) | Česká obchodní inspekce | inspekce |
| doložit podmínky uvedení baterií na trh (písm. q)) | Česká obchodní inspekce | inspekce |
| určit pověřeného zástupce u elektrozařízení (písm. h)) | inspekce | Česká obchodní inspekce |

- **Úroveň:** P2 a P4
- **Ustanovení a znění:** § 126 odst. 1, § 130 odst. 1 písm. a), § 131 odst. 1, § 79 odst. 1 a § 125 odst. 2 písm. h), l) a q), znění od 1. 7. 2025
- **Trvání:** od 1. 1. 2021, trvá
- **Dopad:** Úřad, který porušení zjistí, musí věc předat druhému. Ten sám takovou kontrolu dělat nemůže.
- **Co s tím:** V § 126 odst. 1 přesunout písmena l) a q) k České obchodní inspekci a písmeno h) k inspekci.
- **Co mluví proti:** Předání věci mezi úřady je běžné a rozdělení může být záměr. U písmene q) zákon České obchodní inspekci výslovně jen předkládá dokumentaci.
- **Jak se našel:** Model § 126 v `jadro/`, věta `kdo_tresta` v `P4/Vety542.lean`, citáty v `P1/nalezy.csv`.

### N10: Zákaz vybírat peníze za potvrzení o převzetí vraku nemá pokutu

Sběrné místo „nesmí vybírat úplatu za vystavení potvrzení o převzetí“ vozidla (§ 108 odst. 2). Přestupek jmenuje jen povinnosti „stanovené v § 106 odst. 4 nebo 5, § 108 odst. 1“ a v dalších paragrafech. Druhý odstavec § 108 v něm chybí.

- **Úroveň:** P1
- **Ustanovení a znění:** § 108 odst. 2 a § 125 odst. 2 písm. w), znění od 1. 1. 2021 i od 1. 7. 2025
- **Trvání:** od 1. 1. 2021, trvá
- **Dopad:** Kdo nevystaví potvrzení vůbec, tomu hrozí pokuta, ale kdo si za něj řekne o peníze, podle tohoto ustanovení ne. Za ostatní povinnosti sběrného místa hrozí ale pokuta do 5 000 000 Kč.
- **Co s tím:** V § 125 odst. 2 písm. w) nahradit „§ 108 odst. 1“ slovy „§ 108 odst. 1 nebo 2“.
- **Co mluví proti:** Kdo vydání potvrzení podmíní platbou, může tím porušit i povinnost ho vydat podle odstavce 1. Inspekce také může uložit opatření k nápravě.
- **Jak se našel:** Porovnání skutkových podstat s povinnostmi, citáty v `P1/nalezy.csv`.

### N11: Podle zákona berou baterie zpět jen vybrané prodejny, podle nařízení každý prodejce

Zákon ukládá zpětný odběr prodejcům přenosných baterií, jejichž činnost je v příloze č. 4. U potravin, sportu, hraček nebo nábytku jen tehdy, když prodejna „přesahuje 200 m2“. Ostatní odebírají dobrovolně. Nařízení takové omezení nemá: „Distributoři přijímají nazpět odpadní baterie od konečných uživatelů bezplatně“, a to i autobaterie a baterie z elektrokol.

- **Úroveň:** P1
- **Ustanovení a znění:** § 88 odst. 1 a příloha č. 4, znění od 1. 7. 2025, a nařízení (EU) 2023/1542, čl. 62 odst. 1 a 2
- **Trvání:** od 18. 8. 2025, trvá
- **Dopad:** Malá prodejna nebo trafika, která baterie prodává, si ze zákona odvodí, že je zpět brát nemusí. Podle nařízení musí, aspoň ty druhy, které nabízí. Pokutu za to zákon nemá.
- **Co s tím:** § 88 nahradit odkazem na čl. 62 nařízení a doplnit přestupek.
- **Co mluví proti:** Nařízení platí přímo, takže povinnost existuje i bez zákona. Množství je omezené na to, co lidé běžně odkládají.
- **Jak se našel:** Porovnání zákona s nařízením v `P2/predpisy_eu.csv`, citáty v `P1/nalezy.csv`.

## Vlastnosti, které plynou ze zákona

- **Solární panely a skok.** Kdo prodává jen panely, nemusí dosáhnout žádné úrovně zpětného odběru, protože se do ní nepočítají. Dodavatel tisíce tun panelů ročně, který přidá jedinou tunu jiného elektra, musí ale odebrat 650,65 t. Dokazuje to věta `skok_u_panelu`.
- **První rok na trhu.** Výrobci, který loni prodal jednu tunu a letos sto tun, stačí 0,65 t. Kdo loni neprodal nic, musí odebrat 65 t. Bez prodeje v předchozích letech se totiž počítá letošek.
- **Rezerva kolektivního systému** smí chybět každé druhé účetní období bez časového omezení, dvakrát po sobě ne (§ 48 odst. 4). Dokazují to věty `rezerva_obden` a `rezerva_dvakrat`.
- **Kolektivní systém** musí mít kvůli stropu 34 % na podíl aspoň tři společníky.
- **Emisní poplatek** s vyšší emisní normou nikdy neroste.

## Pozorování

**O1: Den 1. 1. 2013 patří do dvou režimů.** Za panel uvedený na trh přesně toho dne platí provozovatel elektrárny (§ 72) a výrobce za něj zároveň skládá kauci (§ 31). Jiný takový den není.

**O2: Chybějící odstavec v příslušnosti.** § 126 odst. 1 písm. b) píše „§ 123 písm. b) a d)“, o dvě písmena dál „§ 123 odst. 1“. Cíl je zřejmý, novela to opravuje.

**O3: Kdy vrak není úplný.** Bezplatné převzetí smí podle směrnice 2000/53/ES odpadnout, když vozidlu chybí podstatné součásti, „zejména motor a karoserii“. Výčet v § 102 odst. 1 písm. f) je delší, patří do něj i sedadla, kola a osvětlení. Slovo „zejména“ to připouští.

**O4: Povinnosti bez vlastního přestupku.** Omezení převodu podílu v kolektivním systému (§ 41 odst. 7), souhlas ministerstva s prodejem závodu (§ 41 odst. 8) a zákaz vyplatit peníze společníkům po zániku oprávnění (§ 55 odst. 8) v přestupcích nejsou. Zákon ale u nich počítá s neúčinností nebo jiným následkem.

**O5: Návrh, nebo žádost.** Do Seznamu výrobců se zapisuje na „návrh“ (§ 21), přestupek mluví o „žádosti“ (§ 122 odst. 1 písm. g)).

**O6: Nové nařízení o vozidlech.** Nařízení (EU) 2026/1738 zruší směrnici 2000/53/ES od 1. 9. 2028. Cíle 95 a 85 % v § 109 dnes směrnici odpovídají, do té doby se ale bude muset změnit celá část o vozidlech.

## Výsledky podle úrovní

<!-- Tabulku skládá P5/prehledy.py z výsledků kontrol. -->

| Úroveň | Co se kontrolovalo | Výsledek |
| --- | --- | --- |
| [P0 Archiv](P0/) | 8 souborů, znění: 1. 7. 2025, 1. 1. 2021, vyhlášené; z toho 2 texty návrhu, který neplatí | otisky v manifestu |
| [P1 Odkazy](P1/) | stavba textu a 701 vnitřních odkazů ve znění od 1. 7. 2025, čtené dvakrát | N1, N2, N5, N6, N8, N10, N11 |
| [P2 Význam](P2/) | 2 008 případů modelu proti výpočtu z textu, 24 z 152 ustanovení aspoň zčásti | N3, N4, N7, N9 |
| [P3 Proces](P3/) | 34 přechodů v 5 řízeních, soupis 54 lhůt | žádná slepá ulička |
| [P4 Důkazy](P4/) | 21 vět o modelu | N1, N3, N4, N7, N9 |
| [Srovnání s předpisy EU](P2/predpisy_eu.csv) | 21 pravidel proti 5 předpisům EU, shodných je 9 | N1 až N8, N11 |

## Meze

- Zákon se nečetl celý se stejnou pozorností. Podrobně se četla ustanovení v modelu, tabulky řízení, přestupky, baterie a místa, která mají protějšek v předpisech EU. Ostatní prošla kontrolou odkazů a stavby textu.
- Srovnání s předpisy EU má jen ta pravidla, která obsahují číslo, datum, rozsah nebo zákaz. Zda zákon převzal každou povinnost ze směrnic, neověřuje.
- Text novely je z webu Poslanecké sněmovny, stav projednávání k 1. 1. 2027. Vliv novely na nálezy se posuzoval čtením, úplné znění po novele se nesestavovalo.
- Ministerstvo v listopadu 2026 předložilo do připomínek i jiný návrh, který má zavést odpovědnost výrobců za textil podle směrnice (EU) 2025/1892. Jeho text se nečetl.
- Z prováděcí vyhlášky č. 16/2022 Sb. vychází jen to, co je u [jejího hodnocení](../16-2022-podrobnosti-vyrobky/). Judikatura kromě rozsudku C-181/20 se nehledala.
- Metodiky ministerstva a praxe kolektivních systémů se nečetly. Jak se sporná místa řeší dnes, se nezjišťovalo.
