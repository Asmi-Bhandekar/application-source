
from flask import Flask, request, jsonify

app = Flask(__name__)


def calculate_total(price, quantity):
    """Calculate the total price."""
    return price * quantity


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to the application!"
    })


@app.route("/calculate", methods=["GET"])
def calculate():
    try:
        price = float(request.args.get("price"))
        quantity = int(request.args.get("quantity"))

        total = calculate_total(price, quantity)

        return jsonify({
            "price": price,
            "quantity": quantity,
            "total": total
        })

    except (TypeError, ValueError):
        return jsonify({
            "error": "Please provide valid price and quantity"
        }), 400


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"})

def main():
    price = 100
    quantity = 5
    total = calculate_total(price, quantity)

    print("Welcome to the application!")
    print("Total amount:", total)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
