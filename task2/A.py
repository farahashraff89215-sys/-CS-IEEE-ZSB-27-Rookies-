
t = int(input())

for i in range(t):
    n = int(input())
    s = input()

    seen = []
    ans = 0

    for x in s:
        if x not in seen:
            ans += 2
            seen.append(x)
        else:
            ans += 1

    print(ans)
