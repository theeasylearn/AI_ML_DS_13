# Find the root parent of a vertex
def find_parent(parent, vertex):
    if parent[vertex] != vertex:
        parent[vertex] = find_parent(parent, parent[vertex])
    return parent[vertex]

# Kruskal's Algorithm
def kruskal(vertices, edges):

    parent = {}
    minimum_spanning_tree = []
    total_weight = 0

    # Initially, every vertex is its own parent
    for vertex in vertices:
        parent[vertex] = vertex

    # Sort edges in ascending order of weight
    edges = sorted(edges, key=lambda edge: edge[2])

    # Process each edge
    for source, destination, weight in edges:

        source_parent = find_parent(parent, source)
        destination_parent = find_parent(parent, destination)

        # Different parents mean no cycle will be formed
        if source_parent != destination_parent:

            # Join both groups
            parent[destination_parent] = source_parent

            # Add edge to minimum spanning tree
            minimum_spanning_tree.append(
                (source, destination, weight)
            )

            total_weight += weight

            # Stop when MST contains V - 1 edges
            if len(minimum_spanning_tree) == len(vertices) - 1:
                break

    return minimum_spanning_tree, total_weight


# Graph vertices
vertices = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']

# Graph edges (source, destination, weight)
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

minimum_spanning_tree, total_weight = kruskal(vertices, edges)

print("Minimum Spanning Tree:")

for source, destination, weight in minimum_spanning_tree:
    print(source, "--", destination, ":", weight)

print("Total Weight:", total_weight)