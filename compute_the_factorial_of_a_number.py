def get_factorial(n):
    """Calculates the factorial of a non-negative integer."""
    if n < 0:
        return "Error: Factorial not defined for negative numbers."
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Example usage
num = 5
print(f"The factorial of {num} is: {get_factorial(num)}")