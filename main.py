from heapq import heappush, heappop
from math import isfinite

def route(graph, start, goal, heuristic=lambda n: 0):
    for edges in graph.values():
        if any(not isfinite(w) or w < 0 for _, w in edges):
            raise ValueError('Invalid weight')
    queue = [(heuristic(start), 0, start)]
    best = {start: 0}
    parent = {}
    while queue:
        _, cost, node = heappop(queue)
        if cost != best[node]: continue
        if node == goal:
            path = [node]
            while node != start:
                node = parent[node]
                path.append(node)
            return cost, path[::-1]
        for nxt, w in graph.get(node, []):
            new = cost + w
            if new < best.get(nxt, float('inf')):
                best[nxt] = new
                parent[nxt] = node
                heappush(queue, (new + heuristic(nxt), new, nxt))
    return float('inf'), []
