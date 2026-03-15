import math

with open("cofe.txt") as f:
    for line in f:
        line = line.strip()

        try:
            n = int(line)
        except:
            continue
        
        if n < 2:
            continue
            
        is_prime = True
        for i in range(2, int(math.sqrt(n)) + 1):
            if n % i == 0:
                is_prime = False
                break
        
        if is_prime:
            print(f'{n} "1 * {n}"')