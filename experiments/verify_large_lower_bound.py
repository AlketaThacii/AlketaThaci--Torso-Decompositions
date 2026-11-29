import sys
from pathlib import Path

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_FOLDER / "src"))

from graph import lexo_grafin
from elimination import krijo_fqinjet


def main():
    graph_path = PROJECT_FOLDER / "data" / "large.gr"
    n, edges = lexo_grafin(str(graph_path))
    adjacency = krijo_fqinjet(n, edges)

    critical_node = 1026
    clique = set(adjacency[critical_node])
    clique.add(critical_node)

    clique_size = len(clique)
    expected_size = 500
    expected_edges = clique_size * (clique_size - 1) // 2

    actual_edges = sum(
        len(adjacency[node] & clique)
        for node in clique
    ) // 2

    is_clique = (
        clique_size == expected_size
        and actual_edges == expected_edges
    )

    print("VERIFIKIMI I KUFIRIT TË POSHTËM")
    print("-" * 45)
    print("Nyje në klikë:", clique_size)
    print("Brinjë të pritshme:", expected_edges)
    print("Brinjë ekzistuese:", actual_edges)
    print("Është klikë K500:", is_clique)

    if not is_clique:
        raise SystemExit("GABIM: Nuk u verifikua klika K500.")

    lower_bound = clique_size - 1

    print("Kufiri i poshtëm:", lower_bound)
    print("treewidth(G) >=", lower_bound)


if __name__ == "__main__":
    main()
