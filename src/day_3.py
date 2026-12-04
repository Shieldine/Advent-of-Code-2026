from itertools import combinations

import numpy as np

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

    combs = combinations(indices, 4)

    for comb in combs:
        first, second, third, fourth = np.array(comb[0]), np.array(comb[1]), np.array(comb[2]), np.array(comb[3])

        dists = [np.linalg.norm(second - first), np.linalg.norm(fourth - third), np.linalg.norm(third - first),
                 np.linalg.norm(fourth - second)]

        diagonals = [np.linalg.norm(fourth - first), np.linalg.norm(third - second)]

        if len(set(dists)) == 1 and len(set(diagonals)) == 1:
            squares += 1

    print(squares)


if __name__ == '__main__':
    # part_1()
    part_2()
