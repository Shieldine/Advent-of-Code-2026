from itertools import combinations

forest = []

with open("../input/day_3.txt") as f:
    for line in f:
        forest.append(line.strip())


def part_1():
    squares = 0

    for index, row in enumerate(forest):
        indices = [i for i, v in enumerate(row) if v == "#"]
        combs = combinations(indices, 2)

        for comb in combs:
            dist = comb[1] - comb[0]
            if index + dist >= len(forest):
                continue

            if forest[index + dist][comb[0]] == "#" and forest[index + dist][comb[1]] == "#":
                squares += 1

    print(squares)


def part_2():
    squares = 0
    indices = []

    for index, row in enumerate(forest):
        if len(indices) == 0:
            indices = [(index, i) for i, v in enumerate(row) if v == "#"]
        else:
            indices.extend([(index, i) for i, v in enumerate(row) if v == "#"])

    combs = combinations(indices, 2)
    checked = []

    for comb in combs:
        first, second = comb[0], comb[1]
        rows, cols = second[0] - first[0], first[1] - second[1]

        third = first[0] - cols, first[1] - rows
        fourth = second[0] - cols, second[1] - rows

        if third[0] >= len(forest) or third[0] < 0 or fourth[0] >= len(forest) or fourth[0] < 0:
            continue
        if third[1] >= len(forest[0]) or third[1] < 0 or fourth[1] >= len(forest[0]) or fourth[1] < 0:
            continue

        if forest[third[0]][third[1]] == "#" and forest[fourth[0]][fourth[1]] == "#":
            if sorted([first, second, third, fourth]) not in checked:
                squares += 1
                checked.append(sorted([first, second, third, fourth]))

    print(squares)


if __name__ == '__main__':
    # part_1()
    part_2()
