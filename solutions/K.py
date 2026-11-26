"""
NWERC 2025 - Problem K: KIT Finding
Time Limit: 2.0s | Balloon: #ca3639 (Red)

Problem Summary:
Create an h x w word search grid containing only letters 'K', 'I', 'T'.
The grid must contain:
  - exactly k occurrences of 'K'
  - exactly i occurrences of 'I'
  - exactly t occurrences of 'T' (k + i + t = h * w)
  - EXACTLY ONE occurrence of the word "KIT" across all 8 directions
    (horizontal, vertical, diagonal, forwards, or backwards).
Output:
  The h lines with w characters forming the grid.

Test with:
  python nwerc.py test K
Submit with:
  python nwerc.py submit K
"""

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    h, w, k, i, t = map(int, input_data[:5])
    
    # TODO: Construct valid h x w grid
    # Grid must have exactly one "KIT" and exact counts of K, I, T.
    pass

if __name__ == '__main__':
    solve()
