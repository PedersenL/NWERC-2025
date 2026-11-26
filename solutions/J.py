"""
NWERC 2025 - Problem J: Juggling Keys
Time Limit: 5.0s | Balloon: #00ade6 (Cyan)

Problem Summary:
n people, m keys, and q trips.
Each trip specifies person p, start time s, and return time e.
Output:
  A binary string of length q where the i-th char is '1' if the person takes a key,
  or '0' if they do not, ensuring no one gets locked out.
  If impossible, output "impossible".

Test with:
  python nwerc.py test J
Submit with:
  python nwerc.py submit J
"""

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    it = iter(input_data)
    
    n = int(next(it))
    m = int(next(it))
    q = int(next(it))
    
    trips = []
    for _ in range(q):
        p = int(next(it))
        s = int(next(it))
        e = int(next(it))
        trips.append((p, s, e))
        
    # TODO: Graph / 2-SAT / interval scheduling
    # Output binary string of length q or "impossible"
    print("impossible")

if __name__ == '__main__':
    solve()
