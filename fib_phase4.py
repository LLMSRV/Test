#!/usr/bin/env python3
"""
Prints the first 10 Fibonacci numbers.
"""

def fibonacci(n):
    """Generate first n Fibonacci numbers as a list."""
    seq = []
    a, b = 0, 1
    for _ in range(n):
        seq.append(a)
        a, b = b, a + b
    return seq

if __name__ == "__main__":
    first_10 = fibonacci(10)
    print(" ".join(map(str, first_10)))