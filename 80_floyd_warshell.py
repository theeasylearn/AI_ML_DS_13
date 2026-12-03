def floyd_warshall(total_vertices, edges):

    INFINITY = float('inf')

    # Create a distance matrix
    distance = []

    for row in range(total_vertices):
        distance.append([INFINITY] * total_vertices)

    # Distance from a vertex to itself is always initially 0
    for vertex in range(total_vertices):
        distance[vertex][vertex] = 0

    # Store the weight of each directed edge
    for source, destination, weight in edges:
        if weight < distance[source][destination]:
            distance[source][destination] = weight

    # Find the shortest distance between every pair of vertices
    for intermediate in range(total_vertices):

        for source in range(total_vertices):

            for destination in range(total_vertices):

                # Calculate distance through the intermediate vertex
                new_distance = (
                    distance[source][intermediate] +
                    distance[intermediate][destination]
                )

                # Update distance if a shorter path is found
                if new_distance < distance[source][destination]:
                    distance[source][destination] = new_distance

    # Check for negative weight cycles
    for vertex in range(total_vertices):
        if distance[vertex][vertex] < 0:
            raise ValueError("Negative weight cycle detected")

    return distance


# Graph represented using an edge list
# Format: (source, destination, weight)

edges = [
    (0, 1, 3),
    (0, 2, 8),
    (0, 4, -4),
    (1, 3, 1),
    (1, 4, 7),
    (2, 1, 4),
    (3, 0, 2),
    (3, 2, -5),
    (4, 3, 6)
]

total_vertices = 5

# Call the function
result = floyd_warshall(total_vertices, edges)

# Display shortest distance matrix
for row in result:
    print(row)