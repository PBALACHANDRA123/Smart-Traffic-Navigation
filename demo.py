from main import route
if __name__=='__main__':
    graph={'A':[('B',2),('C',9)],'B':[('C',3)]}
    cost,path=route(graph,'A','C')
    print(' -> '.join(path), 'cost:',cost)
