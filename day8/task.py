from itertools import combinations
import heapq

def get_points():
    out = []
    with open('input.txt') as f:
        for line in f:
            out.append(tuple(map(int, line.split(','))))
    return out

class UF:
    def __init__(self, n):
        self.p = list(range(n))
        self.sz = [1]*n
        self.cnt = n
    def find(self, x):
        if self.p[x] != x:
            self.p[x] = self.find(self.p[x])
        return self.p[x]
    def union(self, x, y):
        xr, yr = self.find(x), self.find(y)
        if xr == yr:
            return False
        self.p[yr] = xr
        self.sz[xr] += self.sz[yr]
        self.cnt -= 1
        return True
    def sizes(self):
        roots = {}
        for i in range(len(self.p)):
            r = self.find(i)
            roots[r] = roots.get(r, 0) + 1
        return list(roots.values())

def d2(a, b):
    return (a[0]-b[0])**2 + (a[1]-b[1])**2 + (a[2]-b[2])**2

pts = get_points()
n = len(pts)

# Part 1: get the k closest pairs, union them, then multiply the sizes of the 3 biggest groups
k = min(1000, n*(n-1)//2)
def pairs():
    for i, j in combinations(range(n), 2):
        yield (d2(pts[i], pts[j]), i, j)
topk = heapq.nsmallest(k, pairs(), key=lambda x: x[0])
uf = UF(n)
for d, i, j in sorted(topk):
    uf.union(i, j)
sizes = sorted(uf.sizes(), reverse=True)
while len(sizes) < 3:
    sizes.append(1)
print('Part 1:', sizes[0]*sizes[1]*sizes[2])

# Part 2: Kruskal's MST, then multiply x-coords of last joined pair
edges = [(d2(pts[i], pts[j]), i, j) for i, j in combinations(range(n), 2)]
edges.sort()
uf2 = UF(n)
last = (0, 0)
for d, i, j in edges:
    if uf2.union(i, j):
        last = (i, j)
        if uf2.cnt == 1:
            break
print('Part 2:', pts[last[0]][0] * pts[last[1]][0])