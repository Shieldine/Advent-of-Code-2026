import networkx as nx

connections = open("../input/day_6.txt").read().splitlines()
ids = set()
vertices = []

for connection in connections:
    first, rest = int(connection.split("-")[0]), connection.split("-")[1]
    rest = rest.split(",")

    ids.add(first)
    ids.update([int(r) for r in rest])

    for r in rest:
        vertices.append((first, int(r)))

g = nx.Graph(vertices)
print(nx.center(g))
