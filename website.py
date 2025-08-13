from flask import Flask, render_template, request, redirect, url_for, session, flash
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Needed for session support

products = [
    {"id": 1, "name": "Laptop", "price": 55000, "image": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8", "desc": "Powerful laptop with 16GB RAM, 512GB SSD"},
    {"id": 2, "name": "Phone", "price": 14000, "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9", "desc": "Smartphone with 6.5-inch display and 128GB storage"},
    {"id": 3, "name": "Headphones", "price": 2500, "image": "https://images.unsplash.com/photo-1511367461989-f85a21fda167", "desc": "Wireless noise-cancelling headphones"},
    {"id": 4, "name": "Smartwatch", "price": 7500, "image": "https://images.unsplash.com/photo-1516574187841-cb9cc2ca948b", "desc": "Water-resistant smartwatch with heart rate monitor"},
]

@app.route('/')
def index():
    return render_template("index.html", products=products)

@app.route('/add_to_cart/<int:product_id>', methods=['POST'])
def add_to_cart(product_id):
    # Find the product by ID
    product = next((p for p in products if p['id'] == product_id), None)
    if product is None:
        flash("Product not found!", "danger")
        return redirect(url_for('index'))
    # Initialize cart in session if not present
    cart = session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    session['cart'] = cart
    flash(f"Added {product['name']} to cart.", "success")
    return redirect(url_for('index'))

@app.route('/cart')
def cart():
    cart = session.get('cart', {})
    cart_items = []
    total = 0
    for pid, qty in cart.items():
        product = next((p for p in products if str(p['id']) == pid), None)
        if product:
            cart_items.append({'product': product, 'qty': qty})
            total += product['price'] * qty
    return render_template("cart.html", cart_items=cart_items, total=total)

@app.route('/clear_cart')
def clear_cart():
    session.pop('cart', None)
    flash("Cart cleared.", "info")
    return redirect(url_for('cart'))

# If you want to display or handle "Buy" as a real checkout, extend this route.
@app.route('/buy/<int:product_id>', methods=['POST'])
def buy(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    return f"Purchased {product['name']}!" if product else "Product not found!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
