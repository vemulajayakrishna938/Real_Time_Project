import networkx as nx
import matplotlib.pyplot as plt

# STEP 1: Create an empty graph
G = nx.Graph()

# STEP 2: Add roads and distances
G.add_weighted_edges_from([
    ('A', 'B', 4),
    ('A', 'C', 2),
    ('B', 'D', 5),
    ('C', 'D', 8),
    ('C', 'E', 10),
    ('D', 'F', 3),
    ('E', 'F', 2)
])

# STEP 3: Display locations
print("Locations:", list(G.nodes()))

# STEP 4: Display roads and distances
print("\nRoads and Distances:")
print(list(G.edges(data=True)))

# STEP 5: Set positions for locations
pos = {
    'A': (0, 2),
    'B': (2, 3),
    'C': (2, 1),
    'D': (4, 3),
    'E': (4, 1),
    'F': (6, 2)
}

# STEP 6: Draw graph
nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=1500,
    node_color='lightblue',
    font_size=15
)

# STEP 7: Display road distances
edge_labels = nx.get_edge_attributes(G, 'weight')

nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=edge_labels
)

# STEP 8: Add title
plt.title("Emergency Ambulance Road Network")

# STEP 9: Display graph
plt.show()