pos = 50
with open('input.txt') as f:
    rotations = [line.strip() for line in f if line.strip()]

position = 50
landings_on_0 = 0
crossings_on_0 = 0

for rot in rotations:
    direction = rot[0]
    amount = int(rot[1:])
    step = 1 if direction == 'R' else -1
    # Count crossings during this rotation
    for i in range(1, amount + 1):
        new_pos = (position + step * i) % 100
        if new_pos == 0:
            crossings_on_0 += 1
    # Move the dial
    position = (position + step * amount) % 100
    if position == 0:
        landings_on_0 += 1

print("Part 1:", landings_on_0)
print("Part 2:", crossings_on_0)