import sys
import time
from pathlib import Path

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_FOLDER / "src"))

from graph import lexo_grafin
from elimination import krijo_fqinjet, llogarit_gjeresite
from heuristics import randomized_minimum_degree


def main():
    graph_path = PROJECT_FOLDER / "data" / "large.gr"

    num_nodes, edges = lexo_grafin(str(graph_path))
    adjacency = krijo_fqinjet(num_nodes, edges)

    seeds = [11, 22, 33, 44, 55, 66, 77, 88, 99, 110]

    results = []

    print("HYBRID SEARCH - LARGE")
    print(f"Nyje: {num_nodes} | Brinje: {len(edges)}")
    print()

    for seed in seeds:
        start = time.perf_counter()

        order = randomized_minimum_degree(
            adjacency,
            rng=__import__("random").Random(seed)
        )

        width = llogarit_gjeresite(adjacency, order)[0]
        elapsed = time.perf_counter() - start

        results.append((width, seed, order))

        print(
            f"Seed: {seed:3} | "
            f"Gjeresia: {width:4} | "
            f"Koha: {elapsed:.2f}s"
        )

    best_width, best_seed, best_order = min(
        results,
        key=lambda item: item[0]
    )

    print()
    print("=" * 45)
    print(f"Gjeresia me e mire: {best_width}")
    print(f"Seed-i me i mire: {best_seed}")
    print("=" * 45)


if __name__ == "__main__":
    main()