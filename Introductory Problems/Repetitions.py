import sys
from collections import defaultdict, Counter, deque
from math import gcd, ceil, floor

input = sys.stdin.readline

def solve():
    s = input()
    l = 0
    ans = 1
    c = 'A'
    for i in s:
        if i==c:
            l+=1
        else:
            l=1
            c=i
        ans = max(l , ans)


    print(ans)

    

if __name__ == "__main__":
    solve()