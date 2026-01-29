from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["coupon_db"]

coupons = db["coupons"]
orders = db["orders"]
