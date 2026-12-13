
"""Basic inventory operations."""


def sell_stock(inventory, item, quantity):
    """
    Sell quantity units of an item.
    Return the updated quantity.
    """
    if quantity < 0:
        raise ValueError("quantity must be positive")

    if item not in inventory:
        raise KeyError(item)

    if inventory[item] < quantity:
        raise ValueError("not enough stock")

    inventory[item] = inventory[item] - quantity
    return inventory[item]


def low_stock_items(inventory, threshold=5):
    """Return item names at or below threshold, sorted alphabetically."""
    return [
        item
        for item, quantity in inventory.items()
        if quantity < threshold
    ].sort()
