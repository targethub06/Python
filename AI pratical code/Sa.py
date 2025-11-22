import random
import math

def f(x):
    return -x*x + 10*x   # same function as your hill climbing

def simulated_anneal():
    x = random.uniform(0, 10)
    fx = f(x)

    T = 1.0          # starting temperature
    T_min = 0.001    # ending temperature
    alpha = 0.95     # cooling rate

    while T > T_min:
        # generate a neighbor
        x_new = x + random.uniform(-0.1, 0.1)
        fx_new = f(x_new)

        # difference
        delta = fx_new - fx

        # accept rule
        if delta > 0 or random.random() < math.exp(delta / T):
            x, fx = x_new, fx_new

        T *= alpha   # cool down

    return x, fx

best_x, best_val = simulated_anneal()

print("Best_x:", round(best_x, 4))
print("Best_val:", round(best_val, 4))
