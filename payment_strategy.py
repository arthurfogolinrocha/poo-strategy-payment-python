from abc import ABC, abstractmethod


# 1. Strategy Interface
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: float) -> str:
        pass


# 2. Concrete Strategies
class PixPayment(PaymentStrategy):
    def pay(self, amount: float) -> str:
        message = f"Payment of R$ {amount:.2f} processed via PIX."
        print(message)
        return message


class CreditCardPayment(PaymentStrategy):
    def pay(self, amount: float) -> str:
        message = f"Payment of R$ {amount:.2f} processed via Credit Card."
        print(message)
        return message


class PayPalPayment(PaymentStrategy):
    def pay(self, amount: float) -> str:
        message = f"Payment of R$ {amount:.2f} processed via PayPal."
        print(message)
        return message


# 3. Context
class Checkout:
    def __init__(self, strategy: PaymentStrategy):
        self._payment_strategy = strategy

    def set_payment_strategy(self, strategy: PaymentStrategy) -> None:
        self._payment_strategy = strategy

    def process_order(self, amount: float) -> str:
        if amount <= 0:
            raise ValueError("Payment amount must be greater than zero.")
        return self._payment_strategy.pay(amount)


if __name__ == "__main__":
    checkout = Checkout(PixPayment())
    checkout.process_order(150.00)

    checkout.set_payment_strategy(CreditCardPayment())
    checkout.process_order(300.00)

    checkout.set_payment_strategy(PayPalPayment())
    checkout.process_order(89.90)
