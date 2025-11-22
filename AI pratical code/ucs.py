import heapq
graph = {
    'A': [('B',1), ('C',2)],
    'B': [('D',4), ('E',1)],
    'C': [('F',5)],
    'D': [], 'E': [('G',3)], 'F': [], 'G': []
}

def ucs(start,goal):
    if goal not in graph:
        return f"Goal '{goal}' not in graph."
    pq = [(0,start)]
    visited = []
    while pq:
        cost,node=heapq.heappop(pq)
        if node not in visited:
            visited.append(node)
            if node==goal:
                return visited,cost
            for nxt,w in graph[node]:
                heapq.heappush(pq,(cost+w,nxt))
    return visited

print(ucs('A','G'))
    
