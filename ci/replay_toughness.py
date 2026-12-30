"""Cross-check the five starting graphs using survivor masks and component merging."""

from fractions import Fraction
from runpy import run_path


def partition(adj, survivors):
    # Inserting v joins exactly the existing components that meet N(v).
    parts = []
    for v, neighbors in enumerate(adj):
        if v in survivors:
            group = {v}
            for part in parts.copy():
                if not neighbors.isdisjoint(part):
                    group.update(part)
                    parts.remove(part)
            parts.append(group)
    return sorted(tuple(sorted(part)) for part in parts)


def replay(name, adj, checker):
    n = len(adj)
    vertices = set(range(n))
    best = None
    checked = 0
    for mask in range(1, 1 << n):
        survivors = {v for v in vertices if mask & (1 << v)}
        removed = vertices - survivors
        parts = partition(adj, survivors)
        if len(parts) != checker["num_components"](n, adj, removed):
            raise SystemExit(f"{name}: component count mismatch after deleting {removed}")
        checked += 1
        if len(parts) >= 2:
            candidate = (Fraction(len(removed), len(parts)), sorted(removed), parts)
            if best is None or candidate < best:
                best = candidate
    if best is None or best[0] != checker["exact_toughness"](n, adj):
        raise SystemExit(f"{name}: minimum mismatch, replay found {best}")
    ratio, cut, parts = best
    left = "/".join(",".join(map(str, part)) for part in parts)
    print(f"REPLAY {name} sets={checked} min={ratio} removed={','.join(map(str, cut))} left={left}")


if __name__ == "__main__":
    companion = run_path("verify_mo504792.py")
    for graph, adjacency in companion["graphs"]().items():
        replay(graph, adjacency, companion)
