# Zákon č. 215/2026 Sb., novela stavebního zákona a dalších zákonů: hodnocení P1

Vyhlášené znění a znění od 1. 1. 2027, stav k 29. 12. 2026. Hodnotí se dopad čl. I na [stavební zákon](../283-2021-stavebni-zakon/) a dopad na odkazy v [zákoně č. 416/2009 Sb.](../416-2009-strategicky-vyznamna-infrastruktura/)

> Pracovní materiál. Neprošel právní kontrolou, není to úřední výklad.

**Novela má čtyři vady. Část změn platí už od 1. 12. 2026, ale ustanovení, na kterých závisejí, až od 1. 1. 2027. Jeden nový odstavec odkazuje na paragraf, který novela sama ruší. Jeden bod ukládá dvě doplnění na stejné místo bez určení pořadí. A jedno přečíslování písmen nedoprovází oprava odkazu, který na ně míří.** První vada se týká jen prosince 2026, ostatní trvají.

## Nedostatky v předpisu

### N1: Dělená účinnost rozpojila související body

Čl. LXXXV písm. a) vyjmenovává body, které platí od prvního dne měsíce po vyhlášení, tedy od 1. 12. 2026. Ostatní platí od 1. 1. 2027. V šesti případech zůstala na každé straně polovina jedné změny.

| Platí od 1. 12. 2026 | Platí až od 1. 1. 2027 | Co v prosinci nesedí |
| --- | --- | --- |
| bod 560: nový § 264 odst. 8 odkazuje na § 111a | bod 260: vkládá § 111a | [stavební zákon N1](../283-2021-stavebni-zakon/#n1-obnova-stavby-odkazuje-na--111a-který-ještě-neplatí) |
| bod 527: zrušuje § 244 | bod 596: opravuje § 301, který na něj odkazuje | [stavební zákon N2](../283-2021-stavebni-zakon/#n2-přestupek-odkazuje-na-zrušený--244) |
| bod 426: § 187 odst. 5 odkazuje na poznámku č. 80 | bod 126: poznámku č. 80 vkládá | [stavební zákon N4](../283-2021-stavebni-zakon/#n4-chybí-poznámka-pod-čarou-č-80) |
| bod 446: doplňuje § 193 odst. 4 až 6 | bod 444: vkládá nový odstavec 2 a dosavadní přečíslovává na 3 | [stavební zákon N7](../283-2021-stavebni-zakon/#n7--193-nemá-odstavec-3) |
| body 646 a 673 až 680: přečíslovávají položky příloh č. 1 a 2 | body 360, 361 a 364: mění odkazy na ty položky v § 159 | [stavební zákon N10](../283-2021-stavebni-zakon/#n10-výjimky-ze-svépomoci-míří-v-prosinci-na-jiné-stavby) |
| čl. LXIV bod 25: doplňuje § 2n odst. 4 | čl. LXIV bod 24: zrušuje dosavadní odst. 3 | [zákon č. 416/2009 Sb. N1](../416-2009-strategicky-vyznamna-infrastruktura/) |

- **Úroveň:** P1
- **Ustanovení a znění:** čl. LXXXV písm. a) a body čl. I a čl. LXIV uvedené v tabulce, vyhlášené znění
- **Trvání:** od 1. 12. 2026 do 31. 12. 2026
- **Dopad:** Jen prosinec 2026. Lednové znění je ve všech šesti případech opravené. Pro jednání z prosince 2026 ale zůstává rozhodné prosincové znění.
- **Co s tím:** Zpětně už nic. Pro příští novely: před vyhlášením projít body s dřívější účinností a ověřit, že cíle jejich odkazů platí ve stejný den a že se ve stejný den mění i odkazy na místa, která tyto body přečíslovávají.
- **Jak se našel:** Kontroly odkazů, stavby a přečíslování v prosincovém znění [stavebního zákona](../283-2021-stavebni-zakon/P1/) a kontrola odkazů zákona č. 416/2009 Sb., citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

### N2: Nový odstavec odkazuje na paragraf, který novela ruší

Bod 203 zrušuje § 91. Bod 444 vkládá do § 193 nový odstavec 2, který odkazuje na „náklady uvedené v § 91 odst. 1“. Oba body platí od 1. 1. 2027.

- **Úroveň:** P1
- **Ustanovení a znění:** čl. I body 203 a 444, vyhlášené znění
- **Trvání:** od 1. 1. 2027, trvá
- **Dopad:** Trvalý, popisuje ho [stavební zákon N5](../283-2021-stavebni-zakon/#n5-plánovací-smlouva-odkazuje-na-zrušený--91).
- **Co s tím:** Opravit odkaz v § 193 odst. 2. Pro příští novely: po zrušení paragrafu vyhledat jeho číslo i v nově vkládaných textech téže novely, nejen v dosavadním znění.
- **Co mluví proti:** Odkaz může být míněn na § 91 ve znění do 31. 12. 2026. Text to neříká a novela stejný odkaz jinde vypustila.
- **Jak se našel:** Vlastní čtení odkazů v [`odkazy.py`](../283-2021-stavebni-zakon/P1/odkazy.py) stavebního zákona, citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

### N3: Dvě doplnění na stejné místo

Bod 497 doplňuje do § 230 odst. 2 slova „na konci textu věty první“ a další slova „na konci textu odstavce 2“. Odstavec měl jedinou větu, obě místa jsou totožná. Úplné znění e-Sbírky obsahuje jen první doplnění.

- **Úroveň:** P1
- **Ustanovení a znění:** čl. I bod 497, vyhlášené znění
- **Trvání:** od 1. 12. 2026, trvá
- **Dopad:** Trvalý, popisuje ho [stavební zákon N8](../283-2021-stavebni-zakon/#n8-v-úplném-znění--230-odst-2-chybějí-slova-z-novely).
- **Co s tím:** Nahradit pokyn novým zněním celé věty.
- **Co mluví proti:** Pokyn lze provést tak, že se obě doplnění zařadí za sebe v pořadí, v jakém je bod uvádí. Vada pak není v novele, ale ve složení úplného znění.
- **Jak se našel:** Kontrola promítnutí novely [`novela.py`](../283-2021-stavebni-zakon/P1/novela.py), citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

### N4: Přečíslování bez opravy odkazu

Bod 577 vkládá do § 277 odst. 1 nové písmeno e) a dosavadní písmena e) a f) označuje jako f) a g). Odstavec 2 téhož paragrafu odkazuje na „odstavci 1 písm. a), b), c), e) a f)“ a novela ho nemění.

- **Úroveň:** P1
- **Ustanovení a znění:** čl. I bod 577, vyhlášené znění; § 277 odst. 2 stavebního zákona ve znění od 1. 1. 2027
- **Trvání:** od 1. 1. 2027, trvá
- **Dopad:** Popisuje ho [stavební zákon N9](../283-2021-stavebni-zakon/#n9-odkaz-v--277-odst-2-míří-po-přečíslování-na-jiné-podmínky).
- **Co s tím:** Opravit odkaz v § 277 odst. 2, nebo záměr vyjádřit výslovně. Pro příští novely: ke každému pokynu „dosavadní … se označují jako …“ vyhledat odkazy na dotčená místa.
- **Co mluví proti:** Kontrola ověřila jen text: novela písmena posunula a odstavec 2 nezměnila. Důvodovou zprávu nečetla, takže neví, zda se podmínky pro odborníka z vysoké školy měnit měly. Do jejího přečtení jde o podezření na opomenutí, ne o doloženou chybu.
- **Jak se našel:** Kontrola přečíslování [`precislovani.py`](../283-2021-stavebni-zakon/P1/precislovani.py), citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

## Výsledky podle úrovní

| Úroveň | Co se kontrolovalo | Výsledek |
| --- | --- | --- |
| [P0 Archiv](P0/) | vyhlášené znění ve dvou formátech a znění od 1. 1. 2027 | otisky v manifestu |
| [P1 Odkazy](P1/) | návaznost bodů na čl. LXXXV a [promítnutí bodů čl. I do úplného znění](../283-2021-stavebni-zakon/P1/) | N1 až N4 |
| P2 až P4 | | novela se samostatně nemodeluje, její výsledek je ve stavebním zákoně |

## Meze

Kontrola prošla čl. I a odkazy ve dvou zákonech. Novela mění desítky dalších předpisů, ty prověřené nejsou. Počty a meze kontroly čl. I uvádí [přehled P1 stavebního zákona](../283-2021-stavebni-zakon/P1/).
