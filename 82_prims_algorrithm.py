import heapq
def prim(adjacency_list, start_vertex):
    # Store visited vertices
    visited = set()
    visited.add(start_vertex)

    # Store edges of Minimum Spanning Tree
    minimum_spanning_tree = []

    # Store total weight of Minimum Spanning Tree
    total_weight = 0

    # Create an empty priority queue
    priority_queue = []

    # Add all edges connected to the starting vertex
    for neighbor, weight in adjacency_list[start_vertex]:
        heapq.heappush(priority_queue, (weight, start_vertex, neighbor))

    # Continue until all vertices are visited
    while priority_queue and len(visited) < len(adjacency_list):

        # Select the edge with minimum weight
        weight, source, destination = heapq.heappop(priority_queue)

        # Skip the edge if destination is already visited
        # This prevents the formation of a cycle
        if destination in visited:
            continue

        # Mark destination vertex as visited
        visited.add(destination)

        # Add selected edge to Minimum Spanning Tree
        minimum_spanning_tree.append((source, destination, weight))

        # Update total weight
        total_weight = total_weight + weight

        # Explore neighbors of the newly visited vertex
        for neighbor, edge_weight in adjacency_list[destination]:

            if neighbor not in visited:
                heapq.heappush(
                    priority_queue,
                    (edge_weight, destination, neighbor)
                )

    return minimum_spanning_tree, total_weight
# Define graph edges (source, destination, weight)
edges = [
    ('A', 'B', 4),
    ('A', 'H', 8),
    ('B', 'C', 8),
    ('B', 'H', 11),
    ('C', 'D', 7),
    ('C', 'F', 4),
    ('C', 'I', 2),
    ('D', 'E', 9),
    ('D', 'F', 14),
    ('E', 'F', 10),
    ('F', 'G', 2),
    ('G', 'H', 1),
    ('G', 'I', 6),
    ('H', 'I', 7)
]

# Create an empty adjacency list
adjacency_list = {}

# Create adjacency list for an undirected graph
for source, destination, weight in edges:

    if source not in adjacency_list:
        adjacency_list[source] = []

    if destination not in adjacency_list:
        adjacency_list[destination] = []

    adjacency_list[source].append((destination, weight))
    adjacency_list[destination].append((source, weight))

# print(adjacency_list)
# exit(1)

# Call Prim's algorithm
minimum_spanning_tree, total_weight = prim(adjacency_list, 'A')

# Display result
print("Minimum Spanning Tree:")

for source, destination, weight in minimum_spanning_tree:
    print(source, "->", destination, "Weight:", weight)

print("Total Weight:", total_weight)