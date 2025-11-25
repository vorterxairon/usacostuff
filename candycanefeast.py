n, m = map(int, input().split())
cows = list(map(int, input().split()))
canes = list(map(int, input().split()))
for cane in canes:
    base = 0   # how much of this candy cane has been eaten from the bottom
    for i in range(n):
        if base >= cane:
            break  # cane fully eatenx
        reach = cows[i] - base
        if reach <= 0:
            continue  # cow can't reach remaining cane
        eat = min(reach, cane - base)
        base += eat
        cows[i] += eat
for i in cows:
    print(i)
