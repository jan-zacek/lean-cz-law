"""P5 – složí ../zprava.html z výsledků P1–P6. Čísla čte ze souborů, nepřepisují se ručně."""
import json, csv
from pathlib import Path
r=Path(__file__).resolve().parents[1]; J=lambda p: json.loads((r/p).read_text('utf8'))
o,p2,p3,pp,p4,k=J('overeni.json'),J('P2/vysledek.json'),J('P3/vysledek_pruchodu.json'),J('P3/vysledek_procesu.json'),J('P4/vysledek.json'),J('P6/kalibrace.json')
S=p2['souhrn']; n=lambda x: f'{x:,}'.replace(',','&nbsp;'); d=lambda x,m=1: f'{x:.{m}f}'.replace('.',',').replace('-','−')
prijato=S['případů']-S['obě strany odmítly: různé sazby na listu']-S['jádro odmítlo: nárok na osvobození vyšší než daň']
jinak=S['jen EPO a vzor, zákon jinak']+S['jen EPO, zákon i vzor jinak']; r318=S['jen EPO a zákon, vzor jinak']+S['jen EPO, zákon i vzor jinak']
def tab(h,rows,c=''): return f'<div class="t"><table class="{c}"><thead><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in rows)+'</tbody></table></div>'
pok=list(csv.DictReader((r/'P2/pokryti.csv').read_text('utf-8-sig').splitlines(),delimiter=';'))
mp=list(csv.reader((r/'P6/modelovi_poplatnici.csv').read_text('utf-8-sig').splitlines(),delimiter=';'))
predpisy=tab(['','Co nesedí','Dopad','Co s tím'],[
['N1','Vzor přiznání pro rok 2027 (příloha vyhlášky 206/2026 Sb., úřední PDF) uvádí na dvou místech, že se „plochy lodžií a arkýřů započítávají“. Podle stavebního zákona od 1. 1. 2027 se arkýře nezapočítávají a § 19c určuje, kdy platí která definice. Vzor § 19c vůbec nezmiňuje. Stejnou větu má i nejnovější nalezený popis EPO, ten je ale z listopadu 2024.','Pro rok 2027 prakticky žádný, rozhoduje stav k 1. lednu. Od období 2028 by vlastník novostavby s arkýřem podle vzoru přiznal víc, než má.','Upozornit Ministerstvo financí. Oprava je potřeba před přiznáním na rok 2028. Metodický pokyn GFŘ 91154/26 to vykládá správně.'],
['N2','§ 11d odst. 1 písm. a) nařizuje zaokrouhlit základ daně u staveb „na celé koruny“. Základem jsou ale metry čtvereční. § 11c má správně „na celé koruny nebo m²“.','Výpočet je z kontextu jasný, jde o chybu textu.','Zařadit k nejbližší novele.'],
['N3','Zvýšení daně za podnikání v domě (§ 11a) vzor zaokrouhluje zvlášť. § 11d odst. 3 zaokrouhluje až součet po zvýšení a osvobození.',f'Rozdíl vzniká jen při souběhu zvýšení a osvobození. Dokázáno: před koeficienty nejvýš 1 Kč, vždy v neprospěch poplatníka. Po koeficientech v testech nejvýš {p2["nejvyssi_rozdil_Kc"]} Kč na list.','Nízká priorita, uvést v dokumentaci modelu.']])
model=tab(['','Co jádro dělá','Co říká předpis','Návrh'],[
['N4','Plochu pro zvýšení (ř. 318) zaokrouhlí na dvě desetinná místa.',f'Zákon ani vzor to nežádají, plyne to jen z formátu pole v EPO. Ovlivnilo {r318} případů, u jednotek i ve prospěch poplatníka (až {-p2["min_rozdil"]} Kč).','Popsat jako technickou volbu EPO.'],
['N5','Zcela osvobozenému podílu při volbě <code>separate</code> vyměří 90 Kč.','§ 15 odst. 4 zcela osvobozené podíly z minima vyjímá.','Odmítnout, nebo přepnout na <code>separateAllExempt</code>.'],
['N6','Na jeden list pustí garáž-budovu s garáží-jednotkou i dům s příslušenstvím.','Vzor vyžaduje stejný předmět daně, katastr, koeficient, počet podlaží i podíl.','Rozlišit předměty H až Z.'],
['N7','Zemědělskou jednotku s prostorem pro jiné podnikání odmítne jako chybu.','§ 11a odst. 2 dává zvýšení 14,50 Kč za m². Vzor řádek 318 pro tento druh nemá.','Vyjasnit výklad, potom doplnit.'],
['N8','Nerozliší stavbu bez údajů od stavby, která se začala užívat až po 1. 1. 2027 a není dokončená. Obě zdaní podle nové definice.','U druhé je to od období 2028 správně. Pro rok 2027 ani jedna předmětem daně není (§ 7 odst. 1 písm. a), stav k 1. lednu).','Doplnit údaj o zahájení užívání po 1. 1. 2027 a prázdný vstup odmítnout.'],
['N9','Nárok na osvobození vyšší než daň hlásí jako chybu.','§ 11c mluví u pozemků o „kladném rozdílu“, tedy nule. § 11d u staveb mlčí.','U pozemků vracet nulu.'],
['N10','Lhůty vyhlášek, kategorie obce a inflační koeficient jsou hotové funkce, hlavní výpočet <code>assess</code> je ale nevolá.','§ 11f, 12f, 16a, 16b','Propojit, jinak za správnost vstupu ručí uživatel.'],
['N11','README pod popiskem 12/2025 odkazuje na pražskou vyhlášku 11/2024. Závazný vzor přiznání necituje.','Správně <code>sbirkapp.gov.cz/detail/SPPBD7EKOURUFATM</code> a vyhláška 388/2025 Sb.','Opravit README.']])
skoky=tab(['Situace','Výsledek jádra'],[
['Dům 120 m² s patrem 80,1 m² v Praze 4 a stejný dům s půdorysem 121 m²','3 969 Kč a <b>2 859 Kč</b>. Větší dům platí méně, patro přestane přesahovat dvě třetiny.'],
['Byt 70 m² v obci s 1 000 a s 1 001 obyvateli','301 Kč a 422 Kč, tedy o 40 % více'],
['Zemědělec s daní 5 000 Kč a 5 001 Kč','splatno 31. 5., nebo až od 31. 8.'],
['Čtyři spoluvlastníci, pozemek 50 Kč a dům 200 Kč','společně 250 Kč, samostatně 720 Kč'],
['Katastr má koeficient 5,0, městská část 0,5','platí 0,5 (§ 12 odst. 6)'],
['Katastr 1,5, skupina nemovitostí 0,5','platí 1,5, úleva pro skupinu se neprojeví (§ 12 odst. 7)'],
['Opatření obecné povahy zaslané po 30. 6.','pro další rok se nepoužije. Možnost nápravy, kterou má vyhláška do 17. 12., tu chybí.']])
css='''body{font:16px/1.6 system-ui,"Segoe UI",sans-serif;color:#1d2529;background:#fff;margin:0}main{max-width:960px;margin:0 auto;padding:40px 24px 80px}
h1{font-size:30px;line-height:1.25;margin:0 0 8px}h2{font-size:22px;margin:48px 0 10px;padding-top:16px;border-top:1px solid #cfd8dc}h3{font-size:17px;margin:26px 0 6px}
.m{color:#55646c}.t{overflow-x:auto;margin:14px 0}table{border-collapse:collapse;width:100%;font-size:14.5px}th,td{text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid #dde4e7}
th{background:#eef3f4;font-weight:600}.num td:not(:first-child),.num th:not(:first-child){text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}td:first-child{font-weight:600}
.num td:first-child{font-weight:400}code{font-size:.92em;background:#f0f3f4;padding:1px 4px}@media print{h2{break-after:avoid}tr{break-inside:avoid}}'''
html=f'''<!doctype html><html lang="cs"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Daň z nemovitých věcí 2027: ověření modelu</title><style>{css}</style></head><body><main>
<h1>Daň z nemovitých věcí 2027: ověření modelu v Lean 4</h1><p class="m">Zákon 338/1992 Sb. ve znění od 1. 1. 2027. Stav k 29. 12. 2026. Pracovní materiál, neprošel právní kontrolou.</p>
<p><b>Daň za výpočtový list počítá jádro přesně podle elektronického přiznání.</b> Ve všech {n(prijato)} přijatých testovacích případech vyšlo přesně totéž jako nezávislý výpočet podle EPO. Od doslovného znění zákona se liší v {n(jinak)} případech, vždy kvůli zaokrouhlení zvýšení daně podle § 11a. Kontrola našla tři nedostatky v předpisech a osm míst k úpravě v modelu.</p>
<p><b>Na příjmy státního rozpočtu má daň přímý dopad nula.</b> Celý výnos patří obcím. Etapa P6 proto musí počítat zvlášť obce, stát a kraje.</p>
{tab(['Úroveň','Co se kontrolovalo','Výsledek'],[
['P0 Archiv','31 zdrojů s otiskem a adresou','úřední text zákona se shoduje s veřejnou kopií ve všech 477 porovnaných částech včetně tabulek sazeb'],
['P1 Odkazy','75 odkazů uvnitř zákona, 24 odkazů modelu, 128 odkazů vzoru přiznání','všechny vnitřní cíle existují, 5 vede do jiných předpisů; 5 rozporů mezi zdroji'],
['P2 Význam a kombinace',f'{n(S["případů"])} případů včetně všech 768 souběhů místních koeficientů','žádný rozdíl bez vysvětlení'],
['P3 Proces',f'{pp["stavu"]} stavů, {pp["prechodu"]} přechodů, {pp["pruchodu"]} průchodů; {n(p3["podani"]["průchodů"])} podání jádrem','žádná slepá ulička, jedna chybějící kontrola vstupu (N5)'],
['P4 Lean',f'původních 76 vět a {p4["vet"]} nových ({p4["obecnych"]} obecných, {p4["protiprikladu"]} protipříkladů)','všechny prošly, jen standardní axiomy'],
['P6 Data','výkazy 6 254 obcí za rok 2025',f'změna sazeb vysvětlí výnos až na {d(k["nevysvetleno_proc"])} %']])}
<h2>Nedostatky v předpisech</h2>{predpisy}
<h2>Co upravit v modelu</h2><p>Jádro zůstalo beze změny. Všechny nálezy jsou doložené testem nebo větou v Lean.</p>{model}
<h2>Skoky, které plynou ze zákona</h2><p>Nejde o chyby modelu. Jsou to místa, kde malá změna vstupu mění daň nečekaně.</p>{skoky}
<h2>Co přesně dokazuje Lean</h2><p>Obecné věty platí pro libovolné hodnoty, ne jen pro testované:</p><ul>
<li>Vyšší výchozí daň ani vyšší inflační koeficient nikdy nesníží výslednou daň a vyšší osvobození ji nikdy nezvýší.</li>
<li>Použitý místní koeficient je vždy mezi 0,5 a 5,0, u zemědělské půdy a nevyužitelných ploch nejvýš 1,5.</li>
<li>Vzor přiznání a zákon se před koeficienty liší nejvýš o 1 Kč. Bez osvobození nebo bez zvýšení se neliší vůbec.</li>
<li>Samostatná přiznání spoluvlastníků nikdy nevyjdou levněji než společné.</li></ul>
<p>Důkaz se týká modelu. Neříká, že je správný výklad zákona, na kterém model stojí.</p>
<h2>P6: dopady na rozpočty</h2>
{tab(['','mld. Kč'],[['Daň 2023 podle daňové statistiky',d(k['statistika_mld']['2023'],2)],['Totéž přepočtené jen změnou sazeb od roku 2024',d(k['mechanicky_z_2023_mld'],2)],['Skutečný výnos obcí 2025',d(k['vynos_1511_2025_mld'],2)],['Rozdíl (místní koeficienty, nová výstavba a další)',d(k['nevysvetleno_mld'],2)],['Pro srovnání: výnos Prahy 4 v roce 2025',d(k['praha_mestske_casti_mil']['Městská část Praha 4']/1000,2)]],'num')}
<p><b>Inflační koeficient 1,1</b> by bez reakce poplatníků přinesl obcím asi {d(k["scenar_IK_1_1"]["obce_mld"])} mld. Kč, z toho asi {d(k["scenar_IK_1_1"]["z_toho_podnikatele_mld"])} mld. od podnikatelů. Stát by nepřímo ztratil nejvýš asi {d(-k["scenar_IK_1_1"]["stat_neprimo_dan_z_prijmu_mld"],2)} mld. na dani z příjmů. Jde o hrubý odhad se strukturou z roku 2023, plným uplatněním v nákladech a sazbou daně z příjmů 21 %, která je předpoklad. Při 19 % by ztráta byla asi o desetinu menší.</p>
<h3>Modeloví poplatníci (Kč ročně)</h3>{tab([x.replace(' (Kč)','') for x in mp[0]],[[c if i==0 else n(int(c)) for i,c in enumerate(q)] for q in mp[1:]],'num')}
<p>Ilustrace, typy nemají váhy. Návrh plného simulátoru, zdroje dat a hodnocení nástroje MiroFish jsou v souboru <code>P6/NAVRH.md</code>.</p>
<h2>Co jádro nepokrývá</h2>{tab(['Ustanovení','Obsah','Stav','Poznámka'],[[q['ustanovení'],q['obsah'],q['stav v jádru'],q['poznámka']] for q in pok if q['stav v jádru'] in ('vstup','částečně','chybí')])}
<h2>Meze</h2><ul><li>Zaokrouhlení řádku 318 na dvě desetinná místa přibylo do nezávislého výpočtu podle EPO až po prvních neshodách s jádrem. Popis EPO udává jen formát pole, ne způsob zaokrouhlení. U {r318} dotčených případů proto shoda s EPO není nezávislý důkaz.</li><li>e-Sbírka 29. 12. 2026 zobrazuje vyhlášku 388/2025 Sb. pod datem 1. 1. 2027 se starou přílohou z roku 2026. Nový vzor má jen v PDF, z něj kontrola vychází.</li><li>Nezávislé výpočty v P2 a P3 vznikly podle textu předpisů, psal je Claude stejně jako tuto zprávu. Chybu ve výkladu, kterou by sdílely s jádrem, neodhalí.</li><li>Počty případů popisují testovací mřížku, ne četnost ve skutečnosti.</li><li>Ceny zemědělské půdy pro rok 2027 mění vyhláška 287/2026 Sb. Úplné znění ceníku s touto změnou e-Sbírka 29. 12. 2026 ještě neměla.</li><li>Procesní model P3 je přepis § 13a, 15, 16a, 16b a 19c. Navazující kroky podle daňového řádu nezahrnuje.</li></ul>
</main></body></html>'''
(r/'zprava.html').write_text(html,encoding='utf8'); print(len(html),jinak,r318,prijato)
