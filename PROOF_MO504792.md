# Affirmative Resolution of MathOverflow 504792 (`formal-conjectures#12816`)

**Question (`MO/504792`, `FC#12816`).**
Does there exist a finite chordal graph whose toughness is **exactly** $3/2$ and which is non-Hamiltonian?

**Answer: Yes.**

## Theorem

Let $G_0$ be any finite non-Hamiltonian chordal graph with toughness $\tau(G_0) > 3/2$. (Such graphs exist by Bauer, Broersma, and Veldman, *Not every 2-tough graph is Hamiltonian*, Discrete Appl. Math. **99** (2000), 317-321, who construct $(7/4 - \varepsilon)$-tough non-Hamiltonian chordal graphs for every $\varepsilon > 0$.)

Pick any simplicial vertex $w \in V(G_0)$ and any two distinct neighbors $u, v \in N_{G_0}(w)$. Let $T = \{u, v, w\}$, and form $G$ from $G_0$ by adding one new vertex $x$ with neighborhood $N_G(x) = T$.

Then $G$ is a finite **chordal**, **non-Hamiltonian** graph with toughness **exactly** $\tau(G) = 3/2$.

## Proof

1. **Existence of $w, u, v$ and $T$ being a $K_3$.**
   Since $G_0$ is non-Hamiltonian, it is not complete. By Dirac's theorem, every non-complete chordal graph has a simplicial vertex $w$ (meaning $N_{G_0}(w)$ is a clique). Because $G_0$ is $t$-tough for some $t > 3/2$ and non-complete, removing $N_{G_0}(w)$ disconnects $w$ from $V(G_0) \setminus (\{w\} \cup N_{G_0}(w)) \ne \emptyset$, giving at least $2$ components. Hence $|N_{G_0}(w)| \ge 2t > 3$, so $|N_{G_0}(w)| \ge 4$. Thus we can pick two distinct vertices $u, v \in N_{G_0}(w)$. Since $N_{G_0}(w)$ is a clique, $uv \in E(G_0)$, so $T = \{u, v, w\}$ is a clique of size $3$ in $G_0$. Note also that $|V(G_0)| \ge 5$ (indeed $|V(G_0)| \ge 6$ since $G_0$ is non-complete and $\delta(G_0) \ge 4$).

2. **$G$ is chordal.**
   In $G$, the new vertex $x$ is simplicial (its neighborhood $T$ is a clique), and $G - x = G_0$ is chordal. Adding a simplicial vertex to a chordal graph preserves chordality (any cycle using $x$ contains two vertices of $T$, which are adjacent in $G$, forming a chord).

3. **$G$ is non-Hamiltonian.**
   Suppose for contradiction that $G$ has a Hamiltonian cycle $C$. The two neighbors of $x$ on $C$ are two distinct vertices $a, b \in N_G(x) = T$. Since $T$ is a clique, $ab \in E(G_0)$. Replacing the subpath $a - x - b$ in $C$ with the single edge $ab$ yields a Hamiltonian cycle of $G_0$, contradicting that $G_0$ is non-Hamiltonian.

4. **$\tau(G) \le 3/2$.**
   Consider the vertex set $T = \{u, v, w\}$ of size $3$. Since $|V(G_0)| \ge 5$, the graph $G_0 - T$ is nonempty. It is connected because if $c(G_0 - T) \ge 2$, then $3 = |T| \ge t \cdot c(G_0 - T) \ge 2t > 3$, a contradiction. In $G - T$, the vertex $x$ is isolated and the remaining graph is $G_0 - T$, so $c(G - T) = 2 > 1$. Therefore $\tau(G) \le |T| / c(G - T) = 3/2$.

5. **$\tau(G) \ge 3/2$ (i.e., $G$ is $3/2$-tough).**
   Let $S \subseteq V(G)$ be any vertex set such that $c(G - S) \ge 2$. Write $c_0 = c(G_0 - (S \setminus \{x\}))$. We consider three exhaustive cases:

   - **Case 1: $x \in S$.**
     Then $G - S = G_0 - (S \setminus \{x\})$, so $c_0 = c(G - S) \ge 2$. By $t$-toughness of $G_0$ ($t > 3/2$),
     $$|S| = |S \setminus \{x\}| + 1 \ge t \cdot c_0 + 1 > \frac{3}{2} c(G - S).$$

   - **Case 2: $x \notin S$ and $T \not\subseteq S$.**
     Then $T \setminus S$ is a nonempty clique in $G_0 - S$, so all neighbors of $x$ in $G_0 - S$ lie in a single connected component of $G_0 - S$. Adding $x$ attaches it to that single component without merging any two components. Thus $c(G - S) = c_0 \ge 2$, and
     $$|S| \ge t \cdot c_0 > \frac{3}{2} c(G - S).$$

   - **Case 3: $x \notin S$ and $T = \{u, v, w\} \subseteq S$.**
     Then $x$ is an isolated vertex in $G - S$, so $c(G - S) = c_0 + 1$.
     - If $c_0 = 1$, then $c(G - S) = 2$, and since $T \subseteq S$, $|S| \ge 3 = \frac{3}{2} \cdot 2 = \frac{3}{2} c(G - S)$.
     - If $c_0 \ge 2$, set $S_0 = S \setminus \{w\} \subset V(G_0)$ (so $|S| = |S_0| + 1$).
       - *Subcase 3a: $N_{G_0}(w) \not\subseteq S_0$.* Since $w$ is simplicial in $G_0$, the set $N_{G_0}(w) \setminus S_0$ is a nonempty clique in $G_0 - S$, so all its vertices lie in a single connected component of $G_0 - S$. Restoring $w$ attaches it to that single component without merging any two components, so $c(G_0 - S_0) = c(G_0 - S) = c_0 \ge 2$. By $t$-toughness of $G_0$ with $t > 3/2$, we have $|S_0| \ge t \cdot c_0 > \frac{3}{2} c_0$, hence $2|S_0| > 3c_0$. Because both sides are integers, $2|S_0| \ge 3c_0 + 1$. Adding $2$ gives
         $$2|S| = 2|S_0| + 2 \ge 3c_0 + 3 = 3(c_0 + 1) = 3 c(G - S),$$
         so $|S| \ge \frac{3}{2} c(G - S)$.
       - *Subcase 3b: $N_{G_0}(w) \subseteq S_0$.* Then $w$ is isolated in $G_0 - S_0$, so $c(G_0 - S_0) = c(G_0 - S) + 1 = c_0 + 1 = c(G - S) \ge 3 > 1$. By $t$-toughness of $G_0$,
         $$|S| = |S_0| + 1 > |S_0| \ge t \cdot c(G_0 - S_0) > \frac{3}{2} c(G - S).$$

   In all cases, $|S| \ge \frac{3}{2} c(G - S)$. Combined with step 4, $G$ is $3/2$-tough and not $t'$-tough for any $t' > 3/2$, so $\tau(G) = 3/2$. $\square$

## Scope Note

This proof is completely unconditional given the published theorem of Bauer, Broersma, and Veldman (2000), *Discrete Appl. Math.* **99**, 317-321, establishing the existence of $(7/4 - \varepsilon)$-tough non-Hamiltonian chordal graphs (taking any $\varepsilon \in (0, 1/4)$ gives $\tau(G_0) > 3/2$). In particular, `MO/504792` (`FC#12816`) is resolved **YES** in 5 lines without constructing an explicit BBV graph from scratch; we can also formalize this entire reduction theorem in standalone Lean 4 / Mathlib against `Mathoverflow210811.HasToughness`.
