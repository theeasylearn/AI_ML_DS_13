import heapq

def dijkstra(adj, src):
    # exit(1)
    dist = {u: float('inf') for u in adj}
    # print(dist)
    # exit(1)
    dist[src] = 0
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:                   # outdated entry
            continue
        for v, w in adj[u]:
            if d + w < dist[v]:           # relax
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))
    return dist

def build(edges):                         # undirected weighted graph
    g = {}
    for u, v, w in edges:
        g.setdefault(u, []).append((v, w))
        g.setdefault(v, []).append((u, w))
    return g

edges = [('A','B',4),('A','C',3),('B','C',1),('B','D',2),('C','D',4),('C','E',5),
         ('D','E',1),('D','F',6),('E','G',4),('F','G',2),('F','H',3),('G','H',5)]
distance = dijkstra(build(edges), 'A')
print(distance)
# {'A': 0, 'B': 4, 'C': 3, 'D': 6, 'E': 7, 'F': 12, 'G': 11, 'H': 15}
vertex = input("Enter vertax to findout distance from A")
print(distance[vertex])