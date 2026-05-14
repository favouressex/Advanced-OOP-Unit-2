"""Refactored shopping system aligned with SOLID principles.

SRP:
- Product and CartItem represent data.
- Order handles cart operations and total calculations.
- DiscountPolicy handles discount calculation.
- PaymentMethod hierarchy handles payment behavior.

OCP:
- New payment methods or discounts can be added via new classes
  without modifying existing core logic.

LSP:
- Any PaymentMethod subclass can replace PaymentMethod and be used
  safely by CheckoutService.

ISP:
- PaymentMethod defines one focused behavior: pay(amount).

DIP:
- CheckoutService depends on abstractions (PaymentMethod, DiscountPolicy),
  not concrete classes.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class Product:
    name: str
    price: float


@dataclass
class CartItem:
    product: Product
    quantity: int = 1

    def line_total(self) -> float:
        return self.product.price * self.quantity


class DiscountPolicy(ABC):
    @abstractmethod
    def apply(self, amount: float) -> float:
        """Return discounted total amount."""


class NoDiscount(DiscountPolicy):
    def apply(self, amount: float) -> float:
        return round(amount, 2)


class PercentageDiscount(DiscountPolicy):
    def __init__(self, percent: float):
        if not 0 <= percent <= 100:
            raise ValueError("Discount percent must be between 0 and 100")
        self.percent = percent

    def apply(self, amount: float) -> float:
        discounted = amount - (amount * self.percent / 100)
        return round(discounted, 2)


class FlatDiscount(DiscountPolicy):
    def __init__(self, amount_off: float):
        if amount_off < 0:
            raise ValueError("Flat discount cannot be negative")
        self.amount_off = amount_off

    def apply(self, amount: float) -> float:
        discounted = max(0.0, amount - self.amount_off)
        return round(discounted, 2)


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: float) -> None:
        """Process payment for the given amount."""


class CreditCardPayment(PaymentMethod):
    def pay(self, amount: float) -> None:
        print(f"Paid ${amount:.2f} via Credit Card")


class PayPalPayment(PaymentMethod):
    def pay(self, amount: float) -> None:
        print(f"Paid ${amount:.2f} via PayPal")


class CryptoPayment(PaymentMethod):
    def pay(self, amount: float) -> None:
        print(f"Paid ${amount:.2f} via Crypto Wallet")


class Order:
    def __init__(self):
        self._items: List[CartItem] = []

    def add_item(self, product: Product, quantity: int = 1) -> None:
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")
        self._items.append(CartItem(product=product, quantity=quantity))

    def subtotal(self) -> float:
        return round(sum(item.line_total() for item in self._items), 2)

    @property
    def items(self) -> List[CartItem]:
        return list(self._items)


class CheckoutService:
    def __init__(self, discount_policy: DiscountPolicy):
        self.discount_policy = discount_policy

    def total(self, order: Order) -> float:
        return self.discount_policy.apply(order.subtotal())

    def checkout(self, order: Order, payment_method: PaymentMethod) -> float:
        final_total = self.total(order)
        payment_method.pay(final_total)
        return final_total


def demo() -> None:
    order = Order()
    order.add_item(Product("Laptop", 1200.00), quantity=1)
    order.add_item(Product("Mouse", 50.00), quantity=2)

    print(f"Subtotal: ${order.subtotal():.2f}")

    ten_percent_discount = PercentageDiscount(10)
    checkout_service = CheckoutService(discount_policy=ten_percent_discount)

    total = checkout_service.checkout(order, PayPalPayment())
    print(f"Final total after discount: ${total:.2f}")

    crypto_total = checkout_service.checkout(order, CryptoPayment())
    print(f"Paid again with another method (demo): ${crypto_total:.2f}")


if __name__ == "__main__":
    demo()
