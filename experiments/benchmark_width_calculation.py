import sys
import time
from pathlib import Path
from random import Random
from statistics import mean

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_FOLDER / "src"))

from graph import lexo_grafin
from elimination import krijo_fqinjet, llogarit_gjeresite
from heuristics import randomized_minimum_degree


def main():
    graph_path = PROJECT_FOLDER / "data" / "large.gr"

    n, edges = lexo_grafin(str(graph_path))
    adjacency = krijo_fqinjet(n, edges)

    order = randomized_minimum_degree(
        adjacency,
        rng=Random(42)
    )

    times = []

    for i in range(5):
        start = time.perf_counter()
        width = llogarit_gjeresite(adjacency, order)[0]
        elapsed = time.perf_counter() - start

        times.append(elapsed)

        print(
            f"Prova {i + 1}: "
            f"Gjeresia = {width}, "
            f"Koha = {elapsed:.3f}s"
        )

    print()
    print(f"Koha mesatare: {mean(times):.3f}s")


if __name__ == "__main__":
    main()