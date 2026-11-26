"""
NWERC 2025 - Problem E: Erratic Lights
Time Limit: 2.0s | Balloon: #7cbb5a (Green)

Problem Summary:
A string of n light bulbs, each coloured 'r' (red), 'g' (green), or 'b' (blue).
In each step, a bulb is chosen and its state transitions according to the problem rules.
Output:
  Expected number of steps until all bulbs are the same colour (or goal condition).
  Float output accepted within 10^-6 absolute or relative error.

Test with:
  python nwerc.py test E
Submit with:
  python nwerc.py submit E
"""

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    s = input_data[1]
    
    # TODO: Compute expected value / Markov chain / linear equations
    ans = 0.0
    print(f"{ans:.8f}")

if __name__ == '__main__':
    solve()
