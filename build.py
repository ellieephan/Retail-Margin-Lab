"""Generate the study locally with Python 3.11+ and SQLite."""
import random,sqlite3,csv,datetime,os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
r=random.Random(4739)
db=sqlite3.connect(':memory:')
db.executescript('''
PRAGMA foreign_keys=ON;
CREATE TABLE products(sku INTEGER PRIMARY KEY,category TEXT,price INTEGER,cost INTEGER);
CREATE TABLE orders(id INTEGER PRIMARY KEY,placed TEXT,sku INTEGER REFERENCES products,channel TEXT,discount INTEGER,shipping INTEGER);
CREATE TABLE returns(id INTEGER PRIMARY KEY REFERENCES orders,cost INTEGER);
''')
lines=[('Ceramics',58,29,12,.12),('Textiles',84,35,7,.16),('Lighting',155,89,19,.09),('Stationery',32,12,5,.05)]
for j,(cat,price,cost,ship,rate) in enumerate(lines):
 for k in range(5):db.execute('INSERT INTO products VALUES(?,?,?,?)',(j*5+k,cat,price*(80+10*k),cost*(80+10*k)))
for n in range(1,24001):
 m=r.choices(range(1,13),[8,7,8,9,8,8,8,7,9,10,15,13])[0]
 date=datetime.date(2025,m,r.randint(1,28 if m==2 else 30 if m in [4,6,9,11] else 31))
 j=r.choices(range(4),[30,29,19,22])[0];cat,price,cost,ship,rate=lines[j]
 channel=r.choices(['Direct','Email','Paid social'],[40,25,35])[0]
 disc=r.choices([0,10,20,30],[55 if channel=='Direct' else 24,25,20,28 if m>=11 else 10])[0]
 db.execute('INSERT INTO orders VALUES(?,?,?,?,?,?)',(n,str(date),j*5+r.randrange(5),channel,disc,100*(ship+r.randrange(-1,3))))
 if r.random()<rate+disc*.001:db.execute('INSERT INTO returns VALUES(?,?)',(n,ship*100+250))
names=iter(['bands','trend']);query=''
for l in Path('analysis.sql').read_text().splitlines(True):
 query+=l
 if sqlite3.complete_statement(query):
  cur=db.execute(query);query=''
  if cur.description:print(next(names),cur.fetchall())
cur=db.execute('SELECT * FROM portfolio ORDER BY month,category,channel,discount')
rows=cur.fetchall()
assert sum(x[4] for x in rows)==24000 and len(rows)==576
assert all(abs(x[6]-x[7]-x[8]-x[9])<.001 and abs(x[9]-sum(x[10:14]))<.001 for x in rows)
assert db.execute('SELECT count(*) FROM returns').fetchone()[0]==sum(x[5] for x in rows)
with open('portfolio.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow([x[0] for x in cur.description]);w.writerows(rows)
print([round(sum(x[j] for x in rows),2) for j in range(4,14)])
