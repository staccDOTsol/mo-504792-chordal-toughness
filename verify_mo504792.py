"""Exhaustive finite checks of the chordality and toughness reduction."""

import sys
from fractions import Fraction
from itertools import combinations

TARGET = Fraction(3, 2)


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def num_components(n, adj, removed):
    seen = set(removed)
    count = 0
    for start in range(n):
        if start in seen:
            continue
        count += 1
        seen.add(start)
        stack = [start]
        while stack:
            for v in adj[stack.pop()]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
    return count


def exact_toughness(n, adj):
    """Minimum |S|/c over disconnecting S, or None for a complete graph."""
    best = None
    checked = 0
    # For c >= 2, k/2 is an upper bound on k/c. Never prune larger cuts by it.
    for k in range(n):
        for removed in combinations(range(n), k):
            c = num_components(n, adj, removed)
            checked += 1
            if c >= 2:
                ratio = Fraction(k, c)
                if best is None or ratio < best:
                    best = ratio
    require(checked == 2**n - 1, f"incomplete enumeration for n={n}: {checked} sets")
    return best


def is_clique(adj, vertices):
    return all(v in adj[u] for u, v in combinations(vertices, 2))


def is_chordal(n, adj):
    # A perfect elimination ordering exists exactly for chordal graphs.
    alive = set(range(n))
    while alive:
        for w in alive:
            if is_clique(adj, adj[w] & alive):
                alive.remove(w)
                break
        else:
            return False
    return True


def attach_k3(n, adj, w, u, v):
    new_adj = [s.copy() for s in adj] + [{u, v, w}]
    for z in (u, v, w):
        new_adj[z].add(n)
    return n + 1, new_adj


def clique_union(n, *cliques):
    adj = [set() for _ in range(n)]
    for clique in cliques:
        for u, v in combinations(clique, 2):
            adj[u].add(v)
            adj[v].add(u)
    return adj


def split_graph(k, m):
    # K_k joined to m mutually nonadjacent vertices.
    return clique_union(k + m, *[(*range(k), x) for x in range(k, k + m)])


def graphs():
    return {
        "K5+2simp": split_graph(5, 2),
        "K7+3simp": split_graph(7, 3),
        "K6_K4_K6": clique_union(8, range(6), (0, 1, 2, 3, 6, 7)),
        "K8_3K5_simp": clique_union(11, range(8), (0, 1, 2, 3, 4, 8),
                                   (0, 1, 2, 3, 5, 9), (0, 1, 2, 4, 5, 10)),
        "K8+4simp": split_graph(8, 4),
    }


# Audited minimizing cut {0, ..., k-1}, its component count, and eligible
# (w, unordered pair) count. Zero marks the required strict-hypothesis rejection.
EXPECTED = {
    "K5+2simp": (5, 2, 20),
    "K7+3simp": (7, 3, 63),
    "K6_K4_K6": (4, 2, 40),
    "K8_3K5_simp": (6, 4, 0),
    "K8+4simp": (8, 4, 112),
}


def test_case(name, adj):
    n = len(adj)
    require(is_chordal(n, adj), f"{name}: starting graph is not chordal")
    k, components, expected_choices = EXPECTED[name]
    c = num_components(n, adj, range(k))
    t0 = exact_toughness(n, adj)
    require(c == components and t0 == Fraction(k, c),
            f"{name}: cut size {k}, components={c}, minimum={t0}")
    summary = f"{name} sets={2**n - 1} cut={k}/{c} tau0={t0}"

    if t0 <= TARGET:
        require(expected_choices == 0 and t0 == TARGET, f"{name}: unexpected rejection")
        print(f"REJECT {summary} strict=false choices=0")
        return 0
    require(expected_choices > 0, f"{name}: incorrectly accepted as strictly above {TARGET}")

    simplicial = [w for w in range(n) if is_clique(adj, adj[w])]
    choices = 0
    for w in simplicial:
        require(len(adj[w]) >= 4, f"{name}: degree below 4 at w={w}")
        for u, v in combinations(sorted(adj[w]), 2):
            n1, adj1 = attach_k3(n, adj, w, u, v)
            label = f"{name} w={w} pair=({u},{v})"
            require(is_chordal(n1, adj1), f"{label}: lost chordality")
            require(num_components(n1, adj1, {w, u, v}) == 2, f"{label}: bad triangle cut")
            t1 = exact_toughness(n1, adj1)
            require(t1 == TARGET, f"{label}: tau={t1}, expected {TARGET}")
            choices += 1
    require(choices == expected_choices, f"{name}: checked {choices} of {expected_choices}")
    print(f"PASS {summary} strict=true w={len(simplicial)} choices={choices} tau={t1}")
    return choices


def main():
    require(len(sys.argv) == 1, "usage: python3 -I -B verify_mo504792.py")
    inputs = graphs()
    require(inputs.keys() == EXPECTED.keys(), "starting graph inventory changed")
    counts = [test_case(name, adj) for name, adj in inputs.items()]
    require(counts.count(0) == 1 and sum(counts) == 235, "incomplete regression suite")
    print(f"PASS graphs={len(counts)} strict={len(counts) - counts.count(0)} "
          f"rejected={counts.count(0)} choices={sum(counts)}")


if __name__ == "__main__":
    main()
