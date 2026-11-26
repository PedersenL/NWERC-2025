"""
NWERC 2025 - Problem A: Arcade Crane
Time Limit: 2.0s | Balloon: #a3b48d (Olive Green)

Problem Summary:
You have n plushies with distinct cuteness values 1 to n in a row.
With one operation, you can take 3 consecutive plushies starting at index i
and re-insert them starting at index j (1-based indices).
Goal: Sort the plushies in increasing order using at most 5000 operations.
Output:
  q (number of operations)
  q lines with: i j

Test with:
  python nwerc.py test A
Submit with:
  python nwerc.py submit A
"""

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    it = iter(input_data)
    
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    
    moves = []
    
    # TODO: Implement your sorting algorithm here using at most 5000 operations.
    # Each operation grabs 3 consecutive items at index i and puts them at index j (1-indexed).
    #
    # Example move:
    # moves.append((i, j))
    
    # Output the result
    print(len(moves))
    for i, j in moves:
        print(f"{i} {j}")

if __name__ == '__main__':
    solve()
