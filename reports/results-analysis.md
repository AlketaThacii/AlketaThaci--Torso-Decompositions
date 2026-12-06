# Analiza e rezultateve

## Qellimi

Ne kete projekt u krahasuan tri metoda per gjenerimin e renditjeve te eliminimit te nyjeve:

- **Randomized Min-Degree** zgjedh nyjen me shkallen me te vogel. Kur ka barazim, zgjedh rastesisht mes nyjeve kandidate.
- **Bounded Min-Fill** kontrollon nje numer te kufizuar nyjesh kandidate, te zgjedhura sipas shkalles me te vogel, dhe zgjedh ate qe krijon me pak lidhje te reja mes fqinjeve. Ne konfigurimin kryesor perdoren 8 kandidate.
- **Minimum Degree** zgjedh nyjen me shkallen me te vogel. Ne rast barazimi, zgjedh nyjen me numrin me te vogel.

Per secilen renditje u llogarit gjeresia per `t = 0` dhe u mat koha e ekzekutimit. Programi ruan vecmas zgjidhjet Pareto ne skedaret JSON.

## Rezultatet

Tabela paraqet rezultatet e eksperimenteve per tri madhesite e grafikeve. Te dhenat jane marre nga skedaret `small-experiment.csv`, `medium-experiment.csv` dhe `large-experiment.csv`, te krijuar nga ekzekutimet e fundit te projektit.

| Grafi | Metoda | Prova | Gjeresia me e mire | Gjeresia mesatare | Koha mesatare/prove | Koha totale |
|---|---|---:|---:|---:|---:|---:|
| Small | Randomized Min-Degree | 30 | 19 | 21.40 | 0.066 s | 1.993 s |
| Small | Bounded Min-Fill | 30 | 20 | 20.57 | 1.191 s | 35.734 s |
| Small | Minimum Degree | 1 | 20 | 20.00 | 0.075 s | 0.075 s |
| Medium | Randomized Min-Degree | 30 | 272 | 282.83 | 4.340 s | 130.199 s |
| Medium | Bounded Min-Fill | 5 | 279 | 279.00 | 10.302 s | 51.512 s |
| Medium | Minimum Degree | 1 | 285 | 285.00 | 3.595 s | 3.595 s |
| Large | Randomized Min-Degree | 30 | 499 | 499.00 | 56.730 s | 1701.900 s |
| Large | Bounded Min-Fill | 1 | 499 | 499.00 | 188.374 s | 188.374 s |
| Large | Minimum Degree | 1 | 499 | 499.00 | 26.810 s | 26.810 s |

Gjeresia per `t = 0` eshte me e mire kur vlera eshte me e vogel. Kufiri i perdorur nga vleresuesi eshte 500. Vlerat 499 ne grafikun `large` jane brenda ketij kufiri.

Koha mesatare per prove eshte llogaritur duke pjesetuar kohen totale te matur me numrin e provave. Matja perfshin krijimin e renditjes, llogaritjen e gjeresive dhe operacionet e tjera qe kryhen brenda ciklit te metodes, perfshire perditesimin e frontit Pareto. Prandaj, koha paraqet koston e ekzekutimit te metodes ne konfigurimin e projektit dhe jo vetem kohen e algoritmit te renditjes.

## Analiza

### Grafiku Small

Per grafikun `small`, Randomized Min-Degree arriti gjeresine me te mire 19, ndersa gjeresia mesatare ishte 21.40. Bounded Min-Fill arriti gjeresi me te mire 20 dhe mesatare 20.57. Minimum Degree gjithashtu arriti gjeresi 20, me mesatare 20.00.

Sa i perket kohes, Randomized Min-Degree kishte kohen mesatare me te ulet per prove, rreth 0.066 sekonda. Minimum Degree perfundoi nje prove per 0.075 sekonda, ndersa Bounded Min-Fill kishte kohe mesatare rreth 1.191 sekonda per prove. Ne total, Randomized Min-Degree dhe Bounded Min-Fill u ekzekutuan nga 30 here, ndersa Minimum Degree vetem nje here.

### Grafiku Medium

Per grafikun `medium`, Randomized Min-Degree arriti gjeresine me te mire 272, me gjeresi mesatare 282.83 ne 30 prova. Bounded Min-Fill arriti gjeresi 279 ne pese prova, ndersa Minimum Degree arriti gjeresi 285 ne nje prove.

Minimum Degree kishte kohen me te ulet per prove, me 3.595 sekonda. Randomized Min-Degree kishte kohe mesatare rreth 4.340 sekonda per prove, ndersa Bounded Min-Fill rreth 10.302 sekonda per prove. Ne total, keto metoda u ekzekutuan perkatesisht 1, 30 dhe 5 here.

### Grafiku Large

Per grafikun `large`, te tria metodat arriten gjeresi 499. Randomized Min-Degree e arriti kete rezultat ne 30 prova, ndersa Bounded Min-Fill dhe Minimum Degree nga nje prove secila.

Gjeresia 499 eshte optimale, sepse grafiku permban nje klike me 500 nyje, e cila jep kufirin e poshtem 499. Meqenese u gjet edhe nje renditje eliminimi me gjeresi 499, kufiri i poshtem dhe ai i siperm jane te barabarte.

Minimum Degree kishte kohen me te ulet per prove, me 26.810 sekonda. Randomized Min-Degree kishte kohe mesatare 56.730 sekonda per prove, ndersa Bounded Min-Fill perfundoi nje prove per 188.374 sekonda. Randomized Min-Degree u ekzekutua 30 here, ndersa dy metodat e tjera nga nje here.

### Krahasimi grafik

Grafiku `heuristic-comparison.png` paraqet gjeresine me te mire per `t = 0` dhe kohen totale te ekzekutimit per secilen metode dhe madhesi grafiku. Koha paraqitet ne shkalle logaritmike per ta bere me te lehte krahasimin e vlerave qe dallojne shume nga njera-tjetra.

![Krahasimi i gjeresise dhe kohes per tri metodat](heuristic-comparison.png)

## Kufizimet e krahasimit

Gjate krahasimit duhet te merret parasysh se metodat nuk jane ekzekutuar me te njejtin numer provash. Per grafikun `small`, Randomized Min-Degree dhe Bounded Min-Fill jane ekzekutuar nga 30 here, ndersa Minimum Degree vetem nje here. Per `medium`, metodat jane ekzekutuar perkatesisht 30, 5 dhe 1 here. Per `large`, Randomized Min-Degree eshte ekzekutuar 30 here, ndersa dy metodat e tjera nga nje here.

Per kete arsye, koha totale e ekzekutimit nuk paraqet nje krahasim me te njejtin numer provash. Metodat me me shume prova kane pasur me shume kohe totale ekzekutimi. Gjithashtu, rezultatet mesatare duhet te interpretohen duke pasur parasysh numrin e provave, pasi nje prove e vetme nuk jep te njejtin informacion mbi stabilitetin e metodes si disa prova.

Rezultatet tregojne performancen e metodave ne konfigurimin e perdorur ne kete projekt dhe nuk garantojne te njejtin rezultat per cdo ekzekutim ose konfigurim tjeter.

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

## Verifikimi me evaluatoren ESA

Ne nje version paraprak te rezultateve u krye verifikimi lokal i 60 decision vectors me kodin e evaluatorit ESA. Per testim u perdoren klasa `graph_torso_udp` dhe funksioni `fitness()` per secilin vektor. U llogarit gjithashtu Hypervolume duke perdorur piken referente `[n, n]`, ku `n` eshte numri i nyjeve te grafikut.

### Rezultatet e verifikimit paraprak

| Grafi | Nyje | Decision vectors | Hypervolume | combine_scores |
|---|---:|---:|---:|---:|
| Small | 1357 | 20/20 | 1815884 | -1815884 |
| Medium | 1399 | 20/20 | 1612081 | -1612081 |
| Large | 2426 | 20/20 | 4795966 | -4795966 |
| **Gjithsej** | **5182** | **60/60** | - | - |

Funksioni `fitness()` kthen dy objektiva: `max_degree` dhe `threshold`. Te dy objektivat minimizohen.

Per secilin grafik u moren rezultatet vijuese:

- **Small:** `max_degree` varion nga 0 deri ne 19, ndersa `threshold` nga 0 deri ne 1356.
- **Medium:** `max_degree` varion nga 13 deri ne 272, ndersa `threshold` nga 0 deri ne 1385.
- **Large:** `max_degree` varion nga 19 deri ne 499, ndersa `threshold` nga 0 deri ne 2406.

Rezultatet tregojne kompromisin ndermjet dy objektivave: permiresimi i njerit objektiv nuk nenkupton domosdoshmerisht permiresimin e tjetrit. Per kete arsye, Hypervolume perdoret per te vleresuar cilesine e bashkesise se zgjidhjeve Pareto.

### Perditesimi i rezultatit Small

Pas verifikimit paraprak, submission-i Small Graph u permiresua me nje eksperiment te fokusuar ne nyjet kritike. Hypervolume i ri lokal eshte **1816033**, krahasuar me vleren paraprake 1815884.

Ky rezultat u rillogarit dhe u verifikua duke perdorur pikat e ruajtura ne rezultatet eksperimentale. Te 20 decision vectors kaluan validimin strukturor dhe te gjitha 44 testet e projektit kaluan me sukses.

Verifikimi me evaluatoren ESA nuk eshte perseritur pas ketij perditesimi. Prandaj, vlera 1816033 paraqet rezultatin e verifikuar lokalisht, jo nje rezultat te ri te konfirmuar nga evaluatori zyrtar.

### Metodologjia dhe kufizimet

Vleresimi paraprak u krye lokalisht, duke perdorur kodin e evaluatorit ESA. Per shkak se skedari origjinal tentonte te ngarkonte automatikisht nje grafik `easy.gr` qe nuk gjendej ne projekt, inicializimi automatik u anashkalua vetem gjate ngarkimit te modulit. Skedari origjinal i evaluatorit nuk u ndryshua.

Ky verifikim lokal nuk perben renditje zyrtare ne leaderboard-in e ESA-s dhe nuk mund te perdoret per te percaktuar poziten e projektit ne sfide.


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

Te 10 seed-et e testuara, te gjitha ekzekutimet arriten gjeresi 499. Koha e ekzekutimit, duke perfshire krijimin e renditjes dhe llogaritjen e gjeresise, ishte nga 18.12 deri ne 34.05 sekonda, me mesatare 21.82 sekonda. Koha ndryshonte varesisht nga seed-i i perdorur.

Keto matje jane kryer ne nje eksperiment te vecante dhe perfshijne vetem krijimin e renditjes dhe llogaritjen e gjeresise. Prandaj, ato nuk jane drejtpersedrejti te krahasueshme me kohen e benchmark-ut kryesor, i cili perfshin edhe operacionet e perditesimit te frontit Pareto.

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

Nga rezultatet e eksperimenteve shihet se secila metode ka performuar ndryshe, varesisht nga madhesia dhe struktura e grafit.

Per grafikun `small`, Randomized Min-Degree arriti gjeresine me te mire prej 19 dhe kohen mesatare me te ulet per prove. Per grafikun `medium`, kjo metode arriti rezultatin me te mire prej 272, ndersa Minimum Degree kishte kohen me te ulet per prove. Per grafikun `large`, te tri metodat arriten gjeresi 499, ndersa Minimum Degree ishte me e shpejta per prove.

Bounded Min-Fill arriti rezultate te mira ne aspektin e gjeresise, por kerkoi me shume kohe ekzekutimi. Randomized Min-Degree tregoi rezultate te mira ne grafiket Small dhe Medium, ndersa Minimum Degree ishte me efikase ne kohe per grafiket Medium dhe Large.

Per grafikun `large` u vertetua se gjeresia 499 eshte optimale. Kjo u vertetua duke gjetur nje klike me 500 nyje, e cila jep kufirin e poshtem 499, dhe duke arritur te njejten gjeresi me renditjen e eliminimit.

Gjithashtu, eksperimenti me Local Search tregoi permiresim te hypervolume nga 88.6% ne 97.8%, duke ndihmuar ne permiresimin e zgjidhjeve te zgjedhura nga fronti Pareto.

Per grafikun `small`, eksperimenti shtese me fokus ne nyjet kritike permiresoi Hypervolume nga 1815884 ne 1816033. Ky rezultat u verifikua lokalisht duke perdorur pikat e ruajtura eksperimentale. Megjithate, evaluatori zyrtar i ESA-s nuk u riekzekutua pas ketij perditesimi.

Ne perfundim, rezultatet tregojne se kombinimi i heuristikave, frontit Pareto dhe Local Search ndihmon ne gjetjen e zgjidhjeve cilesore per problemin Torso Decompositions. Rezultatet e eksperimenteve vlejne per konfigurimet e testuara dhe duhet te interpretohen duke pasur parasysh numrin e provave te perdorura.
