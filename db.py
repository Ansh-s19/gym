from pymongo import MongoClient
import bcrypt
# Connect to MongoDB
client = MongoClient("mongodb+srv://ansh45:anshh@cluster0.fakbs.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
db = client["gymsupps_db"]

# Collection references
users_collection = db["users"]
cart_collection = db["cart"]
support_collection = db["customer_support"]

# User operations
def add_user(username, password):
    # Check if the username already exists
    if users_collection.find_one({"username": username}):
        raise ValueError("Username already exists!")

    # Encrypt password using bcrypt
    hashed_password = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
    users_collection.insert_one({"username": username, "password": hashed_password})

def get_user(username):
    return users_collection.find_one({"username": username})

def verify_password(stored_password, entered_password):
    # Compare hashed password from DB with entered password
    return bcrypt.checkpw(entered_password.encode("utf-8"), stored_password)

# Cart operations
def update_cart(username, cart):
    cart_collection.update_one({"username": username}, {"$set": {"cart": cart}}, upsert=True)

def get_cart(username):
    user_cart = cart_collection.find_one({"username": username})
    return user_cart["cart"] if user_cart else {}

def clear_cart(username):
    cart_collection.delete_one({"username": username})

support_collection = db["customer_support"]

def add_support_query(name, email, message):
    """Insert a support query into the database."""
    support_collection.insert_one({
        "name": name,
        "email": email,
        "message": message,
        
    })

