# Torso Decompositions

Ky projekt eshte zhvilluar per zgjidhjen dhe analizimin e problemit **Torso Decompositions**, pjese e sfides SpOC 3 te Agjencise Evropiane te Hapesires (ESA).

## Pershkrimi i problemit

Grafi perbehet nga nyje dhe brinje. Qellimi eshte te gjendet nje renditje sa me e mire per eliminimin e nyjeve. Gjate eliminimit te nje nyje, te gjithe fqinjet e saj lidhen mes vete me brinje te reja (*fill-in edges*).

Nje zgjidhje perbehet nga:
- renditja e nyjeve;
- pragu `t`.

Programi provon renditje te ndryshme, llogarit gjeresine per pragje te ndryshme dhe ruan zgjidhjet e perzgjedhura ne formatin JSON qe kerkon sfida.

## Metodat e perdorura

Ne projekt jane implementuar dhe krahasuar tri metoda per krijimin e renditjeve te eliminimit:

- **Randomized Min-Degree:** zgjedh nyjen qe ka numrin me te vogel te fqinjeve. Kur disa nyje kane te njejten shkalle, zgjedhja behet ne menyre te rastesishme. Ne programin kryesor ekzekutohen 30 prova me faren `42`.
- **Bounded Min-Fill:** shqyrton deri ne tete nyjet me shkallen me te vogel dhe zgjedh ate qe krijon me pak brinje te reja gjate eliminimit. Numri i provave ndryshon varesisht nga madhesia e grafit.
- **Minimum Degree:** zgjedh nyjen me shkallen me te vogel. Nese disa nyje kane te njejten shkalle, zgjedh ate me numrin me te vogel. Ekzekutohet nje here.

Numri i provave per secilen metode ne programin kryesor eshte:

| Metoda | Small | Medium | Large |
|---|---:|---:|---:|
| Randomized Min-Degree | 30 | 30 | 30 |
| Bounded Min-Fill | 30 | 5 | 1 |
| Minimum Degree | 1 | 1 | 1 |

Bounded Min-Fill perdor vetem tete kandidatet me shkallen me te vogel ne cdo hap, ne menyre qe koha e ekzekutimit te jete me e kufizuar. Per kete arsye, eshte nje version i kufizuar i metodes Min-Fill.

## Struktura e projektit

```text
Torso-Decompositions/
├── data/
│   ├── small.gr
│   ├── medium.gr
│   └── large.gr
├── experiments/
│   └── skriptet per eksperimente dhe analiza
├── reports/
│   ├── heuristic-comparison.png
│   └── results-analysis.md
├── results/
│   └── skedaret JSON dhe CSV
├── src/
│   ├── elimination.py
│   ├── graph.py
│   ├── heuristics.py
│   ├── main.py
│   ├── pareto.py
│   ├── plot_results.py
│   └── validate_results.py
├── tests/
│   ├── test_elimination.py
│   ├── test_graph.py
│   ├── test_heuristics.py
│   └── test_pareto.py
├── benchmark.py
├── requirements.txt
└── README.md
```

## Instalimi

Per ta ekzekutuar projektin nevojitet Python dhe bibliotekat `matplotlib` dhe `pytest`.

Nga folderi kryesor i projektit, instalimi behet me komanden:

```cmd
py -m pip install -r requirements.txt
```

## Ekzekutimi i programit

Programi mund te ekzekutohet per secilin nga tre grafet duke perdorur komandat:

```cmd
py src/main.py small
py src/main.py medium
py src/main.py large
```

Komandat duhet te ekzekutohen nga folderi kryesor i projektit. Nese nuk specifikohet emri i grafit, programi perdor `small` si vlere te parazgjedhur.

Pas ekzekutimit, per secilin graf krijohen dy skedare ne folderin `results/`:

- `<grafi>-submission.json` – permban zgjidhjet qe dorezohen ne formatin e kerkuar nga sfida.
- `<grafi>-experiment.csv` – ruan rezultatet e provave per metodat e perdorura.

Skedari JSON permban deri ne 20 *decision vectors*. Secili prej tyre perfshin renditjen e nyjeve dhe pragun `t`.

## Benchmark-u i metodave

Per te ekzekutuar benchmark-un e vecante, perdoret komanda:

```cmd
py benchmark.py
```

Ky skript aktualisht ekzekuton vetem grafikun Large, me pese prova per secilen nga tri metodat. Rezultatet ruhen ne:

```text
results/large-benchmark.csv
```

Benchmark-u mat gjeresine per `t = 0` dhe kohen qe i nevojitet seciles metode per te krijuar renditjen e nyjeve.

## Krijimi i grafikut te rezultateve

Per te krijuar grafikun qe krahason rezultatet e tri metodave, ekzekutohet:

```cmd
py src/plot_results.py
```

Grafiku ruhet ne:

```text
reports/heuristic-comparison.png
```

Skripti perdor te dhenat nga tre skedaret `small-experiment.csv`, `medium-experiment.csv` dhe `large-experiment.csv`, te cilet duhet te ekzistojne paraprakisht ne folderin `results/`.

Benchmark-u i vecante ruan rezultatet ne skedarin `large-benchmark.csv` dhe nuk i ndryshon automatikisht te dhenat qe perdoren per krijimin e grafikut. Per kete arsye, grafiku bazohet ne rezultatet eksperimentale te ruajtura paraprakisht ne skedaret `*-experiment.csv`.

Rezultatet per Small dhe Medium jane marre nga ekzekutime te meparshme, ndersa rezultatet per Large jane perditesuar me 3 dhjetor 2026. Kohet e paraqitura ne grafik jane matur ne sesione te ndryshme dhe duhet te krahasohen duke pasur parasysh kete dallim.

## Optimizimi Pareto dhe Local Search

Pasi mblidhen zgjidhjet nga tri metodat, programi krijon frontin Pareto duke marre parasysh pragun dhe gjeresine perkatese.

Me pas perdoren dy hapa per perzgjedhjen dhe permiresimin e zgjidhjeve:

- **Greedy Hypervolume** zgjedh deri ne 20 pika nga fronti Pareto.
- **Local Search** perdor metoden *one-swap hill climbing* per te provuar zevendesimin e pikave. Nje ndryshim pranohet vetem nese e rrit vleren e Hypervolume.

Ky proces vazhdon derisa nuk gjendet me ndonje zevendesim qe e permireson rezultatin. Metoda ndihmon ne perzgjedhjen e zgjidhjeve me te mira, por nuk garanton gjetjen e optimumit global.

### Eksperimentet sintetike

Per te vleresuar ndikimin e Local Search, jane realizuar 1000 eksperimente me fronte sintetike Pareto. Rezultatet jane krahasuar me optimumin e llogaritur duke kontrolluar kombinimet e mundshme.

| Metoda | Raste optimale | Suksesi |
|---|---:|---:|
| Greedy Hypervolume | 886/1000 | 88.6% |
| Greedy + Local Search | 978/1000 | 97.8% |

Rezultatet tregojne se Local Search e permireson perzgjedhjen ne eksperimentet sintetike. Megjithate, ato nuk garantojne arritjen e optimumit ne grafet reale te sfides.

## Testimi i projektit

Projekti permban teste per eliminimin e nyjeve, leximin dhe krijimin e grafit, metodat heuristike dhe optimizimin Pareto.

Per t'i ekzekutuar te gjitha testet, perdoret komanda:

```cmd
py -m pytest tests/ -v
```

## Kontrollimi i rezultateve

Pas gjenerimit te skedareve JSON, mund te kontrollohet nese zgjidhjet jane ne formatin e duhur duke ekzekutuar:

```cmd
py src/validate_results.py
```

Validuesi kontrollon strukturen e skedareve, numrin e zgjidhjeve, gjatesine e secilit *decision vector*, renditjen e nyjeve dhe vleren e pragut `t`.

## Rezultatet dhe analiza
Analiza e rezultateve gjendet ne skedarin:

```text
reports/results-analysis.md
```

Ne kete raport paraqiten rezultatet e tri metodave, krahasimi i gjeresise per `t = 0`, koha e ekzekutimit dhe eksperimentet shtese te realizuara gjate projektit.

## Verifikimi me evaluatoren ESA

Te gjitha 60 decision vectors te skedareve aktuale JSON u testuan lokalisht me kodin e evaluatorit ESA. Per testim u perdor klasa `graph_torso_udp` dhe funksioni `fitness()` per secilin vektor.

| Grafi | Nyje | Decision vectors | Hypervolume |
|---|---:|---:|---:|
| Small | 1357 | 20/20 | 1815884 |
| Medium | 1399 | 20/20 | 1612081 |
| Large | 2426 | 20/20 | 4795966 |
| **Gjithsej** | **5182** | **60/60** | - |

Vleresimi u krye lokalisht. Inicializimi automatik i grafikut `easy.gr`, i cili nuk gjendej ne projekt, u anashkalua vetem gjate ngarkimit te modulit te evaluatorit. Skedari origjinal i evaluatorit nuk u ndryshua.

Ky test konfirmon vleresimin e 60 zgjidhjeve aktuale me funksionin `fitness()` dhe llogaritjen e Hypervolume. Megjithate, rezultatet lokale nuk perbejne renditje zyrtare ne leaderboard-in e ESA-s dhe nuk percaktojne poziten e projektit ne sfide.

## Kufizimet

- Metodat e perdorura jane heuristika dhe nuk garantojne gjetjen e zgjidhjes optimale.
- Numri i provave ndryshon sipas metodes dhe madhesise se grafit, prandaj kohet totale nuk paraqesin nje krahasim me numer te barabarte provash.
- Tabela eksperimentale paraqet gjeresine per `t = 0`, ndersa skedaret JSON permbajne zgjidhje edhe per pragje te tjera.
- Bounded Min-Fill shqyrton vetem tete kandidate ne cdo hap per ta kufizuar kohen e ekzekutimit.
- Rezultatet e benchmark-ut per Small dhe Medium jane marre nga ekzekutime te meparshme, ndersa rezultatet per Large jane perditesuar me 3 dhjetor 2026.

## Burimet

- [Sfida Torso Decompositions ne Optimise](https://optimise.esa.int/challenge/spoc-3-torso-decompositions/About)
- [Kodi zyrtar i vleresimit per Small Graph](https://api.optimize.esa.int/media/problems/spoc-3-torso-decompositions-small-graph-1711380312223.py)
- [Repo zyrtare e SpOC 3](https://github.com/esa/SpOC3)