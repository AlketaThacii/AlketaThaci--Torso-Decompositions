import sys
import time
from pathlib import Path
from random import Random

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_FOLDER / "src"))

from graph import lexo_grafin
from elimination import krijo_fqinjet, elimino_nyjen
from heuristics import randomized_minimum_degree


def main():
    graph_path = PROJECT_FOLDER / "data" / "large.gr"

    n, edges = lexo_grafin(str(graph_path))
    adjacency = krijo_fqinjet(n, edges)

    print("Duke krijuar renditjen...")
    start = time.perf_counter()

    order = randomized_minimum_degree(
        adjacency,
        rng=Random(42)
    )

    print(f"Renditja u krijua për {time.perf_counter() - start:.2f}s")

    graph = [set(neighbors) for neighbors in adjacency]
    degrees = []

    for position, node in enumerate(order):
        degree = len(graph[node])
        degrees.append((degree, position, node))
        elimino_nyjen(graph, node)

    max_width = max(degree for degree, _, _ in degrees)

    critical = [
        item for item in degrees
        if item[0] == max_width
    ]

    print()
    print(f"Gjerësia maksimale: {max_width}")
    print(f"Numri i pozitave kritike: {len(critical)}")
    print()
    print("10 pozitat e para kritike:")

    for degree, position, node in critical[:10]:
        print(
            f"Pozita: {position:4} | "
            f"Nyja: {node:4} | "
            f"Shkalla: {degree}"
        )

    print()
    print("Shkallët maksimale sipas pjesëve të renditjes:")

    for start_pos in range(0, n, 200):
        end_pos = min(start_pos + 200, n)

        local_max = max(
            degree
            for degree, position, _ in degrees
            if start_pos <= position < end_pos
        )

        print(f"Pozitat {start_pos:4}-{end_pos - 1:4}: {local_max}")


if __name__ == "__main__":
    main()