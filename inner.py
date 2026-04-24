# from database import db_connect
# conn = db_connect()
# cur = conn.cursor()
# conn.autocommit = True

# cur.execute(
#     "CREATE DATABASE library"
# )
# print("✅")

# cur.execute(
#     """CREATE TABLE readers(
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100)
#     )"""
# )

# cur.execute(
#     """CREATE TABLE users(
#     reader_id INT,
#     book_id INT
#     )"""
# )
# cur.execute(
#     """CREATE TABLE books(
#     id SERIAL PRIMARY KEY,
#     book_name VARCHAR(100)
#     )"""
# )

# print("table created")

# cur.execute(
#     "INSERT INTO readers(name) VALUES('Ixlosbek'),('Zafarbek'),('Salimbek'),('Alibek')"
# )
# print("readers added")

# cur.execute(
#     "INSERT INTO books(book_name) VALUES('Sariq devni minib'),('Otgan kunlar'),('Sen bir olam men bir olam')"
# )
# print("readers added")


# cur.execute(
#     "INSERT INTO users(reader_id,book_id) VALUES(1,3),(3,2),(2,1),(2,2),(4,3),(4,2),(4,1)"
# )
# print("write")


# cur.execute(
#     "SELECT readers.name,books.book_name FROM users JOIN readers ON readers.id = users.reader_id JOIN books ON books.id = users.book_id"
    
#     )


# data = cur.fetchall()

# for d in data:
#     print(d)
