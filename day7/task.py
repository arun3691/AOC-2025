

def get_grid(fname="input.txt"):
    with open(fname, encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f]

def run_beams(grid):
    rows = len(grid)
    cols = len(grid[0]) if rows else 0

    # Find the S
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 'S':
                start_r, start_c = r, c
                break
        else:
            continue
        break

    # Part 1: just track which columns are active
    active = [False] * cols
    active[start_c] = True
    splits = 0
    for r in range(start_r + 1, rows):
        nxt = [False] * cols
        for c in range(cols):
            if not active[c]:
                continue
            if grid[r][c] == '^':
                if c > 0:
                    nxt[c-1] = True
                if c < cols-1:
                    nxt[c+1] = True
                splits += 1
            else:
                nxt[c] = True
        active = nxt

    # Part 2: count how many ways each column can be reached
    counts = [0] * cols
    counts[start_c] = 1
    for r in range(start_r + 1, rows):
        nxt = [0] * cols
        for c in range(cols):
            cnt = counts[c]
            if cnt == 0:
                continue
            if grid[r][c] == '^':
                if c > 0:
                    nxt[c-1] += cnt
                if c < cols-1:
                    nxt[c+1] += cnt
            else:
                nxt[c] += cnt
        counts = nxt

    return splits, sum(counts)

if __name__ == "__main__":
    grid = get_grid()
    p1, p2 = run_beams(grid)
    print("Part 1:", p1)
    print("Part 2:", p2)