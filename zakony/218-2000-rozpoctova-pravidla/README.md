# Zákon č. 218/2000 Sb., rozpočtová pravidla: hodnocení P0 až P5

Znění od 1. 1. 2027, stav k 31. 12. 2026.

> Pracovní materiál. Neprošel právní kontrolou, není to úřední výklad.

**Vláda smí při zhoršené bezpečnostní situaci překročit výdaje o 10 %, ale zákon neříká, z čeho se to počítá v rozpočtovém provizoriu.**

Model přepisuje do Leanu odvod a penále u státní dotace (§ 44a), rozpočtové provizorium (§ 9), rozpočtovou rezervu (§ 27) a překročení výdajů (§ 31). Dotace a rozpočtové provizorium jsou zapsané jako tabulky řízení.

## Nedostatky v předpisu

### N1: Z čeho se počítá 10 % v provizoriu

Podle § 31 odst. 1 může vláda „překročit celkové výdaje stanovené zákonem o státním rozpočtu až o 10 %“. Odstavec 4 to „obdobně“ vztahuje i na provizorium. V něm ale zákon o rozpočtu na daný rok ještě neplatí a čerpá se po měsících, nejvýš po dvanáctině posledního schváleného rozpočtu (§ 9 odst. 3).

Modelový příklad: poslední rozpočet má výdaje 1 200 miliard Kč, provizorium trvá dva měsíce.

| Výklad | Základ | Překročení nejvýš o |
| --- | --- | --- |
| celý poslední schválený rozpočet | 1 200 miliard Kč | 120 miliard Kč |
| součet měsíčních ukazatelů | 200 miliard Kč | 20 miliard Kč |

- **Úroveň:** P2 a P4
- **Ustanovení a znění:** § 31 odst. 1 a 4 a § 9 odst. 3, znění od 1. 1. 2027
- **Trvání:** zjištěno ve znění od 1. 1. 2027, trvá
- **Dopad:** Po dvou měsících provizoria se oba výklady liší šestkrát.
- **Co s tím:** Doplnit do § 31 odst. 4, z jaké částky se 10 % počítá.
- **Co mluví proti:** Slovo „obdobně“ dovoluje pravidlo přizpůsobit a provizorium má samo o sobě vlastní strop. Druhý výklad proto může být přirozenější. Text to ale neříká.
- **Jak se našel:** Čtením ustanovení při přípravě situace [hospodaření obce](../../situace/hospodareni-obce/). Oba výklady počítá [`P2/kontrola.py`](P2/kontrola.py) a jejich poměr dokazují věty `n1_pomer_vykladu`, `n1_shoda_po_roce` a `n1_priklad` v [`P4/Vety218.lean`](P4/Vety218.lean), citáty jsou v [`P1/nalezy.csv`](P1/nalezy.csv).

### N2: Odkaz na § 72, který zákon nemá

§ 3 písm. h) bod 6 odkazuje u účtů sdružených prostředků na „§ 72“. Po § 70 následuje § 73. Stejné to bylo i ve znění od 1. 1. 2026.

- **Úroveň:** P1
- **Ustanovení a znění:** § 3 písm. h) bod 6, znění od 1. 1. 2027
- **Trvání:** nejméně od 1. 1. 2026, trvá
- **Dopad:** Není zřejmé, které účty bod myslí.
- **Co s tím:** Odkaz opravit nebo vypustit.
- **Co mluví proti:** Kontrola nenašla nic, co by nález zpochybnilo. Ověřila jen, že § 72 není ve znění od 1. 1. 2026 ani od 1. 1. 2027. Starší znění ani novelu, která paragraf zrušila, nečetla, takže neví, co § 72 upravoval.
- **Jak se našel:** Kontrola odkazů v situaci [hospodaření obce](../../situace/hospodareni-obce/P1/), citát v [`P1/nalezy.csv`](P1/nalezy.csv).

## Pozorování

**O1: Na žádosti z konce listopadu má ministerstvo zhruba polovinu času.** Lhůta je 30 dnů, nejpozději ale do 15. prosince (§ 24 odst. 5). Na žádost podanou v poslední možný den tak zbývá podle kalendáře 14 až 17 dnů. Zákon to říká výslovně, nejde o rozpor.

**O2: Zaokrouhlení v § 9, 27 a 31 nechybí.** Dvanáctina a 10 % jsou horní meze, 0,3 % rezervy je dolní mez. U meze je jasné, kterým směrem se na celou korunu jde.

**O3: Přeskočené písmeno.** V § 7 odst. 1 následuje po písmenu p) písmeno r).

**O4: Poznámky pod čarou.** Poznámka č. 42 je v úplném znění dvakrát. Na poznámky č. 11e, 17a a 41a už žádné ustanovení neodkazuje.

**O5: Penále u státu a u obce se liší hranicí.** Sazba i strop jsou stejné. Penále přesně 1 000 Kč se u státní dotace vyměří (§ 44a odst. 10), u dotace od obce neuloží (§ 22 odst. 8 zákona č. 250/2000 Sb.).

## Výsledky podle úrovní

<!-- Tabulku skládá P5/prehledy.py z výsledků kontrol. -->

| Úroveň | Co se kontrolovalo | Výsledek |
| --- | --- | --- |
| [P0 Archiv](P0/) | 8 souborů, znění: 1. 1. 2026, 29. 8. 2026, 1. 11. 2026, 1. 1. 2027 | otisky v manifestu |
| [P1 Odkazy](P1/) | stavba textu a 577 vnitřních odkazů ve znění od 1. 1. 2027, čtené dvakrát | N2 |
| [P2 Význam](P2/) | 3 160 případů modelu proti výpočtu z textu, 4 z 112 ustanovení aspoň zčásti | N1 |
| [P3 Proces](P3/) | 27 přechodů v 2 řízeních, soupis 23 lhůt | žádná slepá ulička |
| [P4 Důkazy](P4/) | 9 vět o modelu | N1 |

## Meze

N1 našlo čtení textu. Strojová kontrola potvrzuje čísla v příkladu, ne to, který výklad je správný. Důvodová zpráva se neprocházela. Soulad výjimek v § 8 odst. 3 s pravidly EU se neověřoval, příslušné nařízení v archivu zatím není.
