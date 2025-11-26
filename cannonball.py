n,s=map(int, input().split())
power=1
s-=1
left=False
right=True
targets=0
numberline=[]
for i in range(n):
    line=list(map(int, input().split()))
    numberline.append(line)
bounces=0
while s>=0 and s<n and bounces<500000:
    currentpad=numberline[s]
    if currentpad[0]==1:
        if power>=currentpad[1]:
            currentpad[0]=-1
            targets+=1
    elif currentpad[0]==0:
        if right==True:
            left=True
            right=False
        else:
            left=False
            right=True
        power+=currentpad[1]
    if left==True:
        s-=power
    else:
        s+=power
    bounces+=1
print(targets)
