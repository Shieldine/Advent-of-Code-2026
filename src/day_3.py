from itertools import combinations

forest = []

with open("../input/day_3.txt") as f:
    for line in f:
        forest.append(line.strip())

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
