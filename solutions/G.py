"""
NWERC 2025 - Problem G: Group Photo
Time Limit: 4.0s | Balloon: #e99c34 (Orange)

Problem Summary:
n people with heights given as a permutation of 1 to n.
Find the minimum number of moves/operations to rearrange them
into the desired group photo order.

Test with:
  python nwerc.py test G
Submit with:
  python nwerc.py submit G
"""

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    a = [int(x) for x in input_data[1:n+1]]
    
    # TODO: Longest Increasing Subsequence (LIS) or Fenwick/Segment Tree
    ans = 0
    print(ans)

if __name__ == '__main__':
    solve()
