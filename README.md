# Online Shopping System: From Bad Design to SOLID

This mini project demonstrates:
- Add products to cart
- Calculate total price
- Apply discounts
- Process payments

## Files

- `initial_bad_design.py`: intentionally poor design with SOLID violations.
- `refactored_solid.py`: refactored design following SOLID principles.

## Run

```bash
python3 initial_bad_design.py
python3 refactored_solid.py
```

## What Improved

1. **SRP**
   - Before: `Order` handled items, discounts, totals, and payments.
   - After: responsibilities split between `Order`, `DiscountPolicy`, and `PaymentMethod`/`CheckoutService`.

2. **OCP**
   - Before: every new payment method required editing conditional logic.
   - After: add a new `PaymentMethod` subclass, no core changes needed.

3. **LSP**
   - Any `PaymentMethod` subclass (`CreditCardPayment`, `PayPalPayment`, `CryptoPayment`) can be substituted safely.

4. **ISP**
   - `PaymentMethod` interface is small and focused (`pay(amount)`).

5. **DIP**
   - `CheckoutService` depends on abstractions (`DiscountPolicy`, `PaymentMethod`) instead of concrete implementations.
