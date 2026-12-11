import networkx as nx
import matplotlib.pyplot as plt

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

# STEP 3: Brute Force Algorithm

def brute_force(current, destination, visited, path, distance, all_routes):

    # Check whether destination is reached
    if current == destination:
        all_routes.append((path.copy(), distance))
        return

    visited.add(current)
    path.append(current)

    # Explore all possible neighboring locations
    for neighbor in G.neighbors(current):

        if neighbor not in visited:

            weight = G[current][neighbor]['weight']

            brute_force(
                neighbor,
                destination,
                visited,
                path,
                distance + weight,
                all_routes
            )

    # Backtracking
    path.pop()
    visited.remove(current)


# STEP 4: Find All Possible Routes

all_routes = []

brute_force('A', 'F', set(), [], 0, all_routes)

# STEP 5: Display All Routes

print("\nBRUTE FORCE ALGORITHM")

for route, distance in all_routes:
    print("Route:", " -> ".join(route))
    print("Distance:", distance, "KM")
    print()

# STEP 6: Find Minimum Distance Route

best_route = min(all_routes, key=lambda x: x[1])

print("BEST ROUTE:", " -> ".join(best_route[0]))
print("MINIMUM DISTANCE:", best_route[1], "KM")


# STEP 7: Graph Visualization

pos = {
    'A': (0, 2),
    'B': (2, 3),
    'C': (2, 1),
    'D': (4, 3),
    'E': (4, 1),
    'F': (6, 2)
}

nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=1500,
    node_color='lightblue',
    font_size=15
)

edge_labels = nx.get_edge_attributes(G, 'weight')

nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=edge_labels
)

plt.title("Emergency Ambulance Road Network")

plt.show()