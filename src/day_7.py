locations = {}

with open("../input/day_7.txt") as f:
    visited = set()
    lines = f.readlines()

    max_tries = 10
    tries = 0
    while len(visited) < len(lines) and tries < max_tries:
        for line in lines:
            if line in visited:
                continue
            if "is at" in line:
                parts = line.strip().split(" ")
                locations[parts[0]] = [int(p) for p in parts[3].split(",")]
                visited.add(line)
            if "from" in line:
                parts = line.strip().split(" ")
                if parts[4] not in locations:
                    continue
                dist = [int(p) for p in parts[2].split(",")]
                locations[parts[0]] = [locations[parts[4]][0] + dist[0], locations[parts[4]][1] + dist[1]]
                visited.add(line)
            if "between" in line:
                parts = line.strip().split(" ")

                if parts[3] not in locations or parts[5] not in locations:
                    continue

                loc_1 = locations[parts[3]]
                loc_2 = locations[parts[5]]
                locations[parts[0]] = [(loc_1[0] + loc_2[0]) / 2, (loc_1[1] + loc_2[1]) / 2]
                visited.add(line)
        tries += 1

print(locations["SHOVEL"])
