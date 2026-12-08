import sys

def solve(n):
    a = -1
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            a = i
            n //= i
            break
    if a == -1:
        return "NO"

    for b in range(a + 1, int(n ** 0.5) + 1):
        if n % b == 0:
            c = n // b
            if c >= 2 and c != b and c != a:
                return f"YES\n{a} {b} {c}"
    return "NO"

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    for i in range(1, t + 1):
        out.append(solve(int(data[i])))
    print("\n".join(out))

main()