# Analiza e rezultateve

## Qellimi

Ne kete projekt u krahasuan tri metoda per gjenerimin e renditjeve te eliminimit te nyjeve:

- **Randomized Min-Degree** zgjedh nyjen me shkallen me te vogel. Kur ka barazim, zgjedh rastesisht mes nyjeve kandidate.
- **Bounded Min-Fill** kontrollon tete nyjet me shkallen me te vogel dhe zgjedh ate qe krijon me pak lidhje te reja mes fqinjeve.
- **Minimum Degree** zgjedh nyjen me shkallen me te vogel. Ne rast barazimi, zgjedh nyjen me numrin me te vogel.

Per secilen renditje u llogarit gjeresia per `t = 0` dhe u mat koha e ekzekutimit. Programi ruan vecmas zgjidhjet Pareto ne skedaret JSON.

## Rezultatet

Tabela paraqet rezultatet e benchmark-ut per tri madhesite e grafikeve. Te dhenat per Small dhe Medium i perkasin ekzekutimeve te meparshme, ndersa te dhenat per Large u rigjeneruan me 3 dhjetor 2026. Prandaj, kohet duhet te interpretohen duke pasur parasysh se matjet jane kryer ne ekzekutime te ndryshme.

| Grafi | Metoda | Prova | Gjeresia me e mire | Gjeresia mesatare | Devijimi standard | Koha mesatare | Koha totale |
|---|---|---:|---:|---:|---:|---:|---:|
| Small | Randomized Min-Degree | 10 | 21 | 21.70 | 0.67 | 0.032 s | 0.324 s |
| Small | Bounded Min-Fill | 10 | 20 | 20.30 | 0.48 | 0.959 s | 9.594 s |
| Small | Minimum Degree | 10 | 20 | 20.00 | 0.00 | 0.035 s | 0.345 s |
| Medium | Randomized Min-Degree | 3 | 273 | 284.33 | 11.02 | 1.533 s | 4.598 s |
| Medium | Bounded Min-Fill | 3 | 279 | 279.00 | 0.00 | 12.525 s | 37.576 s |
| Medium | Minimum Degree | 3 | 285 | 285.00 | 0.00 | 2.543 s | 7.630 s |
| Large | Randomized Min-Degree | 5 | 499 | 499.00 | 0.00 | 27.423 s | 137.117 s |
| Large | Bounded Min-Fill | 5 | 499 | 499.00 | 0.00 | 132.040 s | 660.198 s |
| Large | Minimum Degree | 5 | 499 | 499.00 | 0.00 | 22.263 s | 111.314 s |

Gjeresia per `t = 0` eshte me e mire kur vlera eshte me e vogel. Kufiri i perdorur nga vleresuesi eshte 500; vlerat 499 ne grafikun `large` jane brenda ketij kufiri.

## Analiza

### Grafiku Small

Per grafikun `small`, Bounded Min-Fill dhe Minimum Degree arriten gjeresine me te mire 20. Minimum Degree pati edhe gjeresine mesatare me te ulet, 20.00, me devijim standard 0.00. Randomized Min-Degree arriti gjeresi mesatare 21.70.

Sa i perket kohes, Randomized Min-Degree ishte me e shpejta me mesatare 0.032 sekonda per prove, shume afer Minimum Degree me 0.035 sekonda. Bounded Min-Fill ishte dukshem me e ngadalshme, me 0.959 sekonda per prove.

### Grafiku Medium

Per grafikun `medium`, Randomized Min-Degree gjeti gjeresine me te mire 273, ndersa gjeresia mesatare ishte 284.33. Bounded Min-Fill arriti gjeresi 279 ne te tri provat, ndersa Minimum Degree arriti gjeresi 285.

Randomized Min-Degree ishte edhe metoda me e shpejte, me kohe mesatare 1.533 sekonda per prove. Minimum Degree kishte mesatare 2.543 sekonda, ndersa Bounded Min-Fill ishte me e ngadalshmja me 12.525 sekonda.

### Grafiku Large

Per grafikun `large`, te tria metodat arriten gjeresi 499 ne te pese provat. Devijimi standard ishte 0.00 per secilen metode, qe tregon se rezultatet ishin te njejta ne te gjitha provat.

Ky rezultat eshte optimal, sepse grafiku permban nje klike me 500 nyje, e cila percakton kufirin e poshtem 499.

Minimum Degree pati kohen mesatare me te ulet, 22.263 sekonda per prove. Randomized Min-Degree kishte mesatare 27.423 sekonda, ndersa Bounded Min-Fill ishte me e ngadalshmja, me 132.040 sekonda per prove.

### Krahasimi grafik

Grafiku `heuristic-comparison.png` paraqet gjeresine me te mire per `t = 0` dhe kohen mesatare te ekzekutimit per secilen metode dhe madhesi grafiku.

![Krahasimi i gjeresise dhe kohes per tri metodat](heuristic-comparison.png)

## Kufizimet e krahasimit

Brenda secilit grafik, te tri metodat u ekzekutuan me numer te njejte provash: 10 per `small`, 3 per `medium` dhe 5 per `large`. Kjo mundeson krahasim me te drejte te rezultateve brenda seciles madhesi grafiku.

Megjithate, numri i provave ndryshon ndermjet madhesive te grafikeve. Prandaj, koha totale e ekzekutimit nuk duhet te perdoret si krahasim i drejtperdrejte i shpejtesise ndermjet grafikeve te ndryshem. Per kete qellim perdoret koha mesatare per prove.

Bounded Min-Fill kontrollon vetem tete kandidate me shkallen me te vogel, per te kufizuar kohen e llogaritjes. Kjo e kufizon hapesiren e kerkimit dhe mund ta pengoje metoden te gjeje renditjen me te mire.

Kjo analize krahason vetem rezultatet per `t = 0`. Skedaret JSON permbajne zgjidhjet e perzgjedhura per pragje te ndryshme, te cilat paraqesin kompromisin mes dy objektivave te problemit.

## Kontrollimi i skedareve te dorezimit

U ekzekutua kontrolluesi lokal me komanden `python src/validate_results.py`. Te tre skedaret JSON kaluan kontrollin strukturor:

| Skedari | Zgjidhje | Nyje |
|---|---:|---:|
| small-submission.json | 20 | 1357 |
| medium-submission.json | 20 | 1399 |
| large-submission.json | 20 | 2426 |

Kontrolluesi verifikoi formatin e JSON-it, emrat e sfides dhe problemeve, numrin maksimal te zgjidhjeve, renditjen e nyjeve dhe kufijte e pragut `t`.

Ky eshte kontroll strukturor lokal; nuk eshte vleresim nga platforma zyrtare e ESA-s.

## Prova e optimalitetit per grafikun Large

Gjate analizes se grafikut Large (2426 nyje dhe 253895 brinje), u identifikua nje klike me 500 nyje, e formuar nga nyja 1026 dhe 499 fqinjet e saj.

Verifikimi automatik me skriptin `experiments/verify_large_lower_bound.py` konfirmoi se te gjitha 124750 brinjet e mundshme ndermjet ketyre 500 nyjeve ekzistojne. Prandaj, nen-grafi i induktuar eshte nje klike e plote \(K_{500}\).

Nga vetia e treewidth-it per kliken:

\[
tw(K_{500})=500-1=499
\]

Meqe kjo klike eshte nen-graf i grafikut Large, atehere:

\[
tw(G)\geq 499
\]

Per kufirin e siperm, skripti `experiments/analyze_large_width.py` krijoi nje renditje eliminimi me `Randomized Min-Degree` dhe seed 42. Llogaritja e shkalles gjate eliminimit konfirmoi gjeresine maksimale 499. Nyja 1026 u eliminua ne poziten 1926 dhe ishte e vetmja nyje qe arriti kete shkalle maksimale.

Prandaj:

\[
tw(G)\leq 499
\]

Duke kombinuar te dy kufijte:

\[
\boxed{tw(G)=499}
\]

**Perfundim:** Treewidth-i i grafikut Large eshte matematikisht i provuar te jete 499. Rezultati mbeshtetet ne nje kufi te poshtem te vertetuar nga klika \(K_{500}\) dhe ne nje renditje eliminimi te verifikuar me gjeresi 499, jo vetem ne krahasime eksperimentale.

## Optimizimi i Hypervolume me Local Search

Pas mbledhjes se zgjidhjeve nga heuristikat, projekti perdor Greedy Hypervolume per te perzgjedhur deri ne 20 pika nga fronti Pareto. Me pas aplikohet Local Search me zevendesim te nje pike (one-swap hill climbing).

Algoritmi provon zevendesimin e nje pike te perzgjedhur me nje kandidat tjeter nga fronti Pareto dhe e pranon zevendesimin vetem nese rritet Hypervolume. Procesi perseritet derisa nuk gjendet me permiresim. Kjo metode nuk garanton optimumin global.

### Eksperimenti ne fronte sintetike Pareto

U realizuan 1000 eksperimente me fronte sintetike Pareto. Per secilin rast, rezultati u krahasua me optimumin e llogaritur duke shqyrtuar kombinimet e mundshme te pikave.

| Metoda | Raste optimale | Suksesi |
|---|---:|---:|
| Greedy Hypervolume | 886 nga 1000 | 88.6% |
| Greedy + Local Search | 978 nga 1000 | 97.8% |

Local Search uli rastet jo optimale nga 114 ne 22. Keto rezultate tregojne permiresim ne eksperimentet sintetike dhe nuk perfaqesojne garanci per optimumin global ne grafet reale te sfides.

## Verifikimi me evaluatoren zyrtare te ESA-s

Te gjitha 60 decision vectors te gjeneruara nga projekti u kontrolluan me kodin zyrtar te evaluimit te ESA-s: 20 per secilin nga grafet Small, Medium dhe Large.

Per secilin vector, gjeresia e llogaritur nga evaluatori zyrtar perputhej saktesisht me gjeresine e llogaritur nga implementimi yne.

| Grafi | Decision vectors te kontrolluara | Perputhja |
|---|---:|---|
| Small | 20/20 | E plote |
| Medium | 20/20 | E plote |
| Large | 20/20 | E plote |
| **Gjithsej** | **60/60** | **E plote** |

Ky kontroll konfirmon perputhjen e llogaritjes se fitness-it per keto 60 zgjidhje me evaluatoren zyrtare. Nuk perben rezultat te renditjes ne platformen e sfides dhe nuk garanton pozicion ne leaderboard.

Shenim: Verifikimi 60/60 eshte kryer me nje version te meparshem te kodit te heuristikes. Skedaret JSON te dorezimit nuk kane ndryshuar pas ketij verifikimi, prandaj rezultatet e kontrollit vlejne per 60 decision vectors qe permbajne. Megjithate, verifikimi nuk perben vleresim te versionit aktual te kodit ne platformen zyrtare te ESA-s.


## Eksperimente shtese dhe analiza e parametrave

Pervec benchmark-ut kryesor, u kryen eksperimente shtese per te analizuar qendrueshmerine e heuristikave, ndikimin e parametrave dhe strukturen e grafikut Large.

### Krahasimi i numrit te kandidateve ne Bounded Min-Fill

Ne grafikun Medium u testuan kater konfigurime me 4, 8, 16 dhe 32 kandidate. Per secilin konfigurim u perdoren tre seed-e: 11, 22 dhe 33.

| Kandidate | Gjeresia mesatare | Gjeresia me e mire | Koha mesatare |
|---:|---:|---:|---:|
| 4 | 282.33 | 281 | 6.578 s |
| 8 | 278.67 | 278 | 8.199 s |
| 16 | 280.33 | 277 | 11.846 s |
| 32 | 271.67 | 265 | 18.113 s |

Konfigurimi me 32 kandidate arriti gjeresine me te mire, por kerkoi me shume kohe. Konfigurimi me 8 kandidate paraqet nje kompromis te arsyeshem ndermjet cilesise se rezultatit dhe kohes se ekzekutimit. Megjithate, keto rezultate bazohen ne vetem tri prova per konfigurim dhe nuk garantojne se 8 kandidate jane optimale per te gjitha grafiket.

### Qendrueshmeria e Randomized Min-Degree ne grafikun Large

U testuan 10 seed-e te ndryshme: 11, 22, 33, 44, 55, 66, 77, 88, 99 dhe 110.

Te gjitha 10 ekzekutimet arriten gjeresi 499. Koha totale per prove, duke perfshire krijimin e renditjes dhe llogaritjen e gjeresise, ishte 19.13 deri ne 21.01 sekonda. Keto kohe nuk jane drejtpersedrejti te krahasueshme me benchmark-un kryesor, i cili mat vetem krijimin e renditjes.

Ky rezultat tregon qendrueshmeri te mire te metodes ne kete grafik dhe konfirmon se rezultati 499 nuk varet vetem nga nje seed i vetem.

### Analiza e nyjes kritike 1026

Gjate analizes se renditjes se eliminimit me seed 42, nyja 1026 u identifikua si nyja e vetme qe arrin shkallen maksimale 499 gjate eliminimit. Ajo eliminohet ne poziten 1926.

Nyja ka 499 fqinje. Ne grafikun fillestar, ndermjet tyre ekzistojne 124251 brinje, qe eshte numri maksimal i mundshem i brinjeve per 499 nyje. Prandaj, 499 fqinjet formojne nje klike K499 dhe, se bashku me nyjen 1026, formojne kliken K500.

### Testimi i pozites se nyjes kritike

U testuan gjashte renditje te ndryshuara, ku nyja 1026 u zhvendos nga pozita fillestare 1926 ne pozitat 1700, 1800, 1850, 1900, 1950 dhe 2000.

Ne te gjashte rastet, gjeresia maksimale mbeti 499. Kjo tregon se zhvendosja e nyjes ne keto pozita nuk e permiresoi gjeresine e renditjes.

### Matja e kohes se llogaritjes se gjeresise

Funksioni `llogarit_gjeresite()` u testua pese here ne grafikun Large, duke perdorur te njejten renditje eliminimi me seed 42.

Ne te gjitha provat u llogarit gjeresia 499. Koha mesatare e llogaritjes ishte 6.985 sekonda.

Ky eksperiment mat vetem kohen e llogaritjes se gjeresise dhe nuk perfshin kohen e krijimit te renditjes se eliminimit.

## Perfundim

Eksperimentet tregojne se asnje metode nuk eshte domosdoshmerisht me e mira per te gjithe grafiket.

Per `small`, Bounded Min-Fill dhe Minimum Degree arriten gjeresine me te mire 20, ndersa Minimum Degree pati gjeresine mesatare me te ulet. Per `medium`, Randomized Min-Degree gjeti rezultatin me te mire, 273. Per `large`, te tria metodat arriten gjeresi 499 ne pese prova, rezultat qe eshte matematikisht optimal per kete grafik.

Ne aspektin e kohes, Randomized Min-Degree ishte me e shpejta per `small` dhe `medium`, ndersa Minimum Degree ishte me e shpejta per `large`. Bounded Min-Fill ishte metoda me e ngadalshme ne te tri rastet.

Rezultatet tregojne se zgjedhja e heuristikes ndikon si ne cilesine e renditjes se eliminimit, ashtu edhe ne kohen e ekzekutimit. Permiresime te ardhshme mund te perfshijne optimizimin e Bounded Min-Fill, krahasimin me buxhet te barabarte kohor dhe testimin ne me shume raste.
