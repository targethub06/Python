vars = ['A','B','C','D']
dom = {v:['R','G','B'] for v in vars}
nbr=  { "A":["B","C"],
    "B":["A","C","D"],
    "C":["A","B","D"],
    "D":["B","C"]
        }
def bt(a={}):
    if len(a) == len(vars):
        return a
    v = next(x for x in vars if x not in a)
    for c in dom[v]:
        if all(a.get(n)!=c for n in nbr[v]):
            a[v]=c
            r=bt(a)
            if r:
                return r
            del a[v]
    return None
print(bt())
        
