import random
import itertools
import pygmo as pg
import sys

sys.path.insert(0, "src")

from pareto import permirso_zgjidhjet_local_search

random.seed(42)

def hypervolume(pikat, ref):
    return pg.hypervolume(pikat).compute(ref)


gabime = 0
prova = 1000
ref = (30, 30)

for _ in range(prova):
    n = random.randint(5, 9)

    xs = sorted(random.sample(range(1, 20), n))
    ys = sorted(random.sample(range(1, 20), n, ))
    ys.reverse()

    p = [(x, y, [0]) for x, y in zip(xs, ys)]

    k = random.randint(2, n - 1)

    r = permirso_zgjidhjet_local_search(p, 30, k)

    hv = hypervolume([(x, y) for x, y, _ in r], ref)

    opt = max(
        hypervolume(
            list(c), ref
        )
        for c in itertools.combinations(
            [(x, y) for x, y, _ in p], k
        )
    )

    if hv < opt:
        gabime += 1

print("Rastet gjithsej:", prova)
print("Raste jo optimale:", gabime)
print("Raste optimale:", prova - gabime)
print("Suksesi:", round((prova - gabime) / prova * 100, 2), "%")