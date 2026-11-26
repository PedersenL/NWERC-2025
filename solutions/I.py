"""
NWERC 2025 - Problem I: Illuminated Stalls
Time Limit: 8.0s | Balloon: #59317c (Deep Purple)

Problem Summary:
Given t test cases. In each test case:
  n line segments (neon lights) given as (x1, y1, x2, y2).
Determine if it is possible to form a square by moving and/or rotating at most ONE light.
Output: "yes" or "no" for each test case.

Test with:
  python nwerc.py test I
Submit with:
  python nwerc.py submit I
"""

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    it = iter(input_data)
    
    t = int(next(it))
    for _ in range(t):
        n = int(next(it))
        segments = []
        for _ in range(n):
            x1 = int(next(it))
            y1 = int(next(it))
            x2 = int(next(it))
            y2 = int(next(it))
            segments.append((x1, y1, x2, y2))
            
        # TODO: Check if moving/rotating at most 1 segment can form a square
        print("no")

if __name__ == '__main__':
    solve()
