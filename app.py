from flask import Flask, render_template, redirect, request, session, url_for, flash
from db import add_support_query,verify_password, add_user, get_user, update_cart, get_cart, clear_cart
app = Flask(__name__)
app.secret_key = "gymsupps_secret_key"

products = [
    {"id": 1, "name": "Whey-Protein", "price": 2200, "image": "th.jpg"},
    {"id": 2, "name": "Creatine", "price": 639, "image": "th (1).jpg"},
    {"id": 3, "name": "Multivitamin", "price": 550, "image": "OIP (3).jpg"},
    {"id": 4, "name": "Fish Oil", "price": 499, "image": "OIP (5).jpg"},
    {"id": 5, "name": "Mass Gainer", "price": 1800, "image": "OIP (4).jpg"},
    {"id": 6, "name": "Shaker", "price": 399, "image": "th (2).jpg"},
    {"id": 7, "name": "Isolate protein", "price": 3399, "image": "OIP (6).jpg"},
    {"id": 8, "name": "L-carnitine", "price": 599, "image": "OIP (7).jpg"},
]

cart = {}

users = {}

@app.route("/home1")
def landing_page():
    return render_template("home1.html")

@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/products")
def product_page():
    return render_template("products.html", products=products)

@app.route("/cart", methods=["GET", "POST"])
def cart_page():
    if "user" not in session:
        flash("Please log in to access your cart.")
        return redirect(url_for("login"))

    username = session["user"]
    cart = get_cart(username)

    if request.method == "POST":
        product_id = int(request.form.get("product_id"))
        action = request.form.get("action")

        if action == "add":
            if str(product_id) in cart:
                cart[str(product_id)]["quantity"] += 1
            else:
                product = next((p for p in products if p["id"] == product_id), None)
                if product:
                    cart[str(product_id)] = {"name": product["name"], "price": product["price"], "quantity": 1}

        elif action == "remove":
            if str(product_id) in cart:
                if cart[str(product_id)]["quantity"] > 1:
                    cart[str(product_id)]["quantity"] -= 1
                else:
                    del cart[str(product_id)]

        update_cart(username, cart)

    total = sum(item["price"] * item["quantity"] for item in cart.values())
    return render_template("cart.html", cart=cart, total=total)


@app.route("/payment")
def payment():
    global cart
    total = sum(item["price"] * item["quantity"] for item in cart.values())
    return render_template("payment.html", total=total)

@app.route("/clear_cart")
def clear_cart():
    if "user" in session:
        username = session["user"]
        clear_cart(username)
        flash("Cart cleared successfully.")
    return redirect(url_for("home"))


@app.route('/buy', methods=['POST'])
def buy():
    card_number = request.form['card_number']
    expiry_date = request.form['expiry_date']
    cvv = request.form['cvv']

  
    if card_number and expiry_date and cvv:
        
        session.pop('cart', None)  # Remove the cart
        flash("Order placed successfully!")
        return redirect(url_for('success'))
    else:
        flash("Payment failed! Please try again.")
        return redirect(url_for('home'))

@app.route('/success')
def success():
    return render_template('success.html')

@app.route("/customer_support", methods=["GET", "POST"])
def customer_support():
    if request.method == "POST":
        if "user" in session:
            username = session["user"]
            query = request.form["query"]
            add_support_query(username, query)
            flash("Your query has been submitted!")
        else:
            flash("Please log in to submit a query.")
    return render_template("customer_support.html")



@app.route("/", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if get_user(username):
            flash("Username already exists! Please choose a different one.")
        else:
            add_user(username, password)
            session["user"] = username
            flash("Registration successful! Redirecting to home.")
            return redirect(url_for('landing_page'))

    return render_template("register.html")



from flask import Flask, render_template, redirect, request, session, url_for, flash
from db import add_support_query, add_user, get_user, update_cart, get_cart, clear_cart
app = Flask(__name__)
app.secret_key = "gymsupps_secret_key"

products = [
    {"id": 1, "name": "Whey-Protein", "price": 2200, "image": "th.jpg"},
    {"id": 2, "name": "Creatine", "price": 639, "image": "th (1).jpg"},
    {"id": 3, "name": "Multivitamin", "price": 550, "image": "OIP (3).jpg"},
    {"id": 4, "name": "Fish Oil", "price": 499, "image": "OIP (5).jpg"},
    {"id": 5, "name": "Mass Gainer", "price": 1800, "image": "OIP (4).jpg"},
    {"id": 6, "name": "Shaker", "price": 399, "image": "th (2).jpg"},
    {"id": 7, "name": "Isolate protein", "price": 3399, "image": "OIP (6).jpg"},
    {"id": 8, "name": "L-carnitine", "price": 599, "image": "OIP (7).jpg"},
]


cart = {}

users = {}

@app.route("/home1")
def landing_page():
    return render_template("home1.html")

@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/products")
def product_page():
    return render_template("products.html", products=products)

@app.route("/cart", methods=["GET", "POST"])
def cart_page():
    if "user" not in session:
        flash("Please log in to access your cart.")
        return redirect(url_for("login"))

    username = session["user"]
    cart = get_cart(username)

    if request.method == "POST":
        product_id = int(request.form.get("product_id"))
        action = request.form.get("action")

        if action == "add":
            if str(product_id) in cart:
                cart[str(product_id)]["quantity"] += 1
            else:
                product = next((p for p in products if p["id"] == product_id), None)
                if product:
                    cart[str(product_id)] = {"name": product["name"], "price": product["price"], "quantity": 1}

        elif action == "remove":
            if str(product_id) in cart:
                if cart[str(product_id)]["quantity"] > 1:
                    cart[str(product_id)]["quantity"] -= 1
                else:
                    del cart[str(product_id)]

        update_cart(username, cart)

    total = sum(item["price"] * item["quantity"] for item in cart.values())
    return render_template("cart.html", cart=cart, total=total)


@app.route("/payment")
def payment():
    global cart
    total = sum(item["price"] * item["quantity"] for item in cart.values())
    return render_template("payment.html", total=total)

@app.route("/clear_cart")
def clear_cart():
    if "user" in session:
        username = session["user"]
        clear_cart(username)
        flash("Cart cleared successfully.")
    return redirect(url_for("home"))


@app.route('/buy', methods=['POST'])
def buy():
    card_number = request.form['card_number']
    expiry_date = request.form['expiry_date']
    cvv = request.form['cvv']

  
    if card_number and expiry_date and cvv:
        
        session.pop('cart', None)  # Remove the cart
        flash("Order placed successfully!")
        return redirect(url_for('success'))
    else:
        flash("Payment failed! Please try again.")
        return redirect(url_for('home'))

@app.route('/success')
def success():
    return render_template('success.html')

@app.route("/customer_support", methods=["GET", "POST"])
def customer_support():
    if request.method == "POST":
        if "user" in session:
            username = session["user"]
            query = request.form["query"]
            add_support_query(username, query)
            flash("Your query has been submitted!")
        else:
            flash("Please log in to submit a query.")
    return render_template("customer_support.html")



@app.route("/", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        try:
            add_user(username, password)
            session["user"] = username
            flash("Registration successful! Redirecting to home.")
            return redirect(url_for("landing_page"))
        except ValueError as e:
            flash(str(e))  # Display error message for duplicate username
            return redirect(url_for("register"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # Retrieve user document
        user = get_user(username)
        if user and verify_password(user["password"], password):
            session["user"] = username
            flash("Login successful!")
            return redirect(url_for("product_page"))  # Redirect to products page
        else:
            flash("Invalid username or password. Please try again.")
            return redirect(url_for("login"))

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    flash("You have been logged out!")
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)  


@app.route("/logout")
def logout():
    session.pop("user", None)
    flash("You have been logged out!")
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)  
