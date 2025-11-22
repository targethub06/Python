graph={
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [], 'E': ['G'], 'F': []
}
def dfs(start,goal):
    stack = [start]
    visited=[]
    while stack:
        node = stack.pop(0)
        if node==goal:
            return visited + [node]
        if node not in visited:
            visited.append(node)
            stack.extend(reversed(graph[node]))
    return visited
print(dfs('A','G'))
