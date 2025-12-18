import sqlite3

conn = sqlite3.connect("orders.db")
cur = conn.cursor()

cur.execute("SELECT * FROM orders")
rows = cur.fetchall()

print("ORDERS IN DATABASE:")
print("-------------------")

for row in rows:
    print(row)

conn.close()
