train = [
    ("Red","Small","Smooth","Apple"),
    ("Red","Small","Rough","Apple"),
    ("Yellow","Large","Smooth","Banana"),
    ("Yellow","Small","Smooth","Banana")
]
classes = set([r[3] for r in train])
pri = {}
for c in classes:
    pri[c] = sum(1 for r in train if r[3] == c) / len(train)

# Likelihoods
lik = {c:{} for c in classes}
for c in classes:
    sub = [r for r in train if r[3] == c]
    for i in range(3):
        values = set(r[i] for r in sub)
        lik[c][i] = {}
        for v in values:
            lik[c][i][v] = sum(1 for r in sub if r[i] == v) / len(sub)

# Predict
test = ("Red","Small","Smooth")
best, best_p = None, -1

for c in classes:
    p = pri[c]
    for i in range(3):
        p *= lik[c][i].get(test[i], 0)
    if p > best_p:
        best, best_p = c, p

print("Prediction:", best)

    
              
