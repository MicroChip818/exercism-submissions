"""Functions to keep track and alter inventory."""


def frequency_map(items, inventory, operator):
    """Returns a dict containing updated frequencies of items.
    
    Parameters: 
        items (list): List of items to update the inventory with.
        inventory (dict): Dictionary of new or existing inventory.
        operator (str): Sign that determines whether to add or subtract from the inventory.

    Returns:
        dict: The new or updated inventory dictionary.
    """
    
    for item in items:
        if item in inventory:
            if inventory[item] == 0 and operator == "-":
                continue
            inventory[item] += 1 if operator == "+" else -1
        elif operator == "+":
            inventory[item] = 1

    return inventory


def create_inventory(items):
    """Create a dict that tracks the amount (count) of each element on the `items` list.

    Parameters:
        items (list): Items to create an inventory from.

    Returns:
        dict: The inventory dictionary.
    """

    return frequency_map(items, {}, "+")


def add_items(inventory, items):
    """Add or increment items in inventory using elements from the items `list`.

    Parameters:
        inventory (dict): Dictionary of existing inventory.
        items (list): List of items to update the inventory with.

    Returns:
        dict: The inventory updated with the new items.
    """

    return frequency_map(items, inventory, "+")


def decrement_items(inventory, items):
    """Decrement items in inventory using elements from the `items` list.

    Parameters:
        inventory (dict): Inventory dictionary.
        items (list): List of items to decrement from the inventory.

    Returns:
        dict: Updated inventory with items decremented.
    """

    return frequency_map(items, inventory, "-")


def remove_item(inventory, item):
    """Remove item from inventory if it matches `item` string.

    Parameters:
        inventory (dict): Inventory dictionary.
        item (str): Item to remove from the inventory.

    Returns:
        dict: Updated inventory with item removed. Current inventory if item does not match.
    """

    if item in inventory:
        del inventory[item]
    return inventory


def list_inventory(inventory):
    """Create a list containing only available (item_name, item_count > 0) pairs in inventory.

    Parameters:
        inventory (dict): An inventory dictionary.

    Returns:
        list[tuple]: List of key, value tuples from the inventory dictionary.
    """

    return [(item, frequency) for item, frequency in inventory.items() if frequency > 0]