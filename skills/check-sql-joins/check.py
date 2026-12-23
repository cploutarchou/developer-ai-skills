"""SQL performance example with made-up data."""
import sqlite3

db = sqlite3.connect(":memory:")
try:
    db.executescript("""
        CREATE TABLE orders(id INTEGER PRIMARY KEY, dollars INTEGER);
        CREATE TABLE updates(order_id INTEGER);
        CREATE INDEX ix_updates ON updates(order_id);
        INSERT INTO orders VALUES (1,40),(2,40);
        INSERT INTO updates VALUES (1),(1);
    """)
    join = "SELECT SUM(dollars) FROM orders o JOIN updates u ON o.id=u.order_id"
    once = """SELECT SUM(dollars) FROM orders o
              WHERE EXISTS (SELECT 1 FROM updates u WHERE u.order_id=o.id)"""
    def total(query):
        return db.execute(query).fetchone()[0]

    assert total(join) == 80 and total(once) == 40
    print("Join $80, EXISTS $40")
    for row in db.execute("EXPLAIN QUERY PLAN " + once):
        print(row[-1])
    db.execute("INSERT INTO updates VALUES (2)")
    assert total(once) == 80 and total(join) == 120
finally:
    db.close()
print("PASS check-sql-joins")
