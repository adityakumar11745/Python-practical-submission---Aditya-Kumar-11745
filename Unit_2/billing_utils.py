# Name       : Aditya Kumar
# Roll No    : ERP : RU-25-11745
# Unit       : 2 - Collections, Modules & Functions
# Question   : 2.1 - Helper module (billing_utils.py)
import math

GST_RATE = 0.18


def tiered_discount_rate(subtotal):
    """Return discount rate based on cart subtotal."""
    if subtotal >= 5000:
        return 0.15
    if subtotal >= 2000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def line_total(price, qty):
    return round(price * qty, 2)


def calculate_bill(subtotal, promo_discount=0.0):
    """Return (discount_rate, discount_amount, taxable, gst, grand_total)."""
    rate = tiered_discount_rate(subtotal)
    discount = round(subtotal * rate + promo_discount, 2)
    taxable = round(subtotal - discount, 2)
    gst = round(taxable * GST_RATE, 2)
    grand = math.ceil(taxable + gst)          # round bill up to next rupee
    return rate, discount, taxable, gst, grand


def in_stock(inventory, code, qty):
    return code in inventory and inventory[code]["stock"] >= qty
