#!/usr/bin/env python3
"""Exact maximum Frobenius genus G(n,k) for n<=24 (Erdos #434).

Genus of A (gcd 1) = #{positive integers not a nonnegative combination of A}.
Computed by bitset closure of the representable set up to B=(min A - 1)*max A.
Bound justification: Apery set w.r.t. m=min A: least representable in each
residue class mod m is a sum of at most m-1 elements of A (a shortest path in
the residue graph has no repeated vertex), hence <= (m-1)*max A. Every
integer >= that bound in its class is representable by adding copies of m,
so all nonrepresentable positive integers are < B+1... precisely <= (m-1)*max A,
and counting nonrepresentable in [1, B] with B=(m-1)*max A is exact: any
x > B is representable (x = dist[x mod m] + t*m, t>=0 since dist <= B < x and
x == dist (mod m)).
"""
import itertools, math, json, sys

def genus(A):
    m = A[0]
    if m == 1:
        return 0
    B = (m - 1) * A[-1]
    R = 1
    mask = (1 << (B + 1)) - 1
    while True:
        R2 = R
        for a in A:
            R2 |= (R << a)
        R2 &= mask
        if R2 == R:
            break
        R = R2
    return B - bin(R >> 1).count("1")  # nonrepresentable in [1,B]

def main(nmax=24):
    assert genus((5, 9, 10)) == 16 and genus((8, 9, 10)) == 16
    rows = []
    for n in range(2, nmax + 1):
        for k in range(1, n + 1):
            best, cnt, examples = -1, 0, []
            for A in itertools.combinations(range(1, n + 1), k):
                g = 0
                for a in A:
                    g = math.gcd(g, a)
                if g != 1:
                    continue
                v = genus(A)
                if v > best:
                    best, cnt, examples = v, 1, [list(A)]
                elif v == best:
                    cnt += 1
                    if len(examples) < 5:
                        examples.append(list(A))
            interval = list(range(n - k + 1, n + 1))
            ig = genus(tuple(interval)) if math.gcd(*interval) == 1 else None
            rows.append(dict(n=n, k=k, G=best, maximizers=cnt,
                             examples=examples, interval=interval,
                             interval_genus=ig,
                             interval_is_maximizer=(ig == best)))
            print(n, k, best, cnt, ig, flush=True)
    with open("results/results.json", "w") as f:
        json.dump(rows, f, indent=1)
    with open("results/table.csv", "w") as f:
        f.write("n,k,G,maximizers,interval_genus,interval_is_maximizer\n")
        for r in rows:
            f.write(f"{r['n']},{r['k']},{r['G']},{r['maximizers']},"
                    f"{r['interval_genus']},{r['interval_is_maximizer']}\n")
    # headline checks
    assert all(r["interval_is_maximizer"] for r in rows if r["k"] >= 2)
    print("PASS enumerate n<=", nmax)

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 24)
