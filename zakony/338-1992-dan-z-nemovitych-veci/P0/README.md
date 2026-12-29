<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P0 Archiv: z jakých textů vycházíme

31 zdrojů stažených 29. 12. 2026, z toho 29 úředních a 2 sekundární. Každý má v [`manifest.csv`](manifest.csv) adresu, velikost a otisk SHA-256.

## Na co si dát pozor

- **e-Sbírka pod datem 1. 1. 2027 vydávala starý vzor přiznání.** Vyhláška č. 388/2025 Sb. tam 29. 12. 2026 měla ještě přílohu z roku 2026. Nový vzor je jen v PDF novely č. 206/2026 Sb. ([`206_2026_priloha_vzor_2027.pdf`](zdroje/206_2026_priloha_vzor_2027.pdf)), kontrola proto vychází z něj.
- **Ceník zemědělské půdy je bez poslední novely.** Vyhlášku č. 298/2014 Sb. mění od 1. 1. 2027 vyhláška č. 287/2026 Sb. Úplné znění k 29. 12. 2026 chybělo, místo textu novely e-Sbírka vydávala jen oznámení, že ho teprve digitalizuje. Archiv proto ceny pro rok 2027 nemá.
- **Popis elektronického přiznání (EPO) je z 29. 11. 2024.** Novější se nenašel.
- **5 zdrojů v repozitáři není.** Jde o materiály, které nejsou právním předpisem. Adresy jsou níže, otisky v manifestu.

## Zdroje v repozitáři

| Soubor | Předpis | Znění | K čemu je |
| --- | --- | --- | --- |
| [338_1992_zneni_2027-01-01.meta.json](zdroje/338_1992_zneni_2027-01-01.meta.json) | 338/1992 Sb. | 2027-01-01 | zákon o dani z nemovitých věcí |
| [338_1992_zneni_2027-01-01.fragmenty.json](zdroje/338_1992_zneni_2027-01-01.fragmenty.json) | 338/1992 Sb. | 2027-01-01 | text zákona po fragmentech |
| [338_1992_zneni_2026.meta.json](zdroje/338_1992_zneni_2026.meta.json) | 338/1992 Sb. | platné k 2026-12 | předchozí znění |
| [338_1992_zneni_2026.fragmenty.json](zdroje/338_1992_zneni_2026.fragmenty.json) | 338/1992 Sb. | platné k 2026-12 | předchozí znění pro porovnání |
| [338_1992_zneni_2021-2023.meta.json](zdroje/338_1992_zneni_2021-2023.meta.json) | 338/1992 Sb. | 2021-01-01 až 2023-12-31 | sazby před konsolidací (P6) |
| [338_1992_zneni_2021-2023.fragmenty.json](zdroje/338_1992_zneni_2021-2023.fragmenty.json) | 338/1992 Sb. | 2021-01-01 až 2023-12-31 | sazby před konsolidací (P6) |
| [243_2000_rud.meta.json](zdroje/243_2000_rud.meta.json) | 243/2000 Sb. | aktuální k 2026-12-29 | rozpočtové určení daní |
| [243_2000_rud.fragmenty.json](zdroje/243_2000_rud.fragmenty.json) | 243/2000 Sb. | aktuální k 2026-12-29 | rozpočtové určení daní |
| [298_2014_ceny_pozemku.meta.json](zdroje/298_2014_ceny_pozemku.meta.json) | 298/2014 Sb. | znění od 2026-01-01 | průměrné ceny zemědělských pozemků |
| [298_2014_ceny_pozemku.fragmenty.json](zdroje/298_2014_ceny_pozemku.fragmenty.json) | 298/2014 Sb. | znění od 2026-01-01 | průměrné ceny, znění bez novely 287/2026 |
| [287_2026_novela_cen.meta.json](zdroje/287_2026_novela_cen.meta.json) | 287/2026 Sb. | účinnost 2027-01-01 | novela cen pozemků |
| [287_2026_novela_cen.fragmenty.json](zdroje/287_2026_novela_cen.fragmenty.json) | 287/2026 Sb. | účinnost 2027-01-01 | novela cen pozemků |
| [145_2026_pocty_obyvatel.meta.json](zdroje/145_2026_pocty_obyvatel.meta.json) | 145/2026 Sb. | od 2026-09-01 | počty obyvatel pro RUD (§ 12f) |
| [145_2026_pocty_obyvatel.fragmenty.json](zdroje/145_2026_pocty_obyvatel.fragmenty.json) | 145/2026 Sb. | od 2026-09-01 | počty obyvatel pro RUD (§ 12f) |
| [388_2025_formular.meta.json](zdroje/388_2025_formular.meta.json) | 388/2025 Sb. | text roku 2026 | vzor přiznání před novelou |
| [388_2025_formular.fragmenty.json](zdroje/388_2025_formular.fragmenty.json) | 388/2025 Sb. | text roku 2026; e-Sbírka ho 2026-12-29 vydávala i pod datem 2027-01-01 | vzor a pokyny před novelou |
| [206_2026_novela_formulare.meta.json](zdroje/206_2026_novela_formulare.meta.json) | 206/2026 Sb. | účinnost 2027-01-01 | novela vzoru přiznání |
| [206_2026_novela_formulare.fragmenty.json](zdroje/206_2026_novela_formulare.fragmenty.json) | 206/2026 Sb. | účinnost 2027-01-01 | novela vzoru přiznání |
| [388_2025_formular_2026.fragmenty.json](zdroje/388_2025_formular_2026.fragmenty.json) | 388/2025 Sb. | 2026-01-01 | doklad, že text pod datem 2027 je starý |
| [206_2026_priloha_vzor_2027.pdf](zdroje/206_2026_priloha_vzor_2027.pdf) | 206/2026 Sb. | účinnost 2027-01-01 | závazný vzor přiznání a pokyny od roku 2027 |
| [283_2021_stavebni_zakon_2026.fragmenty_str1.json](zdroje/283_2021_stavebni_zakon_2026.fragmenty_str1.json) | 283/2021 Sb. | 2026-12-01 | stará definice zastavěné plochy, § 13 písm. o) |
| [283_2021_stavebni_zakon_2027.fragmenty_str1.json](zdroje/283_2021_stavebni_zakon_2027.fragmenty_str1.json) | 283/2021 Sb. | 2027-01-01 | nová definice zastavěné plochy, § 13 písm. o) |
| [338_1992_zneni_2025-01-01.fragmenty.json](zdroje/338_1992_zneni_2025-01-01.fragmenty.json) | 338/1992 Sb. | 2025-01-01 | sazby zdaňovacího období 2025 (P6) |
| [Praha_OZV_12_2025.docx](zdroje/Praha_OZV_12_2025.docx) | OZV hl. m. Prahy 12/2025 | účinnost 2026-01-01 | místní koeficienty Prahy |
| [Praha_OZV_14_2019.pdf](zdroje/Praha_OZV_14_2019.pdf) | OZV hl. m. Prahy 14/2019 | archivní | starší vyhláška |
| [Praha_OZV_11_2024.pdf](zdroje/Praha_OZV_11_2024.pdf) | OZV hl. m. Prahy 11/2024 | účinnost 2025-01-01 | předchozí vyhláška, na ni míří odkaz v README |

## Zdroje mimo repozitář

| Soubor | Co to je | Znění | K čemu je |
| --- | --- | --- | --- |
| [GFR_91154_26_zastavena_plocha.pdf](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/91154_26_MP_urceni_zastavene_plochy.pdf) | GFŘ č. j. 91154/26 | účinnost 2027-01-01 | metodický pokyn k § 19c |
| [EPO_DNEDP6.html](https://adisspr.mfcr.cz/dpr/adis/idpr_pub/epo2_info/popis_struktury_detail.faces?zkratka=DNEDP6) | EPO DNEDP6 | verze 01.02.01 (2024-11-29) | popis elektronické struktury |
| [MF_inflacni_koeficient_2027.html](https://mf.gov.cz/cs/dane-a-ucetnictvi/dane/danova-a-celni-legislativa/2026/inflacni-koeficient-pro-dan-z-nemovitych-veci-zust-64563) | sdělení MF | zdaňovací období 2027 | inflační koeficient 1,0 |
| [zakonyprolidi_338_1992_2027-01-01.html](https://www.zakonyprolidi.cz/cs/1992-338/zneni-20270101) | 338/1992 Sb. | 2027-01-01 | kontrola shody textu |
| PAQ_Chytrejsi_dane.pdf (PAQ Research – studie Chytřejší daně) | studie PAQ Research | 2024/25 | podklad pro P6 |

---

[Zpět na závěrečnou zprávu](../README.md)
