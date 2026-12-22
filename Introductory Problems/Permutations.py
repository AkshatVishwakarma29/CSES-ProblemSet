import sys
from collections import defaultdict, Counter, deque
from math import gcd, ceil, floor

input = sys.stdin.readline

def solve():
    n = int(input())
    if n==2 or n==3:
        print("NO SOLUTION")
        return

    if n%2==0:
        arr = list(range(2, n+1, 2)) + list(range(1, n+1, 2))
    else:
        arr = list(range(1, n+1, 2)) + list(range(2, n+1, 2))

    print(*arr)

if __name__ == "__main__":
    solve()