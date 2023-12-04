#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        self.discount = discount
        self.total = 0
        self.items = []
        self.last_transaction_amount = 0

    def add_item(self, title, price, quantity=1):
        item_cost = price * quantity
        self.total += item_cost
        self.last_transaction_amount = item_cost
        self.items.extend([title] * quantity)

    def apply_discount(self):
        if self.discount > 0:
            discount_amount = (self.discount / 100) * self.total
            self.total -= discount_amount
        else:
            print("There is no discount to apply.")

    def void_last_transaction(self):
        # Subtract the last transaction amount from the total
        self.total -= self.last_transaction_amount
        # Clear the last transaction amount
        self.last_transaction_amount = 0
        

# Example usage:
register = CashRegister(discount=20)
register.add_item("eggs", 0.98)
register.apply_discount()

print(register.total)  # Output: 0.784 (20% discount on 0.98)