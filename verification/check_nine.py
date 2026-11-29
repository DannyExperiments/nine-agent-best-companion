#!/usr/bin/env python3
"""Independently exhaust the Q3472 witness using triple exact covers."""

from collections import Counter
from itertools import combinations

PREFERENCES = (
    (7, 5, 2, 8, 1, 3, 4, 6),
    (4, 8, 0, 3, 6, 7, 5, 2),
    (8, 7, 1, 0, 4, 5, 6, 3),
    (7, 2, 5, 0, 4, 6, 8, 1),
    (8, 0, 1, 5, 2, 6, 7, 3),
    (2, 1, 4, 0, 7, 3, 8, 6),
    (5, 0, 1, 4, 8, 3, 7, 2),
    (1, 4, 2, 0, 5, 6, 8, 3),
    (0, 7, 5, 2, 6, 4, 3, 1),
)


def member_mask(members):
    return sum(1 << member for member in members)


def main():
    population = len(PREFERENCES)
    agents = set(range(population))
    for agent, row in enumerate(PREFERENCES):
        assert len(row) == population - 1 and set(row) == agents - {agent}

    triples = tuple(combinations(sorted(agents), 3))
    masks = {triple: member_mask(triple) for triple in triples}
    exact_cover = member_mask(agents)
    hist = Counter()
    stable = []

    for partition in combinations(triples, 3):
        partition_mask = 0
        for triple in partition:
            partition_mask |= masks[triple]
        if partition_mask != exact_cover:
            continue

        better = [0] * population
        for triple in partition:
            for agent in triple:
                for candidate in PREFERENCES[agent]:
                    if masks[triple] & (1 << candidate):
                        break
                    better[agent] |= 1 << candidate

        num_blocking = sum(
            all(better[agent] & masks[triple] for agent in triple)
            for triple in triples
        )
        hist[num_blocking] += 1
        if num_blocking == 0:
            stable.append(partition)

    assert len(triples) == 84
    assert sum(hist.values()) == 280
    assert not stable, stable
    print(f"{sum(hist.values())} exact covers, {len(stable)} stable")
    print("Blocking triples per partition -> count")
    for count in sorted(hist):
        print(f"{count:2} -> {hist[count]:2}")


if __name__ == "__main__":
    main()
