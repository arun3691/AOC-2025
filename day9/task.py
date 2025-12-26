

def get_points(fname="input.txt"):
    out = []
    with open(fname) as f:
        for line in f:
            s = line.strip()
            if s:
                out.append(tuple(map(int, s.split(","))))
    return out

def rect_corners(a, b):
    x1, y1 = a
    x2, y2 = b
    return min(x1, x2), max(x1, x2), min(y1, y2), max(y1, y2)

def poly_edges(pts):
    n = len(pts)
    out = []
    for i in range(n):
        a, b = pts[i], pts[(i+1)%n]
        if a[0] != b[0] and a[1] != b[1]:
            raise Exception("edges must be axis-aligned")
        out.append((a, b))
    return out

def edge_crosses_rect(edge, xmin, xmax, ymin, ymax):
    (x1, y1), (x2, y2) = edge
    if x1 == x2:
        x = x1
        ylo, yhi = min(y1, y2), max(y1, y2)
        if xmin < x < xmax:
            if yhi > ymin and ylo < ymax:
                return min(yhi, ymax) > max(ylo, ymin)
        return False
    else:
        y = y1
        xlo, xhi = min(x1, x2), max(x1, x2)
        if ymin < y < ymax:
            if xhi > xmin and xlo < xmax:
                return min(xhi, xmax) > max(xlo, xmin)
        return False

def point_in_poly(px, py, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i+1)%n]
        if ((y1 > py) != (y2 > py)):
            xinters = x1 + (py - y1) * (x2 - x1) / (y2 - y1)
            if xinters > px:
                inside = not inside
    return inside

def point_on_edge(px, py, edges):
    for (x1, y1), (x2, y2) in edges:
        if x1 == x2:
            if px == x1 and min(y1, y2) <= py <= max(y1, y2):
                return True
        else:
            if py == y1 and min(x1, x2) <= px <= max(x1, x2):
                return True
    return False

def part1(points):
    best = 0
    n = len(points)
    for i in range(n):
        x1, y1 = points[i]
        for j in range(i+1, n):
            x2, y2 = points[j]
            if x1 == x2 or y1 == y2:
                continue
            area = (abs(x2-x1)+1) * (abs(y2-y1)+1)
            if area > best:
                best = area
    return best

def part2(points):
    edges = poly_edges(points)
    best = 0
    n = len(points)
    for i in range(n):
        for j in range(i+1, n):
            x1, y1 = points[i]
            x2, y2 = points[j]
            if x1 == x2 or y1 == y2:
                continue
            xmin, xmax, ymin, ymax = rect_corners(points[i], points[j])
            area = (xmax - xmin + 1) * (ymax - ymin + 1)
            if area <= best:
                continue
            if any(edge_crosses_rect(e, xmin, xmax, ymin, ymax) for e in edges):
                continue
            px = xmin + (xmax - xmin)//2
            py = ymin + (ymax - ymin)//2
            if point_on_edge(px, py, edges) or point_in_poly(px, py, points):
                best = area
    return best

if __name__ == "__main__":
    pts = get_points()
    if not pts:
        print("No points found in input.txt")
        exit(1)
    print("Part 1:", part1(pts))
    print("Part 2:", part2(pts))