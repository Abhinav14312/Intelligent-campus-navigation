import heapq
def dijkstra(graph, start, end):
    pq = [(0, start, [])]
    visited = set()
    while pq:
        cost, node, path = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)
        path = path + [node]
        if node == end:
            return cost, path
        for neighbor in graph.get(node, {}):
            weight = graph[node][neighbor]["time"]
            heapq.heappush(pq, (cost + weight, neighbor, path))
    return float("inf"), []