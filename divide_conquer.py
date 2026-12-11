import networkx as nx

# STEP 1: Create Graph
G = nx.Graph()

G.add_weighted_edges_from([
    ('A', 'B', 4),
    ('A', 'C', 2),
    ('B', 'D', 5),
    ('C', 'D', 8),
    ('C', 'E', 10),
    ('D', 'F', 3),
    ('E', 'F', 2)
])

# STEP 2: Divide the graph into regions

region1 = {'A', 'B', 'C'}
region2 = {'D', 'E', 'F'}

# STEP 3: Find shortest route recursively
def find_route(graph, current, destination, visited):

    if current == destination:
        return [current], 0

    visited = visited | {current}

    best_path = None
    min_distance = float('inf')

    for neighbor in graph.neighbors(current):

        if neighbor not in visited:

            result = find_route(
                graph,
                neighbor,
                destination,
                visited
            )

            if result is not None:

                path, distance = result

                total = graph[current][neighbor]['weight'] + distance

                if total < min_distance:
                    min_distance = total
                    best_path = [current] + path

    if best_path is None:
        return None

    return best_path, min_distance


# STEP 4: Divide and solve subproblems

crossing_roads = [
    ('B', 'D'),
    ('C', 'D'),
    ('C', 'E')
]

results = []

for left, right in crossing_roads:

    left_graph = G.subgraph(region1)
    right_graph = G.subgraph(region2)

    left_result = find_route(
        left_graph, 'A', left, set()
    )

    right_result = find_route(
        right_graph, right, 'F', set()
    )

    if left_result and right_result:

        left_path, left_distance = left_result
        right_path, right_distance = right_result

        crossing_distance = G[left][right]['weight']

        total_distance = (
            left_distance
            + crossing_distance
            + right_distance
        )

        complete_path = left_path + right_path

        results.append((complete_path, total_distance))


# STEP 5: Combine the results

print("\nDIVIDE AND CONQUER ALGORITHM")

for path, distance in results:

    print("Route:", " -> ".join(path))
    print("Distance:", distance, "KM")
    print()

best_route = min(results, key=lambda x: x[1])

print("BEST ROUTE:", " -> ".join(best_route[0]))
print("MINIMUM DISTANCE:", best_route[1], "KM")