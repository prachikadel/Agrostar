from flask import Flask, request, jsonify
from datetime import datetime
from db import coupons, orders

app = Flask(__name__)

@app.route("/")
def home():
    return "APP IS RUNNING"

@app.route("/coupon", methods=["POST"])
def create_coupon():
    data = request.json

    coupon = {
        "code": data["code"],
        "discount": data["discount"],
        "expiry_date": data["expiry_date"],
        "max_usage": data["max_usage"],
        "used_count": 0
    }

    if coupons.find_one({"code": data["code"]}):
        return jsonify({"error": "Coupon already exists"}), 400

    coupons.insert_one(coupon)
    return jsonify({"message": "Coupon created"}), 201


@app.route("/apply-coupon", methods=["POST"])
def apply_coupon():
    data = request.json
    code = data["code"]
    price = data["price"]

    coupon = coupons.find_one({"code": code})
    if not coupon:
        return jsonify({"error": "Invalid coupon"}), 400

    if datetime.strptime(coupon["expiry_date"], "%Y-%m-%d") < datetime.now():
        return jsonify({"error": "Coupon expired"}), 400

    if coupon["used_count"] >= coupon["max_usage"]:
        return jsonify({"error": "Usage limit exceeded"}), 400

    final_price = max(price - coupon["discount"], 0)

    coupons.update_one(
        {"code": code},
        {"$inc": {"used_count": 1}}
    )

    orders.insert_one({
        "original_price": price,
        "final_price": final_price,
        "coupon_code": code
    })

    return jsonify({
        "original_price": price,
        "discount": coupon["discount"],
        "final_price": final_price
    })


if __name__ == "__main__":
    app.run(debug=True)
