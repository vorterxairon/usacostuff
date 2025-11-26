T=int(input())
for _ in range(T):
    n=int(input())
    opinions=list(map(int, input().split()))
    ans=set()
    if n==2:
        x=opinions[0]
        y=opinions[1]
        if x==y:
            print(x)
            continue
        else:
            print(-1)
            continue
    for i in range(n-2):
        x=opinions[i]
        y=opinions[i+1]
        z=opinions[i+2]
        if x==z:
            ans.add(x)
        elif x==y:
            ans.add(x)
        elif y==z:
            ans.add(y)
    if ans==set():
        print(-1)
    else:
        print(*sorted(ans))
