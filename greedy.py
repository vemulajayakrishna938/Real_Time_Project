import networkx as nx
import heapq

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

# STEP 3: Dijkstra's Greedy Algorithm

def dijkstra(graph, start, destination):

    distances = {node: float('inf') for node in graph.nodes()}

    previous = {node: None for node in graph.nodes()}

    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current = heapq.heappop(priority_queue)

        if current_distance > distances[current]:
            continue

        if current == destination:
            break

        for neighbor in graph.neighbors(current):

            weight = graph[current][neighbor]['weight']

            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:

                distances[neighbor] = new_distance

                previous[neighbor] = current

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    # STEP 4: Reconstruct Shortest Path

    path = []
    current = destination

    while current is not None:

        path.append(current)
        current = previous[current]

    path.reverse()

    return path, distances[destination]


# STEP 5: Find Shortest Route

start = 'A'
destination = 'F'

best_route, minimum_distance = dijkstra(
    G, start, destination
)

# STEP 6: Display Results

print("\nGREEDY ALGORITHM - DIJKSTRA")

print("Starting Point:", start)

print("Destination:", destination)

print("Best Route:", " -> ".join(best_route))

print("Minimum Distance:", minimum_distance, "KM")