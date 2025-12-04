n, q=map(int, input().split())
c=list(map(int, input().split()))
t=list(map(int, input().split()))
differences=[]
for i in range(n):
    differences.append(c[i]-t[i])
differences=sorted(differences, reverse=True)
for i in range(q):
    v, s=map(int, input().split())
    if differences[v-1]>s:
        print("YES")
    else:
        print("NO")
