import random
import itertools
import pygmo as pg
import sys

sys.path.insert(0, "src")

from pareto import zgjedh_zgjidhjet_hypervolume

random.seed(42)

gabime = 0
prova = 1000
ref = (30, 30)

for _ in range(prova):
    n = random.randint(5, 9)

    xs = sorted(random.sample(range(1, 20), n))
    ys = sorted(random.sample(range(1, 20), n), reverse=True)

    p = [(x, y, [0]) for x, y in zip(xs, ys)]

    k = random.randint(2, n - 1)

    r = zgjedh_zgjidhjet_hypervolume(p, 30, k)

    hv = pg.hypervolume([(x, y) for x, y, _ in r]).compute(ref)

    kombinimet = itertools.combinations(
        [(x, y) for x, y, _ in p], k
    )

    opt = max(
        pg.hypervolume(list(c)).compute(ref)
        for c in kombinimet
    )

    if hv < opt:
        gabime += 1

print("Rastet gjithsej:", prova)
print("Raste jo optimale:", gabime)
print("Raste optimale:", prova - gabime)