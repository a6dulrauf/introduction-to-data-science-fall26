import random
import sqlite3
from datetime import date, timedelta

rnd = random.Random(9)


def pick(items):
    return items[int(rnd.random() * len(items))]


def rint(lo, hi):
    return lo + int(rnd.random() * (hi - lo + 1))


CITIES = ['Karachi'] * 4 + ['Lahore'] * 3 + ['Islamabad'] * 2 + ['Peshawar']
PRODUCTS = [('Earbuds Pro', 'Electronics', 4500), ('Power Bank', 'Electronics', 3200),
            ('Smart Lamp', 'Electronics', 2800), ('Phone Case', 'Electronics', 700),
            ('Blender', 'Home', 6500), ('Cookware Set', 'Home', 8000),
            ('Bedsheet', 'Home', 2200), ('Wall Clock', 'Home', 1500),
            ('Kurta', 'Fashion', 3500), ('Sneakers', 'Fashion', 7000),
            ('Cap', 'Fashion', 900), ('Backpack', 'Fashion', 2600),
            ('Rice 5kg', 'Grocery', 1800), ('Cooking Oil', 'Grocery', 1200),
            ('Tea Pack', 'Grocery', 650), ('Biscuits', 'Grocery', 120),
            ('Notebook Set', 'Stationery', 450), ('Pen Box', 'Stationery', 300),
            ('Desk Organizer', 'Stationery', 950), ('Marker Pack', 'Stationery', 380)]
FIRST = ['Ayesha', 'Bilal', 'Hira', 'Usman', 'Sana', 'Hamza', 'Fatima', 'Zain', 'Maryam', 'Ali',
         'Noor', 'Saad', 'Iqra', 'Daniyal', 'Areeba', 'Farhan', 'Mehwish', 'Talha', 'Rabia', 'Shahid']
LAST = ['Khan', 'Ahmed', 'Malik', 'Siddiqui', 'Raza', 'Qureshi', 'Sheikh', 'Hussain', 'Baig', 'Ansari']

con = sqlite3.connect('shop.db')
cur = con.cursor()
for t in ('payments', 'order_items', 'orders', 'products', 'customers'):
    cur.execute(f'DROP TABLE IF EXISTS {t}')
cur.execute('CREATE TABLE customers (customer_id INTEGER PRIMARY KEY, name TEXT, city TEXT, segment TEXT, joined TEXT)')
cur.execute('CREATE TABLE products (product_id INTEGER PRIMARY KEY, name TEXT, category TEXT, price INTEGER)')
cur.execute('CREATE TABLE orders (order_id INTEGER PRIMARY KEY, customer_id INTEGER, order_date TEXT, status TEXT, total_amount REAL)')
cur.execute('CREATE TABLE order_items (item_id INTEGER PRIMARY KEY, order_id INTEGER, product_id INTEGER, quantity INTEGER, unit_price INTEGER, discount REAL)')
cur.execute('CREATE TABLE payments (payment_id INTEGER PRIMARY KEY, order_id INTEGER, method TEXT, amount REAL, paid_date TEXT)')

start = date(2025, 10, 1)
for cid in range(1, 301):
    joined = start - timedelta(days=rint(30, 700))
    seg = 'Premium' if rnd.random() < 0.2 else 'Regular'
    cur.execute('INSERT INTO customers VALUES (?,?,?,?,?)',
                (cid, f'{pick(FIRST)} {pick(LAST)}', pick(CITIES), seg, joined.isoformat()))
for pid, (n, c, p) in enumerate(PRODUCTS, 1):
    cur.execute('INSERT INTO products VALUES (?,?,?,?)', (pid, n, c, p))

item_id = pay_id = 0
for oid in range(1, 2001):
    cid = 7 if rnd.random() < 0.03 else rint(1, 300)
    day = start + timedelta(days=int(rnd.random() * 365))
    mon = day.month
    r = rnd.random()
    status = 'cancelled' if r < 0.08 else 'returned' if r < 0.13 else 'pending' if (r < 0.20 and day > date(2026, 9, 10)) else 'delivered'
    total = 0.0
    for _ in range(rint(1, 4)):
        w = rnd.random()
        pid = rint(13, 16) if w < 0.35 else rint(1, 20)
        if pid == 1 and mon > 3 and rnd.random() < 0.5: pid = rint(2, 20)
        qty = rint(1, 3) if pid < 13 else rint(1, 5)
        price = PRODUCTS[pid - 1][2]
        disc = None if rnd.random() < 0.05 else pick([0, 0, 0, 0.05, 0.10])
        item_id += 1
        cur.execute('INSERT INTO order_items VALUES (?,?,?,?,?,?)', (item_id, oid, pid, qty, price, disc))
        total += qty * price * (1 - (disc or 0))
    cur.execute('INSERT INTO orders VALUES (?,?,?,?,?)', (oid, cid, day.isoformat(), status, round(total, 2)))
    pay_id += 1
    method = pick(['card', 'cash', 'cash', 'jazzcash', 'easypaisa'])
    paid = None if status in ('pending', 'cancelled') else (day + timedelta(days=rint(0, 3))).isoformat()
    cur.execute('INSERT INTO payments VALUES (?,?,?,?,?)', (pay_id, oid, method, round(total, 2), paid))
con.commit()
for t in ('customers', 'products', 'orders', 'order_items', 'payments'):
    print(t, cur.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0])
con.close()
