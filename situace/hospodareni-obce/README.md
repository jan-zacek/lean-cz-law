# Životní situace: hospodaření obce

Právní stav od 29. 8. 2026, zpracováno k 30. 12. 2026.

> Pracovní materiál. Neprošel právní kontrolou, není to úřední výklad.

Obec žije hlavně z podílu na daních a zákon jí hlídá dluh. Obě věci upravují jiné zákony: jeden říká, kolik daní dostane, druhý, kolik smí dlužit, a když dluží moc, první jí část daní pozastaví. Tady jsou spojené do jednoho výpočtu.

**Hlavní nález: zákon chce, aby obec nad limitem dluh snížila, ministerstvo podle všeho posuzuje zaplacené splátky.** Podle čistého snížení dluhu by za rok 2025 povinnost nesplnilo 90 až 100 obcí, ministerstvo jich napočítalo 16.

**V zákoně je i skok:** komu do povinného snížení chybí koruna, tomu se má pozastavit převod daní ve výši plných 5 % překročení. V praxi se to zatím neprojevilo. Podle zpráv za roky 2019, 2023, 2024 a 2025 ministerstvo převod nepozastavilo žádné obci a od 29. 8. 2026 má zákon i tři výjimky.

## Předpisy v této situaci

| Předpis | Role | Hodnocení |
| --- | --- | --- |
| [Zákon č. 23/2017 Sb.](../../zakony/23-2017-rozpoctova-odpovednost/), rozpočtová odpovědnost | dluhový limit a povinné snížení, § 17 | 4 nálezy |
| [Zákon č. 243/2000 Sb.](../../zakony/243-2000-rozpoctove-urceni-dani/), rozpočtové určení daní | podíly na daních, pozastavení převodu | 2 nálezy |
| [Zákon č. 218/2000 Sb.](../../zakony/218-2000-rozpoctova-pravidla/), rozpočtová pravidla | státní rozpočet, provizorium | 2 nálezy |
| [Zákon č. 250/2000 Sb.](../../zakony/250-2000-uzemni-rozpocty/), územní rozpočty | rozpočet obce, městské části | podklad |
| [Zákon č. 90/1995 Sb.](../../zakony/90-1995-jednaci-rad-snemovny/), jednací řád Sněmovny | schvalování státního rozpočtu | 1 pozorování |
| [Zákon č. 155/2026 Sb.](../../zakony/155-2026-novela-verejnych-rozpoctu/) | novela, která čtyři z těchto zákonů změnila | podklad |

## Jak dluhové pravidlo běží podle zákona

1. K rozvahovému dni se dluh porovná s 60 % průměru příjmů za poslední 4 roky.
2. Kdo je nad limitem, musí v dalším roce snížit dluh aspoň o 5 % rozdílu.
3. Kdo to nesplní a na konci roku je pořád nad limitem, tomu ministerstvo v následujícím roce pozastaví převod části daní. Výše je 5 % z rozdílu, který zbyl.
4. Ministerstvo převod nepozastaví, když platí některá ze tří výjimek.
5. Když dluh klesne pod limit, pozastavené peníze obec dostane. Dřív si o ně může požádat jen na úhradu dluhu.

## Výsledky podle úrovní

| Úroveň | Co se kontrolovalo | Výsledek |
| --- | --- | --- |
| P0 Archiv | texty šesti předpisů | uložené u jednotlivých zákonů, otisky hlídá `zakony/citaty.py` |
| [P1 Odkazy](P1/) | 1 085 odkazů uvnitř pěti zákonů, 29 program neurčil | 3 odkazy bez cíle, popsané u zákonů |
| [P2 Význam](P2/) | 7 640 výsledků modelu proti výpočtu z textu zákona | bez rozdílu, v 1 508 případech vyšlo pozastavení |
| P3 Proces | | neprověřeno |
| [P4 Důkazy](P4/) | 19 vět | vše prošlo, jen standardní axiomy |
| [P6 Dopady](P6/) | dluhové pravidlo na výkazech obcí za roky 2016 až 2025 | asi 577 obcí nad limitem, praxe se liší od textu zákona |

Kontrolní výpočet čte limit, sazby, váhy a koeficienty přímo z archivovaného textu. Počty případů v P2 popisují zkušební data, skutečné obce jsou v P6.

## Co přesně dokazuje Lean

Věty platí pro čisté snížení dluhu, tedy pro text zákona. O tom, jak pravidlo vyhodnocuje ministerstvo, nic neříkají.

- **Pozastaví se skoro celá povinná splátka, i když chybí koruna.** Při stejných příjmech a nerostoucím dluhu je to vždy víc než 95 % povinné splátky a nejvýš celá.
- **Pozastavení nehrozí tomu, kdo splnil povinné snížení**, kdo se dostal pod limit nebo komu ministerstvo uznalo výjimku.
- **Překročení beze změny dluhu má jedinou příčinu:** klesl součet příjmů za čtyři roky.
- **Povinné tempo pod limit nevede.** Při stejných příjmech zůstane obec nad limitem po libovolném počtu let, rozdíl se zmenší na polovinu za 14 let. Z 5 milionů Kč zbude po deseti letech 2 993 684 Kč.
- **Rozdělení daní nemá skoky.** Váhy dávají přesně jedničku a násobek pro obec roste s každým obyvatelem o 1,0000 až 1,3663.

Mimo model skript spočítal i lhůtu z § 24 odst. 5 rozpočtových pravidel: na žádost podanou poslední den zbývá 14 až 17 dnů.

## Meze

- Příklady jsou modelové. Počty skutečných obcí a jejich omezení jsou v [P6](P6/).
- Kontrolní výpočet i model psal stejný autor. Shoda chrání před překlepem, ne před společným omylem ve výkladu.
- Co patří do dluhu a do příjmů, model nepočítá, bere je jako vstup. Stejně tak výjimky v § 6a odst. 1.
- Státní rozpočet, výdajový rámec, dluhová brzda státu a pravidla EU v modelu nejsou.

## Spuštění

```bash
python -X utf8 situace/hospodareni-obce/overit.py "$(elan which lean)" /tmp/obec
```
