> **Support independent research (one-time or monthly):** [Sponsor on GitHub Sponsors](https://github.com/sponsors/staccDOTsol)

# MathOverflow 504792 · A non-Hamiltonian chordal graph of toughness exactly 3/2

**Yes.** The [written proof](PROOF_MO504792.md) uses [Theorem 6 of Bauer, Broersma and Veldman (2000)](https://ris.utwente.nl/ws/files/6708998/Bauer00not.pdf#page=5). Taking $\varepsilon=1/8$ gives a finite chordal graph $G_0$ with no Hamilton path and toughness at least $13/8 > 3/2$.

Choose a simplicial vertex $w$ and two distinct neighbors $u,v$. Add one vertex $x$ adjacent exactly to the triangle $T=\{u,v,w\}$. This preserves chordality. A Hamilton cycle through $x$ would shortcut to one in $G_0$. Deleting $T$ leaves two components, giving the upper bound $3/2$. The cut analysis in Step 5 gives the matching lower bound.

## What the checks establish

[Lean](MO504792_Proof.lean) verifies the integer inequalities. In particular, `MO504792.attach_simplicial_k3_exact_three_halves` proves $3c \le 2s$ for natural numbers $s,c$ given $2 \le c$ and `CutCase s c`. The written proof supplies the graph-to-case argument, the equality cut and the non-Hamiltonicity argument.

[Python](verify_mo504792.py) checks chordality and exact rational toughness on five fixed inputs. **Four pass the strict toughness hypothesis.** For each of those four it tests every simplicial $w$ and every unordered pair of distinct neighbors. All 235 choices give a chordal graph with toughness exactly $3/2$. The examples do not test non-Hamiltonicity.

| Starting graph | Proper removal sets | Minimum cut ratio | Strictly above 3/2 | Attachment choices |
|---|---:|---:|:---:|---:|
| `K5+2simp` | 127 | 5/2 | Yes | 20 |
| `K7+3simp` | 1,023 | 7/3 | Yes | 63 |
| `K6_K4_K6` | 255 | 4/2 = 2 | Yes | 40 |
| `K8_3K5_simp` | 2,047 | 6/4 = 3/2 | **No** | 0 |
| `K8+4simp` | 4,095 | 8/4 = 2 | Yes | 112 |

The fourth input must print `REJECT`. Removing `{0,1,2,3,4,5}` leaves `{6,7}`, `{8}`, `{9}` and `{10}`. Equality fails the strict starting hypothesis. The previous `5/2` came from stopping too early. On the fifth input, deleting the central eight vertices leaves four isolated vertices.

## Run the gate

From the clean repository root with Python 3 and the pinned Lean 4.37.1 installed, run

```sh
python3 -I -B ci/verify.py
```

The [workflow](.github/workflows/lean-and-companion-ci.yml) runs this same command. The gate checks `SHA256SUMS.txt` before and after execution, builds in a temporary directory with warnings fatal and automatic implicit variables disabled, checks the [reviewed signatures](ci/Statements.lean) and compares each compiled theorem's exact axiom set with [the contract](ci/contract.json). Twenty declarations use exactly `propext`, `Classical.choice` and `Quot.sound`. `upper_bound_exact_three_halves` uses none.

The contract also requires successful exits, empty stderr and complete matching output from both Python checks. The [independent replay](ci/replay_toughness.py) compares component counts for all 7,547 proper starting removal sets and reports the minimizing cuts. The main checker enumerates another 1,071,893 proper removal sets across the attachments. See the [local verification report](P0_FIX_RESULT.md).

## Author

[@staccoverflow](https://x.com/staccoverflow)
