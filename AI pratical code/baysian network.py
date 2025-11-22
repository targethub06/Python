def burglary_inference(j=True, m=True):
    # CPTs
    
    P_B = {True: 0.001, False: 0.999}
    P_E = {True: 0.002, False: 0.998}
    
    P_A = {
        (True,  True): 0.95,
        (True,  False): 0.94,
        (False, True): 0.29,
        (False, False): 0.001
    }
    
    P_J = {True: 0.90, False: 0.05}
    P_M = {True: 0.70, False: 0.01}
    
    result = {True: 0, False: 0}
    
    for B in [True, False]:
        for E in [True, False]:
            for A in [True, False]:

                # Joint probability
                p = (
                    P_B[B] *
                    P_E[E] *
                    (P_A[(B, E)] if A else 1 - P_A[(B, E)]) *
                    (P_J[A] if j else 1 - P_J[A]) *
                    (P_M[A] if m else 1 - P_M[A])
                )
                result[B] += p
                
    total = result[True] + result[False]
    return {True: result[True]/total, False: result[False]/total}
print(burglary_inference(True, True))
