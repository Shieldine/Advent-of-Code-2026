import itertools
import sys

# I guess we are kinda cheating, lol
sys.setrecursionlimit(10000)
buttons = open("../input/day_5.txt").read().strip().replace("[", "").replace("]", "").split(" ")


def perform_operation(num, op):
    new_num = num

    if "->" in op:
        vals = op.split("->")
        new_num = new_num.replace(vals[0], vals[1])
    elif "/" in op:
        val = int(op.replace("/", ""))
        new_num = str(int(int(new_num) / val))
    elif "*" in op:
        val = int(op.replace("*", ""))
        new_num = str(int(new_num) * val)
    elif "bksp" in op:
        new_num = new_num[:-1]
        if new_num == "":
            new_num = "0"
    elif "oct" in op:
        new_num = oct(int(num))[2:]
    else:
        new_num += op

    if len(new_num) > 1:
        new_num = new_num.lstrip('0')

    return new_num


def part_1():
    possible = set()
    combs = list(itertools.product(buttons, buttons, buttons)) + list(itertools.product(buttons, buttons)) + list(
        itertools.product(buttons))

    for comb in combs:
        num = "0"

        for button in comb:
            num = perform_operation(num, button)

        possible.add(int(num))

    print(sum(possible))


def try_possibilities(possible, visited, num):
    if num in visited:
        return
    visited.add(num)

    for button in buttons:
        new_num = perform_operation(num, button)
        if len(new_num) > 4:
            continue
        if new_num != num:
            possible.add(int(new_num))
            try_possibilities(possible, visited, new_num)


def part_2():
    possible = set()
    visited = set()
    try_possibilities(possible, visited, "0")

    print(sum(possible))


if __name__ == "__main__":
    part_1()
    part_2()
