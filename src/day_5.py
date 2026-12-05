import itertools

buttons = open("../input/day_5.txt").read().strip().replace("[", "").replace("]", "").split(" ")

possible = set()
combs = list(itertools.product(buttons, buttons, buttons)) + list(itertools.product(buttons, buttons)) + list(
    itertools.product(buttons))

for comb in combs:
    num = "0"

    for button in comb:
        if "->" in button:
            vals = button.split("->")
            num = num.replace(vals[0], vals[1])
        elif "/" in button:
            val = int(button.replace("/", ""))
            num = str(int(int(num) / val))
        elif "*" in button:
            val = int(button.replace("*", ""))
            num = str(int(num) * val)
        elif "bksp" in button:
            num = num[:-1]
            if num == "":
                num = "0"
        elif "oct" in button:
            num = oct(int(num))[2:]
        else:
            num += button

    possible.add(int(num))

print(sum(possible))
