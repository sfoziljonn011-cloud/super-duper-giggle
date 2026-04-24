from db import connection
conn = connection()
cur = conn.cursor()
conn.autocommit = True

# cur.execute(
#     "CREATE DATABASE shop"
# )
# print("✅")

# cur.execute(
#     """CREATE TABLE products(
#     id SERIAL PRIMARY KEY,
#     brand VARCHAR(100),
#     madel VARCHAR(100),
#     price NUMERIC(10,2)
#     )"""
# )
# print("✅")

# cur.execute(
#     "INSERT INTO products(brand,madel,price) VALUES('Artel','TV 90',1500000),('Artel','Muzlatgich',10000000),('Samsung','Gallaxy S26 Ultra',16000000),('Samsung','Changyutgich',1000000)"
# )
# print("✅")

# cur.execute(
    # "SELECT * FROM products"
    # "SELECT SUM(price) FROM products"  -  umumiy summani chiqaradi
    # "SELECT AVG(price) FROM products"  -  o'rtacha narxini xisoblatydi
    # "SELECT MIN(price) FROM products"  -  eng kichik narxni chiqaradi
    # "SELECT MAX(price) FROM products"  -  eng katta narxni chiqaradi
    # "SELECT COUNT(price) FROM products"  -  qiymatni sonini sanaydi
    # "SELECT * FROM products WHERE brand IN ('Artel')"  -  faqat kiritilgan modelni chiqaradi
    # "SELECT * FROM products WHERE brand NOT IN ('Artel')"  -  faqat kiritilgan modeldan boshqa hammasini chiqaradi

# )

# rows = cur.fetchall()
# for row in rows:
#     print(row)


# SUM , AVG , MIN , MAX , COUNT , IN , NOT IN


