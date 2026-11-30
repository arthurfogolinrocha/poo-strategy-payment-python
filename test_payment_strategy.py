import unittest
from payment_strategy import (
    Checkout,
    CreditCardPayment,
    PayPalPayment,
    PixPayment,
)


class TestPaymentStrategy(unittest.TestCase):
    def test_pix_payment(self):
        checkout = Checkout(PixPayment())
        result = checkout.process_order(150.00)
        self.assertEqual(result, "Payment of R$ 150.00 processed via PIX.")

    def test_credit_card_payment(self):
        checkout = Checkout(CreditCardPayment())
        result = checkout.process_order(300.00)
        self.assertEqual(result, "Payment of R$ 300.00 processed via Credit Card.")

    def test_paypal_payment(self):
        checkout = Checkout(PayPalPayment())
        result = checkout.process_order(89.90)
        self.assertEqual(result, "Payment of R$ 89.90 processed via PayPal.")

    def test_switch_strategy_at_runtime(self):
        checkout = Checkout(PixPayment())
        self.assertIn("PIX", checkout.process_order(50.00))

        checkout.set_payment_strategy(CreditCardPayment())
        self.assertIn("Credit Card", checkout.process_order(120.50))

        checkout.set_payment_strategy(PayPalPayment())
        self.assertIn("PayPal", checkout.process_order(75.00))

    def test_invalid_amount_raises_error(self):
        checkout = Checkout(PixPayment())
        with self.assertRaises(ValueError):
            checkout.process_order(0)
        with self.assertRaises(ValueError):
            checkout.process_order(-25.00)


if __name__ == "__main__":
    unittest.main()
