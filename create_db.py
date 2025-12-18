import sqlite3

# connect to database
conn = sqlite3.connect("orders.db")

# create cursor
cur = conn.cursor()

# -------- TABLE 1: orders --------
cur.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    phone TEXT,
    address TEXT
)
""")

# -------- TABLE 2: products --------
cur.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price INTEGER NOT NULL,
    category TEXT,
    image TEXT
)
""")

# save changes and close
conn.commit()
conn.close()

print("Orders and Products tables created successfully")
