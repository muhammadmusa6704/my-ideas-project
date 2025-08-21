from flask import Blueprint, render_template, session, redirect, url_for

routes = Blueprint("routes", __name__)

# Sample products with images
products = [
    {"id": 0, "name": "Laptop", "price": 750.0, "description": "A fast and reliable laptop", "image": "laptop.jpg"},
    {"id": 1, "name": "Phone", "price": 300.0, "description": "Latest smartphone", "image": "phone.jpg"},
    {"id": 2, "name": "Shoes", "price": 120.0, "description": "Comfortable running shoes", "image": "shoes.jpg"},
    {"id": 3, "name": "Clothes", "price": 60.0, "description": "Stylish T-shirt", "image": "clothes.jpg"},
    {"id": 4, "name": "Watch", "price": 200.0, "description": "Elegant wrist watch", "image": "watch.jpg"},
    {"id": 5, "name": "Bag", "price": 90.0, "description": "Durable backpack", "image": "bag.jpg"},
    {"id": 6, "name": "Perfume", "price": 50.0, "description": "Refreshing fragrance", "image": "perfume.jpg"},
    {"id": 7, "name": "Sunglasses", "price": 70.0, "description": "Stylish sunglasses", "image": "sunglasses.jpg"},
    {"id": 8, "name": "Book", "price": 25.0, "description": "Bestselling novel", "image": "book.jpg"},
]

@routes.route("/")
def home():
    return render_template("index.html", products=products)

@routes.route("/add_to_cart/<int:product_id>")
def add_to_cart(product_id):
    cart = session.get("cart", [])
    cart.append(products[product_id])
    session["cart"] = cart
    return redirect(url_for("routes.view_cart"))

@routes.route("/cart")
def view_cart():
    cart = session.get("cart", [])
    total = sum(item["price"] for item in cart)
    return render_template("cart.html", cart_items=cart, total=total)

@routes.route("/remove_from_cart/<int:index>")
def remove_from_cart(index):
    cart = session.get("cart", [])
    if 0 <= index < len(cart):
        cart.pop(index)
    session["cart"] = cart
    return redirect(url_for("routes.view_cart"))
