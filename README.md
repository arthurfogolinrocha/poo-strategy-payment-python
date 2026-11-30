# E-Commerce Payment Processing — OOP & Strategy Pattern (Python)

**Autor:** Arthur Fogolin Rocha  
**Disciplina:** Programação Orientada a Objetos com Python

---

## Problema
Em sistemas de e-commerce, processar diferentes métodos de pagamento (**PIX**, **Cartão de Crédito** e **PayPal**) de forma procedural costuma gerar uma classe `Checkout` cheia de blocos `if/elif/else`. Isso viola o **Princípio da Responsabilidade Única (SRP)** e o **Princípio Aberto/Fechado (OCP)**, dificultando a manutenção e a adição de novas formas de pagamento no futuro.

## Solução (POO + Design Pattern *Strategy*)
Utilizamos o padrão comportamental **Strategy** para encapsular cada método de pagamento em sua própria classe concreta, todas seguindo o mesmo contrato definido pela classe abstrata `PaymentStrategy`:

- **`PaymentStrategy` (Interface / ABC):** define o contrato `pay(amount: float) -> str`.
- **`PixPayment`, `CreditCardPayment`, `PayPalPayment` (Estratégias Concretas):** implementam a lógica específica de cada meio de pagamento (Polimorfismo).
- **`Checkout` (Contexto):** mantém uma referência encapsulada (`_payment_strategy`) para a estratégia atual e delega o processamento sem conhecer os detalhes internos de cada pagamento, permitindo trocar a estratégia em tempo de execução via `set_payment_strategy()`.

---

## Diagrama de Classes (UML)

```mermaid
classDiagram
    class PaymentStrategy {
        <<interface>>
        +pay(amount: float) str
    }

    class PixPayment {
        +pay(amount: float) str
    }

    class CreditCardPayment {
        +pay(amount: float) str
    }

    class PayPalPayment {
        +pay(amount: float) str
    }

    class Checkout {
        -_payment_strategy: PaymentStrategy
        +Checkout(strategy: PaymentStrategy)
        +set_payment_strategy(strategy: PaymentStrategy) None
        +process_order(amount: float) str
    }

    PaymentStrategy <|.. PixPayment : implements
    PaymentStrategy <|.. CreditCardPayment : implements
    PaymentStrategy <|.. PayPalPayment : implements
    Checkout o--> PaymentStrategy : uses
```

---

## Como Executar

```bash
# 1. Executar a demonstração no terminal
python3 payment_strategy.py

# 2. Executar os testes unitários
python3 -m unittest test_payment_strategy.py -v

# 3. Abrir a interface visual interativa (Python puro, sem dependências externas)
python3 app.py
# Depois acesse: http://127.0.0.1:8000
```

