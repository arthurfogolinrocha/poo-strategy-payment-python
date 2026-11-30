import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from payment_strategy import (
    Checkout,
    CreditCardPayment,
    PayPalPayment,
    PixPayment,
)

# Maps each payment key to its Concrete Strategy class
STRATEGIES = {
    "pix": PixPayment,
    "credit_card": CreditCardPayment,
    "paypal": PayPalPayment,
}

# Single Checkout context reused across requests (demonstrates set_payment_strategy)
checkout = Checkout(PixPayment())
HTML_PATH = Path(__file__).parent / "index.html"


class CheckoutHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            content = HTML_PATH.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(content)
            return
        self.send_error(404, "Not Found")

    def do_POST(self):
        if self.path != "/pay":
            self.send_error(404, "Not Found")
            return

        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length).decode("utf-8"))

        method = body.get("method", "pix")
        amount = float(body.get("amount", 0))

        strategy_class = STRATEGIES.get(method)
        if not strategy_class:
            self._send_json(400, {"ok": False, "error": "Invalid payment method."})
            return

        try:
            strategy = strategy_class()
            checkout.set_payment_strategy(strategy)
            message = checkout.process_order(amount)
            self._send_json(
                200,
                {
                    "ok": True,
                    "message": message,
                    "strategy_class": strategy_class.__name__,
                    "amount": amount,
                },
            )
        except ValueError as err:
            self._send_json(400, {"ok": False, "error": str(err)})

    def _send_json(self, status: int, payload: dict):
        data = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format, *args):
        return  # Keep terminal output clean


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), CheckoutHandler)
    print("Checkout Strategy Demo running at http://127.0.0.1:8000")
    server.serve_forever()
