import sys
from collections import defaultdict, Counter, deque
from math import gcd, ceil, floor

input = sys.stdin.readline

def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    su = 0
    for i in arr:
        su += i
    ns = n*(n+1)//2
    print(ns-su)
    
if __name__ == "__main__":
    solve()