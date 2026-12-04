from collections import deque
# Topological Sorting using Kahn's Algorithm (BFS)
def topo_kahn(total_vertices, edges):

    # Create adjacency list
    adjacency_list = [[] for vertex in range(total_vertices)]

    # Store number of incoming edges for each vertex
    in_degree = [0] * total_vertices

    # Prepare adjacency list and calculate in-degree
    for source, destination in edges:
        adjacency_list[source].append(destination)
        in_degree[destination] += 1

    # Create an empty queue
    queue = deque()

    # Add vertices having zero incoming edges
    for vertex in range(total_vertices):
        if in_degree[vertex] == 0:
            queue.append(vertex)

    sorted_vertices = []

    while queue:

        # Remove the first vertex from the queue
        current_vertex = queue.popleft()

        # Add current vertex to the result
        sorted_vertices.append(current_vertex)

        # Process all neighboring vertices
        for neighbor in adjacency_list[current_vertex]:

            # Reduce incoming edge count
            in_degree[neighbor] -= 1

            # Add neighbor to queue if its in-degree becomes zero
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    # Check whether the graph contains a cycle
    if len(sorted_vertices) != total_vertices:
        raise ValueError("Graph has a cycle")

    return sorted_vertices


# Topological Sorting using DFS (Recursion)
def topo_dfs(total_vertices, edges):

    # Create adjacency list
    adjacency_list = [[] for vertex in range(total_vertices)]

    for source, destination in edges:
        adjacency_list[source].append(destination)

    # Initially, all vertices are unvisited
    visited = [False] * total_vertices

    sorted_vertices = []

    def dfs(current_vertex):

        # Mark current vertex as visited
        visited[current_vertex] = True

        # Visit all unvisited neighboring vertices
        for neighbor in adjacency_list[current_vertex]:

            if visited[neighbor] == False:
                dfs(neighbor)

        # Add vertex after visiting all its neighbors
        sorted_vertices.append(current_vertex)

    # Perform DFS for every unvisited vertex
    for vertex in range(total_vertices):

        if visited[vertex] == False:
            dfs(vertex)

    # Reverse the list to get topological order
    sorted_vertices.reverse()

    return sorted_vertices


# Main Program

total_vertices = 9

edges = [
    (5, 2),
    (5, 0),
    (7, 0),
    (7, 4),
    (2, 1),
    (0, 1),
    (0, 8),
    (4, 8),
    (1, 3),
    (8, 3),
    (8, 6)
]

# Topological sorting using Kahn's Algorithm
result = topo_kahn(total_vertices, edges)
print("Kahn's Algorithm:", result)

# Topological sorting using DFS
result = topo_dfs(total_vertices, edges)
print("DFS Algorithm:", result)