# Erdős #434 — exact maximum Frobenius genus for n ≤ 24 (PARTIAL)

## Problem

Let k ≤ n. Which A ⊆ {1,…,n} with gcd(A)=1 and |A|=k maximises the number
of positive integers not representable as a nonnegative integer combination
of elements of A (the *genus* of A)? Is it the interval {n−k+1,…,n}?

## Prior work (declared)

This is **not** an untouched problem and this package does not solve it.
The problem page (erdosproblems.com/434) states the maximal choice is
indeed {n,…,n−k+1}, as proved by Kiss [Ki02] ("On the extremal Frobenius
problem in a new aspect", Ann. Univ. Sci. Budapest 2002, 139–142; cf. also
#433 on the maximum Frobenius number, and Dixmier's work there). A Lean
formalisation by Aristotle (May 2026, from Dixmier's theorem for #433 plus
Kneser) is recorded with fidelity unaudited. The erdosproblemaday page
lists no reader submission for #434 (checked 2026-12-26).

A discussion-thread comment suggested A={5,9,10} (n=10,k=3) beats the
interval, with genus 19 vs 16. **That is incorrect**: direct computation
(both implementations here) gives genus 16 for both {5,9,10} and {8,9,10};
the thread's nonrepresentable list for {5,9,10} wrongly includes e.g.
14=5+9 and 23=5+9+9. The actual nonrepresentable sets are
{1,2,3,4,6,7,8,11,12,13,16,17,21,22,26,31} and
{1,2,3,4,5,6,7,11,12,13,14,15,21,22,23,31}. So the interval is a maximizer
but **not unique** — non-uniqueness is the finite phenomenon tabulated here.

Novelty searches 2026-12-26: no erdosproblemaday submission and no
December-2026 Zenodo/DataCite claim for #434 located; OEIS description
search located no sequence for the maximum genus G(n,k) (nearest hits are
different quantities), so there was no matching b-file/Links to check.
These are "not located" findings, not a priority proof.

## Claim (exact, finite, PARTIAL)

For every 2 ≤ n ≤ 24 and 1 ≤ k ≤ n, `results/table.csv` gives the exact
maximum genus G(n,k) over all k-subsets A ⊆ {1,…,n} with gcd(A)=1, the
exact number of maximizers, and the genus of the interval {n−k+1,…,n}.
In particular:

- For all 2 ≤ k ≤ n ≤ 24, the interval {n−k+1,…,n} **is** a maximizer
  (finite verification of Kiss's theorem in this range).
- Maximizers are usually not unique. E.g. G(10,3)=16 with maximizers
  including {5,9,10} and {8,9,10}; G(24,13)=11 with 343 maximizers;
  G(24,12)=13 with 43 maximizers.
- G(24,k) for k=2..24: 253, 121, 77, 55, 42, 33, 27, 22, 19, 16, 13, 11,
  10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0.

(k=1: gcd forces A={1}, genus 0; the interval {n} is inadmissible for n>1,
so the interval statement is for k≥2.)

## Method and verification

- `code/enumerate.py`: exhaustive enumeration of all k-subsets; genus by
  bitset closure of the representable set up to B=(min A −1)·max A (exact by
  the Apéry-set bound argued in the docstring).
- `code/adversarial.py`: independent second implementation — genus via
  Apéry set / Dijkstra modulo min A, cross-checked against a direct
  representability DP; full re-enumeration for n ≤ 18 agrees with the main
  table (values and maximizer counts). Negative controls: genus({5,9,10})
  =16 ≠ 19 (thread value rejected); mutations {5,9,11} (genus 10) and
  {4,9,10} (genus 8) fall below G(10,3)=16; gcd>1 sets excluded.
- Clean-copy rerun: `./run.sh` (see below) — PASS recorded in the batch log.

## Rerun

```
./run.sh        # enumerate n<=24 (~minutes), then adversarial check
```

## Disclosure

Produced with AI assistance: Muse (Meta) Spark 1.3, authorised by
David Balsa, who has not personally checked the computation. Not peer
reviewed. Intended repository: `erdos-434-extremal-frobenius-genus` under
github.com/davidbp87-droid.
