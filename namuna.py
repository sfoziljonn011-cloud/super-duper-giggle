# import psycopg2

# conn = psycopg2.connect(
#     host="localhost",
#     database="school",
#     user="postgres",
#     password="vorislar2026"
# )

# cur = conn.cursor()

# # CREATE TABLE
# cur.execute("""
# CREATE TABLE IF NOT EXISTS students (
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100),
#     age INTEGER
# )
# """)

# # INSERT
# cur.execute(
#     "INSERT INTO students (name, age) VALUES (%s, %s)",
#     ("Ali", 15)
# )

# # SELECT
# cur.execute("SELECT * FROM students")
# rows = cur.fetchall()

# print("Studentlar:")
# for row in rows:
#     print(row)

# # UPDATE
# cur.execute(
#     "UPDATE students SET age = %s WHERE name = %s",
#     (16, "Ali")
# )

# # DELETE
# cur.execute(
#     "DELETE FROM students WHERE name = %s",
#     ("Ali",)
# )

# conn.commit()

# cur.close()
# conn.close()

from db import connection
conn = connection()
cur = conn.cursor()
conn.autocommit = True

cur.execute(
    "CREATE DATABASE phoneSHOP"
)
print("✅")

cur.execute(
    """CREATE TABLE products(
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    price NUMERIC(10,2)
    )"""
)
print("✅")

cur.execute(
    "INSERT INTO products(name,price) VALUES('iPhone 14',40000),('Samsung Galaxy S23',8000000),('Iphone 17',1700000)"
)
print("✅")

cur.execute(
    "SELECT * FROM products"
    "SELECT SUM(price) FROM products"
)

rows = cur.fetchall()
for row in rows:
    print(row)