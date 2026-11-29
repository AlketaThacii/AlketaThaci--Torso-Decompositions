
def hypervolume_2d(pikat, pika_referuese):

    if not pikat:
        return 0

    pikat = sorted(pikat)

    siperfaqja = 0

    for i, (x, y) in enumerate(pikat):
        x_pasues = (
            pikat[i + 1][0]
            if i + 1 < len(pikat)
            else pika_referuese[0]
        )

        siperfaqja += (
            (x_pasues - x) *
            (pika_referuese[1] - y)
        )

    return siperfaqja


def zgjedh_zgjidhjet_hypervolume(
    zgjidhjet,
    numri_nyjeve,
    kufiri=20
):

    zgjidhjet = sorted(zgjidhjet, key=lambda p: p[0])

    while len(zgjidhjet) > kufiri:
        humbjet = []

        for i, (threshold, width, order) in enumerate(zgjidhjet):

            threshold_pasues = (
                zgjidhjet[i + 1][0]
                if i + 1 < len(zgjidhjet)
                else numri_nyjeve
            )

            width_paraprak = (
                zgjidhjet[i - 1][1]
                if i > 0
                else numri_nyjeve
            )

            humbja = (
                (threshold_pasues - threshold) *
                (width_paraprak - width)
            )

            humbjet.append((humbja, i))

        _, indeksi = min(humbjet)
        zgjidhjet.pop(indeksi)

    return zgjidhjet


def permirso_zgjidhjet_local_search(
    zgjidhjet,
    numri_nyjeve,
    kufiri=20
):
    """
    Përmirëson zgjidhjet e përzgjedhura me Local Search.
    Provon zëvendësimin e një pike me një pikë tjetër
    nga fronti Pareto, derisa nuk gjendet përmirësim.
    """

    if len(zgjidhjet) <= kufiri:
        return sorted(zgjidhjet, key=lambda p: p[0])

    zgjidhjet = sorted(zgjidhjet, key=lambda p: p[0])

    te_zgjedhura = zgjedh_zgjidhjet_hypervolume(
        zgjidhjet,
        numri_nyjeve,
        kufiri
    )

    while True:
        pikat_aktuale = [
            (p[0], p[1]) for p in te_zgjedhura
        ]

        hv_aktual = hypervolume_2d(
            pikat_aktuale,
            (numri_nyjeve, numri_nyjeve)
        )

        u_permiresua = False

        for i in range(len(te_zgjedhura)):
            for kandidati in zgjidhjet:

                if (kandidati[0], kandidati[1]) in pikat_aktuale:
                    continue

                provë = te_zgjedhura.copy()
                provë[i] = kandidati
                provë.sort(key=lambda p: p[0])

                hv_i_ri = hypervolume_2d(
                    [(p[0], p[1]) for p in provë],
                    (numri_nyjeve, numri_nyjeve)
                )

                if hv_i_ri > hv_aktual:
                    te_zgjedhura = provë
                    u_permiresua = True
                    break

            if u_permiresua:
                break

        if not u_permiresua:
            break

    return te_zgjedhura
