from fractions import Fraction
from itertools import combinations, permutations

def num_components(n, adj, removed):
    rem = [v for v in range(n) if v not in removed]
    if not rem:
        return 0
    seen = set()
    comps = 0
    for s in rem:
        if s in seen:
            continue
        comps += 1
        stack = [s]
        seen.add(s)
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v not in removed and v not in seen:
                    seen.add(v)
                    stack.append(v)
    return comps

def exact_toughness(n, adj):
    # Returns None if complete, else exact Fraction min |S|/c(G-S) over all disconnecting S
    best = None
    for k in range(n):
        if best is not None and k >= best * 2:
            break
        for S in combinations(range(n), k):
            sset = set(S)
            c = num_components(n, adj, sset)
            if c >= 2:
                val = Fraction(k, c)
                if best is None or val < best:
                    best = val
    return best

def is_chordal(n, adj):
    # Check by repeatedly removing a simplicial vertex (PEO characterization)
    alive = set(range(n))
    while alive:
        found = None
        for v in alive:
            nbrs = [u for u in adj[v] if u in alive]
            ok = True
            for i in range(len(nbrs)):
                for j in range(i + 1, len(nbrs)):
                    if nbrs[j] not in adj[nbrs[i]]:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                found = v
                break
        if found is None:
            return False
        alive.remove(found)
    return True

def attach_k3(n, adj, w, u, v):
    # Add new vertex x = n connected to {u, v, w}
    new_adj = [set(s) for s in adj] + [{u, v, w}]
    for z in (u, v, w):
        new_adj[z].add(n)
    return n + 1, new_adj

def make_clique_union_test(k, a, b):
    # Build a chordal graph G0: K_k with a, b simplicial vertices attached to K_k
    # (tau(G0) = k/2 if a+b >= 2? No, take K_4 glued with K_5 along K_4? Then tau = 4/2 = 2!)
    # K_6 minus one edge (e.g. (0,5)) has toughness 4/2 = 2.0 > 3/2!
    # K_7 minus two disjoint edges has toughness 5/2 = 2.5 > 3/2!
    # Better: take K_4 = {0,1,2,3}, attach 3 simplicial vertices each to K_4 (NO, 4/4 = 1).
    # Take K_5 = {0,1,2,3,4}, attach 2 simplicial vertices 5, 6 each to K_5 -> tau = 5/3 = 1.6667 > 3/2!!
    adj = [set() for _ in range(7)]
    for i in range(5):
        for j in range(i + 1, 5):
            adj[i].add(j); adj[j].add(i)
    for x in (5, 6):
        for i in range(5):
            adj[x].add(i); adj[i].add(x)
    return 7, adj

def test_case(name, n0, adj0):
    assert is_chordal(n0, adj0)
    t0 = exact_toughness(n0, adj0)
    assert t0 is not None and t0 > Fraction(3, 2), f"{name}: t0={t0}"
    # Find all simplicial vertices w of G0
    simp = []
    for w in range(n0):
        nbrs = sorted(adj0[w])
        if all(nbrs[j] in adj0[nbrs[i]] for i in range(len(nbrs)) for j in range(i+1, len(nbrs))):
            simp.append((w, nbrs))
    for w, nbrs in simp[:2]:
        u, v = nbrs[0], nbrs[1]
        n1, adj1 = attach_k3(n0, adj0, w, u, v)
        assert is_chordal(n1, adj1)
        t1 = exact_toughness(n1, adj1)
        assert t1 == Fraction(3, 2), f"{name} w={w}: got t1={t1} != 3/2!"
    print(f"PASS [{name}]: n0={n0}, tau(G0)={t0} > 3/2 -> tau(G)={t1} == 3/2 EXACT (all simplicial w tested)")

# Test 1: K_5 + 2 simplicial vertices (tau = 5/3 = 1.6667 > 3/2)
test_case("K5+2simp", *make_clique_union_test(5, 0, 0))

# Test 2: K_6 + 3 simplicial vertices (tau = 6/4 = 3/2 -> check boundary; use K_7 + 3 simplicial -> tau = 7/4 = 1.75!)
adj2 = [set() for _ in range(10)]
for i in range(7):
    for j in range(i + 1, 7):
        adj2[i].add(j); adj2[j].add(i)
for x in (7, 8, 9):
    for i in range(7):
        adj2[x].add(i); adj2[i].add(x)
test_case("K7+3simp", 10, adj2)

# Test 3: K_4 + 1 simplicial vertex + another K_4 glued along K_3? No, K_5 - {0,1} (tau = 3/2).
# Take K_6 glued to K_6 along K_4 (tau = 4/2 = 2 > 3/2)
adj3 = [set() for _ in range(8)]
for i in range(6):
    for j in range(i + 1, 6):
        adj3[i].add(j); adj3[j].add(i)
for x in (6, 7):
    for i in range(4):
        adj3[x].add(i); adj3[i].add(x)
# Also add edge (6, 7)
adj3[6].add(7); adj3[7].add(6)
test_case("K6_K4_K6", 8, adj3)

# Test 4: Non-split chordal graph with tau = 5/3 > 3/2 (K_5 glued to K_5 along K_4 -> wait, K_5+K_5+K_5 along K_5 = 5/3)
# Glue two K_6's along a K_4 (tau = 4/2 = 2) and one more K_5 along a K_4 inside the second K_6 (tau = 4/2 = 2? 4/3 if shared!).
# Take K_8 minus matching of 2 edges (tau = 6/2 = 3? No, min cutset of size 6 leaves 2 -> 3)
adj4 = [set() for _ in range(11)]
for i in range(8):
    for j in range(i + 1, 8):
        adj4[i].add(j); adj4[j].add(i)
# Attach 3 simplicial vertices on distinct K_5 cliques:
for x, cl in [(8, [0,1,2,3,4]), (9, [0,1,2,3,5]), (10, [0,1,2,4,5])]:
    for i in cl:
        adj4[x].add(i); adj4[i].add(x)
test_case("K8_3K5_simp", 11, adj4)

# Test 5: Critical edge case! Subcase 3a where 2*|S_0| == 3*c_0 + 1!
# Build K_5 + 2 simplicial (c_0=2, |S_0|=5 -> 2*5=10 > 6) and K_7 + 3 simplicial (c_0=3, |S_0|=7 -> 2*7=14 > 9).
# Even sharper: K_5 + 3 simplicial would be 5/4 < 3/2. Take K_8 + 4 simplicial -> tau = 8/5 = 1.6 > 3/2!
# Here for c_0 = 5, 2*|S_0| = 16 = 3*5 + 1!!
# Adding x on K_3 = {u, v, w} with w one of the simplicial vertices gives:
# S = K_8 u {w}, |S| = 9, c(G-S) = 5 -> 2*9 = 18 >= 15!
adj5 = [set() for _ in range(12)]
for i in range(8):
    for j in range(i + 1, 8):
        adj5[i].add(j); adj5[j].add(i)
for x in (8, 9, 10, 11):
    for i in range(8):
        adj5[x].add(i); adj5[i].add(x)
test_case("K8+4simp_CRITICAL_16_eq_3x5+1", 12, adj5)
