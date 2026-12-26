#!/usr/bin/env python3
"""Adversarial second implementation for #434: genus via Apery/Dijkstra,
re-enumerate n<=18 and compare with results/results.json; negative controls."""
import itertools, math, heapq, json, sys

def genus_apery(A):
    m = min(A)
    dist = [10**18] * m
    dist[0] = 0
    pq = [(0, 0)]
    while pq:
        d, r = heapq.heappop(pq)
        if d != dist[r]:
            continue
        for a in A:
            nr, nd = (r + a) % m, d + a
            if nd < dist[nr]:
                dist[nr] = nd
                heapq.heappush(pq, (nd, nr))
    return sum((dist[r] - r) // m for r in range(m))

def genus_dp(A, bound=5000):
    rep = [False] * (bound + 1)
    rep[0] = True
    for i in range(bound + 1):
        if rep[i]:
            for a in A:
                if i + a <= bound:
                    rep[i + a] = True
    # tail must be fully representable for the count to be exact
    assert all(rep[bound - min(A) + 1:]), "bound too small"
    return sum(1 for i in range(1, bound + 1) if not rep[i])

def main():
    rows = {(r["n"], r["k"]): r for r in json.load(open("results/results.json"))}
    # three-way genus agreement on samples incl. the thread example
    for A in [(5, 9, 10), (8, 9, 10), (6, 10, 15), (7, 11, 13), (12, 18, 20, 21)]:
        if math.gcd(*A) == 1:
            assert genus_apery(A) == genus_dp(A), A
    assert genus_apery((5, 9, 10)) == genus_apery((8, 9, 10)) == 16
    # negative controls
    assert genus_apery((5, 9, 10)) != 19, "thread list value must be rejected"
    assert math.gcd(6, 10, 14) != 1  # gcd>1 sets are excluded, genus infinite
    mutated = (5, 9, 11)  # mutation of a maximizer must drop below G(10,3)=16
    assert genus_apery(mutated) == 10 < 16
    assert genus_apery((4, 9, 10)) == 8 < 16
    # full re-enumeration n<=18 with Apery genus
    for n in range(2, 19):
        for k in range(1, n + 1):
            best, cnt = -1, 0
            for A in itertools.combinations(range(1, n + 1), k):
                if math.gcd(*A) != 1:
                    continue
                v = genus_apery(A)
                if v > best:
                    best, cnt = v, 1
                elif v == best:
                    cnt += 1
            r = rows[(n, k)]
            assert (best, cnt) == (r["G"], r["maximizers"]), (n, k, best, cnt, r)
    print("PASS adversarial n<=18 agrees; negative controls ok")

if __name__ == "__main__":
    main()
