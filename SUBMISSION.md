Subject: Erdős #434 PARTIAL — exact maximum Frobenius genus G(n,k) for n≤24, maximizer counts, interval optimality verified in range

Claim (PARTIAL, finite): For 2≤n≤24, all k, exact maximum genus G(n,k)
over k-subsets A⊆{1..n} with gcd(A)=1, exact maximizer counts, and genus
of the interval {n−k+1..n} (table in repo). The interval is a maximizer for
all 2≤k≤n≤24 (finite verification of Kiss [Ki02] in range); maximizers are
usually non-unique, e.g. G(10,3)=16 attained by {5,9,10} and {8,9,10}
(the discussion-thread genus-19 list for {5,9,10} is incorrect: 14=5+9,
23=5+9+9 are representable; both genera are 16). G(24,k), k=2..24:
253,121,77,55,42,33,27,22,19,16,13,11,10,9,8,7,6,5,4,3,2,1,0.

Prior work declared: Kiss 2002 (interval maximal, per problem page);
Aristotle Lean formalisation May 2026, fidelity unaudited. Novelty checks
2026-12-26: no erdosproblemaday submission for #434 located; no
December-2026 Zenodo/DataCite claim located; OEIS description search
located no matching G(n,k) sequence (no b-file/Links to check). Not a
priority proof.

Method: exhaustive enumeration, genus by bitset closure to the Apéry bound;
adversarial second implementation (Apéry/Dijkstra + direct DP) re-enumerates
n≤18 and agrees; negative controls included. Rerun: ./run.sh

Intended repo: https://github.com/davidbp87-droid/erdos-434-extremal-frobenius-genus
Publish consent: yes

Signed: David Balsa <davidbp87@gmail.com>
AI disclosure: produced by Muse (Meta) Spark 1.3, authorised by David
Balsa, who has not personally checked it. Not peer reviewed.
