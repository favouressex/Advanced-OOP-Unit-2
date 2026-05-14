"""Initial poor design for a shopping system.

This version intentionally violates several SOLID principles:
- SRP: Order manages cart, totals, discounts, and payments.
- OCP: Adding payment methods requires editing Order.pay().
- DIP: High-level Order depends on payment details directly.
"""


class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price


class Order:
    def __init__(self):
        self.items = []
        self.discount_percent = 0.0

    def add_item(self, item: Product):
        self.items.append(item)

    def apply_discount(self, percent: float):
        self.discount_percent = percent

    def calculate_total(self) -> float:
        subtotal = sum(item.price for item in self.items)
        discount_value = subtotal * (self.discount_percent / 100)
        return round(subtotal - discount_value, 2)

    def pay(self, payment_type: str):
        if payment_type == "credit":
            print("Processing credit card payment...")
        elif payment_type == "paypal":
            print("Processing PayPal payment...")
        elif payment_type == "crypto":
            print("Processing crypto wallet payment...")
        else:
            raise ValueError(f"Unsupported payment type: {payment_type}")


if __name__ == "__main__":
    order = Order()
    order.add_item(Product("Laptop", 1200.00))
    order.add_item(Product("Mouse", 50.00))
    order.apply_discount(10)

    print(f"Total after discount: ${order.calculate_total()}")
    order.pay("paypal")
