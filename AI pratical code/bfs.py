graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [], 'E': ['G'], 'F': []
}
def bfs(start,goal):
    if goal not in graph:
        return f"Goal '{goal}' not in graph."
    q=[start]
    visited=[]
    while q:
        node = q.pop(0)
        if node == goal:
            return visited+[node]
        if node not in visited:
            visited.append(node)
            q.extend(graph[node])
    return visited
print(bfs('A','P'))
    
