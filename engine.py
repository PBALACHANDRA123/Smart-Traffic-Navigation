"""Shortest paths over a directed network with nonnegative travel times."""
from collections import defaultdict
from heapq import heappop, heappush

def evaluate(payload):
    if not isinstance(payload, dict):
        raise ValueError("Expected an object")
    start, goal, roads = payload["start"], payload["goal"], payload["roads"]
    if not all(isinstance(node, str) and node for node in (start, goal)):
        raise ValueError("Start and goal must be named nodes")
    if not isinstance(roads, list) or len(roads) > 2000:
        raise ValueError("Provide up to 2000 roads")
    graph = defaultdict(list)
    for source, destination, seconds in roads:
        if not all(isinstance(node, str) and node for node in (source, destination)):
            raise ValueError("Roads require named endpoints")
        if type(seconds) is not int or not 0 <= seconds <= 86400:
            raise ValueError("Travel time must be an integer from 0 to 86400")
        graph[source].append((destination, seconds))
    distances = {start: 0}
    parents = {}
    queue = [(0, start)]
    while queue:
        cost, node = heappop(queue)
        if cost != distances[node]:
            continue
        if node == goal:
            path = [node]
            while path[-1] != start:
                path.append(parents[path[-1]])
            return {"seconds": cost, "route": path[::-1]}
        for neighbor, seconds in graph[node]:
            candidate = cost + seconds
            if candidate < distances.get(neighbor, float("inf")):
                parents[neighbor] = node
                distances[neighbor] = candidate
                heappush(queue, (candidate, neighbor))
    return {"seconds": None, "route": []}
