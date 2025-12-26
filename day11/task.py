from collections import defaultdict
from functools import lru_cache

def get_graph(fname="input.txt"):
    g = defaultdict(list)
    with open(fname) as f:
        for line in f:
            if ':' not in line:
                continue
            left, right = line.split(':')
            node = left.strip()
            for n in right.strip().split():
                g[node].append(n)
    return g


def count_paths(g, start, end):
    @lru_cache(None)
    def go(u):
        if u == end:
            return 1
        return sum(go(v) for v in g[u])
    return go(start)


def part1(g):
    return count_paths(g, "you", "out")


def part2(g):
    A, B = "dac", "fft"
    START, END = "svr", "out"

    @lru_cache(None)
    def to(u, tgt):
        if u == tgt:
            return 1
        return sum(to(v, tgt) for v in g[u])

    @lru_cache(None)
    def from_(u, tgt):
        if u == tgt:
            return 1
        return sum(from_(v, tgt) for v in g[u])

    # Two possible orders
    order1 = to(START, A) * to(A, B) * from_(B, END)
    order2 = to(START, B) * to(B, A) * from_(A, END)
    return order1 + order2


if __name__ == "__main__":
    g = get_graph()
    print("Part 1:", part1(g))
    print("Part 2:", part2(g))
