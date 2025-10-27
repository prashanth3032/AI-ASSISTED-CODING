"""Utility functions for arithmetic sequences."""

from typing import Final


def sum_first_n(n: int) -> int:
    """Return the sum of the first N natural numbers (1 + 2 + ... + N).

    The function uses the closed-form formula n * (n + 1) // 2 for O(1) time.

    Args:
        n: The count of natural numbers to sum. Must be a non-negative integer.

    Returns:
        The sum as an integer.

    Raises:
        TypeError: If n is not an int.
        ValueError: If n is negative.
    """
    if not isinstance(n, int):
        raise TypeError("n must be an int")
    if n < 0:
        raise ValueError("n must be non-negative")

    # Using Gauss's formula
    return n * (n + 1) // 2


DEFAULT_EXAMPLE_N: Final[int] = 10


if __name__ == "__main__":
    example_n = DEFAULT_EXAMPLE_N
    print(f"Sum of first {example_n} natural numbers is {sum_first_n(example_n)}")