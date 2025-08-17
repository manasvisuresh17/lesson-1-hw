def multiply_single_iteration(N, M):
    """
    Multiplies N and M using direct multiplication.
    Time Complexity: O(1)
    Space Complexity: O(1)
    """
    return N * M

def multiply_n_iterations(N, M):
    """
    Multiplies N and M using a loop that runs N times.
    Adds M to result in each iteration.
    Time Complexity: O(N)
    Space Complexity: O(1)
    """
    result = 0
    for _ in range(N):
        result += M
    return result

# Example usage
N = 4
M = 6

print("Using single iteration:", multiply_single_iteration(N, M))
print("Using N iterations:", multiply_n_iterations(N, M))