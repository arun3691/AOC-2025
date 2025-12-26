
import re

def get_shapes_and_regions(fname="input.txt"):
    with open(fname) as f:
        lines = [line.rstrip() for line in f]
    shapes = []
    i = 0
    while i < len(lines):
        if re.match(r'\d+:', lines[i]):
            shape = []
            i += 1
            while i < len(lines) and lines[i] and not re.match(r'\d+:', lines[i]) and not re.match(r'\d+x\d+:', lines[i]):
                shape.append(lines[i])
                i += 1
            shapes.append(shape)
        else:
            i += 1
    regions = []
    for line in lines:
        m = re.match(r'(\d+)x(\d+): (.*)', line)
        if m:
            w, h = int(m.group(1)), int(m.group(2))
            counts = list(map(int, m.group(3).split()))
            regions.append((w, h, counts))
    return shapes, regions


def rotate(shape):
    return [''.join(row[i] for row in reversed(shape)) for i in range(len(shape[0]))]


def flip(shape):
    return [row[::-1] for row in shape]


def all_orientations(shape):
    seen = set()
    out = []
    s = shape
    for _ in range(4):
        for f in [s, flip(s)]:
            t = tuple(f)
            if t not in seen:
                seen.add(t)
                out.append([row for row in f])
        s = rotate(s)
    return out


def can_pack(w, h, shapes, counts):
    grid = [[0]*w for _ in range(h)]
    shape_orients = [all_orientations(s) for s in shapes]
    def go(idx):
        if idx == len(counts):
            return True
        if counts[idx] == 0:
            return go(idx+1)
        for orient in shape_orients[idx]:
            sh = orient
            sh_h, sh_w = len(sh), len(sh[0])
            for y in range(h - sh_h + 1):
                for x in range(w - sh_w + 1):
                    ok = True
                    for dy in range(sh_h):
                        for dx in range(sh_w):
                            if sh[dy][dx] == '#' and grid[y+dy][x+dx]:
                                ok = False
                    if not ok:
                        continue
                    for dy in range(sh_h):
                        for dx in range(sh_w):
                            if sh[dy][dx] == '#':
                                grid[y+dy][x+dx] = 1
                    counts[idx] -= 1
                    if go(idx):
                        return True
                    for dy in range(sh_h):
                        for dx in range(sh_w):
                            if sh[dy][dx] == '#':
                                grid[y+dy][x+dx] = 0
                    counts[idx] += 1
        return False
    return go(0)


def part1():
    shapes, regions = get_shapes_and_regions()
    sizes = [sum(row.count('#') for row in s) for s in shapes]
    count = 0
    for w, h, counts in regions:
        total = sum(n * sizes[i] for i, n in enumerate(counts))
        grid = w * h
        if total * 1.3 < grid:
            count += 1
        elif total > grid:
            continue
        else:
            if can_pack(w, h, shapes, counts[:]):
                count += 1
    return count

if __name__ == "__main__":
    print("Part 1:", part1())
