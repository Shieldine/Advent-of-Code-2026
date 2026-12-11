locations = {}

with open("../input/day_7.txt") as f:
    visited = set()
    lines = f.readlines()

    changed = True
    while changed:
        changed = False

        for line in lines:
            if line in visited:
                continue
            if "is at" in line:
                parts = line.strip().split(" ")

                locations[parts[0]] = [int(p) for p in parts[3].split(",")]
                visited.add(line)

                changed = True
            if "from" in line:
                parts = line.strip().split(" ")
                if parts[4] not in locations and parts[0] not in locations:
                    continue
                dist = [int(p) for p in parts[2].split(",")]

                if parts[0] not in locations:
                    locations[parts[0]] = [locations[parts[4]][0] + dist[0], locations[parts[4]][1] + dist[1]]
                if parts[4] not in locations:
                    locations[parts[4]] = [locations[parts[0]][0] - dist[0], locations[parts[0]][1] - dist[1]]

                visited.add(line)
                changed = True
            if "between" in line:
                parts = line.strip().split(" ")

                if parts[3] not in locations or parts[5] not in locations:
                    continue

                loc_1 = locations[parts[3]]
                loc_2 = locations[parts[5]]
                locations[parts[0]] = [(loc_1[0] + loc_2[0]) / 2, (loc_1[1] + loc_2[1]) / 2]

                visited.add(line)
                changed = True

print(locations["SHOVEL"])
