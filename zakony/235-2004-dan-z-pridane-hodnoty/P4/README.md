<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co o modelu platí vždy

**11 dokázaných vět.** Porovnání v [P2](../P2/) zkouší jen vybrané případy, věta platí pro všechny vstupy modelu. Nálezy opřené o tyto věty: N2, N3.

| Věta | Co říká |
| --- | --- |
| `koeficient_neurcen` | Nález N2: koeficient není určen právě tehdy, když je součet plnění s nárokem záporný a osvobozená plnění ho přesně vyrovnají na nulu. |
| `koeficient_skok` | Skok u nálezu N2: při záporném součtu −100 000 Kč dá osvobozené plnění 99 999 Kč koeficient 100 %, 100 000 Kč žádný a 100 001 Kč koeficient 0 %. |
| `plny_odpocet_nad_94` | Plný odpočet má plátce už při podílu nad 94 %, ne až od 95 %: nejdřív se zaokrouhluje nahoru, potom se porovnává s 95 %. |
| `podminka_plati_vzdy` | Nález N3: lhůta podle § 101b odst. 4 písm. b) skončí nejvýš 24 dnů po lhůtě podle písmene a), v přestupném i nepřestupném roce. Hranice 25 dnů tedy nevyřadí žádný den úmrtí. Záporný rozdíl se tu bere jako menší než 25. |
| `lhuta_b_delsi_jen_na_zacatku` | K nálezu N3: lhůta podle písmene b) je delší než podle písmene a) jen při úmrtí v prvních 24 dnech čtvrtletí. Jindy je stejná nebo kratší. |
| `oba_vypocty_dane_shodne` | Daň spočtená ze základu a daň spočtená z úplaty včetně daně jsou stejné, pokud se nic nezaokrouhluje. |
| `platcem_behem_roku` | Kdo nic nesdělí, je plátcem už během roku jen při obratu nad 2 536 500 Kč. Při obratu nad 2 000 000 Kč do této částky až od ledna. |
| `ctvrtletni_ma_dele` | Čtvrtletní plátce má na zaplacení stejně dlouhou dobu jako měsíční, nebo o jeden či dva měsíce delší. |
| `skok_upravy_odpoctu` | Skok, který plyne ze zákona: u stavby s daní 2 100 000 Kč se změna využití o 10 procentních bodů neupravuje, změna o 11 bodů znamená 23 100 Kč ročně. |
| `prodej_v_prvnim_roce` | Prodej hned v prvním roce vrátí odpočet přesně podle rozdílu ukazatelů: jednorázová úprava se rovná celému rozdílu, ať je lhůta 5, nebo 10 let. |
| `skok_drobne_pohledavky` | Skok u drobné pohledávky: 20 000 Kč včetně daně opravit lze, 20 001 Kč ne. |

Věty jsou v [`Vety235.lean`](Vety235.lean). [`../overit.py`](../overit.py) hlídá, že projdou bez vynechaných důkazů a stojí jen na standardních axiomech Leanu.

## Meze

- Důkaz platí o modelu, ne o zákonu samotném. Že model odpovídá textu, dokládá P2.
- Že lhůta tří měsíců končí dnem stejného čísla a v kratším měsíci jeho posledním dnem, je předpoklad modelu. Zákon o dani z přidané hodnoty to neříká.

---

[Zpět na hodnocení zákona](../README.md)
