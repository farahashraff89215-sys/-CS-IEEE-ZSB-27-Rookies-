
n = int(input())

prev = []

for i in range(n):
    current = [1]

    for j in range(1, i):
        current.append(prev[j-1] + prev[j])

    if i > 0:
        current.append(1)

    print(*current)

    prev = current
