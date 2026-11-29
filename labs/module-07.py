# Academy module 7: Data engineering foundations
# A restaurant preparing a daily demand feature table
import sqlite3
db=sqlite3.connect(':memory:')
db.execute('CREATE TABLE orders(id TEXT PRIMARY KEY, store TEXT, day TEXT, amount REAL CHECK(amount>=0))')
rows=[('a','cafe','2026-01-01',10),('b','cafe','2026-01-02',20),('c','cafe','2026-01-03',90)]
for _ in range(2):
    db.executemany('INSERT OR IGNORE INTO orders VALUES(?,?,?,?)',rows)
past=db.execute('SELECT store,SUM(amount) FROM orders WHERE day < ? GROUP BY store',('2026-01-03',)).fetchall()
assert past == [('cafe',30.0)]
assert db.execute('SELECT COUNT(*) FROM orders').fetchone()[0]==3
print('Point-in-time total:',past)
print('Window:',db.execute('SELECT day,SUM(amount) OVER(ORDER BY day) FROM orders').fetchall())
