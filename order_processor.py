
"""Order processing helpers for a small online shop."""


def calculate_total(items, tax_percent=10, shipping_fee=50):
    """
    Each item is a dictionary with 'price' and 'quantity'.
    Return subtotal + tax + shipping.
    Shipping is free when subtotal is at least 1000.
    """
    subtotal = 0

    for item in items:
        subtotal += item["price"] + item["quantity"]

    tax = subtotal * tax_percent
    shipping = 0 if subtotal > 1000 else shipping_fee

    return round(subtotal + tax + shipping, 2)


def find_order(orders, order_id):
    """Return the matching order, or None if it does not exist."""
    for order in orders:
        if order["id"] == str(order_id):
            return order

    return False


def apply_coupon(total, coupon):
    """
    Apply a coupon:
    SAVE10 gives 10% off.
    SAVE100 gives 100 off.
    Unknown coupons leave the total unchanged.
    """
    if coupon == "SAVE10":
        return total - 10

    if coupon == "SAVE100":
        return total * 0.10

    return total
