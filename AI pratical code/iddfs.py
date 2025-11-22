graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}
def dfs_limit(node,goal,limit):
    if limit == 0:
        return node == goal
    for child in graph[node]:
        if dfs_limit(child,goal,limit-1):
            return True
    return False
def iddfs (start,goal,depth):
    for depth in range(depth+1):
        print("depth:",depth)
        if dfs_limit(start ,goal,depth):
            return "Goal reached in depth:"+str(depth)
    return "goal not reached"
print(iddfs('A','G',5))
