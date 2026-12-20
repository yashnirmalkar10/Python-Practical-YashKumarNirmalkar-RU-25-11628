# Name: Yash Kumar Nirmalkar
# Roll Number (ERP): RU-25-11628
# Section: B
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.1 - Helper module (billing_utils.py)

GST_RATE = 0.18


def show_inventory(inventory):
    print(f"\n{'Code':<7}{'Item':<18}{'Category':<13}{'Price':>8}{'Stock':>7}")
    print("-" * 53)
    for code, item in inventory.items():
        print(f"{code:<7}{item['name']:<18}{item['category']:<13}{item['price']:>8.2f}{item['stock']:>7}")


def add_to_cart(inventory, cart, code, qty):
    """Add an item to the cart list. Returns (success, message)."""
    if code not in inventory:
        return False, "Invalid item code."
    if qty <= 0:
        return False, "Quantity must be positive."
    if qty > inventory[code]["stock"]:
        return False, f"Only {inventory[code]['stock']} in stock."
    inventory[code]["stock"] -= qty
    cart.append({"code": code, "qty": qty})
    return True, f"Added {qty} x {inventory[code]['name']}."


def tiered_discount_rate(subtotal):
    if subtotal >= 5000:
        return 0.15
    elif subtotal >= 2000:
        return 0.10
    elif subtotal >= 1000:
        return 0.05
    return 0.0


def calculate_gst(amount, rate=GST_RATE):
    return amount * rate
