import sys
from collections import defaultdict, Counter, deque
from math import gcd, ceil, floor

input = sys.stdin.readline

def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    ans= 0
    for i in range(1 , len(arr)):
        if arr[i]<arr[i-1]:
            ans+=(arr[i-1]-arr[i])    
            arr[i] = arr[i-1]
        
    print(ans)


if __name__ == "__main__":
    solve()