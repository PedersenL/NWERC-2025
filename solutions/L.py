"""
NWERC 2025 - Problem L: Last Christmas
Time Limit: 1.0s | Balloon: #a487ba (Lavender)

Problem Summary:
n people each provide a list of their top 10 Christmas songs/artists.
Ranking rules:
  1. Primary: Total number of appearances across all lists.
  2. Tie-breaker: Number of #1 appearances, then #2, ..., then #10.
  3. If still tied: output "tie".
Otherwise output the name of the winning artist.

Test with:
  python nwerc.py test L
Submit with:
  python nwerc.py submit L
"""

import sys

def solve():
    lines = sys.stdin.read().splitlines()
    if not lines:
        return
    n = int(lines[0].strip())
    lists = [line.split() for line in lines[1:n+1] if line.strip()]
    
    # TODO: Count appearances and rank by tie-breakers
    # Output best artist name or "tie"
    pass

if __name__ == '__main__':
    solve()
