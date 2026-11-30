from collections import deque

def bfs_shortest_path(adj, src, dst):
    dist = {src: 0}
    parent = {src: None}
    q = deque([src])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in dist:            # first discovery = shortest
                dist[v] = dist[u] + 1
                parent[v] = u
                q.append(v)
    if dst not in dist:
        return None, []
    path, node = [], dst
    while node is not None:              # walk parents back
        path.append(node)
        node = parent[node]
    return dist[dst], path[::-1]

print("Let us start to findout Shortest Path")
# Dictionary (Adjacency List)
g = {
    'A': ['B', 'C', 'D'],
    'B': ['A', 'H'],
    'C': ['A', 'E'],
    'D': ['A', 'F'],
    'E': ['C', 'H'],
    'F': ['D', 'G'],
    'G': ['F', 'I'],
    'H': ['B', 'E', 'J'],
    'I': ['G', 'J'],
    'J': ['H', 'I']
}
print(bfs_shortest_path(g, 'F', 'E'))
