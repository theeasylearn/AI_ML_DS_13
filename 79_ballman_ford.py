def bellman_ford(vertices, edges, source_vertex):

    # Step 1: Create a dictionary to store the shortest
    # distance from the source vertex to every vertex.
    shortest_distances = {}

    # Initially, the distance to every vertex is infinity.
    for vertex in vertices:
        shortest_distances[vertex] = float('inf')

    # Distance from the source vertex to itself is zero.
    shortest_distances[source_vertex] = 0

    total_vertices = len(vertices)

    # Step 2: Relax all edges a maximum of V-1 times.
    for round_number in range(total_vertices - 1):

        # Track whether any distance is updated in this round.
        distance_updated = False

        # Visit every edge in the graph.
        for start_vertex, end_vertex, edge_weight in edges:

            # Process the edge only if its starting vertex
            # is reachable from the source vertex.
            if shortest_distances[start_vertex] != float('inf'):

                # Calculate the distance through the current edge.
                new_distance = (
                    shortest_distances[start_vertex] + edge_weight
                )

                # Check whether the new distance is shorter.
                if new_distance < shortest_distances[end_vertex]:

                    # Update the shortest distance.
                    shortest_distances[end_vertex] = new_distance

                    distance_updated = True

        # If no distance was updated during this round,
        # further rounds are not required.
        if distance_updated == False:
            break

    # Step 3: Check for a negative weight cycle.
    # If a distance can still be reduced, a reachable
    # negative weight cycle exists in the graph.
    for start_vertex, end_vertex, edge_weight in edges:

        if shortest_distances[start_vertex] != float('inf'):

            new_distance = (
                shortest_distances[start_vertex] + edge_weight
            )

            if new_distance < shortest_distances[end_vertex]:

                raise ValueError("Negative weight cycle detected")

    # Step 4: Return the shortest distance to every vertex.
    return shortest_distances


# Define all vertices of the graph.
vertices = ['S', 'A', 'B', 'C', 'D', 'E', 'F']

# Define all directed edges of the graph.
# Format: (start_vertex, end_vertex, edge_weight)

edges = [
    ('S', 'A', 6),
    ('S', 'B', 5),
    ('S', 'C', 5),
    ('A', 'D', -1),
    ('B', 'A', -2),
    ('B', 'D', 1),
    ('C', 'B', -2),
    ('C', 'E', -1),
    ('D', 'F', 3),
    ('E', 'F', 3)
]

# Define the source vertex.
source_vertex = 'S'

# Find the shortest distances.
result = bellman_ford(vertices, edges, source_vertex)

# Display the result.
print("Shortest distances from", source_vertex)

for vertex, distance in result.items():
    print(vertex, ":", distance)