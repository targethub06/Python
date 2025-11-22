rules = {"R":"W","W":"~M"}
fact = {"R"}
goal = "~M"
changed = True
while changed:
    changed = False
    for p,c in rules.items():
        if p in fact:
            for i in c:
                if c not in fact:
                    fact.add(i)

print(fact)
print("Goal:",goal in fact)
