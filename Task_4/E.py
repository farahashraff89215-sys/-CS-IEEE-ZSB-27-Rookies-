import sys

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    for i in range(1, t + 1):
        n = int(data[i])
        if n % 2 == 1:
            out.append("0")
        else:
            out.append(str(n // 4 + 1))
    print("\n".join(out))

main()