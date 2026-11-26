"""
NWERC 2025 - Problem H: Hasty Haul
Time Limit: 3.0s | Balloon: #008f4c (Emerald Green)

Problem Summary:
Multi-pass problem.
You are given t test cases. In each test case:
  h, w, k: height, width of room, and number of furniture pieces ('#').
  Grid of size h x w with '.' (empty) and '#' (furniture).
For each test case:
  If no valid strategy: output "risky"
  Otherwise: output r1 c1 r2 c2 (move furniture from (r1, c1) to (r2, c2))

Test with:
  python nwerc.py test H
Submit with:
  python nwerc.py submit H
"""

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    it = iter(input_data)
    
    t = int(next(it))
    for _ in range(t):
        h = int(next(it))
        w = int(next(it))
        k = int(next(it))
        grid = [next(it) for _ in range(h)]
        
        # TODO: Implement deterministic reversible strategy
        # Output "risky" or "r1 c1 r2 c2" (1-indexed)
        print("risky")

if __name__ == '__main__':
    solve()
