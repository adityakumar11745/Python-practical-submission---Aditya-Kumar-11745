# Name       : Aditya Kumar
# Roll No    : ERP : RU-25-11745
# Unit       : 2 - Collections, Modules & Functions
# Question   : 2.1 - Modular Retail Inventory & Billing System
import math
from datetime import datetime

import billing_utils as bu

inventory = {
    "P101": {"name": "Notebook (A4)", "price": 60.0, "stock": 50, "category": "Stationery"},
    "P102": {"name": "Gel Pen Pack", "price": 120.0, "stock": 40, "category": "Stationery"},
    "P201": {"name": "Rice 5kg", "price": 450.0, "stock": 20, "category": "Grocery"},
    "P202": {"name": "Olive Oil 1L", "price": 850.0, "stock": 15, "category": "Grocery"},
    "P301": {"name": "Bluetooth Speaker", "price": 2499.0, "stock": 8, "category": "Electronics"},
    "P302": {"name": "USB Cable", "price": 199.0, "stock": 60, "category": "Electronics"},
}
promo_categories = {"Electronics", "Beverages", "Toys"}     # categories on promotion
PROMO_OFF = 0.05                                           # extra 5% on promo items


def show_inventory():
    print(f"\n{'Code':<7}{'Item':<22}{'Price':>9}{'Stock':>7}  Category")
    print("-" * 60)
    for code, d in inventory.items():
        print(f"{code:<7}{d['name']:<22}{d['price']:>9.2f}{d['stock']:>7}  {d['category']}")


def main():
    cart = []                                  # list of (code, qty)
    print("=== RETAIL BILLING SYSTEM ===")
    show_inventory()
    print("\nEnter item code and quantity (blank code to finish).")
    while True:
        code = input("Item code: ").strip().upper()
        if not code:
            break
        if code not in inventory:
            print("  Unknown code.")
            continue
        try:
            qty = int(input("Quantity : "))
            if qty <= 0:
                raise ValueError
        except ValueError:
            print("  Quantity must be a positive integer.")
            continue
        if not bu.in_stock(inventory, code, qty):
            print(f"  Only {inventory[code]['stock']} in stock.")
            continue
        cart.append((code, qty))
        inventory[code]["stock"] -= qty

    if not cart:
        print("Cart empty. Exiting.")
        return

    purchased_categories = {inventory[c]["category"] for c, _ in cart}   # set
    promo_hit = purchased_categories & promo_categories                  # intersection
    not_promo = purchased_categories - promo_categories                  # difference

    subtotal, promo_discount = 0.0, 0.0
    now = datetime.now()
    print("\n" + "=" * 62)
    print(f"{'INVOICE':^62}")
    print(f"Date/Time: {now:%d-%b-%Y %H:%M:%S}   Invoice No: INV{now:%Y%m%d%H%M%S}")
    print("=" * 62)
    print(f"{'Item':<22}{'Qty':>5}{'Rate':>10}{'Amount':>12}")
    print("-" * 62)
    for code, qty in cart:
        d = inventory[code]
        amt = bu.line_total(d["price"], qty)
        subtotal += amt
        if d["category"] in promo_categories:
            promo_discount += amt * PROMO_OFF
        print(f"{d['name']:<22}{qty:>5}{d['price']:>10.2f}{amt:>12.2f}")
    print("-" * 62)

    rate, discount, taxable, gst, grand = bu.calculate_bill(subtotal, round(promo_discount, 2))
    print(f"{'Subtotal':<44}{subtotal:>12.2f}")
    print(f"{f'Tiered discount ({rate:.0%}) + promo':<44}{-discount:>12.2f}")
    print(f"{'Taxable value':<44}{taxable:>12.2f}")
    print(f"{f'GST ({bu.GST_RATE:.0%})':<44}{gst:>12.2f}")
    print(f"{'GRAND TOTAL (rounded up)':<44}{grand:>12.2f}")
    print("=" * 62)
    print("Categories purchased  :", ", ".join(sorted(purchased_categories)))
    print("Promotional categories:", ", ".join(sorted(promo_hit)) or "None")
    print("Non-promo categories  :", ", ".join(sorted(not_promo)) or "None")
    print(f"Total items bought    : {sum(q for _, q in cart)}  (sqrt-check: {math.sqrt(grand):.2f})")


if __name__ == "__main__":
    main()
