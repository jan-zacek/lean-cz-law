<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# Zákon č. 283/2021 Sb., stavební zákon: hodnocení P0 až P5

Znění od 1. 12. 2026, od 1. 1. 2027 a od 1. 1. 2028, stav e-Sbírky k 29. 12. 2026. Stavba textu a vnitřní odkazy jsou prověřené ve všech třech zněních dvojím čtením. U 561 z 742 bodů novely je ověřeno, že nový text v cílovém ustanovení je, ne jeho přesné místo. Vlastní model počítá druh stavby u domu, lhůtu pro povolení a jeho platnost. Povolení sítí počítá situace výstavba sítí.

> Pracovní materiál. Neprošel právní kontrolou, není to úřední výklad.

**Znění platné od 1. 1. 2027 má čtyři nedostatky, které nezmizí samy: § 193 odst. 2 odkazuje na § 91, který tatáž novela zrušila, výjimka v § 277 odst. 2 míří po přečíslování na jiné podmínky, v úplném znění § 230 odst. 2 chybějí slova, která novela doplňuje, a dvě poznámky pod čarou mají číslo 67.** Dalších sedm chyb skončilo 31. 12. 2026, pět z nich způsobila dělená účinnost [novely č. 215/2026 Sb.](../215-2026-novela-stavebniho-zakona/). V porovnávaných pravidlech pro povolení uplynutím lhůty (§ 212a) kontrola rozpor nenašla.

## Nedostatky, které trvají

### N5: Plánovací smlouva odkazuje na zrušený § 91

Podle § 193 odst. 2 nenarušuje veřejné zájmy záměr vyhrazené stavby, o kterém je uzavřena plánovací smlouva a stavebník se v ní zaváže podat podnět ke změně územně plánovací dokumentace a „uhradit náklady uvedené v § 91 odst. 1“. Odstavec vložil bod 444 novely č. 215/2026 Sb. Bod 203 téže novely § 91 zrušil. Oba body platí od 1. 1. 2027.

- **Úroveň:** P1
- **Ustanovení a znění:** § 193 odst. 2 a zrušený § 91, znění od 1. 1. 2027
- **Trvání:** od 1. 1. 2027, trvá (i ve znění od 1. 1. 2028)
- **Dopad:** Není určeno, které náklady má stavebník ve smlouvě převzít. Na tom závisí, zda se záměr smí odchýlit od územního plánu. Do 31. 12. 2026 vyjmenovával § 91 odst. 1 náklady na mapové podklady, zpracování dokumentace, vyhodnocení vlivů, úplné znění a náhradu za změnu v území.
- **Co s tím:** Nahradit odkaz výčtem nákladů, nebo odkazem na ustanovení, které úhradu upravuje nově. Novela jinde stejný odkaz důsledně vypustila (body 205, 206, 245 a 256), tady zůstal.
- **Co mluví proti:** Odkaz může být míněn na § 91 ve znění do 31. 12. 2026. Text to neříká a novela stejný odkaz jinde vypustila.
- **Jak se našel:** Vlastní čtení textu v [`P1/odkazy.py`](P1/odkazy.py). e-Sbírka tento odkaz nevyznačila, kontrola jejích údajů ho nevidí. Citáty jsou v [`P1/nalezy.csv`](P1/nalezy.csv).

### N9: Odkaz v § 277 odst. 2 míří po přečíslování na jiné podmínky

§ 277 odst. 1 vyjmenovává podmínky, za kterých lze fyzické osobě udělit oprávnění autorizovaného inspektora. Odstavec 2 dovoluje udělit ho odborníkovi z vysoké školy nebo výzkumného pracoviště bez stanovené praxe, „za splnění podmínek stanovených v odstavci 1 písm. a), b), c), e) a f)“. Bod 577 novely č. 215/2026 Sb. vložil do odstavce 1 nové písmeno e) a dosavadní písmena e) a f) označil jako f) a g). Odstavec 2 novela nezměnila.

| Odstavec 2 vyžaduje | do 31. 12. 2026 | od 1. 1. 2027 |
| --- | --- | --- |
| písm. e) | bezúhonnost | osvědčení o zvláštní odborné způsobilosti nebo o úřednické zkoušce |
| písm. f) | zkoušku před odbornou komisí | bezúhonnost |
| písm. g) | (nebylo) | zkouška před odbornou komisí, odstavec 2 ji nejmenuje |

- **Úroveň:** P1
- **Ustanovení a znění:** § 277 odst. 1 a 2, znění od 1. 1. 2027
- **Trvání:** od 1. 1. 2027, trvá (i ve znění od 1. 1. 2028)
- **Dopad:** Podle doslovného znění odborník z vysoké školy nově nemusí složit zkoušku před odbornou komisí a musí mít osvědčení, které se po něm dřív nechtělo. Jde o podmínky pro oprávnění vydávat kolaudační a další rozhodnutí.
- **Co s tím:** Pokud se podmínky měnit neměly, nahradit v § 277 odst. 2 slova „e) a f)“ slovy „f) a g)“. Pokud měly, napsat to do odstavce 2 výslovně.
- **Co mluví proti:** Kontrola ověřila jen text: novela písmena posunula a odstavec 2 nezměnila. Důvodovou zprávu nečetla, takže neví, zda se podmínky pro odborníka z vysoké školy měnit měly. Do jejího přečtení jde o podezření na opomenutí, ne o doloženou chybu.
- **Jak se našel:** Kontrola [`P1/precislovani.py`](P1/precislovani.py), která hledá odkazy na přečíslovaná místa v ustanoveních, jejichž text se ve stejný den nezměnil. Odkaz má cíl, kontrola existence ho nevidí. Citáty jsou v [`P1/nalezy.csv`](P1/nalezy.csv).

### N6: Dvě poznámky pod čarou mají číslo 67

Jedna poznámka č. 67 uvádí § 6a zákona č. 406/2000 Sb., druhá vyhlášku č. 38/2022 Sb. Značka 67 je v textu třikrát: v § 39 písm. f) u „cíle energetické koncepce“ a dvakrát v § 167 odst. 1.

- **Úroveň:** P1
- **Ustanovení a znění:** poznámky pod čarou č. 67, § 39 písm. f) a § 167 odst. 1, znění od 1. 1. 2027
- **Trvání:** nejméně od 11. 6. 2026, trvá
- **Dopad:** Malý, poznámky nejsou závazné. Čtenář ale nepozná, která poznámka patří ke které značce.
- **Co s tím:** Jednu z poznámek přečíslovat a u každé ze tří značek určit, ke které poznámce patří.
- **Co mluví proti:** Poznámky pod čarou nejsou závazné. Dvojí číslo mohlo vzniknout až při skládání úplného znění, to kontrola nezjišťovala.
- **Jak se našel:** Kontrola poznámek pod čarou v [`P1/odkazy.py`](P1/odkazy.py), citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

### N8: V úplném znění § 230 odst. 2 chybějí slova z novely

Bod 497 novely ukládá tři změny § 230 odst. 2. Druhá zní: „na konci textu odstavce 2 se doplňují slova ‚uvedených v odstavci 1 písm. a) přílohy č. 2 k tomuto zákonu‘“. Úplné znění e-Sbírky tato slova nemá, první a třetí změnu ano.

Odstavec měl před novelou jedinou větu. „Konec textu věty první“ (první změna) a „konec textu odstavce 2“ (druhá změna) je proto stejné místo a pokyn neříká, v jakém pořadí mají slova stát.

- **Úroveň:** P1
- **Ustanovení a znění:** § 230 odst. 2, znění od 1. 12. 2026 a od 1. 1. 2027; bod 497 novely č. 215/2026 Sb.
- **Trvání:** od 1. 12. 2026, trvá
- **Dopad:** Závazná je novela ve Sbírce zákonů, úplné znění je informativní. Kdo čte jen úplné znění, slova nevidí. Věcný rozdíl je malý: písmeno a) přílohy č. 2 jsou rodinné domy a stavby pro rodinnou rekreaci, o kterých odstavec mluví i bez doplnění.
- **Co s tím:** Opravit pokyn nejbližší novelou a do té doby u úplného znění na rozdíl upozornit.
- **Co mluví proti:** Závazná je novela, ne úplné znění, a věcný rozdíl je malý. Pokyn lze provést i tak, že se obě doplnění zařadí za sebe.
- **Jak se našel:** Kontrola promítnutí novely [`P1/novela.py`](P1/novela.py), citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

## Nedostatky, které skončily 31. 12. 2026

### N1: Obnova stavby odkazuje na § 111a, který ještě neplatí

§ 264 odst. 8 dovoluje pro obnovu zničené stavby změnit územní plán „podle § 111a“. Odstavec platí od 1. 12. 2026, § 111a až od 1. 1. 2027.

- **Úroveň:** P1
- **Ustanovení a znění:** § 264 odst. 8 a § 111a, znění od 1. 12. 2026
- **Trvání:** od 1. 12. 2026 do 31. 12. 2026
- **Dopad:** V prosinci nejde zjistit, jakým postupem se má změna pořídit.
- **Co s tím:** Zpětně nic. U věcí z prosince 2026 pracovat s prosincovým zněním a o chybě vědět.
- **Jak se našel:** Kontrola [`P1/odkazy.py`](P1/odkazy.py), citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

### N2: Přestupek odkazuje na zrušený § 244

Podle § 301 odst. 1 písm. h) je přestupkem užívat jednoduchou stavbu v rozporu s rozhodnutím o změně v užívání „podle § 244“. § 244 byl zrušen k 1. 12. 2026, znění přestupku se mění až od 1. 1. 2027.

- **Úroveň:** P1
- **Ustanovení a znění:** § 301 odst. 1 písm. h) a zrušený § 244, znění od 1. 12. 2026
- **Trvání:** od 1. 12. 2026 do 31. 12. 2026
- **Dopad:** Druhá část skutkové podstaty odkazuje na ustanovení, které neplatí. Pro jednání z prosince 2026 je potřeba posoudit, zda se vztahuje i na dřívější rozhodnutí podle § 244.
- **Co s tím:** Zpětně nic. U věcí z prosince 2026 pracovat s prosincovým zněním a o chybě vědět.
- **Jak se našel:** Kontrola [`P1/odkazy.py`](P1/odkazy.py), citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

### N3: § 116 má dva odstavce 3

Třetím odstavcem začíná jak výčet pozemků zahrnutých do zastavěného území, tak pravidlo, že se území vymezuje v územním plánu. § 117 odst. 1 přitom odkazuje na „§ 116 odst. 1 až 3“. Dvojí označení vyznačuje i e-Sbírka. Stejně vypadal § 116 už ve znění od 11. 6. 2026.

- **Úroveň:** P1
- **Ustanovení a znění:** § 116 odst. 3 a § 117 odst. 1, znění od 11. 6. 2026 a od 1. 12. 2026
- **Trvání:** nejméně od 11. 6. 2026 do 31. 12. 2026. Od ledna má § 116 tři odstavce.
- **Dopad:** Citace „§ 116 odst. 3“ není jednoznačná. Na výsledek to nemá vliv, § 117 míří na oba.
- **Co s tím:** Zpětně nic. Při citaci z doby do 31. 12. 2026 uvést i obsah odstavce, ne jen jeho číslo.
- **Jak se našel:** Kontrola stavby textu v [`P1/odkazy.py`](P1/odkazy.py), citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

### N4: Chybí poznámka pod čarou č. 80

§ 187 odst. 5 a § 230 odst. 6 odkazují na věcné břemeno podle „jiného právního předpisu80)“. Poznámka č. 80, která ty předpisy vyjmenovává, přibude až 1. 1. 2027.

- **Úroveň:** P1
- **Ustanovení a znění:** § 187 odst. 5 a § 230 odst. 6, znění od 1. 12. 2026
- **Trvání:** od 1. 12. 2026 do 31. 12. 2026
- **Dopad:** Malý. Poznámky pod čarou nejsou závazné, čtenář ale nepozná, o které předpisy jde.
- **Co s tím:** Zpětně nic. Poznámku č. 80 lze přečíst ve znění od 1. 1. 2027.
- **Jak se našel:** Kontrola poznámek pod čarou v [`P1/odkazy.py`](P1/odkazy.py), citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

### N7: § 193 nemá odstavec 3

V prosincovém znění má § 193 odstavce 1, 2, 4, 5 a 6. Odstavce 4 až 6 doplnil bod 446 novely s účinností od 1. 12. 2026. Nový odstavec 2, který z dosavadního odstavce 2 dělá odstavec 3, vkládá bod 444 až od 1. 1. 2027.

- **Úroveň:** P1
- **Ustanovení a znění:** § 193, znění od 1. 12. 2026
- **Trvání:** od 1. 12. 2026 do 31. 12. 2026
- **Dopad:** Malý, žádný odkaz na § 193 odst. 3 v prosincovém znění není.
- **Co s tím:** Zpětně nic.
- **Jak se našel:** Kontrola stavby textu v [`P1/odkazy.py`](P1/odkazy.py), citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

### N10: Výjimky ze svépomoci míří v prosinci na jiné stavby

§ 159 odst. 2 a 3 říká, které stavby smí stavebník provádět a odstraňovat svépomocí. Výjimky určuje odkazem na položky příloh č. 1 a 2. Body 646 a 673 až 680 novely položky příloh přečíslovaly už od 1. 12. 2026. Odkazy v § 159 mění body 360, 361 a 364 až od 1. 1. 2027.

| § 159 vylučuje ze svépomoci | do 30. 11. 2026 to bylo | v prosinci 2026 to je |
| --- | --- | --- |
| příloha č. 1 odst. 1 písm. a) bod 11 | výměna nebo navýšení kapacity sítí bez překročení ochranného pásma | doplnění vlastní telekomunikační sítě k energetické síti |
| bod 25 | výrobny z obnovitelných zdrojů do 100 kW | zařízení k odběru vod při ohrožení života, zdraví nebo majetku |
| příloha č. 2 odst. 1 písm. m) | výrobny z obnovitelných zdrojů do 250 kW | stavby zařízení staveniště |
| písm. r) | studny | elektrické stanice |
| písm. s) | čistírny odpadních vod do 50 ekvivalentních obyvatel | podzemní plynové vedení do 4 bar |

- **Úroveň:** P1
- **Ustanovení a znění:** § 159 odst. 2 a 3, příloha č. 1 odst. 1 písm. a) a příloha č. 2 odst. 1, znění od 1. 12. 2026
- **Trvání:** od 1. 12. 2026 do 31. 12. 2026
- **Dopad:** Podle doslovného prosincového znění nejsou ze svépomoci vyloučené výrobny z obnovitelných zdrojů, studny ani čistírny, a naopak jsou vyloučené stavby, které zákonodárce vyloučit nechtěl. Pro stavby zahájené v prosinci 2026 je potřeba rozhodnout, zda platí číslo, nebo původní obsah položky.
- **Co s tím:** Zpětně nic. U staveb zahájených v prosinci 2026 výslovně uvést, zda se výjimka posuzuje podle čísla položky, nebo podle jejího původního obsahu.
- **Jak se našel:** Kontrola [`P1/precislovani.py`](P1/precislovani.py). U odkazů do přílohy č. 2 e-Sbírka cíl neuvádí, našlo je čtení prostého textu. Citáty jsou v [`P1/nalezy.csv`](P1/nalezy.csv).

### N11: Příloha č. 6 odkazuje na § 71 odst. 1 písm. h), které neexistuje

Příloha č. 6 mluví o „požadavku podle § 71 odst. 1 písm. h)“. § 71 odst. 1 má jen písmena a) až f). Bod 697 novely odkaz od 1. 1. 2027 vypouští.


- **Úroveň:** P1
- **Ustanovení a znění:** příloha č. 6 část II. a § 71 odst. 1, znění od 11. 6. 2026 a od 1. 12. 2026
- **Trvání:** nejméně od 11. 6. 2026 do 31. 12. 2026
- **Dopad:** Z přílohy nejde zjistit, o jaký požadavek šlo.
- **Co s tím:** Zpětně nic, bod 697 novely č. 215/2026 Sb. odkaz od 1. 1. 2027 vypustil.
- **Jak se našel:** Kontrola [`P1/odkazy.py`](P1/odkazy.py), citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

Jak podobným chybám předejít, popisuje [hodnocení novely](../215-2026-novela-stavebniho-zakona/).

## Pozorování

Místa, která kontrola označila, ale vadou být nemusejí.

- **O1: Přechodné ustanovení míří na zrušený § 30a.** § 313 odst. 4 uznává kvalifikaci dosavadních úředníků „podle § 30a“. Ten byl zrušen k 1. 1. 2027. Přechodná ustanovení se vztahují k minulému stavu.
- **O2: Poznámky pod čarou bez značky v textu.** Od 1. 1. 2027 zůstávají poznámky č. 3, 6, 7, 8 a 9, na které už žádné ustanovení neodkazuje. V prosinci 2026 byly bez značky poznámky č. 54 a 58.
- **O3: Přestupek cituje § 167 bez odstavce.** § 302 odst. 3 trestá porušení povinností „podle § 167 písm. a) až k)“. Od 1. 1. 2027 má § 167 dva odstavce a písmena jsou v odstavci 1. Cíl se dá určit, citace ale není přesná.
- **O4: § 334a odst. 3 jmenuje § 185 odst. 3 písm. c).** Od 1. 1. 2027 nemá § 185 odst. 3 písmena. Věta se týká přechodného období, které skončilo 30. 6. 2024.
- **O5: Zmocnění předbíhá ustanovení.** § 333 odst. 1 od 1. 1. 2027 zmocňuje vládu vydat nařízení k § 36 odst. 5. Ten vznikne až 1. 1. 2028. Může jít o záměr, aby nařízení bylo včas připravené.
- **O6: Stavba u domu, které chybí jen vsakování, nemá v přílohách jasné místo.** Garáž nebo kůlna do 60 m² je drobná, když má odstup 2 m od hranice a aspoň polovina pozemku dál vsakuje (příloha č. 1 odst. 1 písm. a) bod 1). Když nesplní jen odstup, je jednoduchá (příloha č. 2 odst. 2 písm. h). Pro stavbu, která nesplní jen vsakování, podobné pravidlo není. Příklad: garáž 40 m² na pozemku 400 m² s odstupem 1 m je jednoduchá, s odstupem 2 m a vsakem 199 m² ji tyto položky neurčí. Může jít o příslušenství jednoduché stavby podle přílohy č. 2 odst. 2 písm. a), proto to není vedené jako nález.

## Výsledky podle úrovní

| Úroveň | Co se kontrolovalo | Výsledek |
| --- | --- | --- |
| [P0 Archiv](P0/) | 11 souborů: vyhlášené znění a čtyři další znění, u čtyř i úřední označení míst | text se 29. 12. 2026 shodoval s e-Sbírkou, existuje i znění od 1. 1. 2028 |
| [P1 Odkazy](P1/) | stavba textu, 1 220 údajů e-Sbírky o cílech odkazů a 648 cílů vnitřních odkazů přečtených z textu v lednovém znění, 742 bodů novely, 63 přečíslování | N1 až N11, O1 až O5 |
| [P2 Význam](P2/) | 2 892 případů modelu proti výpočtu z textu, 7 z 346 ustanovení aspoň zčásti, část v [situaci výstavba sítí](../../situace/vystavba-vhcn/P2/) | O6, [souběh se zákonem č. 218/2026 Sb.](../218-2026-site-s-velmi-vysokou-kapacitou/#n2-dvě-povolení-uplynutím-lhůty-vedle-sebe) |
| [P3 Proces](P3/) | 23 přechodů v 3 řízeních, soupis 155 lhůt, [zrychlené řízení](../../situace/vystavba-vhcn/P3/) v situaci | žádná slepá ulička |
| [P4 Důkazy](P4/) | 8 vět o modelu, přezkum počítaný od zveřejnění v [situaci](../../situace/vystavba-vhcn/P4/) | O6, mezera ze zákona č. 218/2026 Sb. tu nevzniká |

## Meze

- **Model pokrývá jen malou část zákona.** Aspoň zčásti je porovnaných 7 ustanovení z 346. Dalších 89 obsahuje lhůtu nebo číselnou mez a porovnat by šla, zbytek posuzuje člověk.
- **Existující cíl neznamená správný cíl.** Kontrola pozná odkaz na ustanovení, které není, a odkaz na místo, které novela č. 215/2026 Sb. přečíslovala, když se odkazující text ve stejný den nezměnil. Nepozná odkaz, který byl věcně špatně už dřív, ani posun způsobený staršími novelami.
- **Promítnutí novely je ověřené jen zhruba.** „Ověřeno“ znamená, že slova z bodu novely jsou někde v cílovém ustanovení. Neověřuje se jejich přesné místo ani to, že nahrazená slova zmizela.
- **Odkazy na jiné předpisy nejsou ověřené.** V lednovém znění jich je 472. Cílové předpisy většinou v archivu nejsou.
- **U 180 bodů novely se promítnutí strojově ověřit nedalo.** Jde hlavně o body, které slova jen zrušují nebo přečíslovávají. Přečíslování nepřímo hlídá kontrola souvislých řad.
- **Prováděcí vyhlášky a nařízení v archivu nejsou.** Zákon obsahuje 23 zmocnění.
- Kontrola proběhla nad informativním úplným zněním e-Sbírky. Závazné je znění vyhlášené ve Sbírce zákonů.
