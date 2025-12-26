
# Read the input and split into two parts: ranges and ids
with open('input.txt') as f:
    lines = [line.strip() for line in f]

split_at = lines.index('')
range_bits = lines[:split_at]
id_bits = lines[split_at+1:]

# Grab all the ranges
all_ranges = []
for r in range_bits:
    a, b = map(int, r.split('-'))
    all_ranges.append((a, b))

# Grab all the ids
all_ids = [int(x) for x in id_bits]

# Part 1: count how many ids are in any range
in_count = 0
for x in all_ids:
    for a, b in all_ranges:
        if a <= x <= b:
            in_count += 1
            break
print('Part 1:', in_count)

# Part 2: merge ranges and count total unique ids
all_ranges.sort()
merged = []
for a, b in all_ranges:
    if not merged or merged[-1][1] < a - 1:
        merged.append([a, b])
    else:
        merged[-1][1] = max(merged[-1][1], b)
total = sum(b - a + 1 for a, b in merged)
print('Part 2:', total)