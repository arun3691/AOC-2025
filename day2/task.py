def is_exactly_two_repeats(s):
    if len(s) < 2:
        return False
    for l in range(1, len(s) // 2 + 1):
        if len(s) % l == 0:
            repeats = len(s) // l
            if repeats == 2 and s == s[:l] * repeats:
                return True
    return False

def is_two_or_more_repeats(s):
    if len(s) < 2:
        return False
    for l in range(1, len(s) // 2 + 1):
        if len(s) % l == 0:
            repeats = len(s) // l
            if repeats >= 2 and s == s[:l] * repeats:
                return True
    return False

with open('input.txt') as f:
    line = f.read().strip()

ranges = line.split(',')
total1 = 0
total2 = 0
for r in ranges:
    start, end = map(int, r.split('-'))
    for num in range(start, end + 1):
        s = str(num)
        if is_exactly_two_repeats(s):
            total1 += num
        if is_two_or_more_repeats(s):
            total2 += num

print("Part 1:", total1)
print("Part 2:", total2)