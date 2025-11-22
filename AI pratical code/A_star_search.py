import heapq
graph = {
    "A":[("B",1),("C",3)],
    "B":[("D",3),("E",4)],
    "C":[("E",2)],
    "D":[],
    "E":[]
    }
heuristic = {
    "A":6,
    "B":4,
    "C":3,
    "D":0,
    "E":0
    }
def astar(start,goal):
    openlist = []
    heapq.heappush(openlist,(heuristic[start],0,start,[start]))
    closedlist =* []
    while openlist:
        f,g,node,path=heapq.heappop(openlist)
        if node ==  goal:
            return path,g
        if node in closedlist:
            continue
        closedlist.append(node)
        for neighbour,cost in graph[node]:
            if neighbour not in closedlist:
                g_new=g+cost
                fnew= g_new+heuristic[neighbour]
                heapq.heappush(openlist,(fnew,g_new,neighbour,path+[neighbour]))
    return None,float("inf")
path,cost = astar('A','E')
print (path)
