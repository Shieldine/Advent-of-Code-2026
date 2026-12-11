import re

from src.util.a_star import a_star_search

mazes = []
robots = []
safe_spots = []

with open("../input/day_10.txt") as f:
    idx = 0
    r = 0
    for line in f:
        if line == "\n" and len(mazes[idx]) != 0:
            idx += 1
            r = 0
            continue
        if len(mazes) <= idx:
            mazes.append([])
        mazes[idx].append(line.strip())
        if "@" in line:
            robots.append([(r, match.start()) for match in re.finditer("@", line)])
            line.replace("@", ".")

        if "S" in line:
            safe_spots.append([(r, match.start()) for match in re.finditer("S", line)])
            line.replace("S", ".")

        r += 1

cost = 1

for idx, maze in enumerate(mazes):
    cur_cost = 0
    for robot in robots[idx]:
        for spot in safe_spots[idx]:
            path = a_star_search(maze, robot, spot)

            if len(path) > 0:
                cur_cost += len(path) - 1
                continue

    cost *= cur_cost

print(cost)
