n,q=map(int, input().split())
booleans=input().split()
for i in range(0,n, 2):
    if booleans[i]=="true":
        booleans[i]="True"
    else:
        booleans[i]="False"
#print(booleans)
ans=""
for x in range(q):
    l, r, want=input().split()
    l=int(l)
    r=int(r)
    if want=="true":
        want=True
    else:
        want=False
    obooleans=booleans.copy()
    booleans[l-1:r]=["True"]
    if eval(" ".join(booleans))==want:
        ans+="Y"
        booleans=obooleans
        continue
    else:
        booleans[l-1:r]=["False"]
        if eval(" ".join(booleans))==want:
            ans+="Y"
            booleans=obooleans
        else:
            ans+="N"
            booleans=obooleans
print(ans)
