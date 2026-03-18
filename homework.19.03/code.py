import math

def uslovie(n):
    if n == 1:
        return 1
    
    count = 0
    
    for i in range(1, math.isqrt(n) + 1):
        if n % i == 0:
            if i * i == n:
                count += 1
            else:
                count += 2
    return count

with open("data.txt", "r") as f:
    data = [int(x) for x in f.read().split()]

n = len(data)
natural_check = -1
count = 0

for i in range(n):
    for j in range(i + 2, n):
        a = data[i]
        b = data[j]
        
        summa = a + b
        proizvedenie = a * b

        if summa % 3 != 0:
            continue
            
        if uslovie(proizvedenie) < 5:
            continue
            
        count += 1
        
        if summa > natural_check:
            natural_check = summa

with open("result.txt", "w") as f:
    if count == 0:
        f.write(f"{count} 0")
    else:
        f.write(f"{count} {natural_check}")

print(f"{count} {natural_check}")