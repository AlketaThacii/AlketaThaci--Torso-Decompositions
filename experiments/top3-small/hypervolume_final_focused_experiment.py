import json
import random
import time
import sys
from pathlib import Path

sys.path.insert(0, "src")

from graph import lexo_grafin
from elimination import krijo_fqinjet, llogarit_gjeresite
from pareto import hypervolume_2d, zgjedh_zgjidhjet_hypervolume

SEED = 20261209
TRIALS = 200
KUFIRI = 20

rng = random.Random(SEED)
BASE = Path("experiments/top3-small")

n, edges = lexo_grafin("data/small.gr")
adjacency = krijo_fqinjet(n, edges)

baseline_data = json.loads(
    (BASE / "small-baseline.json").read_text(encoding="utf-8")
)
previous = json.loads(
    (BASE / "hypervolume-multiparent-results.json").read_text(encoding="utf-8")
)

baseline_points = []
for vector in baseline_data[0]["decisionVector"]:
    order = vector[:-1]
    t = vector[-1]
    widths = llogarit_gjeresite(adjacency, order)
    baseline_points.append((t, widths[t], order))

target_order = next(
    order.copy()
    for t, width, order in previous["best_points"]
    if t == 1298 and width == 18
)

best_hv = previous["best_hypervolume"]
best_points = [
    (t, width, order)
    for t, width, order in previous["best_points"]
]
best_order = previous["best_order"]

def pareto_front(points):
    best = {}
    for t, width, order in points:
        if t not in best or width < best[t][0]:
            best[t] = (width, order)

    result = []
    best_width = n + 1

    for t in sorted(best):
        width, order = best[t]
        if width < best_width:
            result.append((t, width, order))
            best_width = width

    return result

def mutate(order):
    candidate = order.copy()

    for _ in range(rng.randint(1, 4)):
        zone = rng.random()

        if zone < 0.60:
            left = rng.randint(1150, n - 2)
        elif zone < 0.90:
            left = rng.randint(900, n - 2)
        else:
            left = rng.randint(0, n - 2)

        right = rng.randint(left + 1, n - 1)
        operation = rng.choice(("swap", "move", "reverse"))

        if operation == "swap":
            candidate[left], candidate[right] = candidate[right], candidate[left]
        elif operation == "move":
            node = candidate.pop(left)
            candidate.insert(right, node)
        else:
            candidate[left:right + 1] = reversed(candidate[left:right + 1])

    return candidate

def evaluate(order):
    widths = llogarit_gjeresite(adjacency, order)
    combined = baseline_points + [
        (t, width, order) for t, width in enumerate(widths)
    ]
    front = pareto_front(combined)
    selected = zgjedh_zgjidhjet_hypervolume(
        front.copy(), n, kufiri=KUFIRI
    )
    hv = hypervolume_2d(
        [(t, width) for t, width, _ in selected], (n, n)
    )
    return hv, selected

print("Baseline HV:", previous["baseline_hypervolume"])
print("Rekordi fillestar:", best_hv)
print("Renditja qe optimizohet: (1298, 18)")
print("Kandidate:", TRIALS)

results = []
start = time.perf_counter()

for trial in range(1, TRIALS + 1):
    candidate = mutate(target_order)
    hv, selected = evaluate(candidate)
    improved = hv > best_hv

    if improved:
        best_hv = hv
        best_points = selected
        best_order = candidate.copy()

    results.append({
        "candidate": trial,
        "hypervolume": hv,
        "delta_vs_baseline": hv - previous["baseline_hypervolume"],
        "improved_best": improved
    })

    if improved or trial % 20 == 0:
        print(
            f"Kandidati {trial}/{TRIALS}: "
            f"HV={hv}, rekordi={best_hv}"
        )

elapsed = time.perf_counter() - start

output = {
    "seed": SEED,
    "candidates": TRIALS,
    "baseline_hypervolume": previous["baseline_hypervolume"],
    "previous_best_hypervolume": previous["best_hypervolume"],
    "best_hypervolume": best_hv,
    "improvement": best_hv - previous["baseline_hypervolume"],
    "best_order": best_order,
    "best_points": [
        [t, width, order] for t, width, order in best_points
    ],
    "results": results
}

json_path = BASE / "hypervolume-final-focused-results.json"
csv_path = BASE / "hypervolume-final-focused-summary.csv"

json_path.write_text(json.dumps(output, indent=2), encoding="utf-8")

import csv
with csv_path.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=list(results[0].keys()))
    writer.writeheader()
    writer.writerows(results)

print("\n--- PERMBLEDHJE ---")
print("Kandidate:", TRIALS)
print("HV paraprak:", previous["best_hypervolume"])
print("HV me i mire:", best_hv)
print("Permiresimi ndaj baseline:", best_hv - previous["baseline_hypervolume"])
print("Koha:", round(elapsed, 2), "sekonda")
print("JSON:", json_path)
print("CSV:", csv_path)
