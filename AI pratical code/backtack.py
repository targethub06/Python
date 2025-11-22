rules = {"R":"W","W":"~M"}
fact = {"R"}
def bc(goal):
    if goal in fact:
        return True
    for i,j in rules.items():
        if i==goal:
            if all(bc(i) for p in j):
                fact.add(p)
                return True
    return False
print("Goal:",bc("~M"))
        
