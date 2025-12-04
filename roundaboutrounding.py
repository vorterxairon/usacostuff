t=int(input())
for _ in range(t):
    x=int(input())
    if x<=3:
        print(0)
        continue
    possiblenumbers=[]
    power=len(x)
    for i in range(2, power):