"""Two small reusable functions."""

def square(n):
    """Return the square of a number."""
    return n * n

def is_even(n):
    """Return True if n is even, otherwise False."""
    return n % 2 == 0

print(square(4))   # 16
print(is_even(8))  # True
