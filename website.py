# app.py
from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

products = [
    {"id": 1, "name": "Laptop", "price": 55000, "image": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8"},
    {"id": 2, "name": "Phone", "price": 14000, "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9"},
]


@app.route('/')
def index():
    return render_template("index.html", products=products)

@app.route('/buy/<int:product_id>', methods=['POST'])
def buy(product_id):
    # Stub logic for buying
    return f"Bought product with id {product_id}!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
