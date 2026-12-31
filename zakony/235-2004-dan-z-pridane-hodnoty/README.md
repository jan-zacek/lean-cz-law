# Zákon č. 235/2004 Sb., o dani z přidané hodnoty: hodnocení P0 až P5

Znění od 1. 1. 2026 a od 1. 1. 2027, stav k 31. 12. 2026.

> Pracovní materiál. Neprošel právní kontrolou, není to úřední výklad ani daňové poradenství.

**Kontrola našla čtyři nedostatky a všechny jsou i ve znění od 1. 1. 2027. Jeden odkaz nemá cíl. V jednom vzácném případě zákon neurčuje koeficient pro odpočet. Jedna číselná hranice u lhůty nemá účinek. A lhůta k registraci může podle doslovného textu skončit dřív, než povinnost vznikne, to ale závisí na výkladu.**

Model přepisuje do Leanu vznik plátcovství podle obratu (§ 6), výpočet daně (§ 37 a 47), drobnou nedobytnou pohledávku (§ 46), opravu odpočtu dlužníka (§ 74b), koeficienty (§ 75 a 76), úpravu odpočtu u majetku (§ 78 až 78d), přiznání za zemřelého (§ 101b) a pokuty za kontrolní hlášení (§ 101h). Registrace, kontrolní hlášení a nespolehlivý plátce jsou zapsané jako tabulky řízení.

## Co se mění od 1. 1. 2027

Mění to novela č. 180/2026 Sb., jedno slovo v § 55a i novela č. 215/2026 Sb. Obě jsou v úplném znění promítnuté, kontrola neshodu nenašla.

- **Drobná nedobytná pohledávka** (§ 46 odst. 1 písm. i)): nejvýš 20 000 Kč místo 10 000 Kč, stačí 3 měsíce po splatnosti místo 6, za jedním dlužníkem 100 000 Kč ročně místo 20 000 Kč. Oprava už není vázaná na poslední zdaňovací období roku.
- **Dlužník snižuje odpočet** u nezaplaceného závazku po konci třetího měsíce od splatnosti místo šestého (§ 74b odst. 3).
- **Strop odpočtu u osobních automobilů** končí (zrušený § 72 odst. 3, 4 a 10 a § 77a).
- **Podávání nealkoholických nápojů** patří do snížené sazby (příloha č. 2).

## Nálezy

### N1: Vrácení daně po zrušené registraci odkazuje na písmeno, které zákon nemá

Kdo při zrušení registrace snížil odpočet, má za podmínek § 79d nárok na vrácení části peněz. Ustanovení vyjmenovává důvody zrušení: „§ 106 odst. 1, § 106 odst. 2 písm. b) nebo § 106 odst. 3 nebo 4“. Odstavec 2 v § 106 ale žádná písmena nemá, je to souvislý text.

Obojí napsala tatáž novela č. 461/2024 Sb. Bod 288 vložil odkaz na písmeno b), bod 407 dal § 106 novou podobu bez písmen.

- **Úroveň:** P1
- **Ustanovení a znění:** § 79d odst. 1 a § 106 odst. 2, znění od 1. 1. 2026 i od 1. 1. 2027
- **Trvání:** od 1. 1. 2025, trvá
- **Dopad:** Osoba z jiného členského státu nebo ze třetí země, které úřad zrušil registraci podle § 106 odst. 2 kvůli roku bez plnění, nemá jisté, zda jí nárok na vrácení vznikl.
- **Co s tím:** V § 79d odst. 1 vypustit slova „písm. b)“, nebo doplnit písmena do § 106 odst. 2.
- **Co mluví proti:** Rozumné čtení je, že se myslí celý odstavec 2. Možný je i užší výklad, že jen jeho druhá věta. Důvodová zpráva se nečetla, výskyt v praxi se nezjišťoval.
- **Jak se našel:** Vlastní čtení textu v `P1/odkazy.py`, citáty v `P1/nalezy.csv`.

### N2: Koeficient pro krácení odpočtu není určen, když je čitatel záporný a jmenovatel nula

Plátce, který má zdanitelná i osvobozená plnění, krátí odpočet koeficientem. V čitateli jsou plnění s nárokem na odpočet, ve jmenovateli „celkový součet hodnoty v čitateli a součtu hodnot plnění“ osvobozených. Po opravách a dobropisech může být čitatel záporný. § 76 odst. 5 proto stanoví, kdy je koeficient 0 % a kdy 100 %. Jeden případ vynechal: záporný čitatel a nulový jmenovatel.

| Plnění s nárokem | Osvobozená plnění | Jmenovatel | Koeficient |
| ---: | ---: | ---: | --- |
| −100 000 Kč | 99 999 Kč | −1 Kč | 100 % |
| −100 000 Kč | 100 000 Kč | 0 Kč | zákon neurčuje |
| −100 000 Kč | 100 001 Kč | 1 Kč | 0 % |

Okolí mezery ukazuje i druhou vlastnost. Dvě koruny osvobozených plnění navíc změní plný odpočet v žádný. To už není mezera, plyne to z pravidel pro záporná čísla.

- **Úroveň:** P2 a P4
- **Ustanovení a znění:** § 76 odst. 3 a 5, znění od 1. 1. 2026 i od 1. 1. 2027
- **Trvání:** zjištěno ve znění od 1. 1. 2026, trvá
- **Dopad:** Plátce, kterému za rok vyjde záporný součet plnění s nárokem a stejně velký součet osvobozených plnění, nemá podle čeho vypočítat odpočet. V příkladu výše jde o celý odpočet, nebo o nic.
- **Co s tím:** Doplnit do § 76 odst. 5, jaký je koeficient při nulovém jmenovateli a záporném čitateli.
- **Co mluví proti:** Oba součty se musejí vyrovnat na korunu přesně, takže případ bude velmi vzácný. Skutečné případy se nehledaly. Pokyny finanční správy ani předpis EU se nečetly.
- **Jak se našel:** Model § 76 v `jadro/`, věty `koeficient_neurcen` a `koeficient_skok` v `P4/Vety235.lean`, citáty v `P1/nalezy.csv`.

### N3: Hranice 25 dnů u přiznání za zemřelého nic nerozlišuje

Kdo spravuje pozůstalost, podává přiznání za období, ve kterém plátce zemřel, do „3 měsíců ode dne smrti zůstavitele“, nebo u čtvrtletního plátce do 25 dnů po skončení čtvrtletí. Druhá lhůta platí jen tehdy, „pokud od posledního dne lhůty podle písmene a) do 25 dnů po skončení zdaňovacího období, ve kterém došlo ke smrti zůstavitele, uplynulo méně než 25 dnů“.

Druhá lhůta ale skončí nejvýš 24 dnů po první. Hranice 25 dnů proto žádné úmrtí nevyřadí a číslo v zákoně nemá účinek. Rozhoduje něco, co text neříká výslovně: která z lhůt skončí později.

| Úmrtí | Tři měsíce od smrti | 25 dnů po čtvrtletí |
| --- | --- | --- |
| 10. 1. 2027 | 10. 4. 2027 | 25. 4. 2027 |
| 20. 3. 2027 | 20. 6. 2027 | 25. 4. 2027 |

V roce 2027 skončí druhá lhůta později u 96 dnů úmrtí a dřív u 265 dnů. Zbylé 4 dny vycházejí stejně.

- **Úroveň:** P3 a P4
- **Ustanovení a znění:** § 101b odst. 4, znění od 1. 1. 2026 i od 1. 1. 2027
- **Trvání:** zjištěno ve znění od 1. 1. 2026, trvá
- **Dopad:** Při rozumném čtení žádný, platí pozdější lhůta. Kdo by ale slovo „uplynulo“ četl čistě početně, dostal by při úmrtí 20. 3. 2027 lhůtu o 56 dnů kratší. Lhůtu nelze prodloužit (§ 101b odst. 6), proto má být jednoznačná.
- **Co s tím:** Napsat, že u čtvrtletního plátce platí ta z obou lhůt, která skončí později, a podmínku o 25 dnech vypustit.
- **Co mluví proti:** Když druhá lhůta skončí dřív než první, od konce první k ní nic neuplynulo. Podmínka se pak dá číst jako nesplněná a pravidlo dává správný výsledek i dnes, jen složitě. Výpočet je kalendářní. Posun konce lhůty na pracovní den upravuje daňový řád, ten v archivu není, a rozdíl by mohl o pár dnů změnit. Praxe úřadů se nezjišťovala.
- **Jak se našel:** Model § 101b v `jadro/`, věty `podminka_plati_vzdy` a `lhuta_b_delsi_jen_na_zacatku` v `P4/Vety235.lean`, citáty v `P1/nalezy.csv`.

### N4: Lhůta k registraci může podle textu skončit dřív, než povinnost vznikne

Nález závisí na výkladu. Kdo má jen osvobozená plnění bez nároku na odpočet, se překročením obratu plátcem nestane. Plátcem je od ledna, pokud ve stejném roce uskuteční i plnění s nárokem na odpočet (§ 6 odst. 3 písm. a)). Zákon tu nežádá, aby toto plnění přišlo až po překročení obratu, stačí „v kalendářním roce tohoto překročení“. Sousední písmeno b) naopak výslovně mluví o plnění, které „se uskutečnilo poté, co“ byl obrat překročen.

Lhůta pro přihlášku ale běží vždy od plnění: „do 10 pracovních dnů ode dne uskutečnění plnění“ (§ 94 odst. 2). Příklad: pronajímatel bytů prodá 1. 2. 2027 službu s nárokem na odpočet a obrat 2 000 000 Kč překročí až v září. Lhůta podle textu skončila 15. 2. 2027, tedy v době, kdy se ještě nevědělo, že se plátcem stane.

- **Úroveň:** P3
- **Ustanovení a znění:** § 94 odst. 2 a § 6 odst. 3 písm. a), znění od 1. 1. 2026 i od 1. 1. 2027
- **Trvání:** zjištěno ve znění od 1. 1. 2026, trvá
- **Dopad:** Přihláška podaná hned po překročení obratu by podle doslovného textu byla opožděná o měsíce.
- **Co s tím:** Lhůtu v § 94 odst. 2 počítat od pozdější z obou událostí, od plnění, nebo od překročení obratu.
- **Co mluví proti:** Osoba, která už zdanitelné plnění měla, nemusí být tou, která „uskutečňuje pouze plnění“ bez nároku. Pak by se na ni vztahovala obecná lhůta od překročení obratu podle § 94 odst. 1 a nález by odpadl. Metodika finanční správy se nečetla.
- **Jak se našel:** Čtení řízení o registraci pro `P3/prechody.csv`, datum počítá `P2/kontrola.py`, citáty v `P1/nalezy.csv`.

## Vlastnosti, které plynou ze zákona

- **Plný odpočet začíná už nad 94 %, ne na 95 %** (§ 76 odst. 3 a 5). Koeficient se nejdřív zaokrouhlí na celé procento nahoru a teprve potom se porovná s 95 %. Podíl 94,01 % tak znamená odpočet v plné výši.
- **Změna využití stavby o 10 procentních bodů se neupravuje vůbec, o 11 bodů celá** (§ 78a odst. 3). U stavby s daní 2 100 000 Kč je to 0 Kč, nebo 23 100 Kč ročně.
- **Pohledávku 20 000 Kč s daní lze opravit jako drobnou, 20 001 Kč ne** (§ 46 odst. 1 písm. i)).
- **Výpočet daně ze základu a z úplaty dává stejný výsledek**, dokud se nezaokrouhluje (§ 37). Jak daň zaokrouhlit, § 37 neříká.

## Pozorování

**O1: Poznámky pod čarou.** Na deset poznámek (č. 5, 24a, 27, 29 až 32, 66, 66a a 71) už žádné ustanovení neodkazuje. Číslo 76 mají dvě různé poznámky. Značka 7i v § 78da odst. 4 poznámku nemá.

**O2: Přechodná ustanovení z roku 2004 míří na dnešní čísla, která znamenají něco jiného.** § 111 bod 16 mluví o vratných obalech a odkazuje na § 36 odst. 10, kde je dnes oceňování majetku znalci. Obaly jsou v odstavci 13. Zastarale vypadá i odkaz na § 74 odst. 5 v bodě 9 a na § 81 v bodě 22. Bod 17 v § 111 chybí. Týká se to jen dávno skončených případů.

**O3: Tříletá lhůta pro pokutu se u pevných pokut neuplatní.** O povinnosti platit pokutu lze podle § 101i odst. 2 rozhodnout do 3 let. Podle odstavce 3 ale taková povinnost zanikne, když úřad nevydá platební výměr do 6 měsíců. Tři roky tak mají význam jen u pokut, které úřad ukládá podle uvážení.

**O4: Drobné chyby v textu.** V § 102 odst. 7 je v jedné větě dvakrát slovo „povinnost“. V § 104 odst. 9 stojí „podle odstavce 1 až 8“ místo „odstavců“.

## Výsledky podle úrovní

<!-- Tabulku skládá P5/prehledy.py z výsledků kontrol. -->

| Úroveň | Co se kontrolovalo | Výsledek |
| --- | --- | --- |
| [P0 Archiv](P0/) | 8 souborů, znění: 1. 1. 2026, 1. 1. 2027, vyhlášené | otisky v manifestu |
| [P1 Odkazy](P1/) | stavba textu a 1 350 vnitřních odkazů ve znění od 1. 1. 2027, čtené dvakrát | N1 |
| [P2 Význam](P2/) | 6 850 případů modelu proti výpočtu z textu, 13 z 358 ustanovení aspoň zčásti | N2 |
| [P3 Proces](P3/) | 39 přechodů v 3 řízeních, soupis 136 lhůt | N3, N4 |
| [P4 Důkazy](P4/) | 11 vět o modelu | N2, N3 |

## Meze

- Úřední formulář přiznání ani kontrolního hlášení se se zákonem neporovnával. U daně z nemovitých věcí se právě tam chyby našly.
- Soulad se směrnicí EU, daňový řád, judikatura a pokyny finanční správy se nečetly.
- Zákon se nečetl celý se stejnou pozorností. Podrobně se četla hlavně ustanovení, která jsou v modelu a v tabulkách řízení, a jejich okolí. Místo plnění (§ 7 až 20), většinu osvobození (§ 49 až 71l) a zvláštní režimy (§ 89 až 92f a § 109b až 110zzj) prošla jen kontrola odkazů a stavby textu.
- Přechodná ustanovení novely (§ 33 zákona č. 180/2026 Sb.) model nepočítá. U starších pohledávek a automobilů pořízených před rokem 2027 rozhodují ona.
