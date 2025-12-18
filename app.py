from flask import Flask, render_template, redirect, url_for, session, request
import sqlite3

app = Flask(__name__)
app.secret_key = "mysecretkey"

# ---------------- PRODUCT DATA ----------------
products_list = [
    {
        "id": 1,
        "name": "Panchaloham Saree",
        "price": 2500,
        "category": "saree",
        "image": "saree.jpg"
    },
    {
        "id": 2,
        "name": "Meena Kari Work",
        "price": 1800,
        "category": "meenakari",
        "image": "meena kari.jpg"
    },
    {
        "id": 3,
        "name": "Herbal Soap",
        "price": 150,
        "category": "home",
        "image": "soap.jpg"
    },
    {
        "id": 4,
        "name": "Panchaloham Idol",
        "price": 3000,
        "category": "panchaloham",
        "image": "panchaloham.jpg"
    }
]

# ---------------- DATABASE INIT ----------------
def init_db():
    conn = sqlite3.connect("orders.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            phone TEXT,
            address TEXT,
            pincode TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

# ---------------- DATABASE FUNCTION ----------------
def save_order(name, phone, address, pincode):
    conn = sqlite3.connect("orders.db")
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO orders (name, phone, address, pincode) VALUES (?, ?, ?, ?)",
        (name, phone, address, pincode)
    )
    conn.commit()
    conn.close()

# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("index.html")

# ---------------- PRODUCTS ----------------
@app.route("/products")
def products():
    category = request.args.get("category")
    query = request.args.get("q")

    filtered_products = products_list

    if category:
        filtered_products = [p for p in filtered_products if p["category"] == category]

    if query:
        filtered_products = [
            p for p in filtered_products if query.lower() in p["name"].lower()
        ]

    return render_template(
        "products.html",
        products=filtered_products,
        category=category,
        query=query
    )

# ---------------- ADD TO CART ----------------
@app.route("/add_to_cart/<int:pid>")
def add_to_cart(pid):
    if "cart" not in session:
        session["cart"] = []

    if pid not in session["cart"]:
        session["cart"].append(pid)

    session.modified = True
    return redirect(url_for("cart"))

# ---------------- CART ----------------
@app.route("/cart")
def cart():
    cart_items = []
    total = 0

    for pid in session.get("cart", []):
        for p in products_list:
            if p["id"] == pid:
                cart_items.append(p)
                total += p["price"]

    return render_template("cart.html", items=cart_items, total=total)

# ---------------- CHECKOUT ----------------
@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    if request.method == "POST":
        name = request.form.get("name")
        phone = request.form.get("phone")
        address = request.form.get("address")
        pincode = request.form.get("pincode")

        save_order(name, phone, address, pincode)

        session.pop("cart", None)

        return render_template(
            "order_success.html",
            name=name,
            phone=phone,
            address=address,
            pincode=pincode
        )

    return render_template("checkout.html")

# ---------------- ADMIN : VIEW ORDERS ----------------
@app.route("/admin/orders")
def admin_orders():
    conn = sqlite3.connect("orders.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM orders")
    orders = cur.fetchall()
    conn.close()
    return render_template("admin_orders.html", orders=orders)

# ---------------- WISHLIST ----------------
@app.route("/wishlist")
def wishlist():
    wishlist_ids = session.get("wishlist", [])
    wishlist_items = [p for p in products_list if p["id"] in wishlist_ids]
    return render_template("wishlist.html", items=wishlist_items)

@app.route("/add_to_wishlist/<int:pid>")
def add_to_wishlist(pid):
    if "wishlist" not in session:
        session["wishlist"] = []

    if pid not in session["wishlist"]:
        session["wishlist"].append(pid)

    session.modified = True
    return redirect(url_for("wishlist"))

@app.route("/remove_from_wishlist/<int:pid>")
def remove_from_wishlist(pid):
    if "wishlist" in session and pid in session["wishlist"]:
        session["wishlist"].remove(pid)
        session.modified = True

    return redirect(url_for("wishlist"))

# ---------------- EXTRA PAGES ----------------
@app.route("/profile")
def profile():
    return render_template("profile.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/track")
def track():
    return render_template("track.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
