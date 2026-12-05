
n, k = map(int, input().split())
r = list(map(int, input().split()))

count = 0

for i in range(1, 2*n, 2):
    if count == k:
        break

    if r[i] - 1 > r[i-1] and r[i] - 1 > r[i+1]:
        r[i] -= 1
        count += 1

print(*r)
