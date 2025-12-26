
def get_machines():
    out = []
    with open('input.txt') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            lights = [1 if c == '#' else 0 for c in parts[0][1:-1]]
            btns = [list(map(int, b[1:-1].split(','))) for b in parts[1:-1]]
            jolt = list(map(int, parts[-1][1:-1].split(',')))
            out.append((lights, btns, jolt))
    return out


def min_presses_lights(target, buttons):
    n = len(target)
    k = len(buttons)
    best = float('inf')
    for mask in range(1 << k):
        state = [0]*n
        count = 0
        for i in range(k):
            if mask & (1 << i):
                count += 1
                for j in buttons[i]:
                    state[j] ^= 1
        if state == target:
            best = min(best, count)
    return best if best != float('inf') else 0


def min_presses_jolt(target, buttons):
    import z3
    m = len(target)
    k = len(buttons)
    opt = z3.Optimize()
    x = [z3.Int(f'x_{i}') for i in range(k)]
    for xi in x:
        opt.add(xi >= 0)
    for idx in range(m):
        terms = [x[btn] for btn, btn_aff in enumerate(buttons) if idx in btn_aff]
        if not terms:
            opt.add(0 == target[idx])
        else:
            opt.add(z3.Sum(terms) == target[idx])
    opt.minimize(z3.Sum(x))
    if opt.check() == z3.sat:
        model = opt.model()
        return sum(model[xi].as_long() for xi in x)
    return 0


def part1(machines):
    return sum(min_presses_lights(target, buttons) for target, buttons, _ in machines)


def part2(machines):
    return sum(min_presses_jolt(target, buttons) for _, buttons, target in machines)


if __name__ == "__main__":
    machines = get_machines()
    print("Part 1:", part1(machines))
    print("Part 2:", part2(machines))