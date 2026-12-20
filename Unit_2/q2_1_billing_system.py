# Name: Yash Kumar Nirmalkar
# Roll Number (ERP): RU-25-11628
# Section: B
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.1 - Modular Retail Inventory & Billing System

import math
import datetime

import billing_utils as bu

inventory = {
    "P101": {"name": "Notebook", "price": 60.0, "stock": 100, "category": "Stationery"},
    "P102": {"name": "Gel Pen Pack", "price": 120.0, "stock": 50, "category": "Stationery"},
    "P201": {"name": "Rice 5kg", "price": 350.0, "stock": 40, "category": "Grocery"},
    "P202": {"name": "Cooking Oil 1L", "price": 180.0, "stock": 30, "category": "Grocery"},
    "P301": {"name": "Headphones", "price": 1499.0, "stock": 10, "category": "Electronics"},
    "P302": {"name": "USB Cable", "price": 249.0, "stock": 25, "category": "Electronics"},
}
promo_items = {"P102", "P202", "P302"}          # set of promotional item codes


def main():
    cart = []
    while True:
        print("\n1. View inventory  2. Add to cart  3. Checkout  0. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            bu.show_inventory(inventory)
        elif choice == "2":
            code = input("Item code: ").strip().upper()
            try:
                qty = int(input("Quantity: "))
            except ValueError:
                print("Invalid quantity.")
                continue
            ok, msg = bu.add_to_cart(inventory, cart, code, qty)
            print(msg)
        elif choice == "3":
            if not cart:
                print("Cart is empty.")
                continue
            print_invoice(cart)
            break
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def print_invoice(cart):
    now = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    print("\n" + "=" * 56)
    print(f"{'TAX INVOICE':^56}")
    print(f"Date/Time: {now}")
    print("=" * 56)
    print(f"{'Item':<18}{'Qty':>5}{'Rate':>10}{'Amount':>12}")
    print("-" * 56)

    subtotal = 0.0
    categories = set()
    bought_codes = set()
    for line in cart:
        item = inventory[line["code"]]
        amount = item["price"] * line["qty"]
        subtotal += amount
        categories.add(item["category"])
        bought_codes.add(line["code"])
        print(f"{item['name']:<18}{line['qty']:>5}{item['price']:>10.2f}{amount:>12.2f}")

    rate = bu.tiered_discount_rate(subtotal)
    discount = subtotal * rate
    taxable = subtotal - discount
    gst = bu.calculate_gst(taxable)
    grand_total = math.ceil(taxable + gst)           # round up to next rupee

    print("-" * 56)
    print(f"{'Subtotal':<38}{subtotal:>18.2f}")
    print(f"{'Discount (' + str(int(rate * 100)) + '%)':<38}{-discount:>18.2f}")
    print(f"{'GST (18%)':<38}{gst:>18.2f}")
    print(f"{'GRAND TOTAL':<38}{grand_total:>18.2f}")
    print("=" * 56)
    print("Unique categories purchased :", sorted(categories))
    print("Promotional items bought    :", sorted(bought_codes & promo_items) or "None")
    print("Promotional items not bought:", sorted(promo_items - bought_codes) or "None")
    print("Thank you for shopping!")


if __name__ == "__main__":
    main()
