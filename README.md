> **Support independent research (one-time or monthly):** [Sponsor on GitHub Sponsors](https://github.com/sponsors/staccDOTsol)

# MathOverflow 504792: Non-Hamiltonian Chordal Graph of Toughness Exactly 3/2

This repository proves that the answer to **MathOverflow 504792** (tracked as `google-deepmind/formal-conjectures#12816`) is **Yes**: there exists a finite chordal graph whose toughness is **exactly** `3/2` and which is non-Hamiltonian.

## Main Result

Let $G_0$ be any finite non-Hamiltonian chordal graph with toughness $\tau(G_0) > 3/2$ (guaranteed to exist by Bauer, Broersma, and Veldman, *Not every 2-tough graph is Hamiltonian*, Discrete Appl. Math. **99** (2000), 317-321, who construct $(7/4 - \varepsilon)$-tough non-Hamiltonian chordal graphs for every $\varepsilon > 0$).

By Dirac's theorem, $G_0$ has a simplicial vertex $w$ (so $N_{G_0}(w)$ is a clique). Since $G_0$ is non-complete and $t$-tough with $t > 3/2$, $\deg(w) \ge 2t > 3$, hence $\deg(w) \ge 4$. Pick any two distinct neighbors $u, v \in N_{G_0}(w)$, let $T = \{u, v, w\}$ (a $K_3$), and form $G$ by adding a single new vertex $x$ with neighborhood $N_G(x) = T$.

Then $G$ is:
- finite,
- **chordal** ($x$ is simplicial in $G$),
- **non-Hamiltonian** (shortcutting $x$ along the clique $T$ would yield a Hamiltonian cycle in $G_0$), and
- **toughness exactly $3/2$** (`tau(G) <= 3/2` via $S = T$; `tau(G) >= 3/2` via a 5-case split using integrality `2|S_0| > 3c_0 => 2|S_0| >= 3c_0 + 1 => 2(|S_0|+1) >= 3(c_0+1)`).

## Files

- `PROOF_MO504792.md`: Complete 5-step proof.
- `MO504792_Proof.lean`: Standalone zero-Mathlib Lean 4.37.1 proof of the exact toughness-`3/2` arithmetic/case-split reduction (`-DautoImplicit=false`, 0 errors, 0 warnings, 0 `sorry`, 0 `native_decide`, only standard axioms `[propext, Classical.choice, Quot.sound]`).
- `verify_mo504792.py`: Exhaustive brute-force Python verifier checking chordality and exact rational toughness `3/2` on 5 test families.
- `SHA256SUMS.txt`: Checksums for all files.

## Verification

```bash
lean -DautoImplicit=false MO504792_Proof.lean
python3 verify_mo504792.py
sha256sum -c SHA256SUMS.txt
```

## Scope Note

`MO504792_Proof.lean` verifies the arithmetic/case-split reduction (`attach_simplicial_k3_exact_three_halves`, `case3a_nbr_outside`, etc.), not the graph-theoretic chordal/Hamiltonian/toughness definitions themselves. The existence of a finite non-Hamiltonian chordal graph $G_0$ with $\tau(G_0) > 3/2$ relies on the published theorem of Bauer, Broersma, and Veldman (2000), *Discrete Appl. Math.* **99**, 317-321.

## Author

`@staccoverflow` (https://x.com/staccoverflow)
