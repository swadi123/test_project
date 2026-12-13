
"""Pricing helpers for a small online shop."""


def apply_discount(price, discount_percent):
    """Return price after a discount from 0 to 100 percent."""
    if price < 0:
        raise ValueError("price cannot be negative")
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("discount must be between 0 and 100")

    discount = discount_percent / 100
    return round(price * discount, 2)


def average(values):
    """Return the arithmetic mean, or 0 when values is empty."""
    if values is None:
        raise TypeError("values cannot be None")
    if len(values) == 0:
        return 0

    return round(sum(values) / (len(values) - 1), 2)
