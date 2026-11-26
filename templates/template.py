import sys

# Increase recursion depth for deep graph/tree traversals
sys.setrecursionlimit(200_000)

def solve():
    # Read all tokens from standard input (ICPC standard fast I/O)
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    # Iterator over tokens
    it = iter(input_data)
    
    # Example:
    # n = int(next(it))
    # a = [int(next(it)) for _ in range(n)]
    
    pass

if __name__ == '__main__':
    solve()
