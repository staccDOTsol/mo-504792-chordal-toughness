# Affirmative Resolution of MathOverflow 504792 (`formal-conjectures#12816`)

**Question (`MO/504792`, `FC#12816`).**
Does there exist a finite chordal graph whose toughness is **exactly** $3/2$ and which is non-Hamiltonian?

**Answer: Yes.**

## Theorem

Let $G_0$ be any finite, non-complete, non-Hamiltonian chordal graph with toughness $\tau(G_0) > 3/2$. For existence, apply [Theorem 6 of Bauer, Broersma and Veldman, *Not every 2-tough graph is Hamiltonian*, Discrete Appl. Math. **99** (2000), 317–321](https://ris.utwente.nl/ws/files/6708998/Bauer00not.pdf#page=5) with $\varepsilon=1/8$. The resulting chordal graph has toughness at least $7/4-1/8=13/8>3/2$. It has no Hamilton path, so it is non-complete and has no Hamilton cycle.

Pick any simplicial vertex $w \in V(G_0)$ and any two distinct neighbors $u, v \in N_{G_0}(w)$. Let $T = \{u, v, w\}$, and form $G$ from $G_0$ by adding one new vertex $x$ with neighborhood $N_G(x) = T$.

Then $G$ is a finite **chordal**, **non-Hamiltonian** graph with toughness **exactly** $\tau(G) = 3/2$.

## Proof

1. **Existence of $w, u, v$ and $T$ being a $K_3$.**
   By Dirac's theorem, $G_0$ has a simplicial vertex $w$, meaning $N_{G_0}(w)$ is a clique. If $w$ were universal this would make $G_0$ complete. Thus deleting $N_{G_0}(w)$ leaves $w$ isolated and at least one other vertex. Fix $t>3/2$ for which $G_0$ is $t$-tough. Then $|N_{G_0}(w)| \ge 2t > 3$, so $w$ has at least four neighbors and $G_0$ has at least six vertices. Any two distinct neighbors $u,v$ are adjacent, making $T = \{u,v,w\}$ a clique of size three.

2. **$G$ is chordal.**
   Cycles avoiding $x$ lie in the chordal graph $G_0$. In any cycle of length at least four through $x$, its two neighbors on the cycle lie in $T$. The edge between them is a chord.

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

The existence argument uses the published theorem above. [The Lean file](MO504792_Proof.lean) proves the arithmetic consequences of the supplied case hypotheses. Steps 1–5 provide the graph-theoretic reasoning, including why every disconnecting cut satisfies one of those hypotheses.

The [finite checks](README.md#what-the-checks-establish) exercise only chordality and toughness. In particular, the six-vertex cut of `K8_3K5_simp` has $2|S|=12=3c$. This excludes that input from the strict premise used in Step 5. It leaves the conditional argument unchanged.
