<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti 22 z 169 ustanovení.** K výpočtu a významu patří N3, N4, N6, N7, N13.

## Vlastní model

Model je v [`jadro/`](../jadro/). Kontrolní výpočet [`kontrola.py`](kontrola.py) čte částky, sazby a lhůty přímo z archivovaného textu a počítá je jiným postupem, z modelu nic nepřebírá.

| Ustanovení | Co se počítá | Případů | Rozdílů |
| --- | --- | ---: | ---: |
| příloha č. 9, § 110 odst. 2, § 157 odst. 4 a 5 | dílčí základ a rok → sazba a podíl obce | 90 | 0 |
| § 108, § 110 | rok a hmotnosti šesti dílčích základů → poplatek, část pro obec a pro fond | 300 | 0 |
| § 105 odst. 2 | technologický materiál a všechen uložený odpad → osvobozená hmotnost | 200 | 0 |
| § 157 odst. 1, příloha č. 12 bod 1 | rok, obyvatelé, dosud uloženo a nově uloženo → roční množství, část v nižší sazbě a poplatek | 600 | 0 |
| příloha č. 12 bod 3 | obyvatelé původní obce a přihlášení v obou částech → počty po oddělení | 150 | 0 |
| § 106 odst. 1 | pět vlastností odpadu → všechny dílčí základy, které mu odpovídají | 32 | 0 |
| § 42 odst. 6 | nebezpečný, komunální, azbest → rezerva za tunu | 8 | 0 |
| § 59 odst. 3 | rok, vytříděno a celkem → cíl a zda je splněn | 192 | 0 |
| § 95 odst. 3 | množství za rok → zda se posílá hlášení | 32 | 0 |
| § 90 odst. 1 a 4 | množství za rok → odborná osoba, školení, nebo nic | 24 | 0 |
| příloha č. 8 | hmotnost, částky A a S, vzdálenost a kurz → finanční záruka | 420 | 0 |
| § 142 odst. 2 a 3 | den odeslání, den doručení a svátky → konec obou lhůt | 112 | 0 |
| § 117 až 123 | přestupek → horní hranice pokuty a příslušný úřad | 216 | 0 |
| § 117 až 122 | počet skutkových podstat | 1 | 0 |
| § 124 | úřad a zda pokutu dostala obec → dělení pokuty | 12 | 0 |

Celkem 2 389 porovnaných případů, rozdílů 0. Případy jsou na hranicích a náhodné s pevným začátkem, takže se dají zopakovat.

## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | 22 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 47 |
| neporovnáno, posuzuje člověk | 100 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 1. 1. 2027. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

- „Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.
- Kontrolní výpočet a model psal tentýž autor nad stejným textem. Společný omyl ve výkladu proto porovnání neodhalí.
- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.
- Srovnání s předpisy EU ověřuje [`predpisy_eu.py`](predpisy_eu.py): slova zákona i předpisu EU musí stát na uvedeném místě. Závěr, zda se shodují, psal jazykový model po přečtení obou textů.
- Kódy odpadů porovnává [`kody.py`](kody.py). Čte jen tabulky, kódy v běžném textu ne. Jiný název sám o sobě chybou není.
- Seznamy odpadů porovnává [`seznamy.py`](seznamy.py) podle katalogových čísel. Zda je konkrétní odpad uložený odděleně, jak technologický odpad vyžaduje, neposuzuje.
- Přestupky rozebírá kontrola přímo z textu § 117 až 123 a porovnává je s modelem oběma směry: každá podstata ze zákona je v modelu a model žádnou nemá navíc.
- Ve finanční záruce je kurz i částka za náhradní naložení s odpadem vstup. Částky z tabulky č. 1 přílohy č. 8 se zkoušejí jako hodnoty, přiřazení druhu odpadu k řádku tabulky model nemá.

---

[Zpět na hodnocení zákona](../README.md)
