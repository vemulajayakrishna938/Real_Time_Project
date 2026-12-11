import networkx as nx
import math

# STEP 1: Create Graph
G = nx.Graph()

# STEP 2: Add Roads and Distances
G.add_weighted_edges_from([
    ('A', 'B', 4),
    ('A', 'C', 2),
    ('B', 'D', 5),
    ('C', 'D', 8),
    ('C', 'E', 10),
    ('D', 'F', 3),
    ('E', 'F', 2)
])

# STEP 3: Get All Locations
nodes = list(G.nodes())

n = len(nodes)

# STEP 4: Create Distance Matrix
dist = [[math.inf] * n for _ in range(n)]

next_node = [[None] * n for _ in range(n)]

# STEP 5: Initialize Distance Matrix
for i in range(n):

    dist[i][i] = 0
    next_node[i][i] = i

# STEP 6: Add Direct Road Distances
for u, v, data in G.edges(data=True):

    i = nodes.index(u)
    j = nodes.index(v)

    weight = data['weight']

    dist[i][j] = weight
    dist[j][i] = weight

    next_node[i][j] = j
    next_node[j][i] = i

# STEP 7: Floyd-Warshall Algorithm
for k in range(n):

    for i in range(n):

        for j in range(n):

            if dist[i][k] + dist[k][j] < dist[i][j]:

                dist[i][j] = (
                    dist[i][k] + dist[k][j]
                )

                next_node[i][j] = next_node[i][k]

# STEP 8: Get Starting and Destination Locations
source = 'A'
destination = 'F'

s = nodes.index(source)
d = nodes.index(destination)

# STEP 9: Reconstruct Shortest Path
path = []

if next_node[s][d] is not None:

    current = s
    path.append(nodes[current])

    while current != d:

        current = next_node[current][d]
        path.append(nodes[current])

# STEP 10: Display Results
print("\nDYNAMIC PROGRAMMING - FLOYD WARSHALL")

print("Starting Point:", source)
print("Destination:", destination)

print("Best Route:", " -> ".join(path))

print("Minimum Distance:", dist[s][d], "KM")