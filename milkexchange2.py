n,m=map(int, input().split())
direction=input()
buckets=list(map(int, input().split()))
ans=sum(buckets)
giving = [-1] * n
for i in range(n):
    if direction[i]=="R":
        giving[(i+1)%n]+=1
    else:
        giving[(i-1) % n] += 1
for i in range(n):
    if giving[i]==-1:
        idx=i
        bigbucket=0
        change=0
        if direction[i]=="R":
         x   change=1
        else:
            change=-1
        while(direction[idx%n]==direction[i] and giving[idx%n]!=1):
            bigbucket+=buckets[idx%n]
            idx+=change
        ans-=min(bigbucket, m)
print(ans)