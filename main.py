from heapq import heappush, heappop
from math import isfinite

def route(graph,start,goal,heuristic=lambda n:0):
    for edges in graph.values():
        if any(not isfinite(w) or w<0 for _,w in edges): raise ValueError('Invalid weight')
    queue=[(heuristic(start),0,start,[start])]; best={start:0}
    while queue:
        _,cost,node,path=heappop(queue)
        if cost!=best[node]: continue
        if node==goal: return cost,path
        for nxt,w in graph.get(node,[]):
            new=cost+w
            if new<best.get(nxt,float('inf')):
                best[nxt]=new; heappush(queue,(new+heuristic(nxt),new,nxt,path+[nxt]))
    return float('inf'),[]
