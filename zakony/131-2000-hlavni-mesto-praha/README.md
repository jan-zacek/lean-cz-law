# Zákon č. 131/2000 Sb., o hlavním městě Praze: složení orgánů a rozdělení rozhodování

Znění od 1. 1. 2027, stav k 30. 12. 2026. Nález N3 platí i pro znění od 1. 11. 2026.

> Pracovní materiál. Neprošel právní kontrolou, není to úřední výklad.

**§ 119 odkazuje na § 29 a 30, které zákon nemá. Pokud se většina počítá ze stanoveného počtu členů, může navíc rada městské části se šesti nebo osmi členy zůstat ve funkci s polovinou členů, a přitom nepřijmout žádné usnesení.**

| Nález | Jistota |
|---|---|
| N1 rada s polovinou členů | hypotéza, závisí na výkladu slov „všech jejích členů“; počty jsou dokázané |
| N2 hranice 25 000 000 Kč | doloženo textem, dopad malý |
| N3 odkaz bez cíle | doloženo textem |

Model přepisuje do Leanu dvě části zákona: kolik členů mají orgány mít a kolik hlasů potřebují (§ 48, § 60 až 62, § 69 až 71, § 88, § 90, § 94 až 96) a kdo rozhoduje o majetkovém jednání podle částky (§ 59 odst. 3, § 68 odst. 2 a 3, § 89 odst. 2, § 94 odst. 3).

## Nálezy

### N1 Rada městské části s polovinou členů trvá, ale neusnese se (závisí na výkladu)

**Problém.** Podle § 96 odst. 1 přebírá funkce rady zastupitelstvo, až když počet radních klesne „pod polovinu stanoveného počtu“ a není doplněn „alespoň na polovinu stanoveného počtu“. K usnesení rady je ale podle § 70 odst. 2, který se na radu městské části použije přes § 94 odst. 1, potřeba „nadpoloviční většiny všech jejích členů“. Polovina není nadpoloviční většina.

**Příklad.** Zastupitelstvo má 18 členů a stanoví šestičlennou radu, což § 95 odst. 1 dovoluje. Tři radní odstoupí. Rada má tři členy, tedy právě polovinu, takže § 96 odst. 1 nenastane a rada zůstává ve funkci. K usnesení potřebuje čtyři hlasy a má tři. Totéž platí pro osmičlennou radu se čtyřmi členy.

**Dopad.** Městská část má radu, která nemůže rozhodnout, a zastupitelstvo její funkce ze zákona nepřebírá. Záležitosti vyhrazené radě (§ 94 odst. 2) stojí, dokud zastupitelstvo radu nedoplní nebo neodvolá. U lichého počtu radních (5, 7, 9) problém nevzniká a nevzniká ani u rady hlavního města: § 71 žádá doplnění „alespoň na 6“ z 11, což je většina.

**Co s tím.** V § 96 odst. 1 nahradit slova „alespoň na polovinu stanoveného počtu“ slovy „alespoň na nadpoloviční většinu stanoveného počtu“ a stejně upravit podmínku poklesu.

**Na čem nález stojí.** Na výkladu, že „všemi členy“ rady je stanovený počet, ne počet právě obsazených míst. Kdyby se většina počítala z obsazených míst, nález odpadá. Zákon to výslovně neříká a výklad nebyl ověřen v judikatuře, metodikách ani komentářích. Dokázané je jen to, že při tomto výkladu mezera u sudého počtu vzniká a u lichého ne.

Doklad: věty `rada_mc_suda`, `n1_prave_suda` a `n1_priklad` ve [`P4/VetyPraha.lean`](P4/VetyPraha.lean), citáty v [`P1/nalezy.csv`](P1/nalezy.csv).

### N2 Majetková účast za přesně 25 000 000 Kč není vyhrazena nikomu

**Problém.** Zastupitelstvu hlavního města je vyhrazena majetková účast „o hodnotě vyšší než 25 000 000 Kč“ (§ 59 odst. 3 písm. b), radě „o hodnotě nižší než 25 000 000 Kč“ (§ 68 odst. 2 písm. m). Částka přesně 25 000 000 Kč nepatří ani do jednoho ustanovení. U ostatních sedmi dvojic zákon hranici radě přiznává včetně, například u vkladů „v hodnotě nepřevyšující 25 000 000 Kč“.

**Dopad.** Malý. O účasti za přesně 25 000 000 Kč rozhodne rada podle zbytkové působnosti v § 68 odst. 3. Na rozdíl od vyhrazené pravomoci ji ale může svěřit primátorovi nebo Magistrátu a zastupitelstvo si ji může vyhradit. Jde o nepřesnost v textu, ne o mezeru v rozhodování.

**Co s tím.** V § 68 odst. 2 písm. m) nahradit slova „nižší než“ slovem „nepřevyšující“.

Doklad: věty `n2_ucast` a `pary_bez_mezery`.

### N3 Odkaz na § 29 a 30, které zákon nemá

**Problém.** Podle § 119 odst. 1 písm. a) se zákon o správním řízení vztahuje na rozhodování „hlavního města Prahy a městských částí podle § 29 a 30“. Zákon v archivovaných zněních § 29 ani § 30 nemá.

**Dopad.** Písmeno a) nemá na co dopadnout. Správní řízení v přenesené působnosti pokrývá písmeno b) téhož odstavce.

**Co s tím.** Písmeno a) zrušit, nebo odkaz nahradit ustanovením, na které má mířit. Kdy a čím § 29 a 30 zanikly, archiv nedokládá, starší znění v něm nejsou.

## Co se ověřilo

- **P0 Archiv.** Dvě znění z e-Sbírky s otisky: od 1. 11. 2026 a od 1. 1. 2027. Novější znění reaguje na nový stavební zákon a vypouští ustanovení o finanční kontrole; modelované paragrafy mají v obou zněních stejný text.
- **P1 Odkazy.** Z 269 odkazů uvnitř zákona 9 program neurčil (odkazy na přílohy a rozsahy) a 2 odkazy bez cíle jsou nález N3.
- **P2 Význam.** Kontrolní výpočet čte počty členů a částky přímo z textu zákona: šest pásem počtu obyvatel, 9 druhů jednání a 6 různých částek. S modelem v Leanu se shodl ve všech 12 906 výsledků, včetně částek o haléř nad a pod každou hranicí.
- **P4 Důkazy.** 19 vět, všechny jen se standardními axiomy. Mimo nálezy dokazují například:
  - kde se rada volí, tam jde vždy složit;
  - devět radních smí mít jen zastupitelstvo, které má aspoň 27 členů;
  - městská část do 10 000 obyvatel, která počet zastupitelů neurčí včas, radu nevolí;
  - dvě protichůdná usnesení nemohou obě získat většinu všech členů;
  - co je podle částky vyhrazeno zastupitelstvu hlavního města, je ve stejné výši vyhrazeno i zastupitelstvu městské části.

Kontroly spustí `python -X utf8 overit.py <lean> <prázdná složka>`, výsledek je v [`overeni.json`](overeni.json).

## Meze

- **Statut hlavního města Prahy není v archivu.** § 89 odst. 2 platí jen pro jednání, která městské části svěřuje zákon nebo Statut, a Statut může rozhodování rady městské části upravit jinak (§ 94 odst. 1). Model proto neodpovídá na otázku, kdo rozhoduje v konkrétní městské části, jen co plyne ze zákona.
- **Výjimky popsané slovy model nepočítá.** Dotace ze státního rozpočtu a v krizovém stavu, sociální výpomoci, ručení ze smlouvy o spolupráci a jednání bez částky (nemovité věci, dluhopisy, splátky nad 18 měsíců) jsou mimo model.
- **Počty, ne osoby.** Zda mandát vznikl a trvá, zda bylo zasedání řádně svoláno a kdo je ve střetu zájmů, model neřeší.
- **Mimo model zůstává** většina zákona: odměny a příloha č. 2, lhůty pro svolání zasedání a zveřejnění záměrů, dozor (§ 106 až 114), svěřený majetek, § 96 odst. 2 a 3. P3 (proces a lhůty), P5 a P6 nejsou zpracované.
- **Odkazy do jiných zákonů** kontrola P1 neprověřuje.
- Soudní rozhodnutí ani odborná literatura k výkladu „všech členů“ nebyly dohledány.
