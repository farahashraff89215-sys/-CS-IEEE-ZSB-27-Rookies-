import sys
from math import gcd

def main():
    X = int(sys.stdin.read().split()[0])
    best = 1
    a = 1
    while a * a <= X:
        if X % a == 0 and gcd(a, X // a) == 1:
            best = a
        a += 1
    print(best, X // best)

main()