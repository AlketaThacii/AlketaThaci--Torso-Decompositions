import sys
from pathlib import Path
from random import Random

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_FOLDER / "src"))

from graph import lexo_grafin
from elimination import krijo_fqinjet
from heuristics import randomized_minimum_degree


def main():
    n, edges = lexo_grafin(
        str(PROJECT_FOLDER / "data" / "large.gr")
    )

    adjacency = krijo_fqinjet(n, edges)

    order = randomized_minimum_degree(
        adjacency,
        rng=Random(42)
    )

    critical_node = 1026
    position = {node: i for i, node in enumerate(order)}

    neighbors = adjacency[critical_node]

    degrees = [
        len(adjacency[node] & neighbors)
        for node in neighbors
    ]

    before = sum(
        1 for node in neighbors
        if position[node] < position[critical_node]
    )

    after = len(neighbors) - before

    induced_edges = sum(degrees) // 2

    print("ANALIZA E FQINJËVE TË NYJËS 1026")
    print("-" * 40)
    print("Numri i fqinjëve:", len(neighbors))
    print("Fqinjë të eliminuar para saj:", before)
    print("Fqinjë të eliminuar pas saj:", after)
    print("Brinjë mes 499 fqinjëve:", induced_edges)
    print("Shkalla minimale në nën-graf:", min(degrees))
    print("Shkalla mesatare në nën-graf:", round(sum(degrees) / len(degrees), 2))
    print("Shkalla maksimale në nën-graf:", max(degrees))


if __name__ == "__main__":
    main()