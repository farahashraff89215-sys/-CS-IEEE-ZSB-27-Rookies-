
h1, h2, h3, w1, w2, w3 = map(int, input().split())

ans = 0

for a in range(1, h1 - 1):
    for b in range(1, h1 - a):
        c = h1 - a - b

        for d in range(1, h2 - 1):
            for e in range(1, h2 - d):
                f = h2 - d - e

                g = w1 - a - d
                h = w2 - b - e
                i = h3 - g - h

                if g > 0 and h > 0 and i > 0:
                    if c + f + i == w3:
                        ans += 1

print(ans)
