from itertools import combinations
from random import Random
import heapq

def minimum_fill(adjacency, seed=42, candidate_limit=8):
    
    graph = [set(neighbors) for neighbors in adjacency]
    remaining = set(range(len(graph)))
    order = []
    rng = Random(seed)

    while remaining:
        degrees = {
            node: len(graph[node] & remaining)
            for node in remaining
        }


        candidates = heapq.nsmallest(
            candidate_limit,
            remaining,
            key=lambda node: (degrees[node], node)
        )

        best_fill = None
        best_candidates = []

        for node in candidates:
            neighbors = sorted(graph[node] & remaining)

            missing_edges = sum(
                1
                for left, right in combinations(neighbors, 2)
                if right not in graph[left]
            )

            if best_fill is None or missing_edges < best_fill:
                best_fill = missing_edges
                best_candidates = [node]
            elif missing_edges == best_fill:
                best_candidates.append(node)

        node = rng.choice(best_candidates)
        neighbors = list(graph[node] & remaining)

        for left, right in combinations(neighbors, 2):
            graph[left].add(right)
            graph[right].add(left)

        for neighbor in neighbors:
            graph[neighbor].discard(node)

        graph[node].clear()
        remaining.remove(node)
        order.append(node)

    return order

def minimum_degree(adjacency):
    graph = [set(neighbors) for neighbors in adjacency]
    remaining = set(range(len(graph)))
    order = []

    heap = [
        (len(graph[node]), node)
        for node in remaining
    ]
    heapq.heapify(heap)

    while remaining:
        while heap:
            degree, node = heapq.heappop(heap)

            if node not in remaining:
                continue

            current_degree = len(graph[node] & remaining)

            if degree == current_degree:
                break

        else:
            break

        neighbors = list(graph[node] & remaining)

        for i in range(len(neighbors)):
            for j in range(i + 1, len(neighbors)):
                left = neighbors[i]
                right = neighbors[j]

                graph[left].add(right)
                graph[right].add(left)

        for neighbor in neighbors:
            graph[neighbor].discard(node)

        graph[node].clear()
        remaining.remove(node)
        order.append(node)

        for neighbor in neighbors:
            new_degree = len(graph[neighbor] & remaining)
            heapq.heappush(heap, (new_degree, neighbor))

    return order

def randomized_minimum_degree(adjacency, rng=None):
    if rng is None:
        rng = Random(42)

    graph = [set(neighbors) for neighbors in adjacency]
    remaining = set(range(len(graph)))
    order = []

    priorities = {
        node: rng.random()
        for node in remaining
    }

    versions = [0] * len(graph)

    heap = [
        (len(graph[node]), priorities[node], node, versions[node])
        for node in remaining
    ]
    heapq.heapify(heap)

    while remaining:
        while heap:
            degree, _, node, version = heapq.heappop(heap)

            if node not in remaining:
                continue

            if version != versions[node]:
                continue

            if degree != len(graph[node] & remaining):
                continue

            break
        else:
            raise RuntimeError("Nuk u gjet nyje per eliminim")

        neighbors = list(graph[node] & remaining)

        for i in range(len(neighbors)):
            for j in range(i + 1, len(neighbors)):
                left = neighbors[i]
                right = neighbors[j]

                graph[left].add(right)
                graph[right].add(left)

        for neighbor in neighbors:
            graph[neighbor].discard(node)

        graph[node].clear()
        remaining.remove(node)
        order.append(node)

        for neighbor in neighbors:
            versions[neighbor] += 1
            new_degree = len(graph[neighbor] & remaining)

            heapq.heappush(
                heap,
                (
                    new_degree,
                    priorities[neighbor],
                    neighbor,
                    versions[neighbor]
                )
            )

    return order