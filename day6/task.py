

def get_lines(fname="input.txt"):
    with open(fname) as f:
        return [line.rstrip("\n") for line in f]

def eval_row_slice(lines, left, right, op_row):
    vals = []
    for r in range(op_row):
        s = lines[r][left:right+1].strip()
        if s:
            vals.append(int(s))
    if not vals:
        return 0
    if '+' in lines[op_row][left:right+1]:
        return sum(vals)
    else:
        out = 1
        for v in vals:
            out *= v
        return out

def total_normal(lines):
    if not lines:
        return 0
    width = max(len(x) for x in lines)
    lines = [x.ljust(width) for x in lines]
    rows = len(lines)
    op_row = rows - 1
    sep = [all(lines[r][c] == ' ' for r in range(rows)) for c in range(width)]
    total = 0
    c = 0
    while c < width:
        if sep[c]:
            c += 1
            continue
        start = c
        while c < width and not sep[c]:
            c += 1
        end = c - 1
        total += eval_row_slice(lines, start, end, op_row)
    return total

def eval_col_slice(lines, left, right, op_row):
    vals = []
    for c in range(right, left-1, -1):
        digits = [lines[r][c] for r in range(op_row)]
        s = ''.join(digits).strip()
        if not s:
            continue
        vals.append(int(s))
    op = '+' if '+' in lines[op_row][left:right+1] else '*'
    if not vals:
        return 0
    if op == '+':
        return sum(vals)
    else:
        out = 1
        for v in vals:
            out *= v
        return out

def total_ceph(lines):
    if not lines:
        return 0
    width = max(len(x) for x in lines)
    lines = [x.ljust(width) for x in lines]
    rows = len(lines)
    op_row = rows - 1
    sep = [all(lines[r][c] == ' ' for r in range(rows)) for c in range(width)]
    total = 0
    c = 0
    while c < width:
        if sep[c]:
            c += 1
            continue
        start = c
        while c < width and not sep[c]:
            c += 1
        end = c - 1
        total += eval_col_slice(lines, start, end, op_row)
    return total

if __name__ == "__main__":
    lines = get_lines()
    print("Part 1:", total_normal(lines))
    print("Part 2:", total_ceph(lines))