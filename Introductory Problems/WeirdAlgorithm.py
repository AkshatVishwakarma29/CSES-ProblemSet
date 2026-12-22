import sys
from collections import defaultdict, Counter, deque
from math import gcd, ceil, floor

input = sys.stdin.readline

def solve():
    n = int(input())
    print(n)
    while n!=1:
        if n%2==0:
            n//=2
        else:
            n = 3*n + 1
        print(n)

if __name__ == "__main__":
    solve()