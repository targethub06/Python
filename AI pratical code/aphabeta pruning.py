def alphabeta(node,alpha,beta,maxi):
    if isinstance(node, int):
        return node
    if maxi:
        value = float("-inf")
        for child in node:
            value = max(value,alphabeta(child,alpha,beta,False))
            alpha = max(alpha,value);
            if alpha >= beta:
                break
        return value

    else:
        value = float("inf")
        for child in node:
            value = min(value,alphabeta(child,alpha,beta,True))
            beta = min(beta,value)
            if alpha >= beta:
                break;
        return value
    
tree = [
    [3, 5, 6],   # branch A
    [2, 9, 1],   # branch B
    [7, 4]  
    ]
print(alphabeta(tree,float("-inf"),float("inf"),True))
