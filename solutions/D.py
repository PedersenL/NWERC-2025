"""
NWERC 2025 - Problem D: Dreamcatcher
Time Limit: 1.0s | Balloon: #edc0d2 (Pink)

Problem Summary:
Given n (3 <= n <= 10^9), the number of vertices evenly spaced on a circle.
You choose a step k (2 <= k < n/2) such that gcd(n, k) = 1 to form a star polygon {n/k}.
Goal: Output the step k that maximizes the area of the star polygon.
If multiple k achieve the maximum, any valid one is accepted.

Test with:
  python nwerc.py test D
Submit with:
  python nwerc.py submit D
"""

import sys
import math
input = sys.stdin.readline
def solve():
    line = input()
    if not line:
        return
    n = int(line)
    
    # TODO: Find k (2 <= k < n/2) with gcd(n, k) == 1 maximizing area
    for k in range(n//2 + 1,0,-1):
      if math.gcd(n,k) == 1:
        # l = reps * d
        # if l > maxim:
        #   maxk = k
        #   maxim = l
        print(k)
        return

if __name__ == '__main__':
    solve()
