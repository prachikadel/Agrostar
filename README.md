# Coupon & Discount Engine (Backend REST API)

This project implements a **Coupon and Discount System** as part of a backend internship assessment.  
It focuses on clean REST APIs, correct validation logic, and edge‑case handling.

---

## 1. Approach

- Designed a **REST‑based backend service** with no UI as per requirements
- Used **Flask** to expose HTTP APIs
- Used **MongoDB** to store coupons and orders
- Business rules (expiry, max usage) are enforced at API level
- Focused on correctness, readability, and edge‑case handling

---

## 2. Tech Stack

- **Language:** Python
- **Framework:** Flask
- **Database:** MongoDB
- **API Testing:** Postman / curl

---

## 3. API Endpoints

### Create Coupon

**POST** `/coupon`

Creates a new coupon with expiry and usage limits.

**Request**

```json
{
  "code": "NEW50",
  "discount": 50,
  "expiry_date": "2026-12-31",
  "max_usage": 2
}
```

response
{
"message": "Coupon created"
}

Apply Coupon to Order
POST /apply-coupon

Applies a valid coupon to an order and calculates final price.

Request
{
"code": "NEW50",
"price": 500
}

Response

{
"original_price": 500,
"discount": 50,
"final_price": 450
}

Database Schema
Coupons Collection
{
"code": "NEW50",
"discount": 50,
"expiry_date": "2026-12-31",
"max_usage": 2,
"used_count": 1
}

Orders Collection
{
"original_price": 500,
"final_price": 450,
"coupon_code": "NEW50"
}

Validation & Edge Cases
Coupon must exist

Coupon must not be expired

Coupon usage must not exceed max usage limit

Coupon becomes invalid after expiry or max usage

Final order price cannot be negative

Proper error messages returned for invalid cases

Sample API Requests (curl)
Create Coupon
curl -X POST http://127.0.0.1:5000/coupon \
-H "Content-Type: application/json" \
-d '{"code":"NEW50","discount":50,"expiry_date":"2026-12-31","max_usage":2}'
Apply Coupon
curl -X POST http://127.0.0.1:5000/apply-coupon \
-H "Content-Type: application/json" \
-d '{"code":"NEW50","price":500}'
How to Run
Start MongoDB

mongod
Install dependencies

pip install -r requirements.txt
Run the application

python app.py
Server runs at:

http://127.0.0.1:5000

Assumptions
Single currency pricing

Discount is a flat amount

No authentication required

One coupon applied per order

UI intentionally skipped as per instructions

Notes
APIs tested using Postman

Edge cases verified (expiry & max usage)

Code structured for clarity and extensibility
