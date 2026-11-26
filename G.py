h, w = map(int, input().split())

r = []
c = []

for i in range(h):
    s = input()

    for j in range(w):
        if s[j] == 'o':
            r.append(i)
            c.append(j)

ans = abs(r[0] - r[1]) + abs(c[0] - c[1])

print(ans)