def generate_fibonacci(count):
    """Generates a list containing the first 'count' Fibonacci numbers."""
    if count <= 0:
        return []
    elif count == 1:
        return [0]
    
    sequence = [0, 1]
    while len(sequence) < count:
        next_val = sequence[-1] + sequence[-2]
        sequence.append(next_val)
    return sequence

# Example usage
print(f"Fibonacci sequence (10 terms): {generate_fibonacci(10)}")