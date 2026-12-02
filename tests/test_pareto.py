from src.pareto import (
    hypervolume_2d,
    zgjedh_zgjidhjet_hypervolume
)

def test_hypervolume_2d():
    pikat = [(1, 4), (3, 2)]
    referenca = (5, 5)

    assert hypervolume_2d(pikat, referenca) == 8


def test_hypervolume_pa_pika():
    assert hypervolume_2d([], (5, 5)) == 0


def test_zgjedhja_e_maksimumi_20_zgjidhjeve():
    zgjidhjet = [
        (i, 30 - i, list(range(5)))
        for i in range(25)
    ]

    rezultati = zgjedh_zgjidhjet_hypervolume(
        zgjidhjet, 30, 20
    )

    assert len(rezultati) == 20


def test_nuk_ndryshohen_zgjidhjet_origjinale():
    zgjidhjet = [
        (0, 4, [0, 1]),
        (2, 3, [0, 1]),
        (4, 1, [0, 1])
    ]

    kopja = zgjidhjet.copy()

    zgjedh_zgjidhjet_hypervolume(
        zgjidhjet, 5, 2
    )

    assert zgjidhjet == kopja

def test_local_search_kthen_kufirin_e_zgjidhjeve():
    from src.pareto import permirso_zgjidhjet_local_search

    zgjidhjet = [
        (i, 30 - i, list(range(5)))
        for i in range(25)
    ]

    rezultati = permirso_zgjidhjet_local_search(
        zgjidhjet, 30, 20
    )

    assert len(rezultati) == 20


def test_local_search_nuk_ndryshon_zgjidhjet_origjinale():
    from src.pareto import permirso_zgjidhjet_local_search

    zgjidhjet = [
        (i, 30 - i, list(range(5)))
        for i in range(25)
    ]

    kopja = zgjidhjet.copy()

    permirso_zgjidhjet_local_search(
        zgjidhjet, 30, 20
    )

    assert zgjidhjet == kopja

def test_local_search_does_not_reduce_hypervolume():
    from src.pareto import (
        permirso_zgjidhjet_local_search,
        hypervolume_2d
    )

    zgjidhjet = [
        (i, 30 - i, list(range(5)))
        for i in range(25)
    ]

    fillestaret = zgjedh_zgjidhjet_hypervolume(
        zgjidhjet, 30, 20
    )

    rezultati = permirso_zgjidhjet_local_search(
        zgjidhjet, 30, 20
    )

    hv_fillestar = hypervolume_2d(
        [(p[0], p[1]) for p in fillestaret],
        (30, 30)
    )

    hv_perfundimtar = hypervolume_2d(
        [(p[0], p[1]) for p in rezultati],
        (30, 30)
    )

    assert hv_perfundimtar >= hv_fillestar


def test_local_search_with_fewer_than_limit():
    from src.pareto import permirso_zgjidhjet_local_search

    zgjidhjet = [
        (0, 5, [0, 1]),
        (2, 3, [1, 0]),
        (4, 1, [0, 1])
    ]

    rezultati = permirso_zgjidhjet_local_search(
        zgjidhjet, 5, 20
    )

    assert len(rezultati) == 3
    assert rezultati == sorted(zgjidhjet, key=lambda p: p[0])


def test_hypervolume_with_single_point():
    assert hypervolume_2d([(2, 3)], (5, 5)) == 6

def test_greedy_removes_point_with_smallest_hypervolume_loss():
    from src.pareto import hypervolume_2d

    zgjidhjet = [
        (0, 9, [0, 1]),
        (2, 7, [1, 0]),
        (5, 6, [0, 1]),
        (7, 2, [1, 0]),
        (9, 1, [0, 1])
    ]

    pikat = [(p[0], p[1]) for p in zgjidhjet]
    hv_fillestar = hypervolume_2d(pikat, (10, 10))

    humbjet_reale = []

    for i in range(len(zgjidhjet)):
        pikat_pa_piken = [
            (p[0], p[1])
            for j, p in enumerate(zgjidhjet)
            if j != i
        ]

        hv_pas_heqjes = hypervolume_2d(
            pikat_pa_piken, (10, 10)
        )

        humbjet_reale.append(
            hv_fillestar - hv_pas_heqjes
        )

    indeksi_me_humbjen_me_te_vogel = humbjet_reale.index(
        min(humbjet_reale)
    )

    rezultati = zgjedh_zgjidhjet_hypervolume(
        zgjidhjet, 10, 4
    )

    pritet = [
        p for i, p in enumerate(zgjidhjet)
        if i != indeksi_me_humbjen_me_te_vogel
    ]

    assert rezultati == pritet
