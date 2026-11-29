import sys
import time
from pathlib import Path
from random import Random

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_FOLDER / "src"))

from graph import lexo_grafin
from elimination import krijo_fqinjet, llogarit_gjeresite
from heuristics import randomized_minimum_degree


def main():
    graph_path = PROJECT_FOLDER / "data" / "large.gr"

    n, edges = lexo_grafin(str(graph_path))
    adjacency = krijo_fqinjet(n, edges)

    print("Duke krijuar renditjen...")
    order = randomized_minimum_degree(
        adjacency,
        rng=Random(42)
    )

    critical_node = 1026
    old_position = order.index(critical_node)

    print(f"Pozita fillestare: {old_position}")
    print()

    positions = [1700, 1800, 1850, 1900, 1950, 2000]

    for new_position in positions:
        test_order = order.copy()

        node = test_order.pop(old_position)
        test_order.insert(new_position, node)

        start = time.perf_counter()
        width = llogarit_gjeresite(adjacency, test_order)[0]
        elapsed = time.perf_counter() - start

        print(
            f"Pozita e re: {new_position:4} | "
            f"Gjeresia: {width:4} | "
            f"Koha: {elapsed:.2f}s"
        )


if __name__ == "__main__":
    main()