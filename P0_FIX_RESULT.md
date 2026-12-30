# MO 504792 P0 backfill

**Local PASS · 2026-12-30 · macOS arm64 · Lean 4.37.1 · Python 3.14.8**

The fourth graph **fails** the strict starting hypothesis. Removing `{0,1,2,3,4,5}` from `K8_3K5_simp` leaves `{6,7}`, `{8}`, `{9}` and `{10}`. Its minimum ratio is **6/4 = 3/2**. The suite requires this rejection and runs zero attachments on that graph.

## Reproduction and fix

I reproduced the old `5/2` result at base revision `7ee549fb2e500234d13112d0f9b370ddc9b03ffb`. The audit's `evidence/replay_toughness.py` accepted the original source SHA-256 `d141ab3191a06f1f15727d5e9371eff5e1c7f4755c5ebe635f957121a75fa446` and returned `3/2`. All five adjacency lists in the corrected companion match the audited inputs.

For a cut of size $k$ with $c \ge 2$ components, $k/c \le k/2$. The old stopping condition treated that upper bound as a lower bound. The checker now enumerates all $2^n-1$ proper removal sets, including the empty set, and checks the count. It minimizes exact fractions over sets leaving at least two components.

| Graph | Starting sets | Minimum | Eligible simplicial vertices | Attachment choices | Attached sets |
|---|---:|---:|---:|---:|---:|
| `K5+2simp` | 127 | 5/2 | 2 | 20 | 5,100 |
| `K7+3simp` | 1,023 | 7/3 | 3 | 63 | 128,961 |
| `K6_K4_K6` | 255 | 4/2 | 4 | 40 | 20,440 |
| `K8_3K5_simp` | 2,047 | 6/4 | 0 | 0 | 0 |
| `K8+4simp` | 4,095 | 8/4 | 4 | 112 | 917,392 |
| **Total** | **7,547** | | **13** | **235** | **1,071,893** |

Each choice consists of a simplicial vertex and an unordered pair of its distinct neighbors. Different choices can yield the same triangle. Every checked attachment was chordal, left two components after removing its triangle, and had minimum ratio $3/2$. The fifth starting graph has four isolated vertices after deleting the central eight, so the old claim of five components and a critical equality was incorrect.

## Verification

`python3 -I -B ci/verify.py` exited **0**. Both companion commands matched the full output contract with empty stderr. The [replay](ci/replay_toughness.py) independently merges components on survivor masks and agrees with the main search on every starting removal set. The key output lines were

```text
REJECT K8_3K5_simp sets=2047 cut=6/4 tau0=3/2 strict=false choices=0
PASS graphs=5 strict=4 rejected=1 choices=235
REPLAY K8_3K5_simp sets=2047 min=3/2 removed=0,1,2,3,4,5 left=6,7/8/9/10
```

- The template workflow and toolchain pin are unchanged. The verifier adds a source check. Both Lean files have zero occurrences of `sorry`, `sorryAx`, `admit` or `native_decide`.
- The [contract](ci/contract.json) matches all 21 compiled theorem declarations, including 13 generated helpers. Twenty depend on exactly `propext`, `Classical.choice` and `Quot.sound`. `MO504792.upper_bound_exact_three_halves` has the empty set. [Statement checks](ci/Statements.lean) cover all eight named theorems and six case constructors.
- Separate local regression checks restored the prune, weakened the strict comparison, restricted neighbor pairs, restricted simplicial vertices and omitted cases. Each change caused a nonzero exit even under Python optimization.
- [SHA256SUMS.txt](SHA256SUMS.txt) covers every repository file except itself and Git metadata. The gate verifies the manifest before and after execution.

Only comments changed in the original Lean module. Given $2 \le c$ and `CutCase s c`, the main theorem proves $3c \le 2s$. The [written proof](PROOF_MO504792.md) supplies the graph argument. These examples do not establish non-Hamiltonicity. No external push or hosted CI run was performed.
