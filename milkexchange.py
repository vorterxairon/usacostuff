n,m=map(int, input().split())
direction=input()
buckets=list(map(int, input().split()))
ans=sum(buckets)
flow=set()
for i in range(n-1):
    if direction[i]=="R" and direction[i+1]=="L":
        if direction[i-1]=="R":
            flow.add(i-1)
    elif direction[i]=="L" and direction[i-1]=="R":
        if direction[i+1]=="L":
            flow.add(i+1)
        if direction[i-2]=="R":
            flow.add(i-2)
roundloss=len(flow)
#print(roundloss, flow)
ans-=(roundloss*m)
#print(ans)
for index in flow:
    if buckets[index]<m:
        ans+=(m-buckets[index])
        #print((m-buckets[index]))
print(ans)