import math
time = int(input())

def solve():
    n = int(input())
    h = list(map(int, input().split()))
    a = list(map(int, input().split()))
    t = list(map(int, input().split()))

    if n == 1:
        return 0

    order = list(range(n))
    order.sort(key=lambda x: t[x])

    maxdays = 0

    for i in range(n-1):
        idx_small = order[i+1]   
        idx_big = order[i]   

        hi = h[idx_small]
        ai = a[idx_small]
        hj = h[idx_big] 
        aj = a[idx_big]
        if hi<hj and ai > aj:
            need = math.ceil((hi - hj+1) // (aj - ai))
            if need >= maxdays:
                maxdays = need
    for i in range(n):
        h[i]+=maxdays*a[i]
    for idx in range(n-1):
        i=order[idx]
        j=order[idx+1]
        if h[i]<=h[j]:
            return -1
    return maxdays

for _ in range(time):
    print(solve())
