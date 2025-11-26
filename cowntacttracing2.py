n=int(input())
s=input()

posshole=False
holes=0
for i in range(n):
    if s[i]==1 and posshole==True:
        posshole=False
        hole+=1
    if i==n-1:
        break
    if s[i]==1 and s[i+1]==0:
        posshole=True
print(holes+1)
