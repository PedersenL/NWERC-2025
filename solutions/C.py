"""
NWERC 2025 - Problem C: Canal Crossing
Time Limit: 4.0s | Balloon: #f8db46 (Yellow)

Problem Summary:
You are given a tree of n locations connected by n-1 streets with lengths w.
There are also m bridges connecting pairs of locations (a, b).
You must find the length of the shortest tour that:
  - Crosses each bridge at least once.
  - Uses each street at most once.
Output:
  The minimum tour length.

Test with:
  python nwerc.py test C
Submit with:
  python nwerc.py submit C
"""

import sys
sys.setrecursionlimit(200_000)

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    it = iter(input_data)
    
    n = int(next(it))
    adj = [[] for _ in range(n + 1)]
    for _ in range(n - 1):
        u = int(next(it))
        v = int(next(it))
        w = int(next(it))
        adj[u].append((v, w))
        adj[v].append((u, w))
        
    m = int(next(it))
    bridges = []
    for _ in range(m):
        a = int(next(it))
        b = int(next(it))
        bridges.append((a, b))
        
    # TODO: Implement shortest tour calculation
    ans = 0
    print(ans)

if __name__ == '__main__':
    solve()
