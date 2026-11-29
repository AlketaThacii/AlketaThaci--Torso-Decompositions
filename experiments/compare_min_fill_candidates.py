import sys
import time
from pathlib import Path
from statistics import mean

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_FOLDER / "src"))

from graph import lexo_grafin
from elimination import krijo_fqinjet, llogarit_gjeresite
from heuristics import minimum_fill


def main():
    graph_path = PROJECT_FOLDER / "data" / "medium.gr"

    num_nodes, edges = lexo_grafin(str(graph_path))
    adjacency = krijo_fqinjet(num_nodes, edges)

    seeds = [11, 22, 33]

    print("Grafi: MEDIUM")
    print(f"Nyje: {num_nodes} | Brinje: {len(edges)}")
    print()

    for limit in [4, 8, 16, 32]:
        widths = []
        times = []

        for seed in seeds:
            start = time.perf_counter()

            order = minimum_fill(
                adjacency,
                seed=seed,
                candidate_limit=limit
            )

            elapsed = time.perf_counter() - start
            width = llogarit_gjeresite(adjacency, order)[0]

            widths.append(width)
            times.append(elapsed)

        print(
            f"Kandidatet: {limit:2} | "
            f"Gjeresia mesatare: {mean(widths):.2f} | "
            f"Gjeresia me e mire: {min(widths)} | "
            f"Koha mesatare: {mean(times):.3f}s"
        )


if __name__ == "__main__":
    main()