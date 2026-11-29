import sys
import csv
import time
from pathlib import Path
from random import Random
from statistics import mean, stdev

PROJECT_FOLDER = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_FOLDER / "src"))

from graph import lexo_grafin
from elimination import krijo_fqinjet, llogarit_gjeresite
from heuristics import (
    minimum_degree,
    randomized_minimum_degree,
    minimum_fill
)

DATA_FOLDER = PROJECT_FOLDER / "data"
RESULTS_FOLDER = PROJECT_FOLDER / "results"
RESULTS_FOLDER.mkdir(exist_ok=True)

DATASETS = {
    "large": 5
}

METHODS = [
    "Randomized Min-Degree",
    "Bounded Min-Fill",
    "Minimum Degree"
]

for dataset, trials in DATASETS.items():

    num_nodes, edges = lexo_grafin(
        str(DATA_FOLDER / f"{dataset}.gr")
    )

    adjacency = krijo_fqinjet(num_nodes, edges)

    print(f"\n{'=' * 60}")
    print(f"GRAFI: {dataset.upper()}")
    print(f"Nyje: {num_nodes} | Brinjë: {len(edges)}")
    print(f"Numri i provave: {trials}")
    print(f"{'=' * 60}")

    results = []

    for method in METHODS:

        widths = []
        runtimes = []

        for trial in range(trials):

            start = time.perf_counter()

            if method == "Randomized Min-Degree":
                order = randomized_minimum_degree(
                    adjacency,
                    rng=Random(1000 + trial)
                )

            elif method == "Bounded Min-Fill":
                order = minimum_fill(
                    adjacency,
                    seed=1000 + trial
                )

            else:
                order = minimum_degree(adjacency)

            elapsed = time.perf_counter() - start

            all_widths = llogarit_gjeresite(
                adjacency,
                order
            )

            widths.append(all_widths[0])
            runtimes.append(elapsed)

            print(
                f"{method} | Prova {trial + 1}/{trials} "
                f"| Gjerësia: {widths[-1]} "
                f"| Koha: {elapsed:.3f}s"
            )

        result = {
            "method": method,
            "number_of_trials": trials,
            "best_width_at_t0": min(widths),
            "average_width_at_t0": round(mean(widths), 2),
            "std_width_at_t0": round(
                stdev(widths) if len(widths) > 1 else 0,
                2
            ),
            "average_time_seconds": round(mean(runtimes), 3),
            "total_time_seconds": round(sum(runtimes), 3)
        }

        results.append(result)

    output_file = RESULTS_FOLDER / f"{dataset}-benchmark.csv"

    with output_file.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

    print(f"\nRezultatet u ruajtën te: {output_file}")
