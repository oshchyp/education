import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    status TEXT NOT NULL CHECK (status IN ('DRAFT', 'CONFIRMED'))
);
CREATE TABLE order_items (
    order_id INTEGER NOT NULL REFERENCES orders(id),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price_cents INTEGER NOT NULL CHECK (unit_price_cents >= 0)
);
INSERT INTO orders VALUES (1, 'DRAFT'), (2, 'DRAFT');
INSERT INTO order_items VALUES (1, 2, 1500), (1, 1, 500);
""")
report = """
SELECT o.id, o.status,
       COALESCE(SUM(i.quantity), 0) AS items,
       COALESCE(SUM(i.quantity * i.unit_price_cents), 0) AS total_cents
FROM orders o
LEFT JOIN order_items i ON i.order_id = o.id
GROUP BY o.id, o.status
ORDER BY o.id
"""
before = db.execute(report).fetchall()
assert before == [(1, 'DRAFT', 3, 3500), (2, 'DRAFT', 0, 0)]

with db:
    for order_id in (1, 2):
        result = db.execute("""
        UPDATE orders
        SET status = 'CONFIRMED'
        WHERE id = ? AND status = 'DRAFT'
          AND EXISTS (
              SELECT 1 FROM order_items WHERE order_id = orders.id
          )
        """, (order_id,))
        print(f"confirm {order_id}: {result.rowcount}")

after = db.execute(report).fetchall()
assert after == [(1, 'CONFIRMED', 3, 3500), (2, 'DRAFT', 0, 0)]
assert after == db.execute(report).fetchall()
print(before)
print(after)
