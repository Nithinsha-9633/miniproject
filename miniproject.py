import sqlite3

conn = sqlite3.connect('inventory.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS user (
    id INTEGER PRIMARY KEY,
    name TEXT UNIQUE,
    password TEXT,
    role INTEGER
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS product (
    id INTEGER PRIMARY KEY,
    name TEXT,
    price REAL,
    quantity INTEGER
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS supplier (
    id INTEGER PRIMARY KEY,
    name TEXT,
    phone TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS customer (
    id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT UNIQUE,
    phone TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS purchase_invoice (
    id INTEGER PRIMARY KEY,
    supplier_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    total_amount REAL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS sales_invoice (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    total_amount REAL
)
''')

def add_user(name, password, role):
    try:
        cursor.execute(
            "INSERT INTO user (name, password, role) VALUES (?, ?, ?)",
            (name, password, role)
        )
    except sqlite3.IntegrityError:
        pass

def add_product(name, price, quantity):
    cursor.execute(
        "INSERT INTO product (name, price, quantity) VALUES (?, ?, ?)",
        (name, price, quantity)
    )

def add_supplier(name, phone):
    cursor.execute(
        "INSERT INTO supplier (name, phone) VALUES (?, ?)",
        (name, phone)
    )

def add_customer(name, email, phone):
    try:
        cursor.execute(
            "INSERT INTO customer (name, email, phone) VALUES (?, ?, ?)",
            (name, email, phone)
        )
    except sqlite3.IntegrityError:
        print("Customer already exists (duplicate email)")

# add_user('admin', '123', 1)
# add_user('nithinsha', '9633', 0)
# add_product('Laptop', 1000, 10)
# add_product('Phone', 500, 20)
# add_supplier('ABC', '123456789')
# add_supplier('XYZ', '987654321')
# add_customer('John', 'john@mail.com', '999999')
# add_customer('Jane', 'jane@mail.com', '888888')
# conn.commit()

def login():
    print("\n===== LOGIN =====")
    username = input("Username: ")
    password = input("Password: ")

    cursor.execute(
        "SELECT * FROM user WHERE name=? AND password=?",
        (username, password)
    )
    user = cursor.fetchone()

    if user:
        print(f"\nWelcome {username}")
        return True
    else:
        print("\nInvalid login")
        return False

def view_products():
    cursor.execute("SELECT * FROM product")
    print("\n--- Products ---")
    for p in cursor.fetchall():
        print(p)

def update_product():
    pid = int(input("Product ID: "))
    name = input("New name: ")
    price = input("New price: ")
    qty = input("New quantity: ")

    if name:
        cursor.execute("UPDATE product SET name=? WHERE id=?", (name, pid))
    if price:
        cursor.execute("UPDATE product SET price=? WHERE id=?", (float(price), pid))
    if qty:
        cursor.execute("UPDATE product SET quantity=? WHERE id=?", (int(qty), pid))

def delete_product():
    pid = int(input("Product ID: "))
    cursor.execute("DELETE FROM product WHERE id=?", (pid,))

def view_suppliers():
    cursor.execute("SELECT * FROM supplier")
    print("\n--- Suppliers ---")
    for s in cursor.fetchall():
        print(s)

def update_supplier():
    sid = int(input("Supplier ID: "))
    name = input("New name: ")
    phone = input("New phone: ")

    if name:
        cursor.execute("UPDATE supplier SET name=? WHERE id=?", (name, sid))
    if phone:
        cursor.execute("UPDATE supplier SET phone=? WHERE id=?", (phone, sid))

def delete_supplier():
    sid = int(input("Supplier ID: "))
    cursor.execute("DELETE FROM supplier WHERE id=?", (sid,))

def view_customers():
    cursor.execute("SELECT * FROM customer")
    print("\n--- Customers ---")
    for c in cursor.fetchall():
        print(c)

def update_customer():
    cid = int(input("Customer ID: "))
    name = input("New name: ")
    email = input("New email: ")
    phone = input("New phone: ")

    if name:
        cursor.execute("UPDATE customer SET name=? WHERE id=?", (name, cid))
    if email:
        cursor.execute("UPDATE customer SET email=? WHERE id=?", (email, cid))
    if phone:
        cursor.execute("UPDATE customer SET phone=? WHERE id=?", (phone, cid))

def delete_customer():
    cid = int(input("Customer ID: "))
    cursor.execute("DELETE FROM customer WHERE id=?", (cid,))

def add_purchase():
    sid = int(input("Supplier ID: "))
    pid = int(input("Product ID: "))
    qty = int(input("Quantity: "))
    total = float(input("Total Amount: "))

    cursor.execute(
        "INSERT INTO purchase_invoice (supplier_id, product_id, quantity, total_amount) VALUES (?, ?, ?, ?)",
        (sid, pid, qty, total)
    )

    cursor.execute(
        "UPDATE product SET quantity = quantity + ? WHERE id=?",
        (qty, pid)
    )

    print("Purchase added & stock updated")
def add_sales():
    cid = int(input("Customer ID: "))
    pid = int(input("Product ID: "))
    qty = int(input("Quantity: "))
    total = float(input("Total Amount: "))

    cursor.execute("SELECT quantity FROM product WHERE id=?", (pid,))
    stock = cursor.fetchone()

    if not stock:
        print("Product not found")
        return

    if qty > stock[0]:
        print("Not enough stock!")
        return

    cursor.execute(
        "INSERT INTO sales_invoice (customer_id, product_id, quantity, total_amount) VALUES (?, ?, ?, ?)",
        (cid, pid, qty, total)
    )

    cursor.execute(
        "UPDATE product SET quantity = quantity - ? WHERE id=?",
        (qty, pid)
    )

    print("Sale done & stock updated")

if login():
    while True:
        print("\n===== MAIN MENU =====")
        print("1. View Products")
        print("2. Update Product")
        print("3. Delete Product")
        print("4. View Suppliers")
        print("5. View Customers")
        print("6. Purchase")
        print("7. Sales")
        print("8. Exit")

        ch = input("Choice: ")

        if ch == '1':
            view_products()

        elif ch == '2':
            view_products()
            update_product()

        elif ch == '3':
            view_products()
            delete_product()

        elif ch == '4':
            view_suppliers()

        elif ch == '5':
            view_customers()

        elif ch == '6':
            add_purchase()

        elif ch == '7':
            add_sales()

        elif ch == '8':
            break

        else:
            print("Invalid choice")

        conn.commit()

conn.close()