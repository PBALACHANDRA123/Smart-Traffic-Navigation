from main import route
from time import perf_counter
from statistics import median
import json

def run(side=35):
    g={f'{x},{y}':[(f'{a},{b}',1) for a,b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)) if 0<=a<side and 0<=b<side] for x in range(side) for y in range(side)}
    goal=f'{side-1},{side-1}'
    def h(node):
        x,y=map(int,node.split(','));return 2*(side-1)-x-y
    out={}
    for name,heuristic in [('dijkstra',lambda _:0),('astar',h)]:
        times=[]
        for _ in range(7):
            t=perf_counter();cost,path=route(g,'0,0',goal,heuristic);times.append(perf_counter()-t)
            assert cost==2*(side-1)
        out[name]={'median_seconds':median(times),'cost':cost,'path_nodes':len(path)}
    return {'nodes':len(g),'results':out}
if __name__=='__main__': print(json.dumps(run(),indent=2))
