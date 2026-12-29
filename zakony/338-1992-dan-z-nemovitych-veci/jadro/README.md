# Daň z nemovitých věcí • výpočet k 1. lednu 2027

## Ověřená fakta

**Výsledek pro modelový byt na Praze 4 činí 2 387 Kč.** Plocha 82 m² v bytovém domě s kvalifikovaným podílem na pozemku dává po násobení 1,22 a zaokrouhlení 101 m². Sazba 3,50 × 4,5 činí 15,75 Kč/m². Daň před úpravami je 1 591 Kč. Při IK 1,0, celém podílu, bez osvobození a MK 1,5 je výsledkem 2 387 Kč. Pro Prahu 6 vychází při VK 5,0 a MK 2,0 částka 3 536 Kč. Oba příklady předpokládají absenci zvláštního OOP. Vyhlášky [11/2024](https://praha.eu/documents/d/praha/vyhlaska-c-11-2024), [12/2025](https://sbirkapp.gov.cz/detail/SPPGSHO2FHERZ7TG) a [sdělení MF pro rok 2027](https://mf.gov.cz/cs/dane-a-ucetnictvi/dane/danova-a-celni-legislativa/2026/inflacni-koeficient-pro-dan-z-nemovitych-veci-zust-64563) určují použité parametry.

### Spuštění

Samostatné jádro CzechPropertyTax.lean obsahuje výpočet i všechny důkazy. Postačí [Lean 4.19.0](https://github.com/leanprover/lean4/releases/tag/v4.19.0) se standardní knihovnou. Soubor lean-toolchain určuje verzi pro elan. Příkazy v PowerShellu v rozbalené složce se spustitelným souborem lean na PATH jsou následující.

```powershell
lean -DwarningAsError=true -o CzechPropertyTax.olean CzechPropertyTax.lean
$env:LEAN_PATH = (Get-Location).Path
lean --run Example.lean 8200 15
lean Audit.lean
python -X utf8 verify.py
```

První parametr ukázky udává setiny m², druhý desetiny MK. Změna druhého parametru simuluje jiný koeficient. Ukázka ponechává VK 4,5. Kontrolní skript potřebuje Python 3.11+ bez dalších balíčků. Lze jej spustit i samostatně, případně určit cestu ke kompilátoru proměnnou prostředí LEAN. Návratový kód odlišný od nuly znamená selhání. Skript obnovuje verified.json a lean-output.txt až po úspěšné kontrole.

### Rozsah a rozhraní

Model vychází z [338/1992 Sb., znění k 1. 1. 2027](https://www.zakonyprolidi.cz/cs/1992-338/zneni-20270101), [e-Sbírky](https://e-sbirka.gov.cz/sb/1992/338), [pokynů EPO DNEDP6](https://adisspr.mfcr.cz/dpr/adis/idpr_pub/epo2_info/popis_struktury_detail.faces?zkratka=DNEDP6) a [pokynu GFŘ 91154/26/7700-40121-013876](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/91154_26_MP_urceni_zastavene_plochy.pdf). Kontrola proběhla 28. 12. 2026.

| Předpis | Vstup a funkce | Význam |
|---|---|---|
| § 5, 5a, 6 | LandSheet, landTrace | Deset skupin, čisté výměry v setinách m². U zemědělské půdy povinná vyhlášková cena v haléřích za m², u lesa pevně 380 haléřů. Úhrn cen se zaokrouhlí před sazbou. |
| § 10, 10a, 11 | BuildingSheet, item, buildingTrace | Osm skupin, samostatné sazby příslušenství, prahy podlaží bez předčasného zaokrouhlení. U jednotky má přednost katastr, pak prohlášení vlastníka, pak skutečný stav. |
| § 11a | extraArea10000, extraRate | U domu příplatek 3,50 Kč, u jednotky kladný rozdíl proti sazbě 18 Kč. Vstup už vylučuje osvobozené a vyňaté prostory. Ř. 318 na dvě místa, ř. 319 nahoru na Kč podle DNEDP6. |
| § 11b–e | settle, assess2027 | Úhrn základů za list, celé Kč po sazbě, zvýšení a osvobození, IK, podíl, MK. Každý list má jedinečné ID. Portfolio patří jednomu poplatníkovi u jednoho správce. |
| § 11f | nextInflationCoeff, effectiveLandInflation | Index 109,99 % se zadá jako 10999. Vstup IK 10 znamená 1,0. A a B vždy 1,0, W přebírá obecný IK. |
| § 12, 12ab | validMK, resolveLocalCoeff | A, B a W jen skupinový MK 0,5–1,5. Jinak přednost OOP, MČ před katastrem, souběh se skupinou, obec, výchozí 1,0. Výjimka z maxima pouze u MČ nebo obvodu. |
| § 12f, 16a, 16b | category, ozvApplies, oopApplies | Počet z vyhlášky k RUD. Pomocné kontroly lhůt pracují s platnými daty YYYYMMDD, včetně nápravné vyhlášky. Volají se před sestavením LocalCoeffConfig. |
| § 13a, 15 | branchTax, schedule, assess2027 | Samostatné minimum 90 Kč až ze součtu každé větve. Pod 50 Kč se částka stanoví, předpis je nulový. Nad 5 000 Kč se vracejí dvě stejné poloviny v haléřích nebo volba úhrady najednou. |
| § 19c | History, Footprint, oldRules | Zadávají se obě geometrie k rozhodnému dni. Datum dokončení nebo změny podle nové úpravy se porovnává s 1. lednem. Funkce withBay stačí, pokud se liší jen nezapočteným arkýřem. |

Rozhraní computeLandTaxKc a computeBuildingTaxKc vrací výsledek listu před minimy. Trace obsahuje zaokrouhlený základ (Kč nebo m²), hrubou daň v Kč, zvýšení před zaokrouhlením v miliontinách Kč, osvobození v haléřích a částky po jednotlivých krocích. Výstup Except.error označuje nekonzistentní vstup. Neplatný MK se neořezává. Funkce assess2027 fixuje rok a IK, funkce assess přijímá scénář. Změna roku sama neaktualizuje sazby ani vyhlášky.

### Výsledky kontroly

Z celkem **76 vět** je 21 obecných a 55 konkrétních ověření. U 60 vět nehlásí Lean žádné axiomy. U zbývajících jsou povoleny výhradně propext, Classical.choice a Quot.sound. Audit pokrývá každou pojmenovanou větu. Zdroj neobsahuje sorry, admit, native_decide ani vlastní axiomy.

| Kontrola | Počet | Neshody |
|---|---:|---:|
| Částky 1–5 000 Kč × 46 koeficientů | 230 000 | 0 |
| Pět úrovní MK, na každé sedm možností, tři řešení souběhu | 50 421 | 0 |
| Listy pozemků | 10 000 | 0 |
| Listy staveb | 9 000 | 0 |
| Listy jednotek | 5 000 | 0 |
| **Součet** | **304 421** | **0** |

Vectors.lean generuje hodnoty přímo z jádra. Python používá samostatné vzorce s fractions.Fraction a kontroluje u každého listu sedm veličin. Srovnání s binární aritmetikou v samostatném pokusu dalo 1 389 odchylek z 230 000. Příklad 25 × 2,2 dává přesně 55 Kč, zatímco ceil nad float64 může vrátit 56 Kč.

### Odchylky od předlohy

| Kontrola | Předloha | Ověřený výpočet za list |
|---|---:|---:|
| Nádvoří 1 000 m², osvobození 100 Kč, podíl 1/2, IK a MK 1,0 | 75 Kč | 125 Kč |
| Les 994 m², IK a MK 1,0 | 17 Kč | 18 Kč po zaokrouhlení 3 777,20 na 3 778 Kč |
| Dům 101 m², VK 1,0, podnikání 1 m², IK a MK 1,0 | 357 Kč | 358 Kč po samostatném zaokrouhlení 353,50 a 3,50 Kč |
| Katastr 3,5, skupina 0,8, přednost skupiny vůči MČ, bez MČ | 0,8 | 3,5 podle § 12 odst. 7 |

Kontrolní portfolio z předlohy dává 1 236 Kč za dům, 210 Kč za nádvoří a 76 Kč za zahradu, celkem 1 522 Kč. Příklady TV5 a TV6 dávají 1 054 Kč a 1 166 Kč. TV3 začíná částkou 403 Kč před MK. Výsledky 2 015 Kč a 323 Kč ověřují samotný dopad hodnot 5,0 a 0,8.

### Poznámka ke zveřejněné verzi

Text je ponechán tak, jak model provázel při ověřování, jen byl vypuštěn odstavec o nesouvisejícím projektu. Známé nepřesnosti tohoto README jsou v [závěrečné zprávě](../P5/zprava.html) pod N11: odkaz s popiskem 12/2025 vede na vyhlášku 11/2024.

## Hypotézy / nejisté informace

**NEVÍM**, zda pro konkrétní nemovitost existuje zvláštní OOP nebo nárok na osvobození. Právní kvalifikace předmětu daně, poplatníka, výjimek, ceny půdy, příslušnosti k území, slučitelnosti položek a platnosti jednotlivých aktů musí být doložena na vstupu. Automatické načítání KN a vyhlášek není součástí výpočtu. U Říčan je 0,8 parametr převzatý ze zadání, nikoliv ověřený přepis konkrétní přílohy OZV.

**NEVÍM**, jak správce rozdělí lichou korunu při předpisu dvou splátek v celých Kč. Výstup ukazuje matematicky stejné poloviny v haléřích. Uvedeny jsou standardní zákonné termíny, bez posunů podle daňového řádu, mimořádných lhůt podle § 15 odst. 5 a doměření. U řádku 318 se při přesnosti nad dvě desetinná místa používá konvence aritmetického zaokrouhlení na dvě místa.

Důkazy se vztahují k explicitním definicím a předpokladům. Věta split_with_local předpokládá stejnou částku před podílem a stejný MK. Nezahrnuje různé osobní nároky na osvobození. Testy neprokazují shodu všech budoucích případů s EPO ani úplnost formalizace procesních ustanovení.
