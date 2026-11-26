"""
NWERC 2025 - Problem F: Fair Share
Time Limit: 3.0s | Balloon: #4f575c (Slate Gray)

Problem Summary:
n people each have a pair of values (a_i, b_i).
Find an index i (1 <= i <= n) of a person who can settle the bill fairly,
or output "impossible" if no such person exists.
If multiple valid solutions exist, output any one of them.

Test with:
  python nwerc.py test F
Submit with:
  python nwerc.py submit F
"""

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    it = iter(input_data)
    
    n = int(next(it))
    people = []
    for _ in range(n):
        a = int(next(it))
        b = int(next(it))
        people.append((a, b))
        
    # TODO: Find valid person index i (1-based) or output "impossible"
    print("impossible")

if __name__ == '__main__':
    solve()
