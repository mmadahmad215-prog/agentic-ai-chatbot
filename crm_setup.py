import sqlite3

# Connect or create the CRM database
conn = sqlite3.connect("crm.db")
cursor = conn.cursor()

# Create orders table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    customer_id INTEGER,
    order_id TEXT,
    status TEXT,
    last_issue TEXT,
    refund_requested TEXT
)
""")

# Insert sample data (ignore if exists)
cursor.execute("INSERT OR IGNORE INTO orders VALUES (101, 'ORD-2234', 'Delayed', 'Delivery issue', 'No')")
cursor.execute("INSERT OR IGNORE INTO orders VALUES (102, 'ORD-8876', 'Delivered', 'None', 'No')")

# Commit and close
conn.commit()
conn.close()

# This must appear
print("✅ CRM Database created!")
