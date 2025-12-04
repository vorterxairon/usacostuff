t = int(input())
for _ in range(t):
    n = int(input())
    h = list(map(int, input().split()))

    numbers = list(range(1, n + 1))

    if n == 2:
        if h[0] == 2:
            print(-1)
        else:
            print("1 2")
        continue

    if h[-1] != 1:
        print(-1)
        continue


    if h.count(1)==1:
        missing = []
        s = set(h)
        for i in numbers:
            if i not in s:
                missing.append(i)

        if len(missing)!=1:
            print(-1)
            continue
        h.reverse()
        ans = list(h)
        ans.append(missing[0])
        print(*ans)
        continue


    me = []
    s = set(h)
    #print(numbers, s)
    for i in numbers:
        if i not in s:
            me.append(i)

    if len(me) != 2:
        print(-1)
        continue

    a, b = me
    ans = [""] * n


    if a > b:
        ans[-1] = str(a)
        ans[0]  = str(b)
    else:
        ans[-1] = str(b)
        ans[0]  = str(a)

    # remove trailing 1
    h = h[:-1]

    hi = 0
    ti = n - 1

    # fill middle
    for i in range(n-2):
        head = int(ans[hi])
        tail = int(ans[ti])

        if head > tail:
            hi += 1
            ans[hi] = str(h[i])
        else:
            ti -= 1
            ans[ti] = str(h[i])

    print(*ans)
