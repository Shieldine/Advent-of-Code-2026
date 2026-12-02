order = 'roygbv'

program = open('../input/day_2.txt', 'r').read()

distances = {}

for p in order:
    cur_pos = order.find(p)
    for q in order:
        dist = 0
        next_pos = order.find(q)

        if next_pos > cur_pos:
            dist = next_pos - cur_pos

        else:
            dist = len(order) - cur_pos + next_pos

        distances[(p, q)] = dist


def part_1():
    cur = order[0]
    d = 0

    for n in program:
        d += distances[(cur, n)]
        cur = n

    print(d)


def part_2():
    cur, d, remaining = order[0], 0, list(program)

    for _ in range(len(program)):
        possible, highest, move = set(remaining), 0, cur
        for n in possible:
            if distances[(cur, n)] > highest:
                highest, move = distances[(cur, n)], n
        cur = move
        d += highest
        remaining.pop(remaining.index(move))

    print(d)


if __name__ == '__main__':
    part_1()
    part_2()
