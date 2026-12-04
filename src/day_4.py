import itertools
import re

colors = ["r", "o", "y", "g", "b", "v"]

codes = []

with open("../input/day_4.txt") as f:
    for line in f:
        codes.append(line.strip())


def repeats(string):
    for x in range(1, len(string)):
        substring = string[:x]

        if substring * (len(string) // len(substring)) + (substring[:len(string) % len(substring)]) == string:
            return True, substring

    return False, ""


cost = 0

for code in codes:
    unique = set([c for c in code if c != "?"])

    if len(unique) <= 1:
        cost += 1
        continue

    indices = [m.start(0) for m in re.finditer(r"[?]", code)]

    candidates = itertools.product("".join(unique), repeat=len(indices))
    cur = list(code)

    cur_cost = len(code)

    for cand in candidates:
        for idx, index in enumerate(indices):
            cur[index] = cand[idx]

        reps, substr = repeats("".join(cur))
        if reps:
            if cur_cost > len(substr):
                cur_cost = len(substr)

    cost += cur_cost

print(cost)
